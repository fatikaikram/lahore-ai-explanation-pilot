# Review and next steps — Lahore temperature–NDVI pilot

The manuscript is framed as an exploratory workflow and an illustrative AI-explanation exercise. It is not an empirical estimate of vegetation cooling or a general multilingual-model evaluation.

## Changes applied in this revision

- Expanded the literature review with five verified Lahore studies and a bounded gap statement. The manuscript acknowledges existing Lahore LST/land-cover/park research and describes only a narrow workflow and communication gap.
- Expanded findings from all 955 temperature records: overall distribution and percentiles, annual summaries, January–July comparisons, a 12-month/year comparison with day counts, full-period and annual threshold frequencies, and dated extrema. Added detailed numeric synthesis of five published Lahore studies. The incomplete 2026 coverage and non-comparability of LST and T2M are stated explicitly.
- Added a monthly mean temperature figure and improved titles, labels, month annotations, and captions for all three figures. Expanded `src/analysis_example.py` to print the additional descriptive statistics.
- Expanded data and method details: NASA POWER endpoint, request parameters, representative coordinates, field definitions, units, time and grid conventions, cleaning steps, MODIS product specifications, and documented provenance gaps.
- Replaced abbreviated references with complete citations and DOI links. Added `references.bib` for Mendeley import and `docs/literature_review_sources.md` to record the sources and claims used.
- Updated the README and data guide to describe the revised figures, results, limitations, and import steps.
- Kept the partial reproducibility label and preserved the limitations around missing MODIS extraction code and AI source records.
- Reframed the AI component as an illustrative explanation exercise and removed the historical perfect scores from the manuscript findings because the source responses and criterion-level rationales are unavailable.
- Clarified that the literature discussion is focused, not systematic, because the repository does not preserve a database search or selection log.
- Kept the 37.97 °C versus 34.07 °C prompt discrepancy unresolved rather than inferring which value was used in the original AI chats.

## Work still needed for a stronger empirical study

1. **Reproduce the NDVI values.** Add extraction code or an executed notebook; exact collection item/granule IDs; asset/band identifiers; scale, fill-value and QA handling; composite-date selection; geometry/CRS; and valid-pixel counts. MOD13A1 is a 16-day product, so document how each labeled date maps to its composite.
2. **Make the matching operation executable.** The three recorded temperatures match same-date NASA POWER T2M rows, but the pair CSV stores no separate matched-temperature date or original selection offset. The original ±10-day matching cannot therefore be verified or described as having zero-day offsets. Add the selection/tie-breaking code and output audit fields. The temperature point/grid cell is not a spatial mean over the NDVI region.
3. **Expand the environmental sample for environmental claims.** Use repeated and season-matched observations. For spatial cooling, use spatial LST, land-cover units, and appropriate weather/season controls rather than three point/grid-cell air-temperature comparisons.
4. **Make AI evaluation auditable.** Add verbatim prompts and outputs, exact model/version, run date/settings, and criterion-by-criterion scoring notes. A stronger evaluation would use repeated cases, multiple responses, independent bilingual evaluators, and documented agreement/adjudication.
5. **Complete source provenance.** Record the NASA POWER retrieval timestamp and original request/response metadata. Preserve a versioned snapshot and checksum when refreshing the CSV.
6. **Add an environment/test specification.** Add pinned dependencies or an environment file and a simple automated check. `python src/analysis_example.py` currently regenerates the three descriptive figures and prints temperature summaries; it is not an end-to-end MODIS or AI evaluation pipeline.

Do not invent missing extraction details or experimental records. If these cannot be recovered, state that limitation and prospectively collect them in the next study.
