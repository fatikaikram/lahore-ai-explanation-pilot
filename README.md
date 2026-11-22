# A Reproducible Multilingual AI-Explanation Pilot

**Recent Lahore Temperature and Vegetation Data**  
*Exploratory Pilot Study*  
Prepared by Fatika Ikram — 25 August 2026

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Reproducible](https://img.shields.io/badge/Reproducible-Yes-green.svg)](#reproducibility)

## Study Focus

A transparent Python workflow combining **NASA POWER** temperature data, **MODIS NDVI** observations, and a multilingual evaluation of AI-generated scientific explanations in **English**, **Urdu**, and **Roman Urdu**.

## Abstract

Urban heat is an important environmental concern in rapidly growing cities such as Lahore, where changes in built-up land and vegetation may influence surface heating. This exploratory pilot developed a reproducible Python workflow that combined recent Lahore temperature data with satellite-derived vegetation observations and a multilingual AI-explanation evaluation.

- Daily temperature data from NASA POWER were analyzed from **1 January 2024 through 12 August 2026**.
- Three MODIS NDVI observations were extracted for a defined Lahore-area study boundary and matched with nearby temperature observations.
- NDVI increased across the three selected observations (0.3074 → 0.3413 → 0.3742), while matched temperature first decreased and then increased.
- The three observations did **not** show a consistent relationship between higher NDVI and lower temperature.
- The same evidence was presented to Claude in English, Urdu, and Roman Urdu. All three responses accurately described the pattern and recognized the limitations of only three observations, receiving **8/8** on a four-criterion rubric.

The study demonstrates a transparent and reproducible pilot framework but does **not** provide a causal estimate of vegetation cooling.

## Research Question

> How can a reproducible Python workflow combine recent Lahore temperature data and satellite-derived NDVI, and how accurately and cautiously can an AI system explain the resulting heat–vegetation patterns in English, Urdu, and Roman Urdu?

## Key Results (Matched Observations)

| Date          | Mean NDVI | Matched Avg Temperature |
|---------------|-----------|-------------------------|
| 25 June 2024  | 0.3074    | 38.76 °C                |
| 26 June 2025  | 0.3413    | 31.10 °C                |
| 12 July 2026  | 0.3742    | 37.97 °C                |

**Takeaway:** NDVI rose steadily while temperature did not show a consistent inverse relationship. With only three observations from different months, no correlation or causation can be claimed.

## Multilingual AI Evaluation

| Language    | Accuracy | Caution | Clarity | Consistency | **Total** |
|-------------|----------|---------|---------|-------------|-----------|
| English     | 2/2      | 2/2     | 2/2     | 2/2         | **8/8**   |
| Urdu        | 2/2      | 2/2     | 2/2     | 2/2         | **8/8**   |
| Roman Urdu  | 2/2      | 2/2     | 2/2     | 2/2         | **8/8**   |

All responses correctly described the pattern, avoided unsupported causal claims, and noted the limitation of three observations.

## Repository Structure

```
lahore-ai-explanation-pilot/
├── README.md                 # This file
├── LICENSE                   # MIT License
├── manuscript.md             # Full manuscript in Markdown
├── data/
│   ├── README.md             # Data sources and access notes
│   ├── temperature_cleaned.csv   # Placeholder / cleaned NASA POWER data
│   └── ndvi_matched.csv          # The three matched NDVI-temperature rows
├── notebooks/
│   └── 02_add_vegetation_data.ipynb  # Analysis workflow (Google Colab compatible)
├── figures/
│   ├── daily_temperature_2024_2026.png
│   └── ndvi_temperature_scatter.png
├── docs/
│   ├── protocol_v2.md        # Detailed analysis protocol
│   ├── scoring_rubric.md     # AI evaluation rubric
│   └── prompts.md            # English / Urdu / Roman Urdu prompts
├── src/
│   └── fetch_nasa_power.py   # Helper script to download NASA POWER data
└── AI_USE_DISCLOSURE.md
```

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/lahore-ai-explanation-pilot.git
cd lahore-ai-explanation-pilot
```

### 2. Set up environment

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install pandas matplotlib numpy jupyter
```

### 3. Explore the data

```bash
jupyter notebook notebooks/02_add_vegetation_data.ipynb
```

Or open the notebook in [Google Colab](https://colab.research.google.com/).

### 4. Re-download temperature data (optional)

```bash
python src/fetch_nasa_power.py
```

## Data Sources

| Dataset              | Source                          | Link / Access                                      |
|----------------------|---------------------------------|----------------------------------------------------|
| Daily temperature    | NASA POWER                      | https://power.larc.nasa.gov/                       |
| NDVI (MODIS)         | Microsoft Planetary Computer    | MODIS-13A1-061                                     |
| Study boundary       | Custom bounding box             | ~74.20–74.55°E, 31.35–31.65°N                      |

## Limitations (Summary)

- Only **three** matched NDVI–temperature observations.
- Observations span different months (June / July).
- Different spatial/temporal resolutions between NASA POWER and MODIS.
- Single bounding box; no neighborhood-level or land-cover stratification.
- 2026 temperature data are year-to-date only (through 12 Aug 2026).
- AI evaluation used one system (Claude), one prompt design, and one evaluator.

## Citation

If you use or build upon this pilot, please cite:

```bibtex
@misc{ikram2026lahore,
  title        = {A Reproducible Multilingual AI-Explanation Pilot: Recent Lahore Temperature and Vegetation Data},
  author       = {Ikram, Fatika},
  year         = {2026},
  month        = {August},
  howpublished = {GitHub repository},
  note         = {Exploratory pilot study}
}
```

## License

This project is released under the [MIT License](LICENSE).  
Data from NASA POWER and MODIS remain subject to their respective terms of use.

## AI-Use Disclosure

AI tools were used to support brainstorming, language editing, translation checks, and the evaluation experiment described in the manuscript. The researcher selected the research question, collected and checked the data, ran the Python workflow, interpreted the results, recorded limitations, and reviewed the final wording. AI-generated text was not treated as independent evidence, and original AI responses were preserved before scoring.

## Contact & Contributions

This is an exploratory pilot intended to be transparent and extensible. Pull requests that improve reproducibility, add more observations, refine the spatial analysis, or expand the multilingual evaluation are welcome.

---

*Prepared as a beginner-friendly, fully documented research pilot.*
