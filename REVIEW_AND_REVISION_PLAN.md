# Review and next steps — Lahore temperature–NDVI pilot

This document records the revision applied to the project and the work still needed. The manuscript is best framed as an exploratory workflow and an illustrative AI-explanation exercise, not as an empirical estimate of vegetation cooling or a general multilingual-model evaluation.

## Changes applied in this update

- Corrected the README's 12 July 2026 matched temperature from 37.97 °C to 34.07 °C, matching both CSV data and the manuscript.
- Corrected `data/README.md`, which incorrectly called the included 955-row NASA POWER CSV a placeholder.
- Updated the README run instructions to use `python src/analysis_example.py`; the previously cited notebook is absent.
- Marked reproducibility as partial and clarified that the analysis script regenerates the two figures but does not recreate MODIS extraction or AI scoring.
- Revised the manuscript title and abstract to describe the three selected pairs, distinguish 2-m air temperature from land-surface temperature, and limit what can be inferred from three observations.
- Removed duplicated Results wording; clarified the six source variables plus the constructed date field.
- Disclosed that original AI responses, model/run metadata, score justifications, and MODIS extraction details are not currently present in the repository.

## Work still needed for a stronger project

1. **Reproduce the NDVI values.** Add extraction code or an executed notebook; exact Planetary Computer collection and item IDs; band/asset; scale/offset and fill-value handling; quality screening; composite/date selection rule; boundary geometry and CRS; and valid-pixel counts for each result. MODIS-13A1 is a 16-day composite, not a daily measurement; explain how the three reported dates map to product composites.
2. **Document matching.** State the exact temperature date, signed day offset, coordinates, and tie-breaking rule for every pair. The CSV's reported dates coincide with the selected NDVI dates, but the protocol allows a ±10-day search and does not explain its implementation. The temperature point/grid cell is not a spatial average across the NDVI boundary.
3. **Keep claims narrow or expand the analysis.** Do not infer a long-term vegetation increase or cooling from one selected observation per year. For a stronger temporal comparison, use all quality-screened composites in a defined season and aggregate temperature to matching periods. For spatial cooling, use spatially resolved land-surface temperature and land-cover/vegetation units, with appropriate seasonal and weather controls.
4. **Make AI evaluation auditable.** Add verbatim prompts and outputs, exact Claude model/version, run date/settings, and criterion-by-criterion scoring notes. One response per language, one evaluator, and prompts that explicitly request caution cannot estimate accuracy, reliability, or language parity. A stronger study would use multiple cases and repeated runs, blinded independent bilingual evaluators, and documented agreement/adjudication.
5. **Complete provenance and citations.** Replace title-only references with full author/year/journal/volume/pages or article number/DOI details. Cite official NASA POWER and MODIS documentation for variables, resolutions, compositing and QA. Record data access/retrieval dates and NASA POWER snapshot provenance.
6. **Add a clean reproduction path.** Add dependency pins or an environment file and a short test/check command. The included `python src/analysis_example.py` runs the currently included plotting workflow; it is not an end-to-end reproduction of NDVI processing or AI scoring.

## Suggested next files

- `src/extract_modis_ndvi.py` or an executed notebook and configuration.
- `docs/data_dictionary.md` and complete `docs/references.md`.
- `data/ai_responses/` with verbatim outputs and model metadata, plus a scoring CSV with justifications (only if those records exist).
- `requirements.txt` or an environment lock file and a simple verification script.

Do not invent missing extraction details or experimental records. If they cannot be recovered, state that limitation and redesign the next study to collect them prospectively.
