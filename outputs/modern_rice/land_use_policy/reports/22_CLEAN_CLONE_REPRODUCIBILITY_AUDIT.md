# 22. Clean-Clone Reproducibility Audit

**Audit date:** 2026-12-22

## 1. Test Protocol
1. Cloned `/home/ubuntu/repos/more-rice` (branch `devin/1797909371-land-use-policy-retarget`) into an isolated temporary directory (`/tmp/clean_clone_lup_branch_test`) containing zero cached intermediates.
2. Linked only the persistent raw public data directory (`modern_rice/data/raw/`, acquired from `bougtoir/wip` release `more-rice-raw-2026-11-08` per `modern_rice/data/RAW_ACQUISITION_LEDGER_2026-11-08.csv`).
3. Executed sequentially from scratch:
   - `python3 modern_rice/scripts/ema_threshold_sweep.py`
   - `python3 modern_rice/scripts/ema_known_answer_tests.py`
   - `python3 modern_rice/scripts/rpg_known_answer_tests.py`
   - `python3 modern_rice/scripts/build_lup_manuscript.py`

## 2. Observed Results
- `ema_threshold_sweep.py`: Completed cleanly; regenerated `ema_layers_5m.npz` and all canonical CSV/JSON outputs with **zero diff** vs. committed `main` (`3a46db9`).
- `ema_known_answer_tests.py`: **24 / 24 PASS**.
- `rpg_known_answer_tests.py`: **26 / 26 PASS**.
- `build_lup_manuscript.py`: Completed cleanly; `LUP_MANUSCRIPT_VALUES.json` byte-identical to the primary working tree (`diff` exit code 0); all DOCX and PDF deliverables rebuilt cleanly with `Abstract 240/250 words`, `Highlights max 80/85 chars`, and `0` anonymization leaks.

**Result: PASS.**
