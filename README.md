# A Partially Reproducible Descriptive Workflow for Lahore Temperature and Vegetation Data

**Descriptive analysis of archived NASA POWER data and reported MODIS summaries**

*Exploratory pilot study*
Prepared by Fatika Ikram — 16 December 2026

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Reproducibility](https://img.shields.io/badge/Reproducibility-Partial-orange.svg)](#reproducibility)

## Study focus

This report centers on a beginner-oriented, rerunnable workflow for describing an archived NASA POWER daily 2-m air-temperature series. It also records three reported MODIS NDVI summaries, whose extraction cannot be reproduced from the available files. A multilingual AI explanation exercise is secondary and illustrative, not a test of language performance. The report is not a causal estimate of vegetation cooling.

## Main descriptive findings

- The temperature CSV contains **955 daily rows** from **1 January 2024 to 12 August 2026**, with no missing values in its seven stored columns.
- Across the full archive, daily mean T2M averaged **25.42 °C** (median **26.83 °C**, SD **8.42 °C**), with a range from **7.68 °C** to **41.48 °C**.
- The highest monthly mean in each available year occurred in June: **38.44 °C in 2024**, **36.52 °C in 2025**, and **35.32 °C in 2026**. Monthly values and coverage counts are in the manuscript.
- Daily maximum T2M exceeded **45 °C on 57 days**; daily mean T2M exceeded **40 °C on 14 days**. The 2026 counts use an incomplete year.
- Five published Lahore studies provide historical and spatial context. They report changes in vegetation and built-up cover, LST rises across study periods, differences in park-to-buffer cooling by season/type, and associations between landscape configuration and LST. These LST findings are not directly comparable to the point/grid-cell T2M series.
- The three reported NDVI summaries rise from **0.3074** to **0.3413** to **0.3742**, while their same-date daily mean temperatures fall from **38.76 °C** to **31.10 °C** and then rise to **34.07 °C**. The three listed values match same-date NASA POWER T2M records; the original ±10-day selection is not recorded. This three-pair result does not establish an association or cooling effect.
- The repository preserves prompt transcriptions and a scoring rubric, but not the original responses or itemized scoring justifications. Earlier reported perfect scores are therefore not independently verifiable and are not treated as findings in the manuscript.

The manuscript's scope is narrow: Lahore already has substantial LST, land-cover, urban heat, and park-cooling literature. This report contributes a documented recent point/grid-cell air-temperature workflow, accompanied by three reported NDVI summaries and explicit reproducibility limits. The literature discussion is focused, not systematic; the repository does not preserve a database search or selection log. The project remains partially reproducible.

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

The analysis script prints overall, annual, monthly, threshold, and extreme-value summaries and creates the three figures. `python src/fetch_nasa_power.py` optionally requests a fresh NASA POWER series; it replaces the archived CSV, so preserve a copy and record request/retrieval metadata before using fresh values.

## Data sources and scope

Temperature comes from NASA POWER for 31.50° N, 74.35° E, within the approximate study region (74.20–74.55° E, 31.35–31.65° N). NASA POWER T2M is 2-m air temperature from a coarse gridded meteorological product. MOD13A1 Version 6.1 is a 16-day, 500-m NDVI product, but exact product item IDs, quality screening, scale handling, valid pixel counts, and extraction code for the three values are not preserved. See [`data/README.md`](data/README.md) and [`docs/literature_review_sources.md`](docs/literature_review_sources.md).

## Mendeley references

Import [`references.bib`](references.bib) into Mendeley using **Add new → Import library** (or drag the `.bib` file into the Mendeley Reference Manager). The file includes the Lahore studies cited in the manuscript, the MODIS product, NASA POWER documentation, and the pilot record. Check imported metadata against the DOI before journal submission.

## Reproducibility

The temperature summary and charts are reproducible from the included CSVs and script. A script check confirms that the three listed temperatures match same-date NASA POWER T2M records. Their NDVI extraction and original ±10-day selection process are not fully encoded. The AI response text, model/version/run details, and criterion-level scoring notes are missing. The project is therefore **partially reproducible**. See [`REVIEW_AND_REVISION_PLAN.md`](REVIEW_AND_REVISION_PLAN.md) for remaining scientific and documentation priorities.

## Citation

```bibtex
@misc{ikram2026lahore,
  title        = {A Partially Reproducible Descriptive Workflow for Lahore Temperature and Vegetation Data},
  author       = {Ikram, Fatika},
  year         = {2026},
  month        = {December},
  howpublished = {GitHub repository},
  url          = {https://github.com/fatikaikram/lahore-ai-explanation-pilot},
  note         = {Exploratory pilot study}
}
```

## License and AI-use disclosure

The repository is released under the [MIT License](LICENSE). NASA POWER and MODIS data remain subject to their respective terms. AI tools supported brainstorming, language editing, translation checks, and an earlier reported explanation exercise; the original exercise records and model/version are not preserved. The researcher selected the question, checked the archived data, ran the analysis, and reviewed the interpretation.
