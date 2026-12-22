# 18. Anonymization and Submission Requirements Audit

**Audit date:** 2026-12-22

## 1. Double-Anonymized Peer Review Verification (`LUP_ANONYMIZED_MANUSCRIPT.docx`)
Programmatic scan across **every XML file** inside `LUP_ANONYMIZED_MANUSCRIPT.docx` (`word/document.xml`, `docProps/core.xml`, headers, footers, styles):

| Identifying String | Count in `LUP_ANONYMIZED_MANUSCRIPT.docx` | Status |
|---|---|---|
| `Tatsuki` / `Onishi` | 0 | PASS |
| `Shiga University` | 0 | PASS |
| `0000-0001-7261-9062` (ORCID) | 0 | PASS |
| `bougtoir` (GitHub username / URL) | 0 | PASS |
| DOCX `core_properties` (`author`, `last_modified_by`, `comments`) | Empty strings (`""`) | PASS |
| CRediT author identity block | Excluded (placed on `LUP_TITLE_PAGE.docx` & `LUP_DECLARATIONS.docx`) | PASS |

## 2. Official LUP Submission Requirements Checklist
- **Abstract length:** **240 / 250 words** (PASS).
- **Keywords:** **6** (within 1–7; PASS).
- **Highlights (`LUP_HIGHLIGHTS.docx`):** **5 bullets**, max **80 / 85 characters** including spaces; metadata scrubbed (PASS).
- **Title Page (`LUP_TITLE_PAGE.docx`):** Separate file containing title, author name, affiliation, ORCID, CRediT, funding, competing interests, repository URL, and explicit author-pending email/postal placeholders (PASS).
- **Declarations (`LUP_DECLARATIONS.docx`):** Reference draft of Competing Interests, exact Elsevier unfunded sentence, CRediT, ethics, data/code availability, and generative AI disclosure; author action flagged to generate official Competing Interests `.docx` via Elsevier Declarations Tool (`https://declarations.elsevier.com/`) (PASS — author action pending).
- **Generative AI disclosure:** Placed immediately before References in both manuscripts using Elsevier's official wording (PASS).
- **Map jurisdictional disclaimer:** Included verbatim in captions of Figs. 4, 5, and 6 (PASS).
- **Subscription route:** Explicitly stated in Title Page and Cover Letter (USD 0 publication fee; PASS).

**Result: PASS.**
