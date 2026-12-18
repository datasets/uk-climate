"""Build data/*.csv from the Met Office text files in archive/.

Each file has a header row (year, jan..dec, win, spr, sum, aut, ann) and one whitespace-separated row per year. Blank or dashes mean no value (the current year's missing months, or a winter season without the previous
December). Outputs: monthly, seasonal and annual tables, one row per region and period, one column per variable.
Annual and seasonal values are the Met Office's own (means for temperature, totals otherwise).

    python3 scripts/build.py
"""
import csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
VARIABLES = {  # file folder -> output column
    "Tmean": "mean_temp_c", "Tmax": "max_temp_c", "Tmin": "min_temp_c", "Rainfall": "rainfall_mm",
    "Sunshine": "sunshine_hours", "Raindays1mm": "rain_days", "AirFrost": "air_frost_days",
}
REGIONS = {
    "UK": "United Kingdom", "England": "England", "Wales": "Wales", "Scotland": "Scotland",
    "Northern_Ireland": "Northern Ireland", "England_and_Wales": "England and Wales", "England_N": "Northern England",
    "England_S": "Southern England", "Scotland_N": "Northern Scotland", "Scotland_E": "Eastern Scotland",
    "Scotland_W": "Western Scotland", "England_E_and_NE": "East and North East England",
    "England_NW_and_N_Wales": "North West England and North Wales", "Midlands": "Midlands", "East_Anglia": "East Anglia",
    "England_SW_and_S_Wales": "South West England and South Wales", "England_SE_and_Central_S": "South East and Central Southern England",
}
COLS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec", "win", "spr", "sum", "aut", "ann"]
SEASONS = {"win": "winter", "spr": "spring", "sum": "summer", "aut": "autumn"}


def parse(path):
    lines = path.read_text().splitlines()
    i = next(n for n, l in enumerate(lines) if l.startswith("year"))
    assert lines[i].split() == ["year"] + COLS, (path, lines[i])
    # Values are right-aligned under the header: each column ends where its header word ends.
    ends = [m.end() for m in re.finditer(r"\S+", lines[i])][1:]
    out = {}
    for line in lines[i + 1:]:
        if not line.strip():
            continue
        assert re.match(r"^\d{4}", line), (path, line)
        tokens = line.split()
        if len(tokens) == 18:
            cells = tokens[1:]
        else:
            # A partial row (the current year): blanks can sit mid-row (December before the seasons), so cut by position.
            starts = [4] + ends[:-1]
            cells = [line[a:b].strip() for a, b in zip(starts, ends)]
            assert [c for c in cells if c] == tokens[1:], (path, line)
        vals = {col: ("" if c.strip("-") == "" else str(float(c))) for col, c in zip(COLS, cells)}
        out[int(line[:4])] = vals
    return out


def main():
    data = {(v, r): parse(ROOT / "archive" / v / f"{r}.txt") for v in VARIABLES for r in REGIONS}
    monthly, seasonal, annual = [], [], []
    for code, name in REGIONS.items():
        years = sorted(set().union(*(data[(v, code)].keys() for v in VARIABLES)))
        for y in years:
            get = lambda v, col: data[(v, code)].get(y, {}).get(col, "")
            for m in range(12):
                row = {"region": name, "region_code": code, "year": y, "month": m + 1, "date": f"{y}-{m + 1:02d}"}
                row.update({out: get(v, COLS[m]) for v, out in VARIABLES.items()})
                if any(row[o] for o in VARIABLES.values()):
                    monthly.append(row)
            for col, season in SEASONS.items():
                row = {"region": name, "region_code": code, "year": y, "season": season}
                row.update({out: get(v, col) for v, out in VARIABLES.items()})
                if any(row[o] for o in VARIABLES.values()):
                    seasonal.append(row)
            row = {"region": name, "region_code": code, "year": y}
            row.update({out: get(v, "ann") for v, out in VARIABLES.items()})
            if any(row[o] for o in VARIABLES.values()):
                annual.append(row)
    (ROOT / "data").mkdir(exist_ok=True)
    for fname, rows in (("uk-climate-monthly.csv", monthly), ("uk-climate-seasonal.csv", seasonal), ("uk-climate-annual.csv", annual)):
        with open(ROOT / "data" / fname, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(fname, len(rows))


if __name__ == "__main__":
    main()
