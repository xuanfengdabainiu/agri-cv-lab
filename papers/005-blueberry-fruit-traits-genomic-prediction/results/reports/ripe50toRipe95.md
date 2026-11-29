# Ripening 50% to 95% Interval Reproduction

## Conclusion

The 2022-only setup matches the author's 1000-repeat reference almost exactly. The averaged mode is close to the author's single published repeat. The fixed-effect result is lower than the author reference, and the public design matrix contains direct 2022-target leakage. Cross-year prediction is useless in both the reproduction and the author reference.

| Mode | Reproduction | Author Reference | Difference | Status |
|---|---:|---:|---:|---|
| 2022 -> 2022 | 0.4307 | 0.4309 | -0.0002 | close |
| 2021 -> 2022 | -0.1079 | -0.0812 | -0.0267 | no useful prediction in either result |
| 2020–2022 -> 2022, year fixed | 0.3549 | 0.54 (1 repeat) | -0.1851 | lower under ID-safe split |
| 2020–2022 mean -> mean | 0.3582 | 0.38 (1 repeat) | -0.0218 | close; limited reference |

## Metrics

| Mode | Samples | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Heritability |
|---|---:|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 2,797 | 0.4307 | 0.0358 | 0.4157 | 65.2686 | 0.4642 |
| 2021 -> 2022 | 1,226 | -0.1079 | 0.0390 | -0.1232 | 104.3105 | 0.5483 |
| Three-year fixed | 3,153 model / 2,797 evaluation | 0.3549 | 0.0412 | 0.3404 | 73.8527 | 0.2705 |
| Three-year average | 3,153 | 0.3582 | 0.0362 | 0.3523 | 49.8030 | 0.4059 |

All 40 runs completed without missing predictive-ability values.

Phenotype coverage: the 50% -> 95% ripening interval is recorded in 2020 (534 records), 2021 (1,709), and 2022 (3,098), so all three years are used by the fixed-effect and averaged modes.

## Split Audit

The author design contains 631 test rows across 578 plant IDs. A total of 155 test-labelled IDs retain their 2022 interval target in training.

Repeat-level outputs are under [`../tables/ripe50toRipe95/`](../tables/ripe50toRipe95/); author references are under [`../reference/ripe50toRipe95/`](../reference/ripe50toRipe95/).
