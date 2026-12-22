# Land Use Policy — Final Delta QC Report

**Repository:** `https://github.com/bougtoir/more-rice`  
**Target PR:** `https://github.com/bougtoir/more-rice/pull/5`  
**Base public `main` SHA:** `3a46db97836d8a2fca25f79b65ebb92c92df5340`  
**Scientific core status:** FROZEN (0 lines changed in `outputs/modern_rice/ema/` and `outputs/modern_rice/applied_geography/`)

## Delta Corrections Completed (Template + Builder Regenerated; Zero Manual DOCX Patching)

1. **Exact Numeric Precision & Inequalities (Section 1):**
   - Replaced mathematically false `Jaccard ≥ 0.98` (10′ Europe S4 is `0.9761`; 10′ Germany S4 is `0.9789`) with `approximately 0.98 (0.976–0.984)` in prose and 4-decimal exact Jaccard values (`0.9838`, `0.9761`, `0.9821`, `0.9789`, `0.5962`, `0.0335`) in Table 4 and Results.
   - Replaced `≤ 0.02%` French RPG omission with exact `≤ 0.023%` (unrounded cell-level maximum `0.022472%` in `rpg2024_cells.csv`; centroid count `≤ 0.235%`).
   - Replaced mathematically false `≤ 2.4 pp` / `at most 2.4 percentage points` (exact max deviation vs. 5′ is `2.44 pp`) with `up to 2.44 percentage points relative to 5′` and `4.23 percentage points across 2.5′–10′` across Abstract, Highlights, Results, Conclusions, and Cover Letter.
   - Explicitly noted unrounded computation for percentage-point differences: Germany `96.6% vs. 3.2% = 93.3 pp` (`96.57% vs. 3.23%`), Europe Stage 1 `92.1% vs. 54.9% = 37.2 pp` (`92.15% vs. 54.94%`), Europe Stage 1+2 `16.0% vs. 14.2% = 1.8 pp` (`16.01% vs. 14.25%`).
   - Full cross-document ledger saved in `LUP_EXACT_NUMERIC_PRECISION_AUDIT.csv`.

2. **Evaluation Denominator & Cell-Level AEI Clarification (Section 2):**
   - Unified Abstract, Introduction, Methods 2.1, Results, Discussion, Conclusions, Table 2, Highlights, and Cover Letter to state explicitly that `69.7 Mha` (`69,697,894 ha`) is **MapSPAM 2010 harvested area summed across wheat, maize, barley and potato**, NOT physical or convertible farmland area.
   - Unified all deliverables to state explicitly that **GMIA AEI ≥ 10%** is a **cell-level irrigation-equipment indicator circa 2005** and does **not** establish that the incumbent four-crop harvested area inside that cell is irrigated, irrigable, or convertible to paddy rice.

3. **Elimination of RPG & Reference Overclaims (Section 3):**
   - Programmatically verified zero occurrences of `gold-standard`, `zero discriminating power`, and `removes disaggregation noise` across manuscript, highlights, and cover letter.
   - Replaced causal attribution of MapSPAM–RPG divergence with non-causal wording noting consistency with spatial allocation, spatial support, target years (2010 vs. 2010–2024), and data-generating processes without isolating individual contributions.
   - Distinguished general non-identifiability of positive-only observational data from the limited empirical discrimination observed in this dataset, and explicitly noted RPG is neither a field suitability trial nor complete ground truth.
   - Explicitly stated that `T* = 589 GDD10` and `900 GDD10` represent **distinct empirical estimands**, and that the Germany six-bar decomposition is **path-dependent**.
   - Removed the claim that relative dominance would persist under future climates (Section 4.5 now states future-climate behaviour is not evaluated here).

4. **Strengthened *Land Use Policy* Policy Contribution (Section 4):**
   - Connected the frozen Stage 1 (`92.1% vs. 54.9%`, `37.2 pp`) -> Stage 1 + Stage 2 (`16.0% vs. 14.2%`, `1.8 pp`) attenuation result across Abstract, Introduction, Results 3.5, Discussion 4.3, Conclusions, Highlights, and Cover Letter as a decision-support insight for prioritising which uncertainties warrant further investigation and at which stage.
   - Preserved all negative boundaries (no convertibility, cost-effectiveness, optimal resource-allocation, policy-effect, food-crisis, or wheat-disease validation claims); framed proactive screening for wheat failures or crop-specific disease shocks strictly as a potential future planning application.

5. **Primary-Source Literature Grounding & Novelty QC (Section 5):**
   - Verified primary-source abstracts via Semantic Scholar and OpenAlex for 5 of 12 cited *Land Use Policy* articles (including 4 of the Top-5 closest LUP studies) and corrected earlier method summaries for Vasu et al. (2018) and Levers et al. (2016) in `04_LUP_CLOSEST_PRIOR_STUDIES_MATRIX.csv`.
   - Explicitly marked the 7 paywalled LUP studies as `UNVERIFIED_FULLTEXT_AND_ABSTRACT (Crossref/OpenAlex bibliographic metadata only)` rather than passing content fit on DOI alone; distinguished publication dates from acceptance dates.

6. **Cover Letter Rewrite (Section 6):**
   - Rewritten in strictly single-author voice (`I` and `my`; programmatically verified zero `we`/`our`/`us`), signed `Onishi Tatsuki`, articulating planning relevance, gaps in prior suitability assessments, the `37.2 pp -> 1.8 pp` attenuation insight, and *Land Use Policy* readership value without overclaims.

7. **Two-Tier Cryptographic Manifest & Packaging (Section 7):**
   - Internal files finalized first -> `INTERNAL_FILE_MANIFEST_SHA256.csv` generated (excluding ZIPs) -> both ZIPs created (embedding internal manifest, scripts, canonical values, verification logs, figures, tables, and reference ledgers inside `LUP_INDEPENDENT_AUDIT_EVIDENCE_PACKAGE.zip`) -> `LUP_EXTERNAL_SHA256_MANIFEST.csv` generated over all 23 finalized deliverables including both ZIPs -> 100% byte-for-byte verification passed.
