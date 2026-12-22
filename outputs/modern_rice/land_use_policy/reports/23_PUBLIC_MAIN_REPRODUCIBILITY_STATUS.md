# 23. Public `main` Reproducibility Status

**Audit date:** 2026-12-22  
**Current public `main` HEAD:** `3a46db97836d8a2fca25f79b65ebb92c92df5340`

## 1. Status Breakdown
- **Frozen scientific core on public `main` (`3a46db9`):** **VERIFIED REPRODUCIBLE.** Clean clone of `main` + persistent raw public data (`more-rice-raw-2026-11-08`) reproduces `ema_threshold_sweep.py` (0 diff), `ema_known_answer_tests.py` (24/24 PASS), and `rpg_known_answer_tests.py` (26/26 PASS).
- **New *Land Use Policy* manuscript builder & outputs:** Currently reside on the focused PR branch (`devin/1797909371-land-use-policy-retarget`) awaiting explicit author merge authorization. They are **not yet on public `main`**.
- **Restricted raw data check:** Verified zero GMIA rasters, zero raw RPG parcel geometries, and zero private credentials staged or committed in git.

## 2. Sync Status
**PUBLIC SYNC PENDING** until the author reviews and merges the *Land Use Policy* PR into `main`.
