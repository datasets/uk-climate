"""Download the Met Office UK and regional climate series (HadUK-Grid areal values) into archive/.

One whitespace-delimited text file per variable and region, from
https://www.metoffice.gov.uk/pub/data/weather/uk/climate/datasets/{variable}/date/{region}.txt
Saved as archive/{variable}/{region}.txt. Fails loudly on any HTTP error or a file without the expected header.

    python3 scripts/fetch.py
"""
import pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://www.metoffice.gov.uk/pub/data/weather/uk/climate/datasets/{v}/date/{r}.txt"
VARIABLES = ["Tmean", "Tmax", "Tmin", "Rainfall", "Sunshine", "Raindays1mm", "AirFrost"]
REGIONS = ["UK", "England", "Wales", "Scotland", "Northern_Ireland", "England_and_Wales", "England_N", "England_S",
           "Scotland_N", "Scotland_E", "Scotland_W", "England_E_and_NE", "England_NW_and_N_Wales", "Midlands",
           "East_Anglia", "England_SW_and_S_Wales", "England_SE_and_Central_S"]


def main():
    for v in VARIABLES:
        (ROOT / "archive" / v).mkdir(parents=True, exist_ok=True)
        for r in REGIONS:
            req = urllib.request.Request(BASE.format(v=v, r=r), headers={"User-Agent": "datahub.io data bot"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                text = resp.read().decode("utf-8")
            if "\nyear " not in text and "\nyear\t" not in text:
                raise SystemExit(f"{v}/{r}: no header row")
            (ROOT / "archive" / v / f"{r}.txt").write_text(text)
    print("fetched", len(VARIABLES) * len(REGIONS), "files")


if __name__ == "__main__":
    main()
