# Post-Merge Semantic Code, Hardcoding & Editorial Consistency Audit — *Land Use Policy*

## 1. Non-Regression & Frozen Scientific Core
- **Baseline public `main` (`1ba39bd8`):** Zero modifications to `outputs/modern_rice/ema/` and `outputs/modern_rice/applied_geography/`.
- **Dynamic data sourcing:** `modern_rice/scripts/build_lup_manuscript.py` dynamically loads all empirical metrics from frozen canonical JSON/CSV outputs and unrounded `rpg2010..2024_cells.csv` (`rpg_om_max = ceil(max_pct * 1000) / 1000 = 0.023%` for exact `0.0224716936%`). Zero empirical headline values are hardcoded in prose or tables.
- **Known-answer tests:** Core EMA **24/24 PASS**; French RPG **26/26 PASS**.

## 2. Minor Editorial & Mathematical Consistency Checks (Surgical Final Closure)
| Check | Scope | Result |
|---|---|---|
| Author name unification (`Onishi Tatsuki`, 0 occurrences of `Tatsuki Onishi`) | `LUP_MANUSCRIPT_FINAL.docx`, `LUP_TITLE_PAGE.docx`, `LUP_COVER_LETTER_FINAL.docx`, `LUP_DECLARATIONS_REFERENCE_DRAFT.docx` | **PASS** |
| Single-author Cover Letter (`I`/`my`, 0 occurrences of `we`/`our`/`us`) | `LUP_COVER_LETTER_FINAL.docx` | **PASS** |
| Exact manuscript title match | Full manuscript, Anonymized manuscript, Title Page, Cover Letter | **PASS** |
| Native Word OMML equations (`<m:oMath>`) | `LUP_MANUSCRIPT_FINAL.docx` (2), `LUP_ANONYMIZED_MANUSCRIPT_FINAL.docx` (2) | **PASS** |
| Figure & table first-mention order & immediate placement | Figs. 1–6 (`[1, 2, 3, 4, 5, 6]`), Tables 1–4 (`[1, 2, 3, 4]`) | **PASS** |
| Double-anonymization XML/metadata audit | `LUP_ANONYMIZED_MANUSCRIPT_FINAL.docx` (`0` leaks of author, affiliation, ORCID, repo URL) | **PASS** |
| Zero hard line breaks inside DOCX paragraph runs | All generated DOCX deliverables (`0` `\n`/`\r` inside runs) | **PASS** |
| Mathematical condition for non-increase (`37.2 pp -> 1.8 pp`) | Section 4.3 & Cover Letter explicitly state the **nested-sets condition** ("Because the two thermal candidate sets are nested in this analysis, intersecting both with the same irrigation-equipment constraint cannot increase their absolute area difference...") rather than making an invalid claim for arbitrary sets | **PASS** |
| Scope audit of 7 metadata-only LUP references (`Romano 2015`, `Louhichi 2017`, `Mahy 2015`, `Murgue 2015`, `Yang 2024`, `Tan & Fang 2026`, `Huang 2026`) | Removed `Huang et al., 2026` from Section 4.2 crop-distribution calibration sentence (retained only in Section 1 for farmland governance/protection matching its verified title); all 7 citations strictly within verified title scope | **PASS** |

## 3. Verdict
- **PASS — ZERO DEFECTS REMAINING.**
