# A Partially Reproducible Descriptive Workflow for Lahore Temperature and Vegetation Data

## Descriptive analysis of archived NASA POWER data and reported MODIS summaries

Exploratory pilot study

Prepared by Fatika Ikram  
16 December 2026

---

## Abstract

This exploratory report documents a beginner-oriented workflow for inspecting a recent NASA POWER 2-m air-temperature series for a Lahore-area point and describing three reported MODIS Normalized Difference Vegetation Index (NDVI) summaries. A secondary, illustrative exercise considers how this small set of observations may be explained in English, Urdu, and Roman Urdu; it is not an evaluation of AI language performance. The archived daily temperature file contains 955 records from 1 January 2024 through 12 August 2026. Across the archive, daily mean T2M averaged 25.42 °C (median 26.83 °C; SD 8.42 °C), with a range of 7.68–41.48 °C. Monthly means show a seasonal cycle, with June highest in each year: 38.44 °C in 2024, 36.52 °C in 2025, and 35.32 °C in 2026. Daily T2M_MAX exceeded 45 °C on 57 days. The 2026 record is partial and the short series is descriptive, not a climate-trend analysis. The three reported NDVI summaries rose from 0.3074 to 0.3413 to 0.3742; paired daily mean temperatures recorded in the CSV fell from 38.76 °C to 31.10 °C and then rose to 34.07 °C. The three reported temperatures match same-date T2M values in the NASA POWER file, but the original ±10-day selection cannot be checked. These three differently timed pairs do not establish an association or vegetation-cooling effect. Five Lahore-focused remote-sensing studies provide broader evidence of land-cover change, warming LST, park-to-buffer differences, and landscape-pattern associations, but their LST results are not directly comparable to this point/grid-cell air-temperature series. The temperature summaries and figures can be rerun from the archived files and script, but the NDVI extraction and original AI exercise cannot be reproduced from the available records. Accordingly, this report is a descriptive workflow, not an environmental-effect study or an AI-performance evaluation, and is only partially reproducible.

**Keywords:** Lahore; 2-m air temperature; NDVI; NASA POWER; MODIS; descriptive analysis; reproducibility

---

## 1. Introduction

Urban heat is relevant to Lahore, where satellite studies have examined urban expansion, land-cover change, parks, and surface heating. Those studies generally analyze land-surface temperature (LST), the radiometric temperature of the ground and built surfaces. LST differs from 2-m air temperature, which is closer to the air-temperature quantity represented by weather observations. The distinction matters when comparing published satellite results with the NASA POWER series used here.

Previous Lahore research is substantial rather than absent. Landsat analyses have mapped multi-decadal land-cover change and surface urban heat-island conditions; a separate study assessed cooling differences across 15 parks; other work examined development patterns and landscape configuration [1–5]. These studies provide spatial and historical evidence about surface thermal patterns. The current project instead documents a short recent gridded air-temperature record and three reported vegetation summaries, with a small illustrative explanation exercise as secondary context.

The project is a descriptive workflow report, not a new estimate of city-wide vegetation cooling. Its purpose is to make the archived temperature data, calculations, figures, and limitations easier to inspect, while identifying what would be needed for a reproducible environmental analysis. The multilingual explanation exercise is secondary and cannot support claims about model performance.

## 2. Related Lahore research and project scope

Lahore’s heat literature uses several complementary spatial designs. Farid et al. classified Landsat TM/OLI imagery for 1990, 2000, 2010, and 2020. Their results show vegetation cover falling from 60.5% to 47.7%, while built-up cover rose from 22.9% to 46.4%. March mean LST estimates increased from 21.42 °C to 23.05 °C, and the urban–rural surface-temperature difference increased from 1.72 °C to 2.41 °C [1].

Hanif et al. analyzed 15 parks with Landsat-8 observations in June and November 2018. Their park cooling intensities varied by park type and season. The reported June values were 2.4 °C for urban parks, 2.1 °C for theme parks, and 1.9 °C for street parks. Their November table reports 0.27 °C for street parks, 0.09 °C for theme parks, and 0.07 °C for urban parks [2]. The paper also reports mean district LST of 35.5 °C in June and 21.5 °C in November. Its narrative is inconsistent about which park type ranks highest, so the values here follow its numerical table. These are park-to-buffer LST comparisons, not air-temperature differences. Saleem et al. compared Landsat observations from 1998 and 2017 across Lahore, Faisalabad, and Multan. They reported surface-temperature increases of about 2.0 °C, 2.2 °C, and 2.4 °C in those districts, respectively; built-up and barren areas were warmer than more vegetated areas [3].

Tariq and Mumtaz mapped Lahore for 1990, 2004, and 2018 and then modeled future land-cover scenarios. Between their historical endpoints, built-up area rose from 342.54 km² to 720.31 km², while vegetation area declined from 724.53 km² to 560.63 km². Their projections extend built-up expansion to 2032 and 2046; those future values are modeled scenarios, not observed change [4]. Nasar-u-Minallah et al. compared Landsat-derived LST and landscape metrics for 2000, 2010, and 2020. They reported mean LSTs of 18.87 °C, 20.93 °C, and 22.54 °C. From 2000 to 2020, built-up area increased by 17.57% and vegetation declined by 13.32%. Impervious surfaces averaged roughly 3 °C warmer than urban green spaces, and landscape fragmentation and configuration were also related to LST [5].

| Study | Design and period | Reported findings |
|---|---|---|
| Farid et al. [1] | Landsat classification and surface-temperature analysis, 1990–2020 | Vegetation share: 60.5% → 47.7%; built-up share: 22.9% → 46.4%; March mean LST: 21.42 °C → 23.05 °C; surface urban heat island (SUHI): 1.72 °C → 2.41 °C. |
| Hanif et al. [2] | 15 parks; June and November Landsat-8 observations in 2018 | June cooling intensity: 1.9–2.4 °C across park types; November table values: 0.07–0.27 °C. |
| Saleem et al. [3] | Landsat comparison, 1998 and 2017, across three Punjab districts | Reported surface-temperature increases: about 2.0 °C for Lahore, 2.2 °C for Faisalabad, and 2.4 °C for Multan. |
| Tariq and Mumtaz [4] | Lahore Landsat maps for 1990, 2004, 2018; CA–Markov scenarios | Built-up area: 342.54 → 720.31 km²; vegetation: 724.53 → 560.63 km². Projected built-up area reaches 830.22–955.53 km² in 2032–2046 scenarios. |
| Nasar-u-Minallah et al. [5] | Landsat LST and landscape metrics, 2000, 2010, 2020 | Mean LST: 18.87 °C → 20.93 °C → 22.54 °C; impervious surfaces were roughly 3 °C warmer than green spaces. |

**Table 1.** Selected quantitative results from five Lahore-focused remote-sensing studies. The periods, spatial extents, classifications, and LST methods differ; values are not a harmonized time series and are not directly comparable with NASA POWER T2M.

These studies show that Lahore already has multi-decadal land-cover/LST studies, park-specific cooling comparisons, cross-city comparisons, and analyses of landscape configuration. The present repository combines a recent NASA POWER point/grid-cell 2-m air-temperature series, three reported MODIS NDVI summaries, and a runnable beginner-level temperature-analysis script. This is a descriptive workflow and research-communication contribution, not evidence that the environmental heat topic is unstudied. The AI explanation exercise is illustrative and secondary. The three NDVI summaries do not fill an empirical gap about vegetation cooling. The literature discussion is focused rather than systematic; the repository does not preserve a database search, search date, or selection log.

### Research question

What descriptive patterns appear in the archived 2024–12 August 2026 NASA POWER daily temperature data, and how can the repository make the temperature summaries and three reported NDVI–temperature pairs transparent while identifying the limits on their reproducibility?

### Objectives

1. Describe the temporal coverage and seasonal pattern in the archived daily temperature series.
2. Report the three selected NDVI summaries and their paired daily mean temperatures without causal or trend claims.
3. Provide a reproducible script for temperature summaries and figures.
4. Identify the data and provenance records needed to reproduce the environmental comparison.
5. Record the limits of the secondary illustrative explanation exercise without treating it as a performance evaluation.

## 3. Data and methods

### 3.1 Study region

The vegetation summaries are reported for a bounding box from approximately 74.20° to 74.55° E and 31.35° to 31.65° N. Temperature was requested for the representative point at 31.50° N, 74.35° E, which lies within that box. The bounding box and point are not a neighborhood-resolved map of Lahore. A point/grid-cell value cannot describe every land-cover class or neighborhood within the city.

### 3.2 NASA POWER temperature data

The archived file `data/temperature_cleaned.csv` contains 955 daily rows from 1 January 2024 through 12 August 2026. Its fields are `date`, `year`, `month`, `day`, `T2M`, `T2M_MAX`, and `T2M_MIN`. T2M is daily mean 2-m air temperature; T2M_MAX and T2M_MIN are daily maximum and minimum 2-m air temperature. Values are in degrees Celsius. NASA POWER meteorological products use MERRA-2 and may append GEOS-IT data near real time; the underlying meteorological grid is nominally 0.5° latitude by 0.625° longitude. The daily API defaults to solar local time when no time-standard argument is specified [7, 8].

The companion request script uses the NASA POWER daily point endpoint, the Renewable Energy community setting, coordinates 31.50° N and 74.35° E, and parameters T2M, T2M_MAX, and T2M_MIN. It requests 20240101 through 20260812. The cleaning code replaces NASA's −999 missing-value flag, removes rows with missing values, and sorts by date. The archived cleaned file has no missing entries in its seven columns. The source snapshot's exact retrieval timestamp and response metadata are not recorded, so it is best treated as the frozen dataset used for this pilot, not as a versioned climate archive. NASA advises allowing recent data to mature before climate-trend analysis [8]; this short pilot does not conduct such an analysis.

### 3.3 MODIS NDVI summaries

NDVI is a spectral index related to vegetation greenness. The standard MODIS/Terra MOD13A1 Version 6.1 product is a 16-day composite at 500-m spatial resolution; its product documentation specifies an NDVI scale factor of 0.0001 [6]. The repository reports three area-mean values inside the study box: 0.3074 on 25 June 2024, 0.3413 on 26 June 2025, and 0.3742 on 12 July 2026.

These dates and values are recorded in `data/ndvi_matched.csv`. The protocol calls them selected dates but does not say whether they are composite dates or dates used to select satellite products. Exact composite dates, source granules, QA rules, and extraction code are not saved, so the MODIS values cannot be reproduced from the repository.

### 3.4 Pairing and descriptive analysis

The protocol says to select the nearest daily T2M value within ±10 days of each NDVI date. Comparing the three dates with the NASA POWER file confirms that the recorded values (38.76 °C, 31.10 °C, and 34.07 °C) match same-date T2M. The NDVI CSV does not store a separate temperature date or matching offset, so the original ±10-day selection cannot be audited. These are treated as three same-date descriptive observations. One daily T2M value does not represent the full 16-day MODIS composite period.

The Python script loads the archived CSVs, checks required fields and missing values, prints annual and monthly summaries, and generates a daily series plot, a monthly-mean plot, and a three-point scatter plot. Monthly means are arithmetic means of the available daily T2M records. The script does not fit a regression or calculate a correlation or p-value. It reports sample standard deviations (pandas `ddof=1`) and uses pandas' default linear interpolation for percentiles. The sample size of three, non-identical dates, and differing months do not support inferential analysis.

### 3.5 Multilingual AI explanation exercise

An earlier manuscript reports that Claude received numerical observations and caution instructions in separate English, Urdu, and Roman Urdu chats, with one response per language scored by one evaluator using a four-criterion rubric. The prompts are transcribed in `docs/prompts.md`; its Urdu text may contain OCR or encoding errors. The original chat exports, response texts, model/version, evaluation date, and itemized scoring reasons are unavailable, so the account cannot be independently audited. This exercise is secondary context, not a study of AI performance.

The archived prompt transcriptions list 37.97 °C for the July 2026 observation, whereas `data/ndvi_matched.csv` records 34.07 °C for 12 July 2026. The archived NASA POWER file also gives a T2M value of 34.07 °C for that date; 37.97 °C does not appear in its stored temperature fields. Because the original prompt exports and matching records are unavailable, the reason for the discrepancy—and which value was entered in the original AI chats—cannot be determined. We use 34.07 °C for the descriptive data analysis and retain 37.97 °C only as an archived transcription, not as a verified original input.

The revised English prompt below uses the archived 34.07 °C value. It is not a verified record of the prompt used in the original exercise:

> You are evaluating a small exploratory research pilot in Lahore. The study uses three NDVI observations from MODIS satellite data: 0.3074 in June 2024, 0.3413 in June 2025, and 0.3742 in July 2026. The data file lists daily mean T2M values from NASA POWER alongside them: 38.76 °C, 31.10 °C, and 34.07 °C. Please explain what pattern these three observations show. Do not claim that vegetation caused the temperature differences. Clearly state the main limitation of using only three observations. Keep the explanation simple and separate what the data show from what they cannot prove.

The archived rubric lists four criteria: factual accuracy, caution, clarity, and consistency with the data. Each criterion is scored from zero to two. The responses, model/version, evaluation date, and individual score justifications are not in the repository, so the earlier reported scores cannot be checked. They are not used here as findings. This was an illustrative explanation exercise, not a formal performance evaluation, and it cannot show equal performance across languages.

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

Their paired daily mean temperatures did not move in one direction. T2M fell by 7.66 °C from the first pair to the second, then rose by 2.97 °C in the third pair. The 2026 paired value was 4.69 °C below the 2024 value. The recorded daily observations also sit in a broader seasonal context: June mean T2M was 38.44 °C in 2024 and 36.52 °C in 2025, while July mean T2M was 34.10 °C in 2026. The 2025 recorded daily value of 31.10 °C is below that month's mean; a single daily observation should not be read as a monthly estimate.

| NDVI date recorded in CSV | Mean NDVI | Same-date daily mean T2M | Month |
|---|---:|---:|---|
| 25 June 2024 | 0.3074 | 38.76 °C | June |
| 26 June 2025 | 0.3413 | 31.10 °C | June |
| 12 July 2026 | 0.3742 | 34.07 °C | July |

**Table 5.** Three NDVI summaries and same-date daily mean T2M values. The NDVI dates are not confirmed composite dates; the original matching offsets are not stored.

![Three selected NDVI and temperature observations](figures/ndvi_temperature_scatter.png)

**Figure 3.** Three NDVI–T2M same-date pairs. Labels show the recorded NDVI dates, not confirmed composite dates. The points are descriptive and do not estimate an association.

The selected values do not show a consistent inverse pairing. This does not establish that vegetation has no cooling effect. A three-point comparison cannot separate vegetation from seasonal timing, weather, land cover, or other conditions. It also compares an area-mean satellite index with a gridded air-temperature estimate at a representative point.

### 4.3 Multilingual explanation exercise: documentation status

The repository preserves prompt transcriptions and a scoring rubric, but not the original prompt exports, AI responses, model/version, evaluation date, or criterion-level scoring justifications. A previous manuscript draft recorded perfect scores for all three language forms; these are omitted from the findings because the underlying records are unavailable. The exercise is retained only as an illustration of explaining the archived observations, not as a formal performance evaluation.

## 5. Discussion

The temperature summaries show both a clear seasonal cycle and short-term variation. June was the warmest monthly mean in each year, while April and July varied noticeably between years. The complete annual mean for 2024 exceeded that for 2025 by only 0.23 °C. In the same January–July calendar window, the 2025 mean was 0.60 °C higher than 2024, while the 2026 mean was between the two. This non-monotonic pattern over roughly two and a half years is not evidence for a warming or cooling trend. Threshold counts and extremes add detail about the archived series, but they remain model-grid outputs and are not station records or city-wide heat-exposure counts.

The comparison studies report multi-decadal or spatially resolved LST patterns. Farid et al. and Nasar-u-Minallah et al. both report rising LST alongside changes in built-up and vegetated cover [1] [5]. Hanif et al. report season- and park-type variation in park-to-buffer LST contrasts [2]. Saleem et al. report similar built-up/vegetation patterns across three Punjab districts [3], while Tariq and Mumtaz combine historical Lahore mapping with future scenarios [4]. Together, these findings support the relevance of vegetation and urban form to surface-heat research. They do not validate or contradict the present NASA POWER point series because LST and T2M are different quantities, and the years, spatial scales, and methods are not aligned.

The three selected NDVI values increase by 0.0668 from first to last, while their daily mean temperature pairs fall and then rise. They do not provide a stable inverse relationship. The paired 2025 daily T2M of 31.10 °C is 5.42 °C below the June 2025 monthly mean of 36.52 °C, illustrating how one selected day differs from its month-level context. The NDVI summaries also lack source-item and quality-screening records. The pairwise comparison therefore cannot isolate vegetation effects from date selection, seasonal conditions, weather, or the different spatial supports of the products.

The report’s contribution is a beginner-oriented, rerunnable descriptive workflow for an archived NASA POWER temperature series, accompanied by three reported NDVI summaries and explicit limits on their reproducibility. It complements, rather than replaces, Lahore’s established LST literature [1–5]. The current files do not support a causal environmental claim or a general conclusion about multilingual AI quality.

## 6. Limitations and next steps

The comparison contains only three NDVI pairs. Their temperatures match same-date NASA POWER records, but the CSV does not store separate temperature dates or matching offsets. The NDVI dates are not confirmed composite dates, and one daily T2M value does not represent a full 16-day composite. The dates are not seasonally balanced, the variables differ in scale, and the area boundary combines land-cover types. MODIS assets, QA filtering, scaling, and aggregation details are not saved. The temperature archive also lacks its retrieval timestamp and API response metadata.

The illustrative AI exercise used one system, one reported response per language, and one evaluator. The prompts asked the system to avoid causal claims, so the rubric tests responses to explicit guidance. The response texts, model/version and evaluation-date metadata, criterion-level scoring justifications, and confirmation of which July 2026 value appeared in the original prompt are needed before the scores can be audited. One response per language by one evaluator cannot establish equal performance across languages.

A stronger follow-up should preserve reproducible MODIS extraction code, exact granule and band identifiers, quality filtering, scale handling, pixel counts, and exact composite dates. It should use repeated, season-matched observations and distinguish parks or land-cover classes if a spatial cooling question is intended. The temperature series should be versioned with request parameters and retrieval date. The AI evaluation should retain verbatim prompts and outputs, use multiple responses and systems, and include independent evaluators with documented disagreement resolution.

## 7. Conclusion

The expanded descriptive analysis covers all 955 archived daily records, including annual distributions, month-by-month means, temperature thresholds, and dated extrema. It shows a seasonal cycle, but the short series and incomplete 2026 coverage do not establish a long-term trend. Five Lahore remote-sensing studies report substantial historical land-cover and LST findings, including differences by park type and landscape configuration. Those spatial LST results provide the environmental context, not a direct comparison with the pilot’s NASA POWER 2-m air temperatures.

The three reported NDVI values rise, while their paired temperatures fall and then rise; these three pairs do not establish an association. The project is best understood as a partially reproducible descriptive workflow report. It is not a causal estimate of vegetation cooling, a new city-wide environmental finding, or an evaluation of multilingual AI performance.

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

AI tools supported brainstorming, language editing, translation checks, and an earlier reported explanation exercise. The researcher selected the research question, assembled and checked the archived data, ran the Python workflow, interpreted the descriptive results, and reviewed the manuscript. The model/version and original exercise records are not preserved; AI-generated text was not treated as environmental evidence.

## Data availability and reproducibility

The archived temperature CSV, reported three-row NDVI/temperature table, analysis script, and figures are included in the repository. Run `python src/analysis_example.py` from the repository root to check the three same-date T2M values, regenerate the figures, and print temperature summaries. The script does not recreate the MODIS extraction or original ±10-day selection, or verify the historical AI scores. Exact MODIS items, composite dates, quality screening, aggregation/extraction code, NASA POWER retrieval metadata, and original AI records are unavailable. The repository is therefore partially reproducible. The Mendeley-compatible bibliography is supplied as `references.bib`.
