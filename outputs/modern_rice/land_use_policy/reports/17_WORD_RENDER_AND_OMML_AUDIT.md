# 17. Word Render and OMML Audit

**Audit date:** 2026-12-22  
**Audited files:** `LUP_MANUSCRIPT_FINAL.docx`, `LUP_ANONYMIZED_MANUSCRIPT.docx`, `LUP_MANUSCRIPT_REVIEW.pdf`, `LUP_ANONYMIZED_MANUSCRIPT_REVIEW.pdf`, `LUP_COVER_LETTER_FINAL.docx`, `LUP_COVER_LETTER_REVIEW.pdf`.

## 1. Programmatic DOCX XML Inspection
- **Layout:** Single-column, 1-inch margins, double-spaced main text, continuous line numbering, centered page numbers.
- **Native Word OMML equations (`<m:oMath>`):** **2** in both `LUP_MANUSCRIPT_FINAL.docx` and `LUP_ANONYMIZED_MANUSCRIPT.docx` (Eqs. 1 and 2; zero image equations).
- **Font-based subscripts:** `Gᵢ`, `aᵢ`, `rᵢ` rendered via native Word `run.font.subscript = True` (zero plain underscores).
- **Editable Word tables (`<w:tbl>`):** **4** (`Table 1`–`Table 4`, explicit column widths, Times New Roman 9 pt, zero vertical overflow).
- **Embedded figures (`word/media/`):** **6** (high-resolution 300-dpi PNGs; separate PNG and vector PDF files also packaged).
- **Tracked changes / comments:** `0` `<w:ins>`, `0` `<w:del>`, `comments.xml` absent.

## 2. Visual PDF Render Inspection
- **Page counts:** `LUP_MANUSCRIPT_REVIEW.pdf` = 28 pages (0 blank pages); `LUP_ANONYMIZED_MANUSCRIPT_REVIEW.pdf` = 28 pages (0 blank pages); `LUP_COVER_LETTER_REVIEW.pdf` = 2 pages (0 blank pages).
- **Visual checks:** Inspected rendered PNG pages (Title/Abstract, Table 1, OMML Equations 1–2, Fig. 1, Table 2, Section 3.5, References, Cover Letter). Zero clipped figures, zero table cell overflows, crisp equation typesetting, clean hanging-indent APA 7 bibliography.
- **Font note:** DOCX specifies `Times New Roman` explicitly in all styles and table runs; LibreOffice on Linux substitutes metric-compatible `Liberation Serif` during PDF preview export (Microsoft Word on Windows/macOS renders native Times New Roman).

**Result: PASS.**
