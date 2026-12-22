# 03. Land Use Policy — Official Submission Requirements & APC Verification

**Verified:** 2026-12-22 against `https://www.sciencedirect.com/journal/land-use-policy/publish/guide-for-authors` and `https://www.sciencedirect.com/journal/land-use-policy/publish/open-access-options` (archived in `data/journal_requirements/land_use_policy/guide_for_authors.txt`).

## 1. Publication Route & Mandatory Charges

| Item | Official Policy | Author Action / Compliance |
|---|---|---|
| Journal model | Hybrid (Subscription or Gold Open Access) | Select **Subscription** during submission |
| Subscription publication fee | **USD 0 (no publication fee)** | Confirmed fee-free route |
| Gold Open Access APC | USD 4,200 (excl. taxes) — optional | Do NOT select Gold OA |
| Green OA self-archiving embargo | 36 months (accepted manuscript) | Comply with Elsevier sharing policy |
| Colour figure charges (online) | Free online | Submit colour PNG/PDF figures |

## 2. Manuscript Structure & Formatting Requirements

| Requirement | Official Specification | Compliance in This Package |
|---|---|---|
| Article type | Regular paper (original research article) | Regular paper |
| Peer review | **Double anonymized** | Separate `LUP_TITLE_PAGE.docx` and `LUP_ANONYMIZED_MANUSCRIPT.docx`; metadata scrubbed |
| File format | Editable Word (`.doc` / `.docx`), **single-column** layout | Editable `.docx`, single-column, Times New Roman 12 pt, double-spaced |
| Section numbering | Clearly defined numbered sections (`1`, `1.1`, `1.1.1`); Abstract unnumbered | Applied throughout |
| Abstract | **Maximum 250 words**; standalone; no references | Checked programmatically (`<= 250` words) |
| Keywords | **1–7 keywords** in English | 6 focused keywords |
| Highlights | **Mandatory**, separate editable file with "highlights" in filename; **3–5 bullets, max 85 characters including spaces each** | `LUP_HIGHLIGHTS.docx` verified programmatically (`<= 85` chars/bullet) |
| Graphical abstract | Optional (encouraged) | Not required; omitted |
| Equations | Editable native text (not images) | Native Word OMML equations |
| Tables | Editable native Word text, placed next to relevant text or at end, numbered consecutively | Editable Word tables placed inline after first citation + separate CSV files |
| Figures | Separate high-resolution files (PNG/TIFF ≥300 dpi or vector PDF/EPS); numbered consecutively in order of citation | 6 separate 300-dpi PNGs + vector PDFs (Figs. 1–5) + inline placement in review DOCX |
| Map boundary disclaimer | Official Guide for Authors: *"map lines delineate study areas and do not necessarily depict accepted national boundaries."* | Included verbatim in captions of map figures (Figs. 4, 5, 6) |
| References | Any consistent style at submission (APA 7 author–year used); include DOIs where available; `[dataset]` prefix encouraged | Consistent APA 7 with verified DOIs and `[dataset]` tags |

## 3. Mandatory Declarations & Policies

| Declaration | Official Specification | Compliance in This Package |
|---|---|---|
| Research Data (Option C) | Deposit research data in relevant repository and provide link at submission, or state reasons if unavailable | Public GitHub repository (`https://github.com/bougtoir/more-rice`) on Title Page and final manuscript; anonymized placeholder in double-blind file; GMIA/RPG redistribution restrictions explicitly stated |
| CRediT author contributions | Required for research articles | Included (single author: Tatsuki Onishi — all applicable CRediT roles) |
| Funding | State funding sources or use exact Elsevier unfunded sentence | *"This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."* |
| Competing interests | Required as separate `.docx` generated via Elsevier Declarations Tool (`https://declarations.elsevier.com/`) | Reference draft in `LUP_DECLARATIONS.docx`; author must generate official file via Elsevier tool before upload |
| Generative AI disclosure | Separate section immediately before References using Elsevier template wording | Included verbatim naming Devin (Cognition AI) with author responsibility statement |
| Ethics approval | State if applicable | Not applicable (secondary public geospatial data only) |
