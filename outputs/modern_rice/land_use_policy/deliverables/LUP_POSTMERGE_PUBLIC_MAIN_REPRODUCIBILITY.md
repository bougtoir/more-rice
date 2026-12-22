# Post-Merge Public `main` Reproducibility Audit — *Land Use Policy*

## 1. Repository & Merge Verification
- **Public repository:** `https://github.com/bougtoir/more-rice`
- **Merged PR:** `https://github.com/bougtoir/more-rice/pull/5` (`state: closed (merged)`)
- **Merged public `main` commit SHA:** `1ba39bd8bdf66543bc1773f3133798f2eb7c83b5`
- **Verification environment:** Fresh anonymous shallow clone (`git clone --depth 1 --branch main https://github.com/bougtoir/more-rice.git /tmp/more_rice_raw_postmerge`), completely isolated from the local development checkout.

## 2. Raw Data Ledger Verification (SHA-256)
- **Ledger file:** `modern_rice/data/RAW_ACQUISITION_LEDGER_2026-11-08.csv`
- **Durable local raw store:** `modern_rice/data/raw/` (symlinked into the fresh anonymous clone; restricted raw GMIA and IGN RPG parcel geometries are never committed to the public repository).
- **Result:** **78 / 78 files verified** (`matched=78`, `missing=0`, `mismatch=0`).

## 3. Re-execution on Public `main` (`1ba39bd8`) — Raw vs. Intermediate Distinction

| Verification Component | Execution Basis | Result on Merged Public `main` (`1ba39bd8`) |
|---|---|---|
| `ema_threshold_sweep.py` (core Europe/Germany thermal & AEI cascade, MapSPAM omission, LOCO, alignment shifts, Jaccard pairs, transition matrix) | **Full regeneration from raw data** (`modern_rice/data/raw/`, without copying any precomputed `ema_layers_5m.npz`) | **PASS** — `git diff --stat -- outputs/modern_rice/ema/ outputs/modern_rice/applied_geography/` = **0 bytes changed** |
| `ema_known_answer_tests.py` | Executed on regenerated outputs on public `main` | **24 / 24 PASS** |
| `rpg_known_answer_tests.py` | Executed on committed cell-level RPG tables (`outputs/modern_rice/ema/rpg/rpg2010..2024_cells.csv` & summary CSV/JSONs; raw IGN RPG 2010–2024 multi-GB parcel shapefiles/GPKGs are restricted/non-redistributed intermediates, explicitly distinguished from full raw parcel re-extraction) | **26 / 26 PASS** |
| `build_lup_manuscript.py` | Executed on public `main` | **PASS** — `Abstract words: 239/250`, `Highlights max chars: 84/85` |
| `LUP_MANUSCRIPT_VALUES.json` | Byte-for-byte `cmp -s` against committed `main` (`1ba39bd8`) | **PASS (byte-identical)** |
| Non-DOCX/PDF manifest verification on public `main` | SHA-256 & byte-size check of committed CSV/JSON/MD/ZIP files on `1ba39bd8` | **PASS** (`70/70` internal, `15/15` external non-timestamped files) |

## 4. Explicit Separation of Verification Levels
- **Full raw-data regeneration verified:** All WorldClim 2.1, MapSPAM 2010 v2.0, GMIA v5, Natural Earth, and core EM&A / Applied Geography derived layers (`ema_layers_5m.npz` and all EMA CSV/JSON outputs) were regenerated directly from the 78 SHA-256-verified raw files with zero diff against public `main`.
- **Intermediate-based verification explicitly distinguished:** French IGN RPG 2010–2024 parcel-to-cell aggregation (`rpg2010_cells.csv`–`rpg2024_cells.csv`) was verified at the committed cell-level intermediate stage via `rpg_known_answer_tests.py` (26/26 PASS) and unrounded cell-level omission recomputation (`rpg2024_cells.csv`: `3.070557 / 13664.111011 ha = 0.022472% <= 0.023%`), without re-running raw IGN parcel rasterization.

## 5. Verdict
- **PUBLIC MAIN VERIFIED** (`1ba39bd8bdf66543bc1773f3133798f2eb7c83b5`).
