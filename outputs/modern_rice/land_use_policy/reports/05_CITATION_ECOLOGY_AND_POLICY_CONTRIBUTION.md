# 05. Citation Ecology and Policy Contribution Audit (Gate B)

## 1. Transformation from EM&A Citation Ecology to Land Use Policy

The frozen EM&A manuscript contained 26 verified references, of which 9 (34.6%) were *Environmental Monitoring and Assessment* articles chosen specifically to engage EM&A's technical suitability-mapping audience, and **0** were *Land Use Policy* articles. Submitting an unadapted EM&A bibliography to *Land Use Policy* would immediately signal a cosmetic retargeting.

For the *Land Use Policy* manuscript, the bibliography has been deliberately reconstructed to **34 verified references** (all DOIs verified via Crossref on 2026-12-22; metadata archived in `data/journal_requirements/land_use_policy/lup_new_refs_crossref.json`):
- **12 *Land Use Policy* articles (35.3%)**: Vasu et al. (2018), Romano et al. (2015), Villoria & Liu (2018), Sallustio et al. (2018), Levers et al. (2016), Louhichi et al. (2017), Mahy et al. (2015), Murgue et al. (2015), Yang et al. (2024), Tan & Fang (2026), Tabiri (2026), and Huang et al. (2026).
- **17 foundational data, climate, spatial-uncertainty, and crop-adaptation references**: Bai et al. (2010), Fick & Hijmans (2017), IFPRI (2019), IGN (2026), Jelinski & Wu (1996), King et al. (2018), MAFF (2024), Malone et al. (2015), NASA POWER Project (2025), Natural Earth (2024), Siebert et al. (2013), Sloat et al. (2020), Snelder et al. (2023), Tenerelli & Carver (2012), Xu & Zhang (2013), Yu et al. (2020), and Zabel et al. (2014).
- **5 targeted comparative suitability / spatial-resolution references**: Azadi et al. (2023), Bagwan & Gavali (2024), Bazkiaee et al. (2024), Van et al. (2022), and Wang et al. (2024).

Every citation supports a specific substantive claim in the Introduction, Methods, or Discussion; zero references were added for journal-name padding.

## 2. Five Closest Prior *Land Use Policy* Studies

1. **Vasu et al. (2018)** (`10.1016/j.landusepol.2018.08.007`) — Compares alternative land suitability evaluation methods for agricultural land-use planning and shows that method choice alters suitability classifications. *Distinction:* Vasu et al. compare aggregation rules at a single village scale; this study holds the screening rule fixed and isolates how **empirical reference construction** (climate surface, temporal window, spatial aggregation, and quantile choice) alters continental European candidate area by 37.2 percentage points (25.9 Mha) and national area in Germany by 93.3 percentage points.
2. **Romano et al. (2015)** (`10.1016/j.landusepol.2015.05.013`) — Applies GIS-MCDA land suitability mapping for rural land-use planning in Southern Italy. *Distinction:* Uses a single fixed reference specification; this study audits the decision risk of treating single-specification candidate maps as stable planning inputs.
3. **Villoria & Liu (2018)** (`10.1016/j.landusepol.2018.04.010`) — Uses spatially explicit cropland and irrigation data to examine land-supply responses to sustainable irrigation. *Distinction:* Focuses on economic land-supply elasticity; this study demonstrates that adding a non-compensatory irrigation-infrastructure gate (GMIA AEI ≥ 10%) collapses thermally screened European candidate cropland from 92.1% to 16.0% while still not establishing allocable water.
4. **Sallustio et al. (2018)** (`10.1016/j.landusepol.2018.02.033`) — Uses secondary spatial data to map economically marginal agricultural land for national land-use planning in Italy. *Distinction:* Relies on fixed screening thresholds; this study proves that existing cultivation records (both global MapSPAM and independent French RPG parcel registries) fail to discriminate between competing thermal thresholds over a 311 GDD10 range.
5. **Levers et al. (2016)** (`10.1016/j.landusepol.2016.08.013`) — Analyses continental European agricultural land-use intensity drivers using secondary spatial datasets. *Distinction:* Explains historical intensity patterns; this study evaluates the **reliability of forward-looking spatial screening evidence** used to identify agricultural land-use conversion candidates across 40 European countries.

## 3. Genuine Policy Contribution vs. Explicitly Disclaimed Claims

**What this study genuinely contributes to *Land Use Policy*:**
1. **Quantifies reference-construction instability as a primary decision risk:** Demonstrates across 69.7 Mha of European incumbent cropland that empirical reference construction (589 vs 900 GDD10) alters candidate land by 37.2 percentage points (25.9 Mha; Jaccard = 0.60), whereas spatial-support changes (2.5′, 5′, 10′) alter candidate land by ≤ 2.4 percentage points (Jaccard ≥ 0.98).
2. **Proves non-identifiability from positive-only crop records:** Shows that neither global disaggregation products (MapSPAM: 1.37% omission at 589 vs 3.22% at 900 GDD10) nor independent administrative parcel registries (French RPG 2010–2024: 0% omission at 589 GDD10 and ≤ 0.022% at 900 GDD10 across 29–39 cells/yr) can resolve the reference choice, because existing European rice concentrates in warm Mediterranean basins (~1,380–1,734 GDD10) far above the contested temperate-margin thresholds.
3. **Separates screening stages for land-use planners:** Establishes an explicit four-stage decision-evidence framework (Stage 1: environmental screening; Stage 2: mapped infrastructure screening, reducing candidate land from 92.1% to 16.0%; Stage 3: operational feasibility — water rights, soils, drainage, agronomy, economics; Stage 4: policy choice and governance) and concrete reporting standards for spatial decision-support studies.

**What this study explicitly does NOT claim:**
- Does NOT claim to invent threshold sensitivity analysis or multi-criteria land suitability assessment.
- Does NOT claim that European rice conversion is operationally feasible, economically viable, or policy-desirable.
- Does NOT evaluate an enacted land-use policy intervention or simulate farm-level adoption.
- Does NOT evaluate any crop disease scenario (e.g., *Magnaporthe oryzae* / wheat blast) or claim that rice conversion mitigates disease risk.
