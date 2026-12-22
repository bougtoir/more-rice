# Semantic Code, Hardcoding & Non-Regression Audit

1. **Frozen Scientific Core Non-Regression:**
   - `git diff origin/main -- outputs/modern_rice/ema/ outputs/modern_rice/applied_geography/` = **0 lines** (all frozen canonical outputs untouched).
2. **Known-Answer Tests Re-Executed (logs archived in `verification_logs/`):**
   - `python3 modern_rice/scripts/ema_known_answer_tests.py`: **24/24 PASS**.
   - `python3 modern_rice/scripts/rpg_known_answer_tests.py`: **26/26 PASS**.
3. **Zero Hardcoding Audit (`modern_rice/scripts/build_lup_manuscript.py`):**
   - Every headline metric, table cell, highlight statistic, and cover-letter figure is dynamically computed from `GRID_THERMAL_CALIBRATION.json`, `EMA_THRESHOLD_SUMMARY.json`, `THRESHOLD_OMISSION_CURVE.csv`, `OMISSION_ALIGNMENT_SENSITIVITY.csv`, `CLASSIFICATION_STABILITY_PAIRS.csv`, `RICE_OMISSION_BY_COUNTRY.csv`, `CLASSIFICATION_TRANSITION_MATRIX.csv`, `GERMANY_THERMAL_CONTRAST_DECOMPOSITION.csv`, `EUROPE_GATE_CASCADE_BY_COUNTRY.csv`, and `outputs/modern_rice/ema/rpg/*.csv|json`.
   - Built-in runtime assertions enforce: `Abstract ≤ 250 words` (observed: **239**), `Highlights 3–5 bullets ≤ 85 chars` (observed: **5 bullets, max 81 chars**), zero plural pronouns (`we`/`our`/`us`) in Cover Letter, zero prohibited overclaim or false-inequality strings across manuscript/highlights/cover letter, zero hard line breaks (`\n`/`\r`) in DOCX runs, and zero author/affiliation/ORCID/repo leaks in `LUP_ANONYMIZED_MANUSCRIPT.docx` XML.
4. **Zero Manual DOCX Patching:**
   - All DOCX and PDF deliverables are deterministically regenerated from `modern_rice/manuscript_lup/manuscript_template.md` and `modern_rice/scripts/build_lup_manuscript.py`.
