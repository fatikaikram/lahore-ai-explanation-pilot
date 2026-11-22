# Analysis Protocol (v2)

## 1. Study Boundary

- Longitude: 74.20° E – 74.55° E  
- Latitude:  31.35° N – 31.65° N  
- Used consistently for mean NDVI extraction.

## 2. Temperature Data

1. Download daily T2M, T2M_MAX, T2M_MIN from NASA POWER for the approximate study centroid (or bounding-box representative point).
2. Period: 2024-01-01 to 2026-08-12.
3. Clean: remove any –999 missing flags, create a single `date` column, verify no missing values in cleaned table.
4. Expected size after cleaning: ~955 rows.

## 3. NDVI Extraction

1. Access MODIS Vegetation Indices (MODIS-13A1-061 or equivalent 16-day 500 m product) via Microsoft Planetary Computer.
2. For each selected date, compute the mean NDVI inside the study bounding box.
3. Selected dates and resulting means:
   - 2024-06-25 → 0.3074
   - 2025-06-26 → 0.3413
   - 2026-07-12 → 0.3742

## 4. Matching Rule

- For each NDVI date, select the nearest available daily average temperature observation within a **±10-day** window.
- Record both the NDVI value and the matched temperature.
- Treat the resulting three pairs as descriptive only.

## 5. Analysis Steps (Python / Colab)

1. Load cleaned temperature CSV and NDVI table with `pandas`.
2. Inspect dimensions, column names, and missing values.
3. Plot daily average temperature time series with `matplotlib`.
4. Create a simple table of the three matched observations.
5. Create a scatter plot of Mean NDVI vs. Matched average temperature (label by year).
6. **Do not** compute correlation coefficients, p-values, or regression models (n = 3; different months).

## 6. Multilingual Evaluation

1. Present the identical numerical evidence + caution instruction to the AI system in three separate new chats (English, Urdu, Roman Urdu).
2. Save original responses before any scoring.
3. Score each response independently with the four-criterion rubric (max 8 points).
4. Record scores and any qualitative observations.

## 7. Outputs to Preserve

- Cleaned temperature CSV
- Matched NDVI–temperature CSV
- Time-series figure
- Scatter-plot figure
- Notebook / script
- Original AI responses
- Scoring sheet
- This protocol document
- Manuscript draft

## 8. Explicit Non-Claims

- No causal claim that vegetation produced the observed temperature differences.
- No claim of a city-wide or long-term vegetation trend from three observations.
- No statistical inference beyond simple description.
