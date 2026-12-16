# Data Directory

## Files

| File                      | Description                                                                 |
|---------------------------|-----------------------------------------------------------------------------|
| `ndvi_matched.csv`        | The three matched NDVI–temperature observations used in the pilot.          |
| `temperature_cleaned.csv` | Archived cleaned NASA POWER daily temperature series (955 rows).   |

## How the data were obtained

### Temperature (NASA POWER)

- Source: NASA POWER Data Access Viewer / API  
- Parameters: T2M, T2M_MAX, T2M_MIN  
- Location: approximate Lahore centroid (within the study bounding box)  
- Period: 1 January 2024 – 12 August 2026  
- Access: https://power.larc.nasa.gov/

### NDVI (MODIS)

- Product: MODIS Vegetation Indices 16-Day 500 m (MODIS-13A1-061)  
- Access: Microsoft Planetary Computer  
- Statistic: mean NDVI inside the study bounding box  
- Selected dates: 25 Jun 2024, 26 Jun 2025, 12 Jul 2026  

### Study Boundary

Approximate bounding box used for NDVI extraction:

- Longitude: 74.20° E – 74.55° E  
- Latitude:  31.35° N – 31.65° N  

## Matching Rule

The protocol specifies the nearest NASA POWER daily average temperature record within a **±10-day** tolerance of each NDVI date. In the archived matched CSV, the listed dates coincide with the NDVI dates. The exact search/tie-breaking procedure and per-row match offsets should be recorded in a future reproducible extraction/analysis script.

## Reproducibility and Important Notes

- The three matched rows are the only observations used for the NDVI–temperature comparison.
- The repository does not yet include the MODIS extraction code, exact item/band identifiers, pixel quality screening, scale/offset handling, or valid-pixel counts. The NDVI values therefore cannot yet be independently reproduced from the repository.
- No correlation, regression, or causal inference is performed or claimed.
- `temperature_cleaned.csv` is an archived snapshot. Re-running the fetch script retrieves a fresh version; record the retrieval date and version/provenance before comparing results.
- 2026 temperature data are incomplete (year-to-date through 12 August 2026).
