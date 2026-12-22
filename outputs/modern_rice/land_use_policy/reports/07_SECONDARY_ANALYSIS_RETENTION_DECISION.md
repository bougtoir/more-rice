# 07. Secondary Analysis Retention Decision

**Scope:** Evaluation of whether to retain the repository's secondary hydrological (Lower Danube) and portfolio-risk analyses in the *Land Use Policy* main manuscript or preserve them solely in the reproducible research record (`outputs/modern_rice/applied_geography/`).

## 1. Lower Danube Hydrological Analysis

- **Verified canonical values (`outputs/modern_rice/applied_geography/DANUBE_DEMAND_VS_LOWFLOW.csv`):** For an illustrative 250,000 ha conversion block at 1,000 mm seasonal depth over 120 days, net irrigation-demand equivalent is **241.1 m³/s** (gross abstraction at 75% conveyance/application efficiency = **321.5 m³/s**), corresponding to 8.8% of median low-flow discharge and 11.0% of P10 low-flow discharge at the Lower Danube gauge.
- **Decision:** **DO NOT RETAIN in the *Land Use Policy* main manuscript; preserve in the reproducible research record.**
- **Rationale:**
  1. The main manuscript addresses a unified pan-European 5′ spatial screening question (40 countries, 69.7 Mha incumbent cropland, Germany decomposition, continental threshold sweep, MapSPAM + French RPG omission, GMIA AEI gate). Introducing a single-basin Danube discharge comparison based on an illustrative, non-spatially-allocated 250,000 ha assumption breaks analytical symmetry and invites hydrological scope creep.
  2. River discharge is not allocable irrigation water (water rights, ecological flow minimums, navigation, hydropower, and transboundary treaties govern allocation). Retaining the gauge ratio risks readers misinterpreting it as a Stage 3 water-availability test, whereas our Discussion cleanly and rigorously distinguishes Stage 2 (mapped GMIA infrastructure) from Stage 3 (allocable water and operational feasibility).
  3. The withdrawn Q99 calculation and earlier uncorrected demand numbers remain permanently excluded and non-regressed.

## 2. National Portfolio-Risk Analysis

- **Verified canonical values (`outputs/modern_rice/applied_geography/RISK_PORTFOLIO_ROBUSTNESS.csv`):** Across 24 specification cells (corrected rice contributions, paddy-to-milled conversion, 80% shortfall threshold, heterogeneous uncertainty), the share of specifications whose confidence interval excludes zero (`share_CI_excl_0`) is **0.000** for France, Germany, Hungary, Italy, Poland, Portugal, Serbia, Ukraine, United Kingdom, Bulgaria, and Croatia; **0.083** (2/24) for Greece and Spain; and **0.167** (4/24) for Romania. Only non-European countries (Australia 0.667, Kazakhstan 0.583) exceed 0.50.
- **Decision:** **DO NOT RETAIN in the *Land Use Policy* main manuscript; preserve in the reproducible research record.**
- **Rationale:**
  1. Across European countries, the portfolio-risk evidence is predominantly statistically indistinguishable from zero and depends on national aggregate FAOSTAT time series rather than the 5′ spatial screening grid.
  2. Reintroducing an inconclusive national-level portfolio model would weaken the manuscript's high-precision spatial argument, invite justifiable methodological critique from *Land Use Policy* reviewers, and risk misreading as an economic or food-security feasibility claim.
  3. All corrected portfolio scripts and tables remain intact and unmodified in `outputs/modern_rice/applied_geography/` as part of the reproducible repository record.

## 3. Summary Decision Table

| Secondary Analysis | Retain in LUP Main Manuscript? | Preserve in Repository Record? | Regression Guard |
|---|---|---|---|
| Lower Danube hydrological demand vs. low-flow | **No** | **Yes** (`outputs/modern_rice/applied_geography/`) | Withdrawn Q99 & uncorrected demand remain excluded |
| National portfolio-risk analysis | **No** | **Yes** (`outputs/modern_rice/applied_geography/`) | Withdrawn food-security overclaims remain excluded |
