# Experiment Summary

The candidate genotype matrix has been downloaded and verified by checksum, shape, and model geometry. The remaining data limitation is that sample identity/order cannot be independently proven because the public CSV files do not contain sample IDs.

The first five-fold pilot completed successfully with two epochs per fold. The mean best PCC was 0.4104 and the mean best MSE was 0.02635. This confirms that the training loop, GPU path, cross-validation, and metric export work; it is not sufficient to compare with the paper's reported results.

The first formal baseline attempt was manually stopped. It completed Fold 1 and Fold 2, and reached epoch 155 of Fold 3, but did not complete all five folds and did not produce an aggregate metrics file. The partial values are retained in the run log for traceability, not treated as final results.

The resumable formal baseline completed all five folds at 200 epochs per fold. The mean best PCC was 0.6139 and the mean best MSE was 0.01555. Fold best PCC values ranged from 0.5628 to 0.6447. The aggregate result is available at `D:\\science-data\\runs\\pcagp\\formal-002-5fold-e200\\metrics.csv`.

The first ablation removed coordinate attention and retained the three parallel convolution branches. It completed all five folds with mean best PCC 0.6103 and mean best MSE 0.01655. The result is available at `D:\\science-data\\runs\\pcagp\\formal-003-no-ca-e200\\metrics.csv`. In this single-seed run, the attention module provided only a small average PCC difference of 0.0036.

The single 3x3 convolution ablation retained coordinate attention and completed all five folds with mean best PCC 0.6010 and MSE 0.01466 at the selected epochs. Relative to full PCAGP, PCC decreased by 0.01293, while MSE decreased by 0.000886. Neither model dominates both metrics. These are single-seed results with held-out-fold epoch selection, not independent test estimates. The raw results and checkpoints remain under `D:/science-data/runs/pcagp/formal-004-single3-e200`.

The single 5x5 convolution ablation retained coordinate attention and completed all five folds with mean best PCC 0.6128 and MSE 0.01544 at the selected epochs. Full PCAGP has only a 0.00108 PCC advantage, while the single 5x5 variant has slightly lower MSE. Repeated seeds and independent test evaluation would be needed to establish a reliable benefit. Raw results and checkpoints remain under `D:/science-data/runs/pcagp/formal-005-single5-e200`.

The single 7x7 convolution ablation completed all five folds with mean best PCC 0.6126 and MSE 0.01527. Raw results and checkpoints remain under `D:/science-data/runs/pcagp/formal-006-single7-e200`.

## Completed TW ablation comparison

| Model | Mean best PCC | Mean MSE at best PCC |
|---|---:|---:|
| Full PCAGP | 0.6139 | 0.01555 |
| Parallel convolution without CA | 0.6103 | 0.01655 |
| Single 3x3 with CA | 0.6010 | 0.01466 |
| Single 5x5 with CA | 0.6128 | 0.01544 |
| Single 7x7 with CA | 0.6126 | 0.01527 |

Full PCAGP ranks first by PCC, but its advantage over single 5x5 and 7x7 is very small. Single 3x3 ranks first by MSE. This comparison concerns only wheat test weight, one seed, and local model variants. Held-out folds were used for epoch selection and sample alignment cannot be independently verified, so this is not evidence of statistically significant improvement or full reproduction of the paper.

## Paper-setting controlled reruns

| Model | Paper TW PCC | Local 200 epochs, LR 0.0001 | Local 150 epochs, LR 0.00009 | New MSE |
|---|---:|---:|---:|---:|
| Full PCAGP | 0.6271 | 0.613890 | 0.606849 | 0.016103 |
| Parallel without CA | 0.6008 | 0.610321 | 0.578750 | 0.015776 |

The PCC gap increased from 0.00357 to 0.02810, near the paper's 0.0263 gap. Absolute PCC remains lower than the paper for both variants, and MSE is slightly higher for the full model. Both runs completed 750 epochs each, totaling 2106.1 seconds. Changes in epoch budget and learning rate were made jointly, so neither can be identified as the sole cause. BN remains unchanged from public code, and the one-seed, held-out-fold selection and data provenance limitations remain. Outputs are in `D:/science-data/runs/pcagp/formal-007-paper-pcagp-e150` and `D:/science-data/runs/pcagp/formal-008-paper-no-ca-e150`.

## Epoch budget and learning-rate comparison

| Epochs | LR | Full PCC | No-CA PCC | PCC gap | Source |
|---:|---:|---:|---:|---:|---|
| 200 | 0.0001 | 0.613890 | 0.610321 | 0.003569 | formal-002/003 |
| 150 | 0.0001 | 0.612744 | 0.598397 | 0.014347 | first 150 epochs of formal-002/003 |
| 200 | 0.00009 | 0.613252 | 0.609479 | 0.003773 | formal-009/010 |
| 150 | 0.00009 | 0.606849 | 0.578750 | 0.028099 | formal-007/008 |

At 200 epochs, lowering LR changes PCC by less than 0.001 for either model. At LR 0.00009, the separate 200-epoch runs exceed the 150-epoch runs by 0.00640 (full) and 0.03073 (no-CA). This suggests epoch budget may be more consequential for the observed no-CA score, but separate training runs have stochastic variation even at the same seed. The 150-epoch values at LR 0.0001 are retrospective prefixes, not independent runs. The new runs took 2582.1 seconds total, with MSE 0.014613 (full) and 0.015159 (no-CA). Raw outputs remain in `D:/science-data/runs/pcagp/formal-009-pcagp-e200-lr9e5` and `D:/science-data/runs/pcagp/formal-010-no-ca-e200-lr9e5`.

Within the same new training trajectories, the first 150 epochs yield PCC 0.611097 (full) and 0.603642 (no-CA), improving by only 0.002154 and 0.005836, respectively, by epoch 200. These differ from the separate 150-epoch reruns, especially no-CA (0.578750), showing substantial run-to-run variation. Therefore the apparent 0.03073 gain cannot be attributed to training duration alone.

## Training seed repeat at paper hyperparameters

Both repeats use 150 epochs, LR 0.00009, batch 32, and the identical five-fold split seed 2023.

| Training seed | Full PCC | No-CA PCC | PCC gap | Full MSE | No-CA MSE |
|---:|---:|---:|---:|---:|---:|
| 2023 | 0.606849 | 0.578750 | 0.028099 | 0.016103 | 0.015776 |
| 42 | 0.604834 | 0.595890 | 0.008944 | 0.014277 | 0.014740 |
| Two-seed mean | 0.605842 | 0.587320 | 0.018521 | 0.015190 | 0.015258 |

The full model leads in mean PCC at both seeds, although the gap varies considerably. At seed 42, full PCAGP leads in only folds 2 and 4; the remaining three favor no-CA. Two seeds and held-out-fold epoch selection are insufficient to establish a robust superiority claim. Outputs: `D:/science-data/runs/pcagp/formal-011-paper-pcagp-seed42` and `D:/science-data/runs/pcagp/formal-012-paper-no-ca-seed42`.

## Traditional ridge baseline

Ridge regression using the same five outer folds (seed 2023) and inner three-fold regularization selection achieved PCC 0.618786, MSE 0.012731 using outer-training target range, and raw MSE 0.618311 in 25.15 seconds on CPU. All five folds selected alpha 0.1 on the marker-count-normalized linear kernel. Full PCAGP formal-002 achieved PCC 0.613890 in 1379.4 seconds on GPU. Ridge has slightly higher observed PCC, but prior PCAGP selected epochs on the outer fold and used global scaling; MSE and timing are not directly controlled comparisons. A strict matched evaluation is required before drawing conclusions about superiority. See `D:/science-data/runs/pcagp/ridge-001-nested` for predictions and tuning results.

## Independent outer-test comparison

| Fold | Ridge PCC | PCAGP PCC | Ridge MSE | PCAGP MSE |
|---:|---:|---:|---:|---:|
| 1 | 0.6427 | 0.6388 | 0.01292 | 0.01484 |
| 2 | 0.6337 | 0.6188 | 0.01236 | 0.01514 |
| 3 | 0.5626 | 0.5476 | 0.01437 | 0.01856 |
| 4 | 0.6114 | 0.5979 | 0.01300 | 0.01510 |
| 5 | 0.6435 | 0.6316 | 0.01100 | 0.01216 |
| Mean | 0.6188 | 0.6069 | 0.01273 | 0.01516 |

Ridge outperforms PCAGP on both metrics in all five matched outer folds. PCAGP selected epochs on a 20% internal validation subset and refit on all outer-training samples before testing; ridge used internal three-fold tuning. Both used outer-training target ranges for MSE. Raw MSE: ridge 0.618311 versus PCAGP 0.736751. Runtime: 25.15 seconds CPU versus 1855.22 seconds GPU, including selection. This supports a strong linear baseline for this specific TW dataset and split, not a general claim that deep learning is inferior. Verified 2000 unique predictions and identical fold assignments. PCAGP output: `D:/science-data/runs/pcagp/strict-pcagp-001`.

## Random forest baseline

Random forest used the same outer folds, 100 trees, minimum leaf size 2, and inner three-fold selection of max_features. All folds selected 0.02. Output: `D:/science-data/runs/pcagp/rf-001-nested`.

| Model | Outer PCC | Normalized MSE | Wall time (s) |
|---|---:|---:|---:|
| Ridge | 0.618786 | 0.012731 | 25.15 |
| Random forest | 0.598949 | 0.013485 | 94.66 |
| PCAGP | 0.606938 | 0.015160 | 1855.22 |

Ridge leads both metrics. RF has lower PCC than PCAGP but lower MSE. Runtime includes data loading and model selection on different computing devices (CPU for ridge/RF and GPU for PCAGP). The RF search is limited; these results do not establish universal model rankings.

## Four-model independent test comparison

XGBoost 2.1.4 with 100 trees and inner three-fold selection of depth 3 versus 5 selected depth 5 in all folds. Verified 2000 unique predictions and identical outer folds. Raw MSE 0.642490; other outputs in `D:/science-data/runs/pcagp/xgb-001-nested`.

| Model | Outer PCC | Normalized MSE | Wall time (s) |
|---|---:|---:|---:|
| Ridge | 0.618786 | 0.012731 | 25.15 |
| Random forest | 0.598949 | 0.013485 | 94.66 |
| XGBoost | 0.601841 | 0.013227 | 267.72 |
| PCAGP | 0.606938 | 0.015160 | 1855.22 |

Ridge leads both metrics; XGBoost slightly improves on RF, whereas PCAGP has higher PCC than both tree models but higher MSE. The comparison is on identical outer test folds, with selection confined to training data, but tuning budgets differ and CPU/GPU timings are descriptive. These findings apply to the local TW dataset and fixed split only, not all genomic prediction tasks.
