# Ripening 95% Timing Reproduction

## Conclusion

The 2022-only, cross-year, and averaged ripening-late setups closely match the author's 1000-repeat references. The ID-safe fixed-effect result is lower than the author reference, and the public design matrix contains direct 2022-target leakage.

| Mode | Reproduction | Author Mean | Difference | Status |
|---|---:|---:|---:|---|
| 2022 -> 2022 | 0.6498 | 0.6383 | +0.0115 | close |
| 2021 -> 2022 | 0.3331 | 0.3463 | -0.0132 | close |
| 2020–2022 -> 2022, year fixed | 0.6211 | 0.7072 | -0.0861 | lower under ID-safe split |
| 2020–2022 mean -> mean | 0.6477 | 0.6479 | -0.0002 | close |

## Metrics

| Mode | Samples | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Heritability |
|---|---:|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 2,957 | 0.6498 | 0.0220 | 0.6266 | 88.5593 | 0.5576 |
| 2021 -> 2022 | 1,703 | 0.3331 | 0.0488 | 0.3154 | 250.1187 | 0.5826 |
| Three-year fixed | 3,318 model / 2,957 evaluation | 0.6211 | 0.0228 | 0.5988 | 140.8026 | 0.4593 |
| Three-year average | 3,318 | 0.6477 | 0.0180 | 0.6272 | 87.5192 | 0.5583 |

All 40 runs completed without missing predictive-ability values.

Phenotype coverage: ripening 95% is recorded in 2020 (542 records), 2021 (2,261), and 2022 (3,278), so all three years are used by the fixed-effect and averaged modes.

## Split Audit

The author design contains 664 test rows across 592 plant IDs. A total of 237 test-labelled IDs retain their 2022 ripening-95% target in training.

Repeat-level outputs are under [`../tables/ripe95/`](../tables/ripe95/); author references are under [`../reference/ripe95/`](../reference/ripe95/).
