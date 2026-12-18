The UK's ten warmest years since 1884 have all come since 2006, and 2025 was the warmest, at 10.1 °C. Summer 2026 was the warmest on record. This dataset has the Met Office's official monthly, seasonal and annual series for the UK, its four nations, England and Wales, Northern and Southern England and nine climate districts: mean, maximum and minimum temperature since 1884, rainfall since 1836, sunshine since 1910, rain days since 1891 and frost days since 1931.

## What stands out

- **Every one of the ten warmest years is recent.** In order: 2025 (10.1 °C), 2022, 2023, 2014, 2024, 2006, 2020, 2011, 2007 and 2017. The last ten years (2016-2025) averaged 9.6 °C, 1.6 °C warmer than 1884-1913 (8.0 °C).
- **Two record summers in a row.** June to August 2026 averaged 16.5 °C, beating 2025 (16.1 °C); the record before was 15.8 °C, in 2018 (and 2006, 0.01 °C cooler).
- **2025 was also the sunniest year,** with 1,645 hours of sunshine, ahead of 2003 and 1995.
- **Fewer frosts.** The UK averaged 47 days of air frost a year in 2016-2025, against 65 in 1961-1990.
- **The wettest year is still 1872** (1,438 mm), followed by 2000 and 1903.

## Data

- `data/uk-climate-annual.csv`: one row per region and year.
- `data/uk-climate-seasonal.csv`: one row per region, year and season (winter is December to February and belongs to the year of its January).
- `data/uk-climate-monthly.csv`: one row per region and month.

Each has mean, maximum and minimum temperature (°C), rainfall (mm), sunshine (hours), days with at least 1 mm of rain and days with air frost. Regions: the United Kingdom, England, Wales, Scotland, Northern Ireland, England and Wales, Northern and Southern England, and nine climate districts (Northern, Eastern and Western Scotland; East and North East England; North West England and North Wales; Midlands; East Anglia; South West England and South Wales; South East and Central Southern England). Annual and seasonal values are the Met Office's own (means for temperature, totals for rain, sunshine and days) and appear once the period is complete.

## Caveats

- **Areal averages from a grid.** Each value is an average over a region of the Met Office's 1 km HadUK-Grid, built from the station network, not a reading at one place. Rain and frost days are averages over the area, so they are not whole numbers.
- **The Met Office revises recent values** as late station data arrives; the latest months can change slightly.
- **Each variable starts in a different year** (rainfall 1836, temperature 1884, rain days 1891, sunshine 1910, frost 1931); earlier cells are blank.

## Source and licence

Met Office National Climate Information Centre, [UK and regional series](https://www.metoffice.gov.uk/research/climate/maps-and-data/uk-and-regional-series) (areal values from HadUK-Grid), one text file per variable and region, last updated by the Met Office on 1 December 2026 and retrieved 18 December 2026; copies are in `archive/`.

Open Government Licence v3.0, Crown copyright. The Met Office's [legal information](https://www.metoffice.gov.uk/policies/legal): "The Website terms of use contain licence provisions under the terms of the UK Open Government Licence for Public Sector Information v3.0 which govern the use of material presented on this website, ..." Attribution: "Contains public sector information licensed under the Open Government Licence v3.0" (Met Office data © Crown copyright).

Changes made here: the 119 files joined into three tables (monthly, seasonal, annual), with region names written out.

## Upkeep

Living, updated monthly. The Met Office adds each month early in the next; a GitHub Action (`.github/workflows/update.yml`) runs on the 6th of each month, re-downloads all 119 files, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the charts are updated.
