# Data directory

## Included files

| File | Description |
|---|---|
| `temperature_cleaned.csv` | Archived cleaned daily NASA POWER temperature series, 955 rows. |
| `ndvi_matched.csv` | Three reported NDVI summaries and their recorded matched daily mean temperatures. |

## NASA POWER temperature series

The archived series covers 1 January 2024 through 12 August 2026. The request script uses the NASA POWER daily point endpoint and the following parameters:

- Coordinates: 31.50° N, 74.35° E (representative point within the study boundary).
- Parameters: T2M, T2M_MAX, and T2M_MIN, reported in °C.
- Requested period: 20240101–20260812.
- Community: `RE` (Renewable Energy).
- Cleaning: replace the NASA missing flag −999, remove rows with missing values, sort by date, and construct `date`, `year`, `month`, and `day` fields.
- Archived coverage: 955 daily rows, with no missing values in the stored columns.

NASA POWER meteorological data are based on MERRA-2, with GEOS-IT used for recent near-real-time extension. NASA describes the meteorological grid as 0.5° latitude by 0.625° longitude and the POWER time convention as solar local time. See the [daily API documentation](https://power.larc.nasa.gov/docs/services/api/temporal/daily/) and [meteorological source/validation page](https://power.larc.nasa.gov/docs/methodology/data/sources_meteorology/).

The exact retrieval timestamp and original JSON response for this archived CSV are not recorded. Re-running `src/fetch_nasa_power.py` retrieves fresh data and overwrites the CSV. Record the retrieval date, request URL/parameters, and a checksum before replacing the archive.

## MODIS NDVI summaries

The project identifies MODIS/Terra Vegetation Indices MOD13A1 Version 6.1, accessed through Microsoft Planetary Computer. The standard product is a 16-day composite at 500-m resolution; the product's NDVI band has scale factor 0.0001. The pilot reports mean NDVI inside the bounding box:

- 25 June 2024: 0.3074
- 26 June 2025: 0.3413
- 12 July 2026: 0.3742

Study bounding box: 74.20°–74.55° E and 31.35°–31.65° N.

The repository does not preserve the exact collection item/granule IDs, product composite dates, source asset, scale operation, fill-value handling, quality-screening rule, valid-pixel counts, geometry/CRS operation, or extraction code. The three values cannot be recreated from this repository alone. Product documentation describes the standard MOD13A1 product; it does not confirm which processing steps were used in these particular summaries. Official product page: [NASA Earthdata MOD13A1 V061](https://www.earthdata.nasa.gov/data/catalog/lpcloud-mod13a1-061).

## Matching and interpretation

The protocol specifies the nearest NASA POWER daily T2M record within ±10 days of each NDVI summary date. The stored table has a single `date` field and does not preserve a separate temperature date or matching offset. The three recorded temperatures happen to match NASA POWER T2M on the NDVI dates, but the original selection and tie-breaking operation cannot be verified. The script checks the same-date values and plots the archived rows; it does not reconstruct the original matching operation.

There are only three pairs. No correlation, regression, p-value, causal claim, or city-wide vegetation trend is supported. NASA POWER T2M is gridded air temperature, not MODIS land-surface temperature. The representative temperature point is not a spatial mean over the vegetation boundary.
