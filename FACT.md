# Fact check: uk-climate

Claims to check: the README lede, "What stands out" and caveats, the `description` and the two `views` (titles, descriptions, the warmest-ten threshold 9.53 °C, end labels).

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in the archived Met Office files: `archive/Tmean/UK.txt` column `ann`: 2025 10.10, 2022 10.03, 2023 9.97, 2014 9.88, 2024 9.79, 2006 9.70, 2020 9.62, 2011 9.61, 2007 9.56, 2017 9.53 (the ten highest); column `sum`: 2026 16.51, 2025 16.12, 2018 15.76, 2006 15.75. `archive/Sunshine/UK.txt` `ann` 2025 1644.8. `archive/AirFrost/UK.txt` `ann` mean 1961-1990 and 2016-2025. `archive/Rainfall/UK.txt` `ann` 1872 1437.9. The 2026 row has no December or annual value (December is blank mid-row, before the seasonal columns).

Claims not in the data: the licence (Met Office legal page).
