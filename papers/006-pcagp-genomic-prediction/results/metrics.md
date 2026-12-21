# Metrics

| Run | Date | Dataset | Trait | Folds | Epochs | PCC | MSE | Status | Notes |
|---|---|---|---|---:|---:|---:|---:|---|---|
| setup-001 | 2026-12-11 | wheat2000 | testw | - | - | - | - | data-verified | 2000 x 33709 genotype matrix; no training yet |
| smoke-001 | 2026-12-11 | wheat2000 | testw | - | 0 | - | - | passed | data/model forward test only; CUDA; no performance metric |
| pilot-001 | 2026-12-11 | wheat2000 | testw | 5 | 2 | 0.4104 | 0.02635 | completed | process-validation pilot; not a formal paper result |
| formal-001 | 2026-12-11 | wheat2000 | testw | 5 | 200 | - | - | stopped | Fold 1/2 completed, Fold 3 stopped at epoch 155; no final aggregate |
| formal-002 | 2026-12-11 | wheat2000 | testw | 5 | 200 | 0.6139 | 0.01555 | completed | resumable five-fold baseline; mean of fold best metrics |
| formal-003 | 2026-12-11 | wheat2000 | testw | 5 | 200 | 0.6103 | 0.01655 | completed | ablation: parallel convolution without coordinate attention |
| formal-004 | 2026-12-19 | wheat2000 | testw | 5 | 200 | 0.6010 | 0.01466 | completed | single 3x3 convolution with coordinate attention; MSE at best PCC |
| formal-005 | 2026-12-19 | wheat2000 | testw | 5 | 200 | 0.6128 | 0.01544 | completed | single 5x5 convolution with coordinate attention; MSE at best PCC |
| formal-006 | 2026-12-19 | wheat2000 | testw | 5 | 200 | 0.6126 | 0.01527 | completed | single 7x7 convolution with coordinate attention; MSE at best PCC |
| formal-007 | 2026-12-19 | wheat2000 | testw | 5 | 150 | 0.6068 | 0.01610 | completed | full PCAGP; LR 0.00009; same local evaluation |
| formal-008 | 2026-12-19 | wheat2000 | testw | 5 | 150 | 0.5788 | 0.01578 | completed | no CA; LR 0.00009; same local evaluation |
| formal-009 | 2026-12-19 | wheat2000 | testw | 5 | 200 | 0.6133 | 0.01461 | completed | full PCAGP; LR 0.00009; controlled comparison |
| formal-010 | 2026-12-19 | wheat2000 | testw | 5 | 200 | 0.6095 | 0.01516 | completed | no CA; LR 0.00009; controlled comparison |
| formal-011 | 2026-12-19 | wheat2000 | testw | 5 | 150 | 0.6048 | 0.01428 | completed | full PCAGP; LR 0.00009; training seed 42, split seed 2023 |
| formal-012 | 2026-12-19 | wheat2000 | testw | 5 | 150 | 0.5959 | 0.01474 | completed | no CA; LR 0.00009; training seed 42, split seed 2023 |
| ridge-001 | 2026-12-19 | wheat2000 | testw | 5 | - | 0.6188 | 0.01273 | completed | linear ridge, inner 3-fold tuning; outer-training target range for MSE |
| strict-smoke-001 | 2026-12-19 | wheat2000 | testw | 5 | 1 | - | - | passed | independent evaluation pipeline check only |
| strict-pcagp-001 | 2026-12-19 | wheat2000 | testw | 5 | 150 | 0.6069 | 0.01516 | completed | inner holdout selection (max 150); refit selected epochs; independent outer test |
| rf-pilot-001 | 2026-12-21 | wheat2000 | testw | - | - | - | - | passed | 20 trees, inner-fold timing only; no outer evaluation |
| rf-001 | 2026-12-21 | wheat2000 | testw | 5 | - | 0.5989 | 0.01349 | completed | 100 trees, inner 3-fold tuning, independent outer test |
| xgb-pilot-001 | 2026-12-21 | wheat2000 | testw | - | - | - | - | passed | 20 trees, inner-fold timing only |
| xgb-001 | 2026-12-21 | wheat2000 | testw | 5 | - | 0.6018 | 0.01323 | completed | 100 trees, inner 3-fold depth tuning, independent outer test |
