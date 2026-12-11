# A Reproducible Multilingual AI-Explanation Pilot

## Recent Lahore Temperature and Vegetation Data  
Exploratory Pilot Study  

Prepared by Fatika Ikram  
25 August 2026 

---

## Abstract

Urban heat is an important environmental concern in rapidly growing cities such as Lahore, where changes in built-up land and vegetation may influence surface heating. This exploratory pilot developed a reproducible Python workflow that combined recent Lahore temperature data with satellite-derived vegetation observations and a multilingual AI-explanation evaluation. Daily temperature data from NASA POWER were analyzed from 1 January 2024 through 12 August 2026. Three MODIS NDVI observations were extracted for a defined Lahore-area study boundary and matched with nearby temperature observations. The temperature data showed a repeating seasonal pattern. NDVI increased across the three selected observations, from 0.3074 in 2024 to 0.3413 in 2025 and 0.3742 in 2026, while matched temperature first decreased and then increased. Therefore, the three observations did not show a consistent relationship between higher NDVI and lower temperature. The same evidence was presented to Claude in English, Urdu, and Roman Urdu, and its responses were evaluated. All three responses accurately described the pattern and recognized that three observations cannot establish correlation or causation. Each response received 8/8 on a four-criterion rubric. The study demonstrates a transparent and reproducible pilot framework but does not provide a causal estimate of vegetation cooling. Future research should use larger, better-matched datasets, smaller spatial units, additional weather variables, and independent evaluation of multilingual AI responses.

**Keywords:** Lahore; urban heat; NDVI; NASA POWER; MODIS; reproducibility; multilingual AI evaluation

---

## 1 Introduction

Urban heat is a significant environmental concern because roads, roofs, and concrete absorb solar energy and can retain heat after sunset. Satellite research often examines this process through land-surface temperature (LST), which describes the temperature of the ground and built surfaces rather than the air temperature people directly experience. That distinction matters, but LST remains useful for examining how urban growth, land cover, and green space are associated with surface heating.

Lahore was selected because it is a large and rapidly changing city whose urban expansion has affected land cover and green space. Previous studies have used Landsat imagery to examine land-use change, vegetation, parks, LST, and surface urban heat islands in Lahore [1–3, 7, 8]. In general, those studies report warmer conditions over built-up or barren surfaces and cooler conditions in greener areas, although the strength of the relationship varies by season, location, and method.

This project develops a small pilot that another beginner researcher can follow and reproduce. It combines recent Lahore temperature data from NASA POWER with satellite vegetation data represented by the Normalized Difference Vegetation Index (NDVI), using a defined study boundary and a simple matched comparison. It also evaluates AI-generated explanations in English, Urdu, and Roman Urdu. The purpose is exploratory: the study does not claim that vegetation caused the observed temperature differences. Instead, it documents a transparent workflow and tests whether the evidence is explained accurately and cautiously across three language forms.

## 2 Literature Review

Research on Lahore has already examined the relationship between heat and land cover through satellite-based analysis. The study titled *Impact Assessment of Urban Development Patterns on Land Surface Temperature by Using Remote Sensing Techniques* compared built-up areas, barren land, vegetation, and water bodies across Lahore, Faisalabad, and Multan. It reported hotter conditions in more developed or barren areas and cooler conditions in greener areas [7].

Other work has focused specifically on parks. The study *Mapping and Analyzing the Park Cooling Intensity in Mitigation of Urban Heat Island Effect in Lahore, Pakistan* examined 15 parks using Landsat-8 imagery from summer and winter 2018. Its findings suggest that parks can reduce surface temperature, although cooling depends on park type, season, and location [2]. A longer-term study, *Monitoring the Impact of Rapid Urbanization on Land Surface Temperature and Assessment of Surface Urban Heat Island Using Landsat in Megacity (Lahore) of Pakistan*, linked urbanization with changes in vegetation, built-up land, surface temperature, and urban heat-island conditions [1].

Recent research has also considered the arrangement of green and built-up spaces. *Evaluating the Impact of Landscape Configuration, Patterns and Composition on Land Surface Temperature* used Landsat observations from 2000, 2010, and 2020 and reported that both the amount and spatial arrangement of green space were related to surface temperature [3]. Similarly, *Modeling Spatio-Temporal Assessment of Land Use Land Cover of Lahore and Its Impact on Land Surface Temperature Using Multi-Spectral Remote Sensing Data* examined multi-year land-cover change and modeled possible future effects on temperature [8].

The present project differs in scale and purpose. It is a recent, reproducible pilot combining NASA POWER temperature data, MODIS NDVI observations, a beginner-friendly Python workflow, and multilingual AI-explanation evaluation. It is not intended to replace larger spatial studies; it provides a compact framework that can be inspected, repeated, and expanded.

## 3 Research Gap and Objectives

### 3.1 Research Gap

Previous studies have examined Lahore’s urban heat, vegetation, parks, land-cover change, and LST using historical and spatial satellite analysis [1–3]. This project takes a different approach by combining recent 2024–2026 temperature data with selected MODIS NDVI observations in a small, reproducible Python workflow. It also adds a multilingual evaluation of AI-generated explanations in English, Urdu, and Roman Urdu, which was not part of the cited Lahore studies. The goal is not to prove that vegetation directly causes lower temperature, but to develop a transparent pilot framework that can be checked and expanded with a larger dataset.

### 3.2 Research Question

How can a reproducible Python workflow combine recent Lahore temperature data and satellite-derived NDVI, and how accurately and cautiously can an AI system explain the resulting heat–vegetation patterns in English, Urdu, and Roman Urdu?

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

Daily temperature data were collected from the NASA POWER Data Access Viewer and API for 1 January 2024 through 12 August 2026 [5]. After cleaning, the dataset contained 955 observations and six variables: year, month, day, daily average air temperature at 2 meters (T2M), daily maximum temperature (T2M_MAX), and daily minimum temperature (T2M_MIN). The 2026 data are year-to-date only. The fields were loaded into Python with pandas, checked for dimensions and missing values, and combined into a single date column. Matplotlib was used to create a daily time-series chart of average temperature.

### 4.3 Vegetation Data

Vegetation was represented using NDVI, a satellite-based measure of vegetation greenness that does not directly count trees or fully measure vegetation health [4]. NDVI data came from the MODIS Vegetation Indices product accessed through Microsoft Planetary Computer [6]. The product has an approximate 500 m spatial resolution and provides repeated observations. Mean NDVI was calculated within the defined study boundary for three selected dates: 25 June 2024, 26 June 2025, and 12 July 2026. The values were 0.3074, 0.3413, and 0.3742, respectively. The NDVI table was checked for dimensions, column names, and missing values before comparison.

### 4.4 Date Matching

Each NDVI observation was matched with the nearest available temperature observation within a ten-day tolerance. The matched average temperatures were 38.76 °C, 31.10 °C, and 34.07 °C, respectively. This permitted a simple comparison while recognizing that the observations were not necessarily measured at exactly the same time. Two observations were from June and one from July; seasonal differences may therefore affect the comparison. The temperature and NDVI products also differ in spatial and temporal resolution. The comparison was consequently treated as descriptive rather than causal or statistically conclusive.

### 4.5 Analysis Workflow

The workflow was conducted in Google Colab using Python, pandas, and matplotlib. The cleaned CSV files were loaded and checked; date fields were standardized; the daily temperature series was plotted; NDVI and temperature observations were matched and tabulated; and a scatter plot was created. No correlation coefficient, p-value, or regression model was calculated because only three matched observations were available and the observations were not all from the same month. The charts and cleaned data files were saved with the notebook.

### 4.6 Multilingual AI-Explanation Evaluation

The same evidence-based question was presented to Claude in English, Urdu, and Roman Urdu. Each prompt included the three NDVI values, the three matched average temperatures, the data sources, and an instruction not to claim that vegetation caused the temperature differences. Prompts were presented in separate new chats, and original responses were saved before scoring.

Each response was evaluated using four criteria: factual accuracy, appropriate caution, clarity, and consistency with the project data. Each criterion received 0–2 points, for a maximum of 8 points. A high-scoring response correctly described the observed pattern, recognized the limitation of only three observations, explained the result clearly, and avoided unsupported causal or general claims. Because the evaluation used one AI system, one prompt design, one dataset, and one evaluator, the results are specific to these conditions.

## 5 Results

### 5.1 Temperature Pattern

The cleaned temperature dataset contained 955 daily observations from 1 January 2024 through 12 August 2026. It included average, maximum, and minimum temperature variables, with no missing values in the cleaned table. The time series shows a repeating seasonal pattern, with temperatures generally rising during warmer months and falling during cooler months. The 2026 portion is incomplete and should not be treated as a full-year comparison.

### 5.2 NDVI Observations

The vegetation pilot contains three MODIS NDVI observations for the defined Lahore-area study boundary. Mean NDVI increased from 0.3074 on 25 June 2024 to 0.3413 on 26 June 2025 and 0.3742 on 12 July 2026. This is an increase across the selected observations, not proof of a long-term increase in Lahore’s vegetation, because only one observation was selected for each year.

| Date          | Mean NDVI | Matched average temperature |
|---------------|-----------|-----------------------------|
| 25 June 2024  | 0.3074    | 38.76 °C                    |
| 26 June 2025  | 0.3413    | 31.10 °C                    |
| 12 July 2026  | 0.3742    | 34.07 °C                    |

**Table 1.** Matched NDVI–temperature observations.

### 5.3 Temperature–NDVI Pilot Comparison

The matched comparison shows that NDVI increased at each step, while average temperature first decreased and then increased. The 2025 observation had a higher NDVI (0.3413) and a lower temperature (31.10 °C) than the 2024 observation (0.3074 and 38.76 °C). The 2026 observation had the highest NDVI (0.3742) and a temperature of 34.07 °C, which was higher than 2025 but still lower than 2024. The three observations therefore do not show a consistent inverse relationship between NDVI and temperature: as NDVI increased steadily across the three selected observations, while temperature fluctuated, showing no consistent relationship between the two.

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

All three responses correctly described the main pattern: NDVI increased across the selected observations, while temperature first decreased and then increased. Each response stated that three observations were insufficient to establish a reliable relationship or prove that vegetation caused the temperature differences. The responses also recognized that two observations occurred in June and one in July, and that weather and other uncontrolled factors could influence the values.

The multilingual test therefore suggests that the tested AI system preserved the central meaning of the evidence across the three language forms. This result applies only to the tested Claude system, prompts, dataset, evaluator, and collection date. It does not demonstrate equal performance for all scientific questions, all Urdu or Roman Urdu varieties, or all AI systems.

## 7 Discussion

The three selected NDVI observations increased from 0.3074 in June 2024 to 0.3413 in June 2025 and 0.3742 in July 2026. Matched average temperature decreased from 38.76 °C to 31.10 °C and then increased to 34.07 °C. The pilot therefore does not show a consistent inverse relationship in which higher NDVI is always linked with lower temperature.

This finding should not be interpreted as evidence that vegetation has no cooling effect. Rather, the pilot is too small to estimate that relationship reliably. The observations were collected on different dates, two in June and one in July, and temperature may also be influenced by rainfall, humidity, cloud cover, wind, soil moisture, and other conditions. In addition, NASA POWER and MODIS measure different variables at different spatial and temporal scales.

The result does not contradict earlier Lahore studies based on larger spatial datasets, which generally report warmer built-up surfaces and cooler conditions associated with vegetation or parks [1–3, 7, 8]. Instead, it demonstrates that a very small city-area sample cannot reproduce a broader spatial or long-term relationship on its own.

The main contribution of this project is methodological. It documents a transparent workflow that loads real data, records the study boundary and sources, creates reproducible charts, matches observations cautiously, and states its limitations. It also extends the project by testing whether an AI system can explain the same evidence consistently in English, Urdu, and Roman Urdu.

## 8 Limitations

This exploratory pilot has several important limitations:

1. The temperature–NDVI comparison includes only three matched observations. The sample is too small to establish a reliable statistical relationship, calculate a meaningful correlation, or determine whether vegetation changes cause temperature changes.
2. The observations were not collected under exactly the same seasonal conditions. Two NDVI observations were from June and the 2026 observation was from July.
3. The temperature and vegetation data came from different products with different measurement methods, spatial resolutions, and temporal characteristics.
4. The study area was represented by a single Lahore-area bounding box. This simple boundary does not describe every neighborhood and does not distinguish parks, roads, residential areas, industrial areas, agricultural land, or other land-cover types.
5. The 2026 temperature dataset ends on 12 August 2026 and is incomplete.
6. The AI evaluation tested only one system, one prompt set, one small dataset, and one evaluator. The equal 8/8 scores describe the tested responses and should not be generalized.

## 9 Conclusion

This project developed a small, reproducible pilot for examining recent temperature and vegetation data in Lahore. A Python workflow was used to load, inspect, and visualize daily NASA POWER temperature data from 2024 through 12 August 2026. Three MODIS NDVI observations were then extracted for a defined Lahore-area study boundary and matched with nearby temperature observations.

NDVI increased from 0.3074 to 0.3413 and then 0.3742, while matched temperature decreased from 38.76 °C to 31.10 °C and then increased to 34.07 °C. The selected observations therefore did not show a consistent relationship between higher NDVI and lower temperature. Because the comparison contained only three observations from different dates and months, it cannot establish correlation, causation, or a general trend for Lahore.

The multilingual evaluation produced accurate and cautious explanations in English, Urdu, and Roman Urdu, with each response receiving 8/8 under the project rubric. This result is limited to the tested system and conditions. The main contribution is a transparent, beginner-reproducible workflow that combines temperature data, satellite-derived vegetation data, documented limitations, and multilingual AI evaluation.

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

The project materials include the Google Colab notebook `02_add_vegetation_data.ipynb`, cleaned temperature and NDVI CSV files, the two chart PNG files, `protocol_v2.md`, `references_and_literature_notes.md`, and the Markdown manuscript draft. These files preserve the data sources, matching rule, analysis steps, and limitations needed for a future researcher to inspect or extend the pilot.
