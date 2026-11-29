# Ripening 50% Timing Reproduction

## Conclusion

The 2022-only, cross-year, and averaged ripening-midpoint setups closely match the author's 1000-repeat references. The ID-safe fixed-effect result is lower than the author reference, and the public design matrix contains direct 2022-target leakage.

| Mode | Reproduction | Author Mean | Difference | Status |
|---|---:|---:|---:|---|
| 2022 -> 2022 | 0.7415 | 0.7379 | +0.0035 | close |
| 2021 -> 2022 | 0.6499 | 0.6516 | -0.0017 | close |
| 2020–2022 -> 2022, year fixed | 0.7405 | 0.7949 | -0.0544 | lower under ID-safe split |
| 2020–2022 mean -> mean | 0.7333 | 0.7365 | -0.0032 | close |

## Metrics

| Mode | Samples | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Heritability |
|---|---:|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 3,307 | 0.7415 | 0.0202 | 0.7232 | 57.3178 | 0.6156 |
| 2021 -> 2022 | 2,021 | 0.6499 | 0.0318 | 0.6710 | 122.9470 | 0.6974 |
| Three-year fixed | 3,662 model / 3,307 evaluation | 0.7405 | 0.0164 | 0.7217 | 75.1820 | 0.5287 |
| Three-year average | 3,662 | 0.7333 | 0.0242 | 0.7019 | 48.0984 | 0.6162 |

All 40 runs completed without missing predictive-ability values.

## Split Audit

The author design contains 732 test rows across 655 plant IDs. A total of 284 test-labelled IDs retain their 2022 ripening-50% target in training.

Repeat-level outputs are under [`../tables/ripe50/`](../tables/ripe50/); author references are under [`../reference/ripe50/`](../reference/ripe50/).
