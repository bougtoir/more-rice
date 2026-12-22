# 19. Hostile *Land Use Policy* Editorial Review

**Persona:** Skeptical Co-Editor-in-Chief / Associate Editor of *Land Use Policy* conducting initial desk screening.  
**Date:** 2026-12-22

## Overall Editorial Assessment
The manuscript is technically rigorous, transparently bounded, well-written, and directly cites *Land Use Policy*'s suitability and agricultural-planning literature. It avoids the classic flaws of weak GIS submissions (no overclaiming of feasibility, no undefined ROC curve, no hardcoded numbers, and a genuine independent parcel-registry check via French RPG). However, as a desk-screening editor at *Land Use Policy*, I identify **five concrete desk-rejection risks** classified by severity:

## Top 5 Desk-Rejection Risks

| Rank | Risk Description | Risk Class | Mitigation Status in This Package |
|---|---|---|---|
| 1 | **Absence of institutional, governance, stakeholder, or ex-post policy-intervention analysis:** A handling editor who prefers empirical policy-evaluation or governance papers over spatial decision-support audits could desk-reject on editorial selectivity ("too technical / GIS-oriented; better suited to an environmental-change or GIS journal"). | **Selectivity risk** (cannot be eliminated without a new empirical study) | Mitigated as far as frozen evidence allows via the 4-stage decision framework, planner reporting standards (Sec. 4.4), and LUP policy literature integration; *Regional Environmental Change* fallback prepared (`20_REGIONAL_ENVIRONMENTAL_CHANGE_FALLBACK_HANDOFF.md`). |
| 2 | **Single crop-transfer case study (Hokkaido rice → Europe):** Generalisation to other agricultural conversion alternatives is analytical rather than tested across multiple crops. | **Residual limitation** | Explicitly acknowledged in Section 4.5 without overclaiming cross-crop numerical transferability. |
| 3 | **Historical climate/cropland/irrigation baselines (WorldClim 1970–2000, MapSPAM 2010, GMIA ~2005):** Reviewers may ask why CMIP6 future projections or newer irrigation layers were not used. | **Residual limitation** | Explicitly bounded in Section 4.5: the structural mechanism (reference construction dominating spatial support) is invariant to baseline vintage, and avoiding future climate scenarios keeps the frozen scientific scope disciplined. |
| 4 | **Independent parcel check limited to one country (France RPG):** Reviewers may note that Italy and Spain hold far more European rice area than France. | **Residual limitation** | Explicitly acknowledged in Section 4.5; France was selected because IGN RPG provides open, multi-year parcel geometries directly comparable to MapSPAM, and France's 12.1% MapSPAM omission was the exact anomaly requiring diagnostic resolution. |
| 5 | **Double-anonymized vs. open-repository friction:** Reviewers who want to inspect code during double-blind review cannot follow a de-anonymized GitHub username (`bougtoir`). | **Correctable defect** (optional author action) | Handled cleanly per Elsevier rules (URL on Title Page, withheld from anonymized manuscript); author may optionally mint an anonymous Zenodo/OSF snapshot if desired prior to upload. |

## Editorial Verdict
**BORDERLINE SEND TO REVIEW (no fatal scope issue; no correctable scientific defect remaining).** Worth submitting to *Land Use Policy* first because the policy-evidence argument is sharp, honest, and fee-free under the subscription route; if desk-rejected on selectivity Risk #1, pivot cleanly to *Regional Environmental Change*.
