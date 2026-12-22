# 08. Final Semantic and Code Audit

**Audit date:** 2026-12-22  
**Audited scripts:** `modern_rice/scripts/ema_threshold_sweep.py`, `modern_rice/scripts/ema_known_answer_tests.py`, `modern_rice/scripts/rpg_known_answer_tests.py`, `modern_rice/scripts/build_lup_manuscript.py`.

## 1. End-to-End Semantic Verification Matrix

| Dimension | Verified Implementation | Status |
|---|---|---|
| Estimand | `C(T)` = incumbent-arable-harvested-area-weighted share passing `G_i >= T`; `O(T)` = mapped-rice-harvested-area-weighted share failing `G_i < T`; `AEI` gate = `AEI >= 10%` non-compensatory intersection | PASS |
| Numerator / Denominator | Europe incumbent denominator = 69,697,892 ha (`69.7 Mha`, verified independently against AG cascade `69,697,894 ha`); MapSPAM rice denominator = `501,075.0 ha` (all mapped European rice cells; incumbent-cell-only `0.875%` tracked separately) | PASS |
| Sign & Direction | `C(T)` monotonically non-increasing in `T`; `O(T)` monotonically non-decreasing in `T`; combined thermal+AEI gate strictly subset of thermal gate for all 82 thresholds | PASS |
| Units & Scale | Thermal surface in GDD10 (29 Apr–11 Sep); areas in ha / Mha; shares in % (`0–100`); Jaccard in `[0, 1]`; harvested area explicitly distinguished from physical land area | PASS |
| Weighting & Aggregation | Harvested-area weighting confirmed (`92.146%` area-weighted vs `77.854%` unweighted cell share at `T* = 589`); RPG parcels intersected planarly with 5′ grid and split strictly by area share | PASS |
| Geographic Support | 40 European countries via Natural Earth 1:50m v5.1; Russia, Türkiye, Kazakhstan, Georgia, Azerbaijan, Armenia, Cyprus excluded consistently | PASS |
| Temporal Definition | WorldClim 2.1 (1970–2000 normals); MapSPAM 2010 v2.0; GMIA v5 (~2005); NASA POWER daily (1981–2000 and 2000–2024); IGN RPG (2010, 2015, 2020, 2024) | PASS |
| Joins & Missing Data | Zero incumbent cropland ha and zero mapped rice ha excluded for NaN GDD10; RPG nodata overlap excluded cleanly from denominator | PASS |
| Statistical Inference | Deterministic gridded datasets — no cell-level pseudo-replicated bootstrap; scenario ranges (spatial shifts, 3×3 neighbourhood, LOCO) reported explicitly as deterministic ranges, not CIs | PASS |
| Scientific & Policy Interpretation | Stage 1–2 screening explicitly bounded from Stage 3 operational feasibility and Stage 4 policy choice; no ROC curve claimed; no disease scenario evaluated | PASS |

## 2. Result
**PASS.** Zero semantic bugs, zero denominator regressions, and exact byte-level non-regression against `main` (`3a46db97836d8a2fca25f79b65ebb92c92df5340`).
