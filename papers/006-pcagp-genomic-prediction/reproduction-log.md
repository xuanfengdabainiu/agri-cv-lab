# Reproduction Log

## 2026-12-11 - Project initialization

- Selected PCAGP as the first paper in the genomic-prediction series because the method and training protocol are comparatively simple and the authors provide code.
- Cloned the official repository into the local `source/` directory.
- Confirmed that the repository contains `2000_2_phe.csv` and Python source files.
- Confirmed that the genotype file referenced by `data_loader.py` (`2000gene.csv`) is absent from the repository.
- Downloaded the candidate `2000gene.csv` from a third-party Hugging Face dataset mirror to `D:\science-data\datasets\pcagp\2000gene.csv`.
- Verified SHA256: `4e6d48714796ebd5328c65c22dc44fc5c6ef6c9eec11555c9280dcfe1c35a9a1`.
- Verified shape: 2,000 samples x 33,709 SNP features; phenotype file has 2,000 rows.
- The feature count gives a 184 x 184 padded matrix and a 46 x 46 feature map after the official 4x pooling, matching the upstream model constants.
- Sample identity/order cannot be proven independently because the two CSV files have no sample IDs.
- Updated the local loader to use `PCAGP_DATA_DIR` and `PCAGP_TRAIT` instead of the author's absolute Windows path.
- Created the dedicated environment at `D:\\conda_envs\\pcagp-repro` by cloning the existing PyTorch environment and adding scikit-learn.
- Smoke test passed: genotype `(2000, 33709)`, phenotype `(2000, 1)`, matrix `(2, 1, 184, 184)`, model output `(2, 1)`, CUDA available.
- Ran `pilot-001`: five-fold cross-validation, batch size 32, two epochs per fold, CUDA enabled.
- Pilot completed successfully. Mean best PCC was `0.4104` and mean best MSE was `0.02635`.
- Pilot metrics are process-validation results only and are not claimed as the paper's formal reproduction result.
- No formal full training was started. The pilot is a preparation and process-validation step, not a completed reproduction.
- Started `formal-001`: five-fold cross-validation, batch size 32, 200 epochs per fold, seed 2023, CUDA enabled. Output directory: `D:\\science-data\\runs\\pcagp\\formal-5fold-e200`.
- At log time, the training process was running and GPU memory usage was about 3.1 GB of 8.2 GB.
- The run was manually terminated by the user. Fold 1 and Fold 2 completed 200 epochs; Fold 3 reached epoch 155; Folds 4 and 5 did not start.
- Partial best PCC values from the log were 0.6435 (Fold 1), 0.6200 (Fold 2), and 0.5594 (Fold 3). These are incomplete-run diagnostics and must not be reported as the formal five-fold result.
- No final `metrics.csv` was produced for this run.
- Created a resumable training script with per-epoch `progress.csv`, real-time `train.log`, and per-fold `last.pt` checkpoints.
- Started `formal-002` in `D:\\science-data\\runs\\pcagp\\formal-002-5fold-e200`. The monitorable run reached Fold 1, epoch 43 during startup verification.
- `formal-002` completed all five folds and generated `metrics.csv`. Mean best PCC was `0.6139` and mean best MSE was `0.01555`.
- Fold best PCC values were 0.6447, 0.6213, 0.5628, 0.6108, and 0.6297.
- The result is a successful local reproduction run under the adapted data path and fixed seed, but sample identity/order remains a documented limitation.
- Next action: compare the baseline against the paper's reported table and run the planned ablation experiments.
- Started ablation `formal-003`: removed the coordinate-attention block while keeping the parallel 3x3/5x5/7x7 convolutions, data split, seed, batch size, and 200 epochs unchanged. The run uses the resumable monitor and is currently at Fold 1, epoch 41.
- `formal-003` completed all five folds. Mean best PCC was `0.6103` and mean best MSE was `0.01655`.
- Fold best PCC values were 0.6446, 0.6032, 0.5566, 0.6096, and 0.6375.
- Compared with the full PCAGP baseline, removing coordinate attention changed mean PCC from 0.6139 to 0.6103 in this run. This is a small difference and should be interpreted together with repeated seeds and the paper's exact protocol.
- Started ablation `formal-004`: retained coordinate attention but replaced the three parallel branches with a single `3x3` convolution branch. Output directory: `D:\\science-data\\runs\\pcagp\\formal-004-single3-e200`.

## 2026-12-19 - Single 3x3 ablation completed

- `formal-004` completed all five folds of 200 epochs in 1250.7 seconds, with batch size 32 and seed 2023, using `pcagp-repro` and `PCAGP_VARIANT=single_3` in `scripts/formal_train_resume.py`.
- Verified 1,000 progress rows, final `metrics.csv`, and the `TRAINING_COMPLETE` log marker. The stderr log is empty.
- Fold best PCC: 0.6270, 0.6215, 0.5494, 0.5879, 0.6190. Mean PCC: 0.60096; mean MSE at best PCC: 0.01466.
- Full PCAGP had higher PCC (0.61389), but the single-kernel model had lower MSE (0.01466 versus 0.01555). The held-out folds also serve for epoch selection, so these are not independent test estimates.
- Next: evaluate single 5x5 and 7x7 variants under the same settings.

## 2026-12-19 - Single 5x5 ablation started

- Started `formal-005` using `scripts/formal_train_resume.py` in `D:/conda_envs/pcagp-repro`, with `PCAGP_VARIANT=single_5`, trait `testw`, seed 2023, batch size 32, and 200 epochs per fold across five folds.
- Retained coordinate attention and the same 48 output channels as the single 3x3 variant. Only the convolution kernel size changes.
- Output directory: `D:/science-data/runs/pcagp/formal-005-single5-e200`. PID 182956. Per-epoch progress, logs, and checkpoints are saved locally.
- Next: confirm completion and compare metrics before running the single 7x7 variant.
- `formal-005` completed all five folds in 1374.2 seconds. Verified 1,000 epoch records, final `metrics.csv`, `TRAINING_COMPLETE`, and empty stderr.
- Fold best PCC: 0.6340, 0.6227, 0.5564, 0.6113, 0.6396. Mean PCC: 0.61281; mean MSE at best PCC: 0.01544.
- Full PCAGP exceeds the single 5x5 variant by approximately 0.00108 in PCC. The single 5x5 variant has slightly lower MSE. This single-seed comparison does not establish statistical significance.
- Next: run the single 7x7 ablation with identical settings.

## 2026-12-19 - Single 7x7 ablation started

- Started `formal-006` via `scripts/formal_train_resume.py` in `D:/conda_envs/pcagp-repro` with `PCAGP_VARIANT=single_7`, trait `testw`, seed 2023, batch size 32, and five folds of 200 epochs.
- Retained coordinate attention and 48 output channels; only the convolution kernel size differs from the other single-kernel variants.
- Output: `D:/science-data/runs/pcagp/formal-006-single7-e200`. PID 165104. Progress, logs, and checkpoints remain on the D drive.
- Next: verify completion and summarize all local ablations for TW.
- `formal-006` completed all five folds in 1452.8 seconds. Verified 1,000 epoch records, final `metrics.csv`, `TRAINING_COMPLETE` and empty stderr.
- Fold best PCC: 0.6406, 0.6253, 0.5610, 0.5929, 0.6430. Mean PCC: 0.61256; mean MSE at best PCC: 0.01527.
- All four planned local ablations for TW are now complete. Full PCAGP has the highest mean PCC, but single 5x5 and 7x7 are within 0.0014; single 3x3 has the lowest MSE. No statistical significance is established.
- Next: review the paper protocol and data correspondence, then use independent validation for epoch selection and repeated seeds before stronger conclusions.

## 2026-12-19 - Paper protocol audit

- Compared paper methods and Table 9 against upstream commit `e4997a9` and local training/model code. Found epoch/LR and CA batch-normalization discrepancies, unspecified exact ablation designs, and a parameter-count discrepancy.
- Verified genotype and phenotype checksums; downloaded the six-trait candidate table to the D drive and compared the `testw` column row by row using PowerShell `Import-Csv`: all 2000 values match. Genotype row identity remains unverified.
- Recomputed each run's best PCC and corresponding MSE using only epochs 1-150 from existing `progress.csv` records. No new training; results and limitations are in `results/paper-protocol-audit.md`.
- Next: controlled paper-setting reruns at 150 epochs and LR 0.00009; then isolate BN and improve evaluation design.

## 2026-12-19 - Paper-setting controlled reruns

- Added configurable `PCAGP_LR` to `scripts/formal_train_resume.py`, retaining its previous default of 0.0001.
- Started `formal-007` (full PCAGP) with 150 epochs per fold, LR 0.00009, batch 32, seed 2023, five folds, trait `testw`, environment `D:/conda_envs/pcagp-repro`. PID 169244; output `D:/science-data/runs/pcagp/formal-007-paper-pcagp-e150`.
- The model, data, and evaluation protocol remain unchanged; this tests the joint change in epoch budget and learning rate, not BN or strict independent evaluation.
- Planned next run: no-CA with identical settings, after the full model finishes.
- `formal-007` completed 750 epochs across all five folds in 1079.8 seconds. Verified final metrics and empty stderr. Mean best PCC 0.606849, corresponding mean MSE 0.0161033.
- Started `formal-008` (no-CA) with the same settings, except `PCAGP_VARIANT=no_ca`. PID 198084, output `D:/science-data/runs/pcagp/formal-008-paper-no-ca-e150`.
- `formal-008` completed 750 epochs across five folds in 1026.3 seconds. Verified final metrics, 150 rows per fold, `TRAINING_COMPLETE`, and empty stderr. Mean best PCC 0.578750, corresponding mean MSE 0.0157764.
- Full-minus-no-CA PCC gap: 0.02810 (paper TW: 0.0263; previous local 200-epoch runs: 0.00357). MSE is slightly higher for the full model in the new runs. The joint epoch/LR change is not an isolated causal explanation; seed sensitivity and evaluation limitations remain.
- Next: repeat across seeds with independent epoch-selection validation, or isolate the effect of BN separately.

## 2026-12-19 - Learning-rate and epoch-budget comparison

- Started `formal-009` (full PCAGP), 200 epochs per fold, LR 0.00009, batch 32, seed 2023, five folds, trait `testw`, using `scripts/formal_train_resume.py` and `D:/conda_envs/pcagp-repro`.
- PID 176620; output `D:/science-data/runs/pcagp/formal-009-pcagp-e200-lr9e5`. The only intended change relative to formal-002 is learning rate; relative to formal-007 it is epoch budget.
- After completion, run no-CA under the same configuration. Compare both epoch budgets and both learning rates, using existing epoch logs for the 150-epoch prefix.
- `formal-009` completed all 1000 epochs in 1435.0 seconds, mean best PCC 0.613252 and MSE 0.0146133. Verified final metrics, 200 rows per fold and empty stderr.
- Started `formal-010` (no-CA), all other settings unchanged; PID 197920 and output `D:/science-data/runs/pcagp/formal-010-no-ca-e200-lr9e5`.
- `formal-010` completed all 1000 epochs in 1147.1 seconds, mean best PCC 0.609479 and MSE 0.0151593. Verified final metrics, 200 rows per fold, `TRAINING_COMPLETE`, and empty stderr. A transient MSE of 0.49417 at fold 2 epoch 50 recovered to 0.01395 at epoch 100.
- Compared four epoch/LR combinations in `results/experiment-summary.md`. At 200 epochs, both learning rates yield similar mean PCC; extending lower-LR runs from 150 to 200 is associated with a larger gain for no-CA. Separate runs can vary even at the same seed because deterministic GPU execution was not enforced. No causal or significance claim is made.
- Next: compare matched prefixes and repeat with multiple seeds and an independent validation protocol.
- Also computed the 150-epoch prefixes of formal-009/010 from progress logs: full PCC 0.611097 and no-CA 0.603642; within-run gains to epoch 200 are 0.002154 and 0.005836. This indicates run-to-run variability contributes to the difference from formal-007/008.

## 2026-12-19 - Repeat with training seed 42

- Added `PCAGP_SPLIT_SEED`, defaulting to the training seed to preserve previous behavior. For this repeat, keep the fold split at 2023 and change the training seed to 42.
- Started `formal-011` (full PCAGP), 150 epochs, LR 0.00009, batch 32, five folds, TW, training seed 42, split seed 2023, using `scripts/formal_train_resume.py` in `D:/conda_envs/pcagp-repro`.
- PID 187280; output `D:/science-data/runs/pcagp/formal-011-paper-pcagp-seed42`. Next: run no-CA with the same settings after completion. This repeat retains the existing held-out-fold epoch-selection protocol for comparison.
- `formal-011` completed all 750 epochs in 1179.5 seconds, mean best PCC 0.604834 and MSE 0.0142773. Verified final metrics, 150 rows per fold, completion marker and empty stderr.
- Started `formal-012` (no-CA) with identical settings except model variant, PID 198484; output `D:/science-data/runs/pcagp/formal-012-paper-no-ca-seed42`.
- `formal-012` completed all 750 epochs in 892.1 seconds, mean best PCC 0.595890 and MSE 0.0147396. Verified final metrics, 150 rows per fold, completion marker and empty stderr.
- Compared seed 42 with seed 2023 at fixed split seed 2023 and paper hyperparameters. PCC advantage of full PCAGP: 0.008944 at seed 42 versus 0.028099 at seed 2023. Full model is higher on the mean in both repeats, but gain varies substantially; two seeds are insufficient for significance claims.
- Next: repeat further under a proper nested validation protocol, or establish a traditional regression baseline.

## 2026-12-19 - Stage summary

- Reviewed the 11 completed formal runs, excluding the interrupted run and pilot. Consolidated model ablations, training settings, seed comparisons, limitations, and next steps into `results/stage-summary.md` in Chinese; linked it in the project README. No new training was performed.

## 2026-12-19 - Ridge baseline

- Ran `scripts/ridge_baseline.py --data-dir D:/science-data/datasets/pcagp --run-dir D:/science-data/runs/pcagp/ridge-001-nested` using `pcagp-repro` on CPU with four BLAS threads. Verified linear-kernel solution against scikit-learn Ridge on synthetic data before running.
- Same TW data and outer five-fold split seed 2023 as PCAGP; three inner folds select regularization by raw MSE over six candidate alphas. No outer labels used for fitting or selection. Centering uses training samples only. Linear kernel scaled by marker count, so alpha 0.1 corresponds to primal alpha 3370.9.
- All folds selected alpha 0.1; mean PCC 0.618786, mean MSE 0.012731 (scaled by each outer-training target range squared), raw MSE 0.618311. Elapsed 25.15 seconds. Verified all 2000 row indices have exactly one held-out prediction; 30 tuning rows.
- Raw outputs and predictions are in the run directory. This is a stricter evaluation than the prior PCAGP held-out-fold selection; normalized MSE scale also differs. PCC is descriptively comparable on identical folds but does not establish a fair superiority test.
- Next: evaluate PCAGP with independent inner validation and train-only scaling on identical outer folds; compare with ridge.

## 2026-12-19 - Independent PCAGP evaluation

- Added `scripts/pcagp_independent_test.py`. Same five outer folds as ridge, seed 2023; within each outer training fold, 1280 samples train and 320 validate. Select the epoch by inner validation PCC, refit on all 1600 outer-training samples, evaluate 400 outer-test samples once. Scaling fitted only on the relevant training samples, MSE uses outer-training target range as in ridge. Unlike ridge's inner three-fold tuning, PCAGP uses one inner holdout to limit compute.
- Smoke run `strict-smoke-001` completed all five folds with one epoch for selection and refit; CPU/GPU pipeline and final prediction export worked. Not a formal result.
- Started `strict-pcagp-001` using `pcagp-repro`, `--epochs 150`, LR 0.00009, batch 32, seed 2023. PID 196060; run output `D:/science-data/runs/pcagp/strict-pcagp-001` and adjacent log files. Per-epoch progress and completed-fold model checkpoints saved; no mid-fold resume in this script.
- Next: verify completed outer predictions and compare with ridge under the independent evaluation protocol.
- `strict-pcagp-001` completed all five folds, selected epochs 50, 89, 82, 73, 140; elapsed 1855.22 seconds. Mean test PCC 0.606938, normalized MSE 0.0151605, raw MSE 0.736751. Empty stderr; verified 2000 unique predictions and zero outer-fold assignment mismatches against ridge.
- Ridge PCC 0.618786 and MSE 0.0127306 are better on all five matched folds (both metrics). Both approaches used training-only selection and scaling; inner selection procedures differ (three-fold ridge versus single-holdout PCAGP). This is one trait and one outer split, not universal superiority.
- Next: test another traditional nonlinear baseline or repeat independent evaluation on other traits after data correspondence checks.

## 2026-12-21 - Random forest baseline

- Added `scripts/random_forest_baseline.py`. Run with `--data-dir D:/science-data/datasets/pcagp --run-dir D:/science-data/runs/pcagp/rf-pilot-001 --trees 20 --pilot`; inner-fold fit timings 0.7 and 0.8 seconds, no outer evaluation.
- Formal run: same script, `--run-dir D:/science-data/runs/pcagp/rf-001-nested --trees 100 --jobs 8`, using `pcagp-repro` on CPU. Five outer folds seed 2023, three inner folds select max_features (sqrt or 0.02) by raw MSE; min_samples_leaf=2, forest seed 2023. All folds selected 0.02. No outer-test tuning.
- Completed in 94.66 seconds, PCC 0.598949, normalized MSE 0.0134854 (outer-training range), raw MSE 0.654897. Verified 2000 unique held-out predictions and no fold mismatches with ridge. All outputs stored on D drive.
- Ridge remains best on both mean metrics; RF has lower PCC but lower MSE than strict PCAGP. Results concern this configuration, trait and split only. Next: evaluate XGBoost under independent outer testing.

## 2026-12-21 - XGBoost baseline

- Installed `xgboost==2.1.4` in `pcagp-repro` (paper version), added to environment configuration. Script `scripts/xgboost_baseline.py`.
- Pilot `--data-dir D:/science-data/datasets/pcagp --run-dir D:/science-data/runs/pcagp/xgb-pilot-001 --trees 20 --pilot`: depth 3/5 inner fits took 2.6/2.5 seconds; no outer-test evaluation.
- Formal run with `--run-dir D:/science-data/runs/pcagp/xgb-001-nested --trees 100 --jobs 8` and same data directory. Outer and inner fold seeds 2023, inner three-fold raw MSE selects depth 3 or 5; all selected 5. Learning rate 0.05, subsample 0.8, colsample_bytree 0.05, max_bin 16, histogram CPU algorithm, seed 2023.
- Completed in 267.72 seconds, PCC 0.601841, normalized MSE 0.0132266, raw MSE 0.642490. Verified 2000 unique predictions with identical fold assignment to ridge. Raw outputs remain on D drive.
- Ridge leads all four local models on both metrics for TW. XGBoost is slightly ahead of RF on both metrics; PCAGP ranks second by PCC but last by MSE. Limited tuning, fixed split and uncertain genotype row identity prevent wider conclusions. Next: expand to verified additional traits or repeat outer splits.
