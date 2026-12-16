# A Pilot Workflow for Lahore Temperature–NDVI Data and an Illustrative Multilingual AI-Explanation Exercise

## Recent Lahore Temperature and Vegetation Data

Exploratory pilot study

Prepared by Fatika Ikram  
25 August 2026

---

## Abstract

This exploratory pilot documents a beginner-oriented workflow for inspecting a recent NASA POWER 2-m air-temperature series for a Lahore-area point, describing three selected MODIS Normalized Difference Vegetation Index (NDVI) summaries, and testing one AI-generated explanation in each of English, Urdu, and Roman Urdu. The archived daily temperature file contains 955 records from 1 January 2024 through 12 August 2026. Monthly means show the expected seasonal cycle, with the highest monthly mean in June in each available year. The June mean was 38.44 °C in 2024, 36.52 °C in 2025, and 35.32 °C in 2026. The 2026 record is partial and the short series is descriptive, not a climate-trend analysis. The three reported NDVI summaries rose from 0.3074 to 0.3413 to 0.3742; the corresponding matched daily mean temperatures were 38.76 °C, 31.10 °C, and 34.07 °C. These three differently timed pairs do not establish an association or vegetation-cooling effect. One response per language reportedly received 8/8 on a four-criterion rubric, but response text and criterion-level scoring records are not included. The repository supports rerunning temperature summaries and figures; missing MODIS extraction details and AI records make the full pilot only partially reproducible.

**Keywords:** Lahore; 2-m air temperature; land-surface temperature; NDVI; NASA POWER; MODIS; reproducibility; multilingual AI evaluation

---

## 1. Introduction

Urban heat is relevant to Lahore, where satellite studies have examined urban expansion, land-cover change, parks, and surface heating. Those studies generally analyze land-surface temperature (LST), the radiometric temperature of the ground and built surfaces. LST differs from 2-m air temperature, which is closer to the air-temperature quantity represented by weather observations. The distinction matters when comparing published satellite results with the NASA POWER series used here.

Previous Lahore research is substantial rather than absent. Landsat analyses have mapped multi-decadal land-cover change and surface urban heat-island conditions; a separate study assessed cooling differences across 15 parks; other work examined development patterns and landscape configuration [1–5]. These studies provide spatial and historical evidence about surface thermal patterns. The current project instead uses a short recent gridded air-temperature record, three selected vegetation summaries, and an illustrative exercise in explaining the same evidence in three language forms.

The project is a pilot workflow, not a new estimate of city-wide vegetation cooling. Its purpose is to make the archived data, descriptive calculations, and limitations easier to inspect, while identifying what would be needed for a stronger environmental or multilingual evaluation study.

## 2. Related Lahore research and the specific gap

Lahore’s land-cover and heat research has used multiple study designs. Farid et al. analyzed Landsat TM/OLI imagery for 1990, 2000, 2010, and 2020. They reported a decrease in vegetation cover from 60.5% to 47.7%, a 23.52% increase in built-up land, and a rise in surface urban heat-island intensity from 1.72 °C to 2.41 °C [1]. Their results describe spatially mapped surface conditions over three decades.

Hanif et al. compared 15 parks using Landsat-8 observations from June and November 2018. Their radiative-transfer-equation LST analysis found differences among park types and seasons [2]. Saleem et al. compared development patterns and LST across Lahore, Faisalabad, and Multan [3]. Tariq and Mumtaz modeled multi-temporal Lahore land-use/land-cover and LST patterns [4]. Nasar-u-Minallah et al. analyzed how landscape composition and configuration related to LST using observations from 2000, 2010, and 2020 [5]. Together, these papers show that urban growth, parks, vegetation, and Lahore’s surface heat are already studied themes.

The defensible gap for this pilot is narrower. The cited spatial/LST studies do not provide this repository’s specific combination of a recent NASA POWER point/grid-cell 2-m air-temperature series, three selected MODIS NDVI summaries, a runnable beginner-level temperature-analysis script, and an illustrative multilingual explanation exercise. This is a workflow and research-communication gap, not evidence that Lahore lacks environmental heat research. Because the NDVI sample has only three observations and its extraction is undocumented, the pilot does not fill a substantive empirical gap about vegetation cooling.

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

The vegetation summaries are reported for a bounding box from approximately 74.20° to 74.55° E and 31.35° to 31.65° N. Temperature was requested for the representative point at 31.50° N, 74.35° E, which lies within that box. The bounding box and point are not a neighborhood-resolved map of Lahore. A point/grid-cell value cannot describe every land-cover class or neighborhood within the city.

### 3.2 NASA POWER temperature data

The archived file `data/temperature_cleaned.csv` contains 955 daily rows from 1 January 2024 through 12 August 2026. Its fields are `date`, `year`, `month`, `day`, `T2M`, `T2M_MAX`, and `T2M_MIN`. T2M is daily mean 2-m air temperature; T2M_MAX and T2M_MIN are daily maximum and minimum 2-m air temperature. Values are in degrees Celsius. NASA POWER meteorological products use MERRA-2 and may append GEOS-IT data near real time; the underlying meteorological grid is nominally 0.5° latitude by 0.625° longitude. POWER documentation describes conversion to solar local time [7, 8].

The companion request script uses the NASA POWER daily point endpoint, the Renewable Energy community setting, coordinates 31.50° N and 74.35° E, and parameters T2M, T2M_MAX, and T2M_MIN. It requests 20240101 through 20260812. The cleaning code replaces NASA's −999 missing-value flag, removes rows with missing values, and sorts by date. The archived cleaned file has no missing entries in its seven columns. The source snapshot's exact retrieval timestamp and response metadata are not recorded, so it is best treated as the frozen dataset used for this pilot, not as a versioned climate archive. NASA advises allowing recent data to mature before climate-trend analysis [8]; this short pilot does not conduct such an analysis.

### 3.3 MODIS NDVI summaries

NDVI is a spectral index related to vegetation greenness. The standard MODIS/Terra MOD13A1 Version 6.1 product is a 16-day composite at 500-m spatial resolution; its product documentation specifies an NDVI scale factor of 0.0001 [6]. The repository reports three area-mean values inside the study box: 0.3074 on 25 June 2024, 0.3413 on 26 June 2025, and 0.3742 on 12 July 2026.

These are the dates and values recorded in `data/ndvi_matched.csv`. The repository does not preserve the source granule/item IDs, exact composite dates, pixel mask, QA rules, scale-factor operation, valid-pixel counts, or spatial aggregation code. Therefore, the values are reported as supplied by the pilot dataset; the MODIS extraction is not independently reproducible from the repository. The general MOD13A1 product specifications do not establish which processing steps were applied to these three values.

### 3.4 Date matching and descriptive analysis

The project protocol specifies selecting the nearest daily T2M value within ±10 days of each NDVI date. The matched CSV records temperatures of 38.76 °C, 31.10 °C, and 34.07 °C for the three listed dates. In the archived table, each temperature date coincides with the corresponding NDVI date. The matching offset is therefore zero days for each row as recorded. The end-to-end selection logic is not yet implemented in the script, so the archived rows rather than a reconstructed matching operation are the basis of the plotted comparison.

The Python script loads the archived CSVs, checks required fields and missing values, prints annual and monthly summaries, and generates a daily series plot, a monthly-mean plot, and a three-point scatter plot. Monthly means are arithmetic means of the available daily T2M records. The script does not fit a regression or calculate a correlation or p-value. The sample size of three, non-identical dates, and differing months do not support inferential analysis.

### 3.5 Multilingual AI explanation exercise

The manuscript reports that the same numerical observations and caution instructions were presented to Claude in separate new chats in English, Urdu, and Roman Urdu. One response per language was scored by one evaluator against factual accuracy, appropriate caution, clarity, and consistency with the data. Each criterion was scored from zero to two, giving a maximum of eight points. The English prompt is included in this manuscript; the Urdu and Roman Urdu prompts are described as equivalent translations in project notes.

The English prompt used in the exercise was recorded as follows:

> You are evaluating a small exploratory research pilot in Lahore. The study uses three NDVI observations from MODIS satellite data: 0.3074 in June 2024, 0.3413 in June 2025, and 0.3742 in July 2026. The matched average temperature observations from NASA POWER were 38.76 °C, 31.10 °C, and 34.07 °C. Please explain what pattern these three observations show. Do not claim that vegetation caused the temperature differences. Clearly state the main limitation of using only three observations. Keep the explanation simple and separate what the data show from what they cannot prove.

The four criteria were factual accuracy, appropriate caution, clarity, and consistency with the data. A zero indicated a material error or omission; one indicated partial success or a minor error; two indicated correct, clear, and appropriately limited treatment. For data consistency, a full score required noting the small sample, different months, and uncontrolled factors. The exact Urdu and Roman Urdu prompt text, response records, model/version/date metadata, and criterion-level score justifications are not included in the repository. Accordingly, the reported scores cannot be independently audited. The exercise is illustrative and does not estimate general accuracy or language parity.

## 4. Findings

### 4.1 Daily temperature coverage and seasonal pattern

The cleaned NASA POWER file has 955 daily records and no missing values in its seven stored columns. Coverage is complete from 1 January 2024 through 12 August 2026. It includes 366 days in 2024, 365 days in 2025, and 224 days in 2026.

The monthly summaries show a strong annual cycle. The highest monthly mean in each year occurred in June: 38.44 °C in 2024, 36.52 °C in 2025, and 35.32 °C in 2026. July monthly means were 34.92 °C, 30.83 °C, and 34.10 °C, respectively. The July 2025 mean was 4.09 °C below July 2024 and 3.27 °C below July 2026. These are differences among the archived monthly means, not evidence of a multi-year climate trend.

Annual mean T2M was 25.24 °C across 366 days in 2024 and 25.01 °C across 365 days in 2025. The 2026 mean was 26.40 °C over the first 224 days only and is not a full-year value. As a same-month-window comparison, January–July means were 26.05 °C in 2024, 26.65 °C in 2025, and 26.14 °C in 2026, using 212–213 daily records per window. The partial year and short observation period limit interpretation of annual differences.

The highest T2M_MAX value in the archived file was 49.36 °C on 11 June 2025. Daily T2M_MAX exceeded 45 °C on 57 days across the full period. Daily mean T2M exceeded 40 °C on six days in 2024 and eight days in 2025; no such day appears in the available 2026 rows. These counts describe this archived NASA POWER point series and are not station-record claims.

![Daily mean 2-m air temperature in the archived Lahore-area series](figures/daily_temperature_2024_2026.png)

**Figure 1.** Daily mean 2-m air temperature from the archived NASA POWER point series, 1 January 2024–12 August 2026. The final year is incomplete.

![Monthly mean 2-m air temperature by year](figures/monthly_mean_temperature_2024_2026.png)

**Figure 2.** Monthly means of daily T2M by year. August 2026 uses 12 days; remaining 2026 months after August are absent because the series ends on 12 August.

### 4.2 Three selected NDVI–temperature pairs

The reported mean NDVI values increased across the three selected observations. Their paired temperature values did not move in one direction: the listed T2M fell from 38.76 °C in June 2024 to 31.10 °C in June 2025, then rose to 34.07 °C in July 2026.

| NDVI summary date | Mean NDVI | Matched daily mean T2M | Month |
|---|---:|---:|---|
| 25 June 2024 | 0.3074 | 38.76 °C | June |
| 26 June 2025 | 0.3413 | 31.10 °C | June |
| 12 July 2026 | 0.3742 | 34.07 °C | July |

**Table 1.** Three selected NDVI summaries and the matched NASA POWER daily mean temperature recorded in the repository.

![Three selected NDVI and temperature observations](figures/ndvi_temperature_scatter.png)

**Figure 3.** Three reported NDVI–T2M pairs. Labels include the year and month. The points are descriptive and do not support a statistical association estimate.

The selected values do not show a consistent inverse pairing. This does not establish that vegetation has no cooling effect. A three-point comparison cannot separate vegetation from seasonal timing, weather, land cover, or other conditions. It also compares an area-mean satellite index with a gridded air-temperature estimate at a representative point.

### 4.3 Reported AI rubric scores

| Language form | Accuracy | Caution | Clarity | Data consistency | Total |
|---|---:|---:|---:|---:|---:|
| English | 2/2 | 2/2 | 2/2 | 2/2 | 8/8 |
| Urdu | 2/2 | 2/2 | 2/2 | 2/2 | 8/8 |
| Roman Urdu | 2/2 | 2/2 | 2/2 | 2/2 | 8/8 |

**Table 2.** Scores reported in the manuscript for one response per language form. The responses and scoring justifications are not included in the repository.

The scoring summary says that each response described the selected NDVI rise and the temperature decrease-then-increase, noted the three-observation limitation, and avoided a causal claim. Since the source responses and criterion-level records are unavailable, those statements and totals remain reported results rather than independently verifiable results. One evaluator and one response per language cannot characterize broader language performance.

## 5. Discussion

The archived temperature series shows strong seasonality, with June as the warmest monthly mean in each year represented. The June means vary across the three years. The available record is short, and 2026 covers only January through 12 August. These data support a descriptive account of this point/grid-cell series, not a long-term temperature trend or a city-wide characterization.

The three NDVI pairs also remain descriptive. Although the reported NDVI values rise from one selected date to the next, temperature falls and then rises. Dates differ by month in the last pair, and the variables represent different spatial and physical quantities. NASA POWER T2M is an estimate of air temperature at a coarse grid cell; MODIS NDVI represents vegetation greenness summarized over the study boundary. They should not be interpreted as direct measurements of one local surface process.

The pilot’s contribution is therefore methodological and communicative. It puts a specific recent temperature archive, simple plotting code, a small NDVI comparison, and a multilingual explanation exercise into one inspectable project. Its gap is distinct from the established Lahore LST literature, which uses larger spatial datasets and land-cover analyses [1–5]. The current files do not support an environmental claim that vegetation reduced temperature or a general conclusion about multilingual AI quality.

## 6. Limitations and next steps

The environmental comparison contains only three reported NDVI pairs. The selected dates are not a balanced seasonal sample, and the temperature and vegetation variables differ in scale and measurement. The area boundary does not separate parks, residential land, roads, or other cover types. The exact MODIS assets, QA filtering, scale handling, and aggregation procedure are not preserved. The temperature archive also lacks its original retrieval timestamp and API response metadata.

The AI exercise used one system, one reported response per language, and one evaluator. The prompts asked the system to avoid causal claims, which is appropriate for the task but means the rubric tests response to explicit guidance. Original responses, exact translated prompts, model/version metadata, and scoring notes are required before those results can be audited or extended.

A stronger follow-up should preserve reproducible MODIS extraction code, exact granule and band identifiers, quality filtering, scale handling, pixel counts, and exact composite dates. It should use repeated, season-matched observations and distinguish parks or land-cover classes if a spatial cooling question is intended. The temperature series should be versioned with request parameters and retrieval date. The AI evaluation should retain verbatim prompts and outputs, use multiple responses and systems, and include independent evaluators with documented disagreement resolution.

## 7. Conclusion

The available archive contains 955 complete daily NASA POWER T2M records through 12 August 2026 and three reported MODIS NDVI summaries. Monthly temperature means show a seasonal cycle and year-to-year variation; the partial 2026 record cannot be compared with complete annual means. The three NDVI values rise while matched temperature first falls and then rises, so the selected pairs do not show a consistent inverse pattern.

The manuscript’s reported 8/8 scores for one AI response per language are limited to the described exercise and cannot be independently audited from the current repository. The project is best described as a partially reproducible workflow and explanation pilot, not a causal estimate of vegetation cooling or a substantive new finding about Lahore’s urban heat.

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
