# A Pilot Workflow for Lahore Temperature–NDVI Data and an Illustrative Multilingual AI-Explanation Exercise

## Recent Lahore Temperature and Vegetation Data  
Exploratory Pilot Study  

Prepared by Fatika Ikram  
25 August 2026 

---

## Abstract

This exploratory project documents a Python workflow for inspecting daily 2-m air temperature from NASA POWER and three selected satellite-derived Normalized Difference Vegetation Index (NDVI) summaries for a Lahore-area region. The archived temperature series contains 955 daily records from 1 January 2024 through 12 August 2026. The three selected NDVI values were 0.3074, 0.3413, and 0.3742; the matched NASA POWER temperatures were 38.76 °C, 31.10 °C, and 34.07 °C. Across these three selected pairs, NDVI values were progressively higher, while temperature decreased and then increased. This small, non-identically timed sample is descriptive only and cannot establish a temporal trend, statistical association, or vegetation-cooling effect. As an illustrative exercise, one response per language (English, Urdu, and Roman Urdu) from the tested Claude system was scored by one evaluator using a four-criterion rubric; each received 8/8. These scores describe only the three responses and do not establish general multilingual model performance. The repository includes the temperature data and basic analysis script, but not the MODIS extraction workflow or original AI responses, so the full study is only partially reproducible.

**Keywords:** Lahore; 2-m air temperature; NDVI; NASA POWER; MODIS; reproducibility; multilingual AI evaluation

---

## 1 Introduction

Urban heat is a significant environmental concern because roads, roofs, and concrete absorb solar energy and can retain heat after sunset. Satellite research often examines this process through land-surface temperature (LST), which describes the temperature of the ground and built surfaces rather than the air temperature people directly experience. That distinction matters, but LST remains useful for examining how urban growth, land cover, and green space are associated with surface heating.

Lahore was selected because it is a large and rapidly changing city whose urban expansion has affected land cover and green space. Previous studies have used Landsat imagery to examine land-use change, vegetation, parks, LST, and surface urban heat islands in Lahore [1–3, 7, 8]. In general, those studies report warmer conditions over built-up or barren surfaces and cooler conditions in greener areas, although the strength of the relationship varies by season, location, and method.

This project documents a small exploratory pilot combining recent Lahore-area temperature data from NASA POWER with selected satellite vegetation observations represented by NDVI. The temperature analysis can be rerun from the included CSV and script, but the MODIS extraction workflow is not included, so the full data pipeline is not currently reproducible from the repository alone. It also evaluates AI-generated explanations in English, Urdu, and Roman Urdu. The purpose is exploratory: the study does not claim that vegetation caused the observed temperature differences. Instead, it documents a transparent workflow and tests whether the evidence is explained accurately and cautiously across three language forms.

## 2 Literature Review

Research on Lahore has already examined the relationship between heat and land cover through satellite-based analysis. The study titled *Impact Assessment of Urban Development Patterns on Land Surface Temperature by Using Remote Sensing Techniques* compared built-up areas, barren land, vegetation, and water bodies across Lahore, Faisalabad, and Multan. It reported hotter conditions in more developed or barren areas and cooler conditions in greener areas [7].

Other work has focused specifically on parks. The study *Mapping and Analyzing the Park Cooling Intensity in Mitigation of Urban Heat Island Effect in Lahore, Pakistan* examined 15 parks using Landsat-8 imagery from summer and winter 2018. Its findings suggest that parks can reduce surface temperature, although cooling depends on park type, season, and location [2]. A longer-term study, *Monitoring the Impact of Rapid Urbanization on Land Surface Temperature and Assessment of Surface Urban Heat Island Using Landsat in Megacity (Lahore) of Pakistan*, linked urbanization with changes in vegetation, built-up land, surface temperature, and urban heat-island conditions [1].

Recent research has also considered the arrangement of green and built-up spaces. *Evaluating the Impact of Landscape Configuration, Patterns and Composition on Land Surface Temperature* used Landsat observations from 2000, 2010, and 2020 and reported that both the amount and spatial arrangement of green space were related to surface temperature [3]. Similarly, *Modeling Spatio-Temporal Assessment of Land Use Land Cover of Lahore and Its Impact on Land Surface Temperature Using Multi-Spectral Remote Sensing Data* examined multi-year land-cover change and modeled possible future effects on temperature [8].

The present project differs in scale and purpose. It is a recent, reproducible pilot combining NASA POWER temperature data, MODIS NDVI observations, a beginner-friendly Python workflow, and multilingual AI-explanation evaluation. It is not intended to replace larger spatial studies; it provides a compact framework that can be inspected, repeated, and expanded.

## 3 Research Gap and Objectives

### 3.1 Research Gap

Previous studies have examined Lahore’s urban heat, vegetation, parks, land-cover change, and LST using historical and spatial satellite analysis [1–3]. This project takes a different approach by pairing recent 2024–2026 temperature data with three selected MODIS NDVI observations in a small exploratory workflow. It also adds a multilingual evaluation of AI-generated explanations in English, Urdu, and Roman Urdu, which was not part of the cited Lahore studies. The goal is not to prove that vegetation directly causes lower temperature, but to develop a transparent pilot framework that can be checked and expanded with a larger dataset.

### 3.2 Research Question

What descriptive patterns appear in three selected MODIS NDVI summaries and nearby NASA POWER 2-m air-temperature records for a Lahore-area region, and how did one tested Claude response per language summarize those observations under the specified prompts and rubric?

### 3.3 Objectives

1. Load, inspect, and visualize recent Lahore temperature data using Python.
2. Inspect MODIS NDVI observations covering a defined Lahore-area study boundary.
3. Match selected NDVI observations with nearby temperature records and describe the resulting pattern cautiously.
4. Evaluate AI-generated explanations of the same evidence in English, Urdu, and Roman Urdu.
5. Compare the responses using accuracy, caution, clarity, and consistency with the data.
6. Preserve the data, code, charts, sources, and limitations in a reproducible project folder.

## 4 Data and Methods

### 4.1 Study Area

The study focuses on Lahore, Pakistan, represented by a bounding box extending approximately from 74.20° to 74.55° E and from 31.35° to 31.65° N. The boundary was used consistently for vegetation extraction. It represents a Lahore-area pilot region and should not be interpreted as a measurement of every neighborhood in the city.

### 4.2 Temperature Data

Daily temperature data were collected from the NASA POWER Data Access Viewer and API for 1 January 2024 through 12 August 2026 [5]. After cleaning, the dataset contained 955 observations and six variables: year, month, day, daily average air temperature at 2 meters (T2M), daily maximum temperature (T2M_MAX), and daily minimum temperature (T2M_MIN). The 2026 data are year-to-date only. The source fields were loaded into Python with pandas and checked for dimensions and missing values. The archived CSV has six source variables (`year`, `month`, `day`, `T2M`, `T2M_MAX`, and `T2M_MIN`) plus a constructed `date` column. Matplotlib was used to create a daily time-series chart of average temperature.

### 4.3 Vegetation Data

Vegetation was represented using NDVI, a satellite-based measure of vegetation greenness that does not directly count trees or fully measure vegetation health [4]. NDVI data came from the MODIS Vegetation Indices product accessed through Microsoft Planetary Computer [6]. The product is described as having an approximate 500 m spatial resolution and a 16-day compositing period. The manuscript reports mean NDVI within the defined study boundary for three selected dates, but the current repository does not include the extraction code, item/band identifiers, quality-screening procedure, scaling details, or valid-pixel counts needed to independently reproduce these values. The dates below should be understood as the dates assigned to the selected summaries; the precise relationship to each product composite should be documented in a future revision. The reported values are: 25 June 2024, 26 June 2025, and 12 July 2026. The values were 0.3074, 0.3413, and 0.3742, respectively. The NDVI table was checked for dimensions, column names, and missing values before comparison.

### 4.4 Date Matching

Each NDVI observation was matched with the nearest available temperature observation within a ten-day tolerance. The matched average temperatures were 38.76 °C, 31.10 °C, and 34.07 °C, respectively. This permitted a simple comparison while recognizing that the observations were not necessarily measured at exactly the same time. Two observations were from June and one from July; seasonal differences may therefore affect the comparison. The temperature and NDVI products also differ in spatial and temporal resolution. The comparison was consequently treated as descriptive rather than causal or statistically conclusive.

### 4.5 Analysis Workflow

The repository includes `src/analysis_example.py`, which loads the archived temperature and three-row matched CSV files and regenerates the temperature time series and scatter plot. The notebook previously referenced in project notes is not included. The script does not reproduce the MODIS extraction; the exact match search and tie-breaking procedure are also not encoded in an end-to-end workflow. No correlation coefficient, p-value, or regression model was calculated because only three matched observations were available and they were not all from the same month.

### 4.6 Multilingual AI-Explanation Evaluation

The same evidence-based question was presented to Claude in English, Urdu, and Roman Urdu. Each prompt included the three NDVI values, the three matched average temperatures, the data sources, and an instruction not to claim that vegetation caused the temperature differences. The manuscript reports that prompts were presented in separate new chats and that original responses were saved before scoring. However, the original responses, model/version/date metadata, and criterion-level scoring justifications are not present in the current repository, so these results cannot be independently audited from the public files.

Each response was evaluated using four criteria: factual accuracy, appropriate caution, clarity, and consistency with the project data. Each criterion received 0–2 points, for a maximum of 8 points. A high-scoring response correctly described the observed pattern, recognized the limitation of only three observations, explained the result clearly, and avoided unsupported causal or general claims. Because the evaluation used one AI system, one prompt design, one dataset, and one evaluator, the results are specific to these conditions.

## 5 Results

### 5.1 Temperature Pattern

The cleaned temperature dataset contained 955 daily observations from 1 January 2024 through 12 August 2026. It included average, maximum, and minimum temperature variables, with no missing values in the cleaned table. The time series shows a repeating seasonal pattern, with temperatures generally rising during warmer months and falling during cooler months. The 2026 portion is incomplete and should not be treated as a full-year comparison.

### 5.2 NDVI Observations

The vegetation pilot contains three reported MODIS NDVI summaries for the defined Lahore-area study boundary. Their values were progressively higher: 0.3074 on 25 June 2024, 0.3413 on 26 June 2025, and 0.3742 on 12 July 2026. This is a description of the selected values, not evidence of a long-term increase in Lahore’s vegetation, because only one observation was selected for each year.

| Date          | Mean NDVI | Matched average temperature |
|---------------|-----------|-----------------------------|
| 25 June 2024  | 0.3074    | 38.76 °C                    |
| 26 June 2025  | 0.3413    | 31.10 °C                    |
| 12 July 2026  | 0.3742    | 34.07 °C                    |

**Table 1.** Matched NDVI–temperature observations.

### 5.3 Temperature–NDVI Pilot Comparison

The three selected NDVI values were progressively higher, while the matched average temperature first decreased and then increased. The 2025 observation had a higher NDVI (0.3413) and a lower temperature (31.10 °C) than the 2024 observation (0.3074 and 38.76 °C). The 2026 observation had the highest NDVI (0.3742) and a temperature of 34.07 °C, which was higher than in 2025 but lower than in 2024. These three selected pairs do not show a consistent inverse pattern. They are too few and too differently timed to establish a relationship or a temporal change in Lahore vegetation.

## 6 Multilingual AI-Explanation Evaluation

### 6.1 Prompt Design

The multilingual component examined whether one AI system could explain the same small pilot consistently in three language forms. The numerical evidence was identical in every prompt: NDVI values of 0.3074, 0.3413, and 0.3742 for the three selected dates, together with matched temperatures of 38.76 °C, 31.10 °C, and 34.07 °C. Each prompt asked the system to describe the pattern, avoid a causal claim, and state the limitation of using only three observations.

**English prompt:**

> You are evaluating a small exploratory research pilot in Lahore. The study uses three NDVI observations from MODIS satellite data: 0.3074 in June 2024, 0.3413 in June 2025, and 0.3742 in July 2026. The matched average temperature observations from NASA POWER were 38.76 °C, 31.10 °C, and 34.07 °C. Please explain what pattern these three observations show. Do not claim that vegetation caused the temperature differences. Clearly state the main limitation of using only three observations. Keep the explanation simple and separate what the data show from what they cannot prove.

(The Urdu and Roman Urdu prompts used equivalent wording and instructions.)

### 6.2 Scoring Rubric

| Criterion                  | 0 points                              | 1 point                                      | 2 points                                              |
|----------------------------|---------------------------------------|----------------------------------------------|-------------------------------------------------------|
| Factual accuracy           | Misstates the data or pattern         | Partly accurate but contains a minor error   | Correctly describes the NDVI and temperature observations |
| Appropriate caution        | Makes unsupported causal or general claims | Includes some caution but remains partly overstated | Avoids causation and recognizes the three-observation limitation |
| Clarity                    | Confusing or difficult to follow      | Understandable but incomplete or poorly organized | Clear, organized, and understandable                  |
| Consistency with the data  | Ignores important study details       | Mentions some limitations                    | Recognizes the small sample, different months, and uncontrolled factors |

**Table 2.** Four-criterion scoring rubric; maximum score = 8 points per response.

Because only one evaluator scored the responses, the results should be treated as a transparent exploratory assessment rather than a formal independent language-evaluation study.

### 6.3 Results by Language

| Language    | Accuracy | Caution | Clarity | Consistency | Total |
|-------------|----------|---------|---------|-------------|-------|
| English     | 2/2      | 2/2     | 2/2     | 2/2         | 8/8   |
| Urdu        | 2/2      | 2/2     | 2/2     | 2/2         | 8/8   |
| Roman Urdu  | 2/2      | 2/2     | 2/2     | 2/2         | 8/8   |

**Table 3.** Scores for the three tested language forms.

According to the manuscript’s scoring summary, all three responses described the main pattern: the selected NDVI values were progressively higher, while temperature first decreased and then increased. The summary reports that each response noted the small sample and avoided claiming vegetation caused the differences. Since the original responses are not included in the repository, these descriptions and scores cannot currently be independently checked.

In this single illustrative exercise, the three scored responses received the maximum rubric score. Because there was only one response per language and one evaluator—and because the prompt explicitly instructed the system to be cautious—these scores do not estimate accuracy, reliability, or performance parity across languages. They apply only to the reported responses, prompt, dataset, tested Claude system, and evaluator. Original response text and model/version metadata should be published before the scores are treated as independently auditable results.

## 7 Discussion

The three selected NDVI observations increased from 0.3074 in June 2024 to 0.3413 in June 2025 and 0.3742 in July 2026. Matched average temperature decreased from 38.76 °C to 31.10 °C and then increased to 34.07 °C. The pilot therefore does not show a consistent inverse relationship in which higher NDVI is always linked with lower temperature.

This finding should not be interpreted as evidence that vegetation has no cooling effect. Rather, the pilot is too small to estimate that relationship reliably. The observations were collected on different dates, two in June and one in July, and temperature may also be influenced by rainfall, humidity, cloud cover, wind, soil moisture, and other conditions. In addition, NASA POWER and MODIS measure different variables at different spatial and temporal scales.

The result does not contradict earlier Lahore studies based on larger spatial datasets, which generally report warmer built-up surfaces and cooler conditions associated with vegetation or parks [1–3, 7, 8]. Instead, it demonstrates that a very small city-area sample cannot reproduce a broader spatial or long-term relationship on its own.

The current contribution is an exploratory workflow demonstration and an illustrative explanation exercise. The temperature chart and three-point comparison are reproducible from the included CSV files and analysis script. The MODIS extraction and the AI scoring evidence are not yet independently reproducible from the repository.

## 8 Limitations

This exploratory pilot has several important limitations:

1. The temperature–NDVI comparison includes only three matched observations. The sample is too small to establish a reliable statistical relationship, calculate a meaningful correlation, or determine whether vegetation changes cause temperature changes.
2. The observations were not collected under exactly the same seasonal conditions. Two NDVI observations were from June and the 2026 observation was from July.
3. The temperature and vegetation data came from different products with different measurement methods, spatial resolutions, and temporal characteristics.
4. The study area was represented by a single Lahore-area bounding box. This simple boundary does not describe every neighborhood and does not distinguish parks, roads, residential areas, industrial areas, agricultural land, or other land-cover types.
5. The 2026 temperature dataset ends on 12 August 2026 and is incomplete.
6. The AI evaluation tested one response per language from one system, one prompt set, one small dataset, and one evaluator. The prompts themselves requested caution. The equal 8/8 scores describe only those responses and should not be generalized. Original responses, model metadata, and criterion-level score justifications are absent from the repository.

## 9 Conclusion

This project developed a small, reproducible pilot for examining recent temperature and vegetation data in Lahore. A Python workflow was used to load, inspect, and visualize daily NASA POWER temperature data from 2024 through 12 August 2026. Three MODIS NDVI observations were then extracted for a defined Lahore-area study boundary and matched with nearby temperature observations.

NDVI increased from 0.3074 to 0.3413 and then 0.3742, while matched temperature decreased from 38.76 °C to 31.10 °C and then increased to 34.07 °C. The selected observations therefore did not show a consistent relationship between higher NDVI and lower temperature. Because the comparison contained only three observations from different dates and months, it cannot establish correlation, causation, or a general trend for Lahore.

The manuscript reports that one response in each of English, Urdu, and Roman Urdu received 8/8 under the project rubric. This single-evaluator result is limited to the tested responses and conditions; it does not establish general accuracy or language parity. The present contribution is a partially reproducible exploratory workflow: the temperature data and chart-generation script are included, but the MODIS extraction and AI-response records are not. Accordingly, it should be treated as a foundation for a more complete study rather than as a reproducible end-to-end analysis or a final estimate of vegetation cooling in Lahore.

Future work should include many NDVI and temperature observations across the same months or exact dates, smaller neighborhoods or land-cover classes, and additional variables such as rainfall, humidity, cloud cover, and soil moisture. Future AI evaluation should include multiple systems, independent human evaluators, and a larger set of scientific prompts. Overall, the pilot is a foundation for stronger research rather than a final estimate of vegetation cooling in Lahore.

## References

1. Monitoring the Impact of Rapid Urbanization on Land Surface Temperature and Assessment of Surface Urban Heat Island Using Landsat in Megacity (Lahore) of Pakistan. https://doi.org/10.3389/frsen.2022.897397
2. Mapping and Analyzing the Park Cooling Intensity in Mitigation of Urban Heat Island Effect in Lahore, Pakistan. https://doi.org/10.7780/kjrs.2022.38.1.10
3. Evaluating the Impact of Landscape Configuration, Patterns and Composition on Land Surface Temperature: An Urban Heat Island Study in the Megacity Lahore, Pakistan. https://doi.org/10.1007/s10661-024-12758-0
4. NASA Earthdata. Normalized Difference Vegetation Index (NDVI). NASA Earthdata resource.
5. NASA Langley Research Center. NASA POWER Data Access Viewer and API. https://power.larc.nasa.gov/
6. Microsoft Planetary Computer. MODIS Vegetation Indices 16-Day, 500 m. MODIS-13A1-061 dataset page.
7. Impact Assessment of Urban Development Patterns on Land Surface Temperature by Using Remote Sensing Techniques: A Case Study of Lahore, Faisalabad and Multan District. https://doi.org/10.1007/s11356-020-10050-5
8. Modeling Spatio-Temporal Assessment of Land Use Land Cover of Lahore and Its Impact on Land Surface Temperature Using Multi-Spectral Remote Sensing Data. https://doi.org/10.1007/s11356-022-23928-3

## AI-Use Disclosure

AI tools were used to support brainstorming, language editing, translation checks, and the evaluation experiment described in Section 6. The researcher selected the research question, collected and checked the data, ran the Python workflow, interpreted the results, recorded limitations, and reviewed the final wording. AI-generated text was not treated as independent evidence, and original AI responses were preserved before scoring.

## Reproducibility Note

The repository currently includes the archived temperature CSV, the three-row matched CSV, temperature and scatter-plot figures, `src/fetch_nasa_power.py`, `src/analysis_example.py`, the analysis protocol, prompts, scoring rubric, and this manuscript draft. Running `python src/analysis_example.py` from the repository root regenerates the two figures from the archived CSV files. The repository does not currently include the MODIS NDVI extraction code and provenance details, the original AI responses, the model/version and run metadata, or criterion-level score justifications. The notebook and literature-notes file mentioned in earlier project notes are also absent. Thus, the temperature visualization and reported three-row comparison can be inspected, but the full study cannot yet be independently reproduced or the AI scores audited. These missing materials should be added, or claims of end-to-end reproducibility should remain qualified.
