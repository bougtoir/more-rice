# 10. Hardcoding and Non-Regression Audit

**Audit date:** 2026-12-22

## 1. Hardcoding Audit (`manuscript_lup/manuscript_template.md` and `build_lup_manuscript.py`)

- **Method:** Programmatic scan of `modern_rice/manuscript_lup/manuscript_template.md` (with `{placeholders}` and `# REFERENCES` stripped) and `modern_rice/scripts/build_lup_manuscript.py`.
- **Result:** **PASS — Zero hardcoded empirical headline results.** Every area, percentage, percentage-point difference, omission rate, Jaccard similarity, cluster count, national GDD10 median, RPG cell count, and Highlight bullet is computed dynamically from frozen canonical outputs (`GRID_THERMAL_CALIBRATION.json`, `EMA_THRESHOLD_SUMMARY.json`, `THRESHOLD_OMISSION_CURVE.csv`, `OMISSION_ALIGNMENT_SENSITIVITY.csv`, `CLASSIFICATION_STABILITY_PAIRS.csv`, `RICE_OMISSION_BY_COUNTRY.csv`, `CLASSIFICATION_TRANSITION_MATRIX.csv`, `GERMANY_THERMAL_CONTRAST_DECOMPOSITION.csv`, `EUROPE_GATE_CASCADE_BY_COUNTRY.csv`, and `outputs/modern_rice/ema/rpg/*.csv|json`).
- Remaining numeric literals in the template are strictly design constants, section numbers (`2.4`, `3.2`), calendar dates (`1970–2000`, `2010–2024`), domain counts (`40` countries, `82` thresholds), or named benchmark thresholds (`900`, `1100`, `1800` GDD10).

## 2. Scientific Non-Regression Audit

| Forbidden Obsolete Value / Claim | Present in LUP Manuscript or Builder? | Canonical Value Confirmed |
|---|---|---|
| `92.2%` (double-rounded European thermal pass) | **No** | `92.1%` (`92.146%`) |
| `0.87%` as primary all-rice omission | **No** | `1.37%` (`1.369%`; `0.875%` tracked only as incumbent-cell variant) |
| `900 GDD10` as universal physiological threshold | **No** | Explicitly framed as point-derived NASA POWER alternative reference |
| Incorrect European denominator | **No** | `69.7 Mha` (`69,697,892 ha`) |
| Withdrawn Lower Danube irrigation-demand / Q99 claim | **No** | Excluded from main narrative |
| Withdrawn national portfolio-risk food-security claim | **No** | Excluded from main narrative |
| Unrequested disease-scenario analysis | **No** | Explicitly disclaimed in Introduction and Section 4.4 |
| Byte-level modification of frozen `outputs/modern_rice/ema/` or `applied_geography/` | **No** | `git diff` on canonical outputs = empty after re-running `ema_threshold_sweep.py` |
