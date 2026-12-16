# Lahore temperature–NDVI and multilingual AI-explanation pilot

**Recent Lahore Temperature and Vegetation Data**

*Exploratory pilot study*
Prepared by Fatika Ikram — 25 August 2026

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Reproducibility](https://img.shields.io/badge/Reproducibility-Partial-orange.svg)](#reproducibility)

## Study focus

This pilot documents a beginner-oriented workflow for describing an archived NASA POWER daily 2-m air-temperature series, three selected MODIS NDVI summaries, and one reported AI explanation in each of English, Urdu, and Roman Urdu. It is not a causal estimate of vegetation cooling. The temperature analysis and figures can be rerun; the MODIS extraction workflow and verbatim AI records are not included, so full reproduction is not yet possible.

## Main descriptive findings

- The temperature CSV contains **955 daily rows** from **1 January 2024 to 12 August 2026** with no missing values in its seven stored columns.
- Monthly mean T2M was highest in June in each year: **38.44 °C in 2024**, **36.52 °C in 2025**, and **35.32 °C in 2026**.
- The 2026 series contains 224 days and is incomplete. The annual 2026 mean is not comparable to a complete-year mean.
- Three reported NDVI values rose from **0.3074** to **0.3413** to **0.3742**, while matched daily mean temperature fell from **38.76 °C** to **31.10 °C** and then rose to **34.07 °C**.
- These three pairs do not establish an association or cooling effect. The AI results report 8/8 for one response in each language form, scored by one evaluator; source responses and score notes are absent.

The manuscript's gap statement is narrow: Lahore already has substantial LST, land-cover, urban heat, and park-cooling literature. This pilot's scope is a documented recent point/grid-cell air-temperature workflow paired with three selected NDVI summaries and an illustrative multilingual explanation exercise.

## Figures

Run `python src/analysis_example.py` to regenerate these figures from the archived CSV files:

- `figures/daily_temperature_2024_2026.png` — daily mean temperature; 2026 ends on 12 August.
- `figures/monthly_mean_temperature_2024_2026.png` — monthly means; August 2026 uses 12 days.
- `figures/ndvi_temperature_scatter.png` — the three selected NDVI–temperature pairs, labeled by year and month.

## Repository structure

```text
lahore-ai-explanation-pilot/
├── README.md
├── manuscript.md
├── references.bib                  # BibTeX import file for Mendeley
├── REVIEW_AND_REVISION_PLAN.md
├── data/
│   ├── README.md
│   ├── temperature_cleaned.csv
│   └── ndvi_matched.csv
├── docs/
│   ├── literature_review_sources.md # Sources and claims supporting revisions
│   ├── protocol_v2.md
│   ├── prompts.md
│   └── scoring_rubric.md
├── figures/
│   ├── daily_temperature_2024_2026.png
│   ├── monthly_mean_temperature_2024_2026.png
│   └── ndvi_temperature_scatter.png
└── src/
    ├── analysis_example.py
    └── fetch_nasa_power.py
```

## Run the analysis

Requires Python 3.10+ and `pandas` and `matplotlib`:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install pandas matplotlib requests
python src/analysis_example.py
```

The analysis script prints annual and monthly summaries and creates the three figures. `python src/fetch_nasa_power.py` optionally requests a fresh NASA POWER series; it replaces the archived CSV, so preserve a copy and record request/retrieval metadata before using fresh values.

## Data sources and scope

Temperature comes from NASA POWER for 31.50° N, 74.35° E, within the approximate study region (74.20–74.55° E, 31.35–31.65° N). NASA POWER T2M is 2-m air temperature from a coarse gridded meteorological product. MOD13A1 Version 6.1 is a 16-day, 500-m NDVI product, but exact product item IDs, quality screening, scale handling, valid pixel counts, and extraction code for the three values are not preserved. See [`data/README.md`](data/README.md) and [`docs/literature_review_sources.md`](docs/literature_review_sources.md).

## Mendeley references

Import [`references.bib`](references.bib) into Mendeley using **Add new → Import library** (or drag the `.bib` file into the Mendeley Reference Manager). The file includes the Lahore studies cited in the manuscript, the MODIS product, NASA POWER documentation, and the pilot record. Check imported metadata against the DOI before journal submission.

## Reproducibility

The temperature summary and charts are reproducible from the included CSVs and script. The three matched NDVI rows can be viewed, but their pixel extraction and match-selection process are not fully encoded. The AI response text, model/version/run details, and criterion-level scoring notes are missing. The project is therefore **partially reproducible**. See [`REVIEW_AND_REVISION_PLAN.md`](REVIEW_AND_REVISION_PLAN.md) for remaining scientific and documentation priorities.

## Citation

```bibtex
@misc{ikram2026lahore,
  title        = {A Pilot Workflow for Lahore Temperature--NDVI Data and an Illustrative Multilingual AI-Explanation Exercise},
  author       = {Ikram, Fatika},
  year         = {2026},
  month        = {August},
  howpublished = {GitHub repository},
  url          = {https://github.com/fatikaikram/lahore-ai-explanation-pilot},
  note         = {Exploratory pilot study}
}
```

## License and AI-use disclosure

The repository is released under the [MIT License](LICENSE). NASA POWER and MODIS data remain subject to their respective terms. AI tools supported brainstorming, language editing, translation checks, and the reported explanation exercise. The researcher selected the question, checked the archived data, ran the analysis, and reviewed the interpretation.
