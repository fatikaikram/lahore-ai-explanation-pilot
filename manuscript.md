# A Pilot Workflow for Lahore Temperature–NDVI Data and an Illustrative Multilingual AI-Explanation Exercise

## Recent Lahore Temperature and Vegetation Data

Exploratory pilot study

Prepared by Fatika Ikram  
16 December 2026

---

## Abstract

This exploratory project documents a Python workflow for inspecting daily 2-m air temperature from NASA POWER and three selected MODIS Normalized Difference Vegetation Index (NDVI) summaries for a Lahore-area region. The archived temperature series contains 955 daily records from 1 January 2024 through 12 August 2026. Across the full series, daily mean T2M averaged 25.42 °C (median 26.83 °C; SD 8.42 °C), and ranged from 7.68 °C to 41.48 °C. Monthly means show a repeating seasonal pattern, with June warmest in each available year. Daily maximum T2M exceeded 45 °C on 57 days. The 2026 record is incomplete, so these data describe this short period rather than a long-term climate trend. The three selected NDVI values were 0.3074, 0.3413, and 0.3742; matched daily mean temperatures were 38.76 °C, 31.10 °C, and 34.07 °C. NDVI increased across the three pairs, while temperature decreased and then increased. This small, differently timed sample cannot establish an association or vegetation-cooling effect. Five Lahore studies provide context on land-cover change, surface temperature, parks, and landscape patterns [1–5]. Their LST results measure a different quantity from the NASA POWER air-temperature series. One response in each of English, Urdu, and Roman Urdu received 8/8 under the project rubric. The original responses and criterion-level scores are not in the repository, and the MODIS extraction workflow is also missing. The temperature script and figures can be rerun, but the full pilot is only partially reproducible.

**Keywords:** Lahore; 2-m air temperature; land-surface temperature; NDVI; NASA POWER; MODIS; reproducibility; multilingual AI evaluation

---

## 1. Introduction

Urban heat is a significant environmental concern because roads, roofs, and concrete absorb solar energy and can retain heat after sunset. Satellite research often examines this process through land-surface temperature (LST), which describes the temperature of the ground and built surfaces rather than the air temperature people experience. That distinction matters when comparing satellite studies with the NASA POWER temperature data used here. LST is still useful for studying how urban growth, land cover, and green space relate to surface heating.

Lahore was selected because it is a large and rapidly changing city where researchers have studied urban expansion, vegetation, parks, and surface heat [1–5]. Those studies use satellite imagery and provide a longer-term or spatial view of surface conditions. This project takes a different approach. It combines recent NASA POWER air-temperature data, three selected MODIS NDVI summaries, a Python analysis workflow, and an illustrative exercise in explaining the same evidence in English, Urdu, and Roman Urdu.

The purpose is exploratory. The project does not claim that vegetation caused the observed temperature differences. It documents the workflow and identifies what a larger environmental study or multilingual evaluation would need.

## 2. Related Lahore research and the specific gap

Research on Lahore has already examined the relationship between heat and land cover through satellite-based analysis. Farid et al. used Landsat imagery from 1990 to 2020. They reported a decline in vegetation cover from 60.5% to 47.7% and an increase in built-up cover from 22.9% to 46.4%. Mean LST rose from 21.42 °C to 23.05 °C, while the urban–rural surface-temperature difference rose from 1.72 °C to 2.41 °C [1].

Other work has focused on parks. Hanif et al. examined 15 parks using Landsat-8 observations from June and November 2018. Their table reports cooling intensities of 2.4 °C for urban parks, 2.1 °C for theme parks, and 1.9 °C for street parks in June. In November, the reported values were 0.27 °C for street parks, 0.09 °C for theme parks, and 0.07 °C for urban parks [2]. The paper's prose does not consistently identify the highest-ranking park type, so the values here follow its numerical table. It also reports mean district LST of 35.5 °C in June and 21.5 °C in November. These are surface-temperature comparisons, not air-temperature differences.

The study by Saleem et al. compared Landsat observations from 1998 and 2017 across Lahore, Faisalabad, and Multan. It reported surface-temperature increases of about 2.0 °C, 2.2 °C, and 2.4 °C, respectively. Built-up and barren areas were warmer than greener areas [3]. Tariq and Mumtaz examined Lahore land-cover maps from 1990, 2004, and 2018. Built-up area increased from 342.54 km² to 720.31 km², while vegetation declined from 724.53 km² to 560.63 km². Their later CA–Markov values are projections, not observed change [4].

Recent work has also considered the arrangement of green and built-up spaces. Nasar-u-Minallah et al. used Landsat observations from 2000, 2010, and 2020. They reported mean LSTs of 18.87 °C, 20.93 °C, and 22.54 °C. Impervious areas were roughly 3 °C warmer than urban green spaces, and landscape patterns were related to LST [5].

| Study | Design and period | Reported findings |
|---|---|---|
| Farid et al. [1] | Landsat classification and surface-temperature analysis, 1990–2020 | Vegetation share: 60.5% → 47.7%; built-up share: 22.9% → 46.4%; mean LST: 21.42 °C → 23.05 °C; surface urban heat island (SUHI): 1.72 °C → 2.41 °C. |
| Hanif et al. [2] | 15 parks; June and November Landsat-8 observations in 2018 | June cooling intensity: 1.9–2.4 °C across park types; November table values: 0.07–0.27 °C. |
| Saleem et al. [3] | Landsat comparison, 1998 and 2017, across three Punjab districts | Reported surface-temperature increases: about 2.0 °C for Lahore, 2.2 °C for Faisalabad, and 2.4 °C for Multan. |
| Tariq and Mumtaz [4] | Lahore Landsat maps for 1990, 2004, 2018; CA–Markov scenarios | Built-up area: 342.54 → 720.31 km²; vegetation: 724.53 → 560.63 km². Projected built-up area reaches 830.22–955.53 km² in 2032–2046 scenarios. |
| Nasar-u-Minallah et al. [5] | Landsat LST and landscape metrics, 2000, 2010, 2020 | Mean LST: 18.87 °C → 20.93 °C → 22.54 °C; impervious surfaces were roughly 3 °C warmer than green spaces. |

**Table 1.** Selected quantitative results from five Lahore-focused remote-sensing studies. The periods, spatial extents, classifications, and LST methods differ; values are not a harmonized time series and are not directly comparable with NASA POWER T2M.

The present project differs in scale and purpose. Previous studies have examined Lahore’s urban heat, vegetation, parks, land-cover change, and LST with historical and spatial satellite analyses [1–5]. This project pairs a recent NASA POWER temperature series with three selected MODIS NDVI summaries and adds a multilingual explanation exercise. It is not intended to replace larger spatial studies. Its purpose is to provide a compact workflow that can be inspected and expanded. The three observations do not establish whether vegetation reduced temperature.

### Research question

What descriptive patterns appear in the archived 2024–12 August 2026 NASA POWER daily temperature data and three reported NDVI–temperature pairs, and what did the documented one-response-per-language AI exercise report about explaining those data in English, Urdu, and Roman Urdu?

### Objectives

1. Describe the temporal coverage and seasonal pattern in the archived daily temperature series.
2. Report the three selected NDVI summaries and their matched daily mean temperatures without causal or trend claims.
3. Provide a reproducible script for temperature summaries and figures.
4. Document the scope and auditability limits of the multilingual AI explanation exercise.
5. Identify the data and evaluation materials needed for a stronger follow-up study.

## 3. Data and methods

### 3.1 Study region

The study focuses on a Lahore-area bounding box extending approximately from 74.20° to 74.55° E and from 31.35° to 31.65° N. The vegetation summaries use this boundary. Temperature was requested for a representative point at 31.50° N, 74.35° E, within the box. This region represents a Lahore-area pilot and does not describe every neighborhood or land-cover type in the city.

### 3.2 NASA POWER temperature data

Daily temperature data were collected from the NASA POWER daily point endpoint for 1 January 2024 through 12 August 2026 [7, 8]. The archived CSV contains 955 observations and the fields `date`, `year`, `month`, `day`, `T2M`, `T2M_MAX`, and `T2M_MIN`. T2M is daily average air temperature at 2 meters; T2M_MAX and T2M_MIN are daily maximum and minimum temperature. Values are in degrees Celsius. The request used coordinates 31.50° N and 74.35° E, the Renewable Energy community setting, and parameters T2M, T2M_MAX, and T2M_MIN for 20240101 through 20260812. NASA POWER's meteorological product is based on MERRA-2 and may append GEOS-IT for near-real-time data. Its nominal grid is 0.5° latitude by 0.625° longitude, and POWER describes conversion to solar local time [7, 8].

The cleaning code replaces NASA's −999 missing-value flag, removes missing rows, and sorts by date. The archived CSV has no missing values in its seven columns. The exact retrieval time and original response metadata were not saved. NASA advises allowing recent values to mature before using them in climate-trend analysis [8]. This short pilot does not estimate a climate trend.

### 3.3 MODIS NDVI summaries

Vegetation was represented using NDVI, a satellite measure of vegetation greenness that does not directly count trees or fully measure vegetation health [6]. The MODIS/Terra MOD13A1 Version 6.1 product has a 500-m spatial resolution and a 16-day compositing period. Its documented NDVI scale factor is 0.0001 [6]. The repository reports mean NDVI within the study boundary for three selected dates: 0.3074 on 25 June 2024, 0.3413 on 26 June 2025, and 0.3742 on 12 July 2026.

The NDVI data came from the MODIS Vegetation Indices product accessed through Microsoft Planetary Computer [6]. The values and dates are recorded in `data/ndvi_matched.csv`. The repository does not include the selected product items, exact composite dates, quality-screening procedure, scale handling, valid-pixel counts, or extraction code. These values are reported as supplied in the pilot dataset and cannot be independently reproduced from the repository alone.

### 3.4 Date matching and descriptive analysis

The project protocol specifies selecting the nearest daily T2M value within ±10 days of each NDVI date. The matched CSV records temperatures of 38.76 °C, 31.10 °C, and 34.07 °C for the three listed dates. In the archived table, each temperature date coincides with the corresponding NDVI date. The matching offset is therefore zero days for each row as recorded. The end-to-end selection logic is not yet implemented in the script, so the archived rows rather than a reconstructed matching operation are the basis of the plotted comparison.

The repository includes `src/analysis_example.py`, which loads the archived temperature and three-row matched CSV files, checks required fields and missing values, and prints descriptive temperature summaries. It regenerates the daily time series, monthly-mean chart, and three-point scatter plot. Monthly means are arithmetic means of the available daily T2M records. The script does not calculate a correlation, p-value, or regression. The MODIS extraction and exact matching search are not reproduced end-to-end.

### 3.5 Multilingual AI explanation exercise

The manuscript reports that the same numerical observations and caution instructions were presented to Claude in separate new chats in English, Urdu, and Roman Urdu. One response per language was scored by one evaluator against factual accuracy, appropriate caution, clarity, and consistency with the data. Each criterion was scored from zero to two, giving a maximum of eight points. The English prompt is included in this manuscript; the Urdu and Roman Urdu prompts are described as equivalent translations in project notes.

The English prompt used in the exercise was recorded as follows:

> You are evaluating a small exploratory research pilot in Lahore. The study uses three NDVI observations from MODIS satellite data: 0.3074 in June 2024, 0.3413 in June 2025, and 0.3742 in July 2026. The matched average temperature observations from NASA POWER were 38.76 °C, 31.10 °C, and 34.07 °C. Please explain what pattern these three observations show. Do not claim that vegetation caused the temperature differences. Clearly state the main limitation of using only three observations. Keep the explanation simple and separate what the data show from what they cannot prove.

The four criteria were factual accuracy, appropriate caution, clarity, and consistency with the data. A zero indicated a material error or omission; one indicated partial success or a minor error; two indicated correct, clear, and appropriately limited treatment. For data consistency, a full score required noting the small sample, different months, and uncontrolled factors. The exact Urdu and Roman Urdu prompt text, response records, model/version/date metadata, and criterion-level score justifications are not included in the repository. Accordingly, the reported scores cannot be independently audited. The exercise is illustrative and does not estimate general accuracy or language parity.

## 4. Findings

### 4.1 Daily temperature coverage, distribution, and seasonal pattern

The cleaned file contains 955 daily observations from 1 January 2024 through 12 August 2026. It has no missing values in its seven stored fields. The annual coverage is 366 days in 2024, 365 days in 2025, and 224 days in 2026.

Across all 955 observations, daily mean T2M averaged 25.42 °C, with a median of 26.83 °C and a standard deviation of 8.42 °C. The 5th and 95th percentiles were 12.00 °C and 37.91 °C. The full observed range of daily mean T2M was 7.68–41.48 °C. These summary statistics combine winter and summer days and therefore describe the full short archive, not a stable annual climate normal.

| Coverage year | Days | Mean T2M (°C) | Median (°C) | SD (°C) | Highest daily mean (°C) | Lowest daily mean (°C) |
|---|---:|---:|---:|---:|---:|---:|
| 2024 | 366 | 25.24 | 26.48 | 8.83 | 41.48 | 10.23 |
| 2025 | 365 | 25.01 | 26.27 | 7.85 | 41.40 | 10.76 |
| 2026 through 12 Aug | 224 | 26.40 | 29.06 | 8.58 | 39.62 | 7.68 |

**Table 2.** Annual descriptive statistics for daily mean T2M. The 2026 row covers only 1 January–12 August.

The complete years 2024 and 2025 had similar annual means, differing by 0.23 °C. The 2026 mean of 26.40 °C covers only January through 12 August and is affected by the missing later-year months. A same-window January–July comparison gives means of 26.05 °C in 2024, 26.65 °C in 2025, and 26.14 °C in 2026. These brief year-to-year contrasts are descriptive and do not estimate a long-term trend.

The monthly values show a recurring warm-season peak. June had the highest monthly mean in each year: 38.44 °C in 2024, 36.52 °C in 2025, and 35.32 °C in 2026. July means were 34.92 °C, 30.83 °C, and 34.10 °C. The 2025 July mean was 4.09 °C below the 2024 value and 3.27 °C below the 2026 value. April also differed across years: its mean was 26.82 °C in 2024, 31.19 °C in 2025, and 26.95 °C in 2026. The complete monthly record is shown below; parenthetical values give the number of available daily observations.

| Month | 2024 mean (days) | 2025 mean (days) | 2026 mean (days) |
|---|---:|---:|---:|
| January | 12.25 (31) | 13.78 (31) | 12.01 (31) |
| February | 14.36 (29) | 17.19 (28) | 17.76 (28) |
| March | 20.49 (31) | 21.93 (31) | 23.13 (31) |
| April | 26.82 (30) | 31.19 (30) | 26.95 (30) |
| May | 34.76 (31) | 34.63 (31) | 33.23 (31) |
| June | 38.44 (30) | 36.52 (30) | 35.32 (30) |
| July | 34.92 (31) | 30.83 (31) | 34.10 (31) |
| August | 30.19 (31) | 29.07 (31) | 30.91 (12) |
| September | 29.35 (30) | 28.30 (30) | — |
| October | 26.45 (31) | 23.98 (31) | — |
| November | 21.10 (30) | 17.49 (30) | — |
| December | 13.52 (31) | 14.89 (31) | — |

**Table 3.** Monthly means of daily T2M in °C. A dash indicates months after the archive end date; August 2026 is partial.

The largest daily maximum temperature, T2M_MAX, was 49.36 °C on 11 June 2025. The highest daily mean T2M was 41.48 °C on 18 June 2024. The lowest daily mean was 7.68 °C on 24 January 2026, when the daily minimum T2M_MIN was 0.93 °C. These extrema are values in this archived NASA POWER point series, not independent station records.

| Coverage year | Days | Daily mean T2M > 35 °C | Daily mean T2M > 40 °C | Daily T2M_MAX > 45 °C |
|---|---:|---:|---:|---:|
| 2024 | 366 | 64 | 6 | 31 |
| 2025 | 365 | 36 | 8 | 18 |
| 2026 through 12 Aug | 224 | 42 | 0 | 8 |
| **Full archive** | **955** | **142** | **14** | **57** |

**Table 4.** Counts of days above selected thresholds in the archived series. The 2026 counts cover an incomplete year. T2M and T2M_MAX are separate daily variables, so the threshold columns use different measures.

![Daily mean 2-m air temperature in the archived Lahore-area series](figures/daily_temperature_2024_2026.png)

**Figure 1.** Daily mean 2-m air temperature from the archived NASA POWER point series, 1 January 2024–12 August 2026. The final year is incomplete.

![Monthly mean 2-m air temperature by year](figures/monthly_mean_temperature_2024_2026.png)

**Figure 2.** Monthly means of daily T2M by year. August 2026 uses 12 days; remaining 2026 months after August are absent because the series ends on 12 August.

### 4.2 Three selected NDVI–temperature pairs

The reported mean NDVI values increased at each selected date: by 0.0339 from June 2024 to June 2025, then by 0.0329 to July 2026. The total difference between the first and last reported NDVI summaries is 0.0668. These are differences among three selected summaries, not a city-wide vegetation trend.

Their paired daily mean temperatures did not move in one direction. T2M fell by 7.66 °C from the first pair to the second, then rose by 2.97 °C in the third pair. The 2026 matched value was 4.69 °C below the 2024 value. The matched daily observations also sit in a broader seasonal context: June mean T2M was 38.44 °C in 2024 and 36.52 °C in 2025, while July mean T2M was 34.10 °C in 2026. The 2025 matched daily value of 31.10 °C is below that month's mean; a single daily observation should not be read as a monthly estimate.

| NDVI summary date | Mean NDVI | Matched daily mean T2M | Month |
|---|---:|---:|---|
| 25 June 2024 | 0.3074 | 38.76 °C | June |
| 26 June 2025 | 0.3413 | 31.10 °C | June |
| 12 July 2026 | 0.3742 | 34.07 °C | July |

**Table 5.** Three selected NDVI summaries and the matched NASA POWER daily mean temperature recorded in the repository.

![Three selected NDVI and temperature observations](figures/ndvi_temperature_scatter.png)

**Figure 3.** Three reported NDVI–T2M pairs. Labels include the year and month. The points are descriptive and do not support a statistical association estimate.

The selected values do not show a consistent inverse pairing. This does not establish that vegetation has no cooling effect. A three-point comparison cannot separate vegetation from seasonal timing, weather, land cover, or other conditions. It also compares an area-mean satellite index with a gridded air-temperature estimate at a representative point.

### 4.3 Reported AI rubric scores

| Language form | Accuracy | Caution | Clarity | Data consistency | Total |
|---|---:|---:|---:|---:|---:|
| English | 2/2 | 2/2 | 2/2 | 2/2 | 8/8 |
| Urdu | 2/2 | 2/2 | 2/2 | 2/2 | 8/8 |
| Roman Urdu | 2/2 | 2/2 | 2/2 | 2/2 | 8/8 |

**Table 6.** Scores reported in the manuscript for one response per language form. The responses and scoring justifications are not included in the repository.

The scoring summary says that each response described the selected NDVI rise and the temperature decrease-then-increase, noted the three-observation limitation, and avoided a causal claim. Since the source responses and criterion-level records are unavailable, those statements and totals remain reported results rather than independently verifiable results. One evaluator and one response per language cannot characterize broader language performance.

## 5. Discussion

The temperature series shows a repeating seasonal pattern, with June as the warmest monthly mean in each year. April and July varied between years. Annual means were similar in 2024 and 2025, while the 2026 mean covers only January through 12 August. In the matched January–July period, the 2025 mean was 0.60 °C higher than 2024, and the 2026 mean fell between them. These short comparisons describe the archived data; they do not estimate a long-term trend. The threshold counts and dated extremes add detail to this point/grid-cell series, but they are not station records or city-wide exposure counts.

Earlier Lahore studies generally report warmer built-up surfaces and cooler conditions associated with vegetation or parks [1–5]. Their findings come from larger spatial datasets and measure land-surface temperature. This pilot uses a short NASA POWER 2-m air-temperature series at a representative point. The different measurements, dates, and spatial scales mean the studies provide context rather than a direct comparison with this series.

The three selected NDVI values increase by 0.0668 from first to last, while their daily mean temperature pairs fall and then rise. They do not provide a stable inverse relationship. The matched 2025 daily T2M of 31.10 °C is 5.42 °C below the June 2025 monthly mean of 36.52 °C, illustrating how one selected day differs from its month-level context. The NDVI summaries also lack source-item and quality-screening records. The pairwise comparison therefore cannot isolate vegetation effects from date selection, seasonal conditions, weather, or the different spatial supports of the products.

The present contribution is an exploratory workflow demonstration and an illustrative explanation exercise. The temperature summaries and figures can be regenerated from the included CSV and script. The MODIS extraction and AI scoring records are not included, so the full study cannot yet be reproduced from the repository alone.

## 6. Limitations and next steps

The environmental comparison contains only three reported NDVI pairs. The selected dates are not a balanced seasonal sample, and the temperature and vegetation variables differ in scale and measurement. The area boundary does not separate parks, residential land, roads, or other cover types. The exact MODIS assets, QA filtering, scale handling, and aggregation procedure are not preserved. The temperature archive also lacks its original retrieval timestamp and API response metadata.

The AI exercise used one system, one reported response per language, and one evaluator. The prompts asked the system to avoid causal claims, which is appropriate for the task but means the rubric tests response to explicit guidance. Original responses, exact translated prompts, model/version metadata, and scoring notes are required before those results can be audited or extended.

A stronger follow-up should preserve reproducible MODIS extraction code, exact granule and band identifiers, quality filtering, scale handling, pixel counts, and exact composite dates. It should use repeated, season-matched observations and distinguish parks or land-cover classes if a spatial cooling question is intended. The temperature series should be versioned with request parameters and retrieval date. The AI evaluation should retain verbatim prompts and outputs, use multiple responses and systems, and include independent evaluators with documented disagreement resolution.

## 7. Conclusion

This project developed a small pilot for examining recent temperature and vegetation data in Lahore. The Python workflow describes the archived NASA POWER series, including annual and monthly patterns, threshold counts, and dated extremes. June had the warmest monthly mean in each available year, but the short record and incomplete 2026 data do not establish a long-term trend. The five studies reviewed here provide a broader picture of Lahore land-cover and surface-temperature research; their LST results are not the same measurement as NASA POWER air temperature.

The three selected NDVI values were progressively higher, while their matched temperatures decreased and then increased. One response in each language received 8/8 in the reported AI exercise, but the original responses and detailed scoring notes are missing. The project is therefore a partially reproducible exploratory workflow, not an estimate of vegetation cooling in Lahore.

## References

1. Farid, N., Moazzam, M. F. U., Ahmad, S. R., Coluzzi, R., & Lanfredi, M. (2022). Monitoring the impact of rapid urbanization on land surface temperature and assessment of surface urban heat island using Landsat in megacity (Lahore) of Pakistan. *Frontiers in Remote Sensing, 3*, 897397. https://doi.org/10.3389/frsen.2022.897397
2. Hanif, A., Nasar-u-Minallah, M., Zia, S., & Ashraf, I. (2022). Mapping and analyzing the park cooling intensity in mitigation of urban heat island effect in Lahore, Pakistan. *Korean Journal of Remote Sensing, 38*(1), 127–137. https://doi.org/10.7780/kjrs.2022.38.1.10
3. Saleem, M. S., Ahmad, S. R., Shafiq-Ur-Rehman, & Javed, M. A. (2020). Impact assessment of urban development patterns on land surface temperature by using remote sensing techniques: A case study of Lahore, Faisalabad and Multan district. *Environmental Science and Pollution Research, 27*(32), 39865–39878. https://doi.org/10.1007/s11356-020-10050-5
4. Tariq, A., & Mumtaz, F. (2023). Modeling spatio-temporal assessment of land use land cover of Lahore and its impact on land surface temperature using multi-spectral remote sensing data. *Environmental Science and Pollution Research, 30*(9), 23908–23924. https://doi.org/10.1007/s11356-022-23928-3
5. Nasar-u-Minallah, M., Haase, D., & Qureshi, S. (2024). Evaluating the impact of landscape configuration, patterns and composition on land surface temperature: An urban heat island study in the Megacity Lahore, Pakistan. *Environmental Monitoring and Assessment, 196*(7), 627. https://doi.org/10.1007/s10661-024-12758-0
6. Didan, K. (2021). *MODIS/Terra Vegetation Indices 16-Day L3 Global 500m SIN Grid V061* [Data set]. NASA Land Processes Distributed Active Archive Center. https://doi.org/10.5067/MODIS/MOD13A1.061
7. NASA Langley Research Center. (n.d.). *NASA POWER daily API documentation*. https://power.larc.nasa.gov/docs/services/api/temporal/daily/
8. NASA Langley Research Center. (n.d.). *NASA POWER meteorological data sources and validation*. https://power.larc.nasa.gov/docs/methodology/data/sources_meteorology/

## AI-use disclosure

AI tools supported brainstorming, language editing, translation checks, and the reported explanation exercise. The researcher selected the research question, assembled and checked the archived data, ran the Python workflow, interpreted the descriptive results, and reviewed the manuscript. AI-generated text was not treated as environmental evidence.

## Reproducibility note

Run `python src/analysis_example.py` from the repository root to regenerate the daily temperature, monthly temperature, and NDVI scatter figures and print temperature summaries from the archived CSV files. This reruns the descriptive analysis but does not recreate the MODIS extraction, prove the recorded matching operation, or audit the AI scores. The repository is therefore partially reproducible. The Mendeley-compatible bibliography is supplied as `references.bib`.
