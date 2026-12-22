# Figure/Table Order, Word Render, OMML & Anonymization Audit

## 1. Citation Order & Immediate Placement
| Item | First-Mention Paragraph Index | Caption Paragraph Index | Order & Placement |
|---|---|---|---|
| Table 1 | 17 | 18 | Sequential, immediate — PASS |
| Fig. 1 | 37 | 38 | Sequential, immediate — PASS |
| Table 2 | 41 | 42 | Sequential, immediate — PASS |
| Fig. 2 | 41 | 43 | Sequential, immediate (follows Table 2 from same paragraph) — PASS |
| Fig. 3 | 44 | 45 | Sequential, immediate — PASS |
| Fig. 4 | 47 | 48 | Sequential, immediate — PASS |
| Table 3 | 49 | 50 | Sequential, immediate — PASS |
| Table 4 | 51 | 52 | Sequential, immediate — PASS |
| Fig. 5 | 51 | 53 | Sequential, immediate (follows Table 4 from same paragraph) — PASS |
| Fig. 6 | 55 | 56 | Sequential, immediate — PASS |

- Uncited figures/tables: **0** | Skipped numbers: **0** | Out-of-order citations: **0**.

## 2. Word DOCX Formatting & OMML Audit
- **Font:** Times New Roman across body (12 pt), headings (black, bold; H2 italic), tables (9 pt), captions (10 pt), references (11 pt).
- **Equations:** **2** native Word OMML `<m:oMath>` equations (`C(T)` and `O(T)`) in both `LUP_MANUSCRIPT_FINAL.docx` and `LUP_ANONYMIZED_MANUSCRIPT.docx`.
- **Tables:** **4** editable Word tables (`Table_1.csv`–`Table_4.csv` also exported).
- **Figures:** **6** high-resolution figures (`Fig1`–`Fig6`), separately provided in `figures/` for Editorial Manager upload and embedded in review DOCX/PDF; all map captions (`Fig. 4`, `Fig. 5`, `Fig. 6`) include Elsevier's verbatim map-boundary disclaimer.
- **Hard-wrap check:** **0** `\n`/`\r` characters inside `paragraph.runs` of both manuscripts.
- **Tracked changes / comments:** **0**.

## 3. PDF Page-by-Page Rendering Audit (LibreOffice Headless)
- `LUP_MANUSCRIPT_REVIEW.pdf`: **31 pages**, **0 blank pages**.
- `LUP_ANONYMIZED_MANUSCRIPT_REVIEW.pdf`: **31 pages**, **0 blank pages**.
- `LUP_COVER_LETTER_REVIEW.pdf`: **3 pages**, **0 blank pages**.

## 4. Scientific Identity & Anonymization Audit
- **Scientific identity (`FINAL` vs. `ANONYMIZED`):** Exact match across all **128** body/reference paragraphs and all **4** tables.
- **Anonymization XML & metadata scan (`LUP_ANONYMIZED_MANUSCRIPT.docx`):** **0** occurrences of `Tatsuki`, `Onishi`, `Shiga University`, `0000-0001-7261-9062`, or `bougtoir`; core properties scrubbed.
- **Subscription route (APC USD 0):** Confirmed in Title Page, Cover Letter, and Handoff (`LUP_DECLARATIONS.docx` explicitly marked Author Reference Draft; official COI DOCX must be generated at `https://declarations.elsevier.com/`).
