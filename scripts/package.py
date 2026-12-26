"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
REGION = [F("region", "string", "Region: the UK, its four nations, England and Wales, or one of the Met Office's climate districts."),
          F("region_code", "string", "Met Office file name for the region (for example UK, Northern_Ireland, England_SE_and_Central_S).")]
def measures(kind):
    t = {"monthly": "for the month", "seasonal": "for the season", "annual": "for the year"}[kind]
    return [
        F("mean_temp_c", "number", f"Mean air temperature {t}, °C (from 1884)."),
        F("max_temp_c", "number", f"Mean of daily maximum temperatures {t}, °C (from 1884)."),
        F("min_temp_c", "number", f"Mean of daily minimum temperatures {t}, °C (from 1884)."),
        F("rainfall_mm", "number", f"Total rainfall {t}, mm (from 1836)."),
        F("sunshine_hours", "number", f"Total hours of bright sunshine {t} (from 1910)."),
        F("rain_days", "number", f"Days with at least 1 mm of rain {t} (an areal average, so not a whole number; from 1891)."),
        F("air_frost_days", "number", f"Days with air frost (minimum below 0 °C) {t} (an areal average; from 1931)."),
    ]
pkg = {
    "name": "uk-climate",
    "title": "UK Climate: Rainfall since 1836, Temperature since 1884, Sunshine since 1910",
    "description": "The UK's ten warmest years since the series began in 1884 have all come since 2006, with 2025 the warmest at 10.1 °C, and summer 2026 was the warmest on record. Monthly, seasonal and annual temperature, rainfall, sunshine, rain days and frost days for the UK, its four nations and its climate districts, from the Met Office. Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "UK temperature since 1884", "UK climate data", "UK annual mean temperature", "warmest years UK",
        "UK rainfall by year", "UK sunshine hours by year", "Met Office climate series", "HadUK-Grid",
        "Scotland Wales Northern Ireland England climate", "UK frost days", "UK summer temperature record", "UK weather statistics monthly",
    ],
    "licenses": [{
        "name": "OGL-UK-3.0",
        "title": "Open Government Licence v3.0 (Crown copyright, Met Office): the Met Office website terms of use license material on the site under the OGL v3.0",
        "path": "https://www.metoffice.gov.uk/policies/legal",
    }],
    "sources": [
        {"title": "Met Office National Climate Information Centre, UK and regional series (HadUK-Grid areal values)",
         "path": "https://www.metoffice.gov.uk/research/climate/maps-and-data/uk-and-regional-series"},
        {"title": "Met Office, series files (one per variable and region)",
         "path": "https://www.metoffice.gov.uk/pub/data/weather/uk/climate/datasets/Tmean/date/UK.txt"},
        {"title": "Met Office legal information (Open Government Licence)", "path": "https://www.metoffice.gov.uk/policies/legal"},
    ],
    "upkeep": {
        "mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 75,
        "gate": {"resources": {
            "uk-climate-annual": {"key": ["region_code", "year"], "maxKeyLoss": 0, "minRows": 3200},
            "uk-climate-monthly": {"key": ["region_code", "date"], "maxKeyLoss": 0, "minRows": 38000},
        }},
    },
    "resources": [
        {"path": "data/uk-climate-annual.csv", "name": "uk-climate-annual", "title": "UK and regional climate by year",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": REGION + [F("year", "integer", "Year. Annual values appear once the year is complete.")] + measures("annual"),
                    "primaryKey": ["region_code", "year"]}},
        {"path": "data/uk-climate-seasonal.csv", "name": "uk-climate-seasonal", "title": "UK and regional climate by season",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": REGION + [
             F("year", "integer", "Year; winter belongs to the year of its January and February (winter 2026 is December 2025 to February 2026)."),
             F("season", "string", "winter (Dec-Feb), spring (Mar-May), summer (Jun-Aug) or autumn (Sep-Nov).", constraints={"enum": ["winter", "spring", "summer", "autumn"]}),
         ] + measures("seasonal"), "primaryKey": ["region_code", "year", "season"]}},
        {"path": "data/uk-climate-monthly.csv", "name": "uk-climate-monthly", "title": "UK and regional climate by month",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": REGION + [F("year", "integer", "Year."), F("month", "integer", "Month, 1 to 12."),
                                        F("date", "yearmonth", "Year and month (YYYY-MM).")] + measures("monthly"),
                    "primaryKey": ["region_code", "date"]}},
    ],
    "views": [
        {
            "name": "uk-annual-temperature",
            "title": "The UK's ten warmest years since 1884 have all come since 2006",
            "description": "UK mean air temperature each year, °C, 1884 to 2025; the ten warmest years are marked. 2025 was the warmest at 10.1 °C. The last ten years averaged 9.6 °C, against 8.0 °C in 1884-1913.",
            "resourceName": "uk-climate-annual",
            "specType": "plot",
            "spec": {
                "height": 360, "marginLeft": 50,
                "x": {"tickFormat": "d", "label": None, "domain": [1884, 2030]},
                "y": {"grid": True, "label": "Mean temperature (°C)", "domain": [6.5, 10.5]},
                "marks": [
                    {"type": "line", "x": "year", "y": "mean_temp_c", "stroke": "#9ca3af", "filter": [{"field": "region_code", "eq": "UK"}]},
                    {"type": "dot", "x": "year", "y": "mean_temp_c", "fill": "#111827", "stroke": "#111827", "r": 3,
                     "filter": [{"field": "region_code", "eq": "UK"}, {"field": "mean_temp_c", "gte": 9.53}]},
                    {"type": "text", "staticData": [{"year": 2025, "v": 10.1, "label": "2025: 10.1 °C"}],
                     "x": "year", "y": "v", "text": "label", "dy": -10, "textAnchor": "end"},
                ],
            },
        },
        {
            "name": "uk-summer-temperature",
            "title": "Summer 2026 was the UK's warmest on record, beating 2025",
            "description": "UK mean air temperature in June to August, °C, 1884 to 2026. 2026 averaged 16.5 °C and 2025 16.1 °C; before that the record was 15.8 °C, in 2018.",
            "resourceName": "uk-climate-seasonal",
            "specType": "plot",
            "spec": {
                "height": 320, "marginLeft": 50,
                "x": {"tickFormat": "d", "label": None, "domain": [1884, 2030]},
                "y": {"grid": True, "label": "Summer mean temperature (°C)", "domain": [12, 17]},
                "marks": [
                    {"type": "line", "x": "year", "y": "mean_temp_c", "stroke": "#111827",
                     "filter": [{"field": "region_code", "eq": "UK"}, {"field": "season", "eq": "summer"}]},
                    {"type": "text", "staticData": [{"year": 2026, "v": 16.51, "label": "2026: 16.5 °C"}],
                     "x": "year", "y": "v", "text": "label", "dy": -8, "textAnchor": "end"},
                ],
            },
        },
    ],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
