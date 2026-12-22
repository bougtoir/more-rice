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

## 3. Re-execution on Public `main` (`1ba39bd8`) — Explicit Distinction Between Raw-Data Re-execution and Frozen Reference / Intermediate Inputs

This post-merge run does **not** claim full raw-to-results regeneration of every upstream script in the entire study. Each component's exact execution basis is distinguished below:

| Verification Component | Execution Basis | Result on Merged Public `main` (`1ba39bd8`) |
|---|---|---|
| `ema_threshold_sweep.py` (Europe/Germany 5′/2.5′/10′ thermal & AEI layers, MapSPAM omission curve, LOCO, alignment shifts, Jaccard stability pairs, transition matrix) | **Re-executed from verified raw rasters/vectors** (`modern_rice/data/raw/`, regenerating `ema_layers_5m.npz` and all EMA CSV/JSON outputs) **while reading frozen reference inputs** `outputs/modern_rice/applied_geography/GRID_THERMAL_CALIBRATION.json` and `GERMANY_THERMAL_CONTRAST_DECOMPOSITION.csv` (those two upstream Applied Geography files were **not** regenerated in this run) | **PASS** — `git diff --stat -- outputs/modern_rice/ema/ outputs/modern_rice/applied_geography/` = **0 bytes changed** |
| Upstream Applied Geography reference files (`GRID_THERMAL_CALIBRATION.json`, `GERMANY_THERMAL_CONTRAST_DECOMPOSITION.csv`, `EUROPE_GATE_CASCADE_BY_COUNTRY.csv`) | **Used as frozen committed reference inputs** (not re-executed from raw data during this post-merge check) | **Verified unchanged (0 diff vs. `main`)** |
| `ema_known_answer_tests.py` | Executed on regenerated EMA outputs + frozen reference inputs on public `main` | **24 / 24 PASS** |
| `rpg_known_answer_tests.py` & unrounded RPG omission check | **Verified from committed cell-level intermediate tables** (`outputs/modern_rice/ema/rpg/rpg2010..2024_cells.csv` & summary CSV/JSONs); **not** re-aggregated from raw multi-GB French IGN administrative parcel polygons (`RPG 2010–2024` restricted/non-redistributed raw geometries) | **26 / 26 PASS**; unrounded `rpg2024_cells.csv` max = `0.0224716936%` (`≤ 0.023%`) |
| `build_lup_manuscript.py` | Executed on public `main` | **PASS** — `Abstract words: 239/250`, `Highlights max chars: 84/85` |
| `LUP_MANUSCRIPT_VALUES.json` | Byte-for-byte `cmp -s` against committed `main` (`1ba39bd8`) | **PASS (byte-identical)** |

## 4. Verdict
- **PUBLIC MAIN VERIFIED** (`1ba39bd8bdf66543bc1773f3133798f2eb7c83b5`) under the exact scope documented above (78/78 raw-ledger SHA-256 verification, raw-raster re-execution of `ema_threshold_sweep.py` with frozen upstream calibration/decomposition reference inputs, cell-intermediate RPG verification, 24/24 core KAT, 26/26 RPG KAT, and byte-identical `LUP_MANUSCRIPT_VALUES.json`).
