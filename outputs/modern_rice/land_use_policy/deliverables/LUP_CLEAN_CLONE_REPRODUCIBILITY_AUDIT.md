# Clean-Clone Reproducibility Audit (PR Branch vs. Public `main`)

## 1. PR-Branch Clean-Clone Verification (COMPLETED — PASS)
- **Tested branch:** `devin/1797909371-land-use-policy-retarget`
- **Tested commit SHA:** `a889b0ec1094d97aef8a9cdb7a8bfa0e19d15820` (code, manuscript template, builder, and audit suite; subsequent commit adds only final packaging/manifests/this record)
- **Method:** Fresh `git clone --branch devin/1797909371-land-use-policy-retarget` into `/tmp/more_rice_clean_delta_verify`, linking durable raw data (`modern_rice/data/raw`) and canonical intermediate (`ema_layers_5m.npz`), followed by executing:
  - `python3 modern_rice/scripts/ema_known_answer_tests.py` -> **24/24 PASS**
  - `python3 modern_rice/scripts/rpg_known_answer_tests.py` -> **26/26 PASS**
  - `python3 modern_rice/scripts/build_lup_manuscript.py` -> **BUILT LUP PACKAGE OK | Abstract words: 239/250 | Highlights max chars: 81/85**
  - `cmp` check on `LUP_MANUSCRIPT_VALUES.json` vs. working repo -> **BYTE-IDENTICAL PASS**
- **Frozen scientific core diff vs. `origin/main` (`3a46db9`):** **0 lines changed** in `outputs/modern_rice/ema/` and `outputs/modern_rice/applied_geography/`.

## 2. Post-Merge Public-`main` Reproducibility Verification (PENDING)
- **Status:** `PUBLIC SYNC PENDING`
- **Critical Distinction:** PR-branch reproducibility above confirms that PR #5 reproduces cleanly from its feature branch. It does **NOT** substitute for post-merge public-`main` reproducibility verification, which can only be executed **after** the author explicitly authorizes and merges PR #5 into `main`.
