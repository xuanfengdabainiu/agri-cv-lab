# Paper Protocol Audit

Scope: wheat2000 test weight (TW), completed runs formal-002 through formal-006. No new training was run.

Sources: [paper](https://doi.org/10.1371/journal.pone.0358451), [Table 9](https://doi.org/10.1371/journal.pone.0358451.t009), [upstream code](https://github.com/Crop-breeding/PCAGP/tree/e4997a9c8a0ec0b06cc043f95cf1c4242e4b844f), and local scripts and run logs.

| Item | Paper | Public code | Local runs |
|---|---|---|---|
| Epochs | 150 | 200 | 200 |
| Learning rate | 0.00009 | 0.0001 | 0.0001 |
| Optimizer | Adam | Adam | Adam |
| Batch size | Not specified in setup | 32 | 32 |
| Loss | Huber plus L2 | Huber; Adam weight decay 0.0001 | Same as code |
| Cross-validation | Five folds | Shuffled KFold, seed 2023 | Same code, 1600/400 per fold |
| Random initialization | Unspecified | No explicit global seed | NumPy and PyTorch seed 2023 |
| Phenotype scaling | 0 to 1 | Fit MinMaxScaler before splitting | Same as code |
| Epoch selection | Not specified in setup | Highest PCC on held-out fold | Same policy |
| Metrics | PCC, MSE | Pearson correlation and MSE | Same functions |
| Python/PyTorch | 3.8.17 / 2.4.0 | Not pinned | Current environment: 3.10.20 / 2.11.0+cu128 |
| GPU | RTX 4090 | CUDA if available | RTX 5060 Laptop |

## Data and model checks

- Genotype checksum still matches the recorded third-party file; dimensions are 2000 x 33709. The D-drive phenotype checksum matches the upstream copy.
- Downloaded [six-trait phenotype table](https://huggingface.co/datasets/Mahahasuper/Deep_GS_datas/blob/main/wheat2000_phon.csv) from the same repository as the genotype matrix using its mirror. All 2000 TW values match the upstream phenotype row by row exactly. The table also contains the other five traits. Neither genotype nor phenotype file contains sample IDs; genotype row correspondence remains unproven.
- Local `source/model.py` has the same Git blob hash as upstream (`b3a0e6d9df532fef194ed34ead4b9ef6120c0f16`). Its wheat input instance contains 3,252,055 parameters, whereas paper Table 10 reports 1.38M without establishing the input configuration for that count.
- The paper describes batch normalization inside CA, but upstream defines `self.bn` without calling it in `forward`. Our copied model follows the code. The effect of this discrepancy has not been isolated.
- Local single-kernel models use 48 channels and retain CA. The paper does not specify the exact single-branch channel counts, and upstream does not supply those ablation implementations, so equivalence is unconfirmed.

## Existing log comparison limited to 150 epochs

For each of five folds, select the highest PCC among epochs 1 through 150 and retain its corresponding MSE, then average. This is a retrospective calculation at the original learning rate, not a new paper-setting training run.

| Model | Paper TW PCC | Local 200-epoch PCC | Local 150-epoch PCC | Local 150-epoch MSE |
|---|---:|---:|---:|---:|
| Full PCAGP | 0.6271 | 0.613890 | 0.612744 | 0.014614 |
| Parallel without CA | 0.6008 | 0.610321 | 0.598397 | 0.017337 |
| Single 3x3 | 0.5853 | 0.600958 | 0.600958 | 0.014664 |
| Single 5x5 | 0.5973 | 0.612813 | 0.612569 | 0.015113 |
| Single 7x7 | 0.5962 | 0.612561 | 0.610259 | 0.016786 |

The full-minus-no-CA PCC gap grows from 0.00357 to 0.01435 when restricted to 150 epochs (paper: 0.0263). The 5x5 variant remains almost tied with full PCAGP. Epoch budget alone does not explain all differences.

## Next steps

1. Run full PCAGP and no-CA at 150 epochs and learning rate 0.00009, keeping other local settings fixed. Keep the existing results unchanged.
2. Separately test the effect of enabling BN and repeat with several seeds. Do not combine simultaneous changes when attributing differences.
3. For stronger generalization claims, fit scaling on training data and select epochs on an inner validation split, reserving outer folds exclusively for evaluation. The current protocol can overestimate performance; the size of this bias is unknown.

## Follow-up completed

The controlled reruns at 150 epochs and LR 0.00009 completed: full PCC 0.606849 (MSE 0.016103), no-CA PCC 0.578750 (MSE 0.015776). The PCC difference of 0.02810 is near the paper TW difference of 0.0263, but both absolute scores remain below the paper. These are jointly changed hyperparameters, not isolated effects. See `experiment-summary.md` for comparison.
