# Metrics

| Run | Date | Dataset | Trait | Folds | Epochs | PCC | MSE | Status | Notes |
|---|---|---|---|---:|---:|---:|---:|---|---|
| setup-001 | 2026-12-11 | wheat2000 | testw | - | - | - | - | data-verified | 2000 x 33709 genotype matrix; no training yet |
| smoke-001 | 2026-12-11 | wheat2000 | testw | - | 0 | - | - | passed | data/model forward test only; CUDA; no performance metric |
| pilot-001 | 2026-12-11 | wheat2000 | testw | 5 | 2 | 0.4104 | 0.02635 | completed | process-validation pilot; not a formal paper result |
| formal-001 | 2026-12-11 | wheat2000 | testw | 5 | 200 | - | - | stopped | Fold 1/2 completed, Fold 3 stopped at epoch 155; no final aggregate |
| formal-002 | 2026-12-11 | wheat2000 | testw | 5 | 200 | - | - | running | resumable run with progress.csv and checkpoints; currently Fold 1 epoch 43 |
