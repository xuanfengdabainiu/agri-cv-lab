# Ripening Duration Reproduction

## Conclusion

The 2022-only and averaged ripening-duration setups closely match the author's references. The cross-year result is lower in both runs, and the fixed-effect result is lower than the author's single-repeat reference. The public design matrix contains direct 2022-target leakage.

| Mode | Reproduction | Author Reference | Difference | Status |
|---|---:|---:|---:|---|
| 2022 -> 2022 | 0.4343 | 0.4513 | -0.0170 | close |
| 2021 -> 2022 | 0.1902 | 0.2662 | -0.0760 | not close |
| Available years -> 2022, year fixed | 0.4336 | 0.59 (1 repeat) | -0.1564 | lower under ID-safe split; limited reference |
| Available-years mean -> mean | 0.4504 | 0.46 (1 repeat) | -0.0096 | close; limited reference |

## Metrics

| Mode | Samples | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Heritability |
|---|---:|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 2,844 | 0.4343 | 0.0358 | 0.4490 | 82.3057 | 0.4645 |
| 2021 -> 2022 | 368 | 0.1902 | 0.1281 | 0.1542 | 85.9875 | 0.4719 |
| Three-year fixed | 2,944 model / 2,844 evaluation | 0.4336 | 0.0321 | 0.4459 | 82.5438 | 0.4217 |
| Three-year average | 2,944 | 0.4504 | 0.0188 | 0.4638 | 77.2106 | 0.4319 |

All 40 runs completed without missing predictive-ability values.

Phenotype coverage: the 5% -> 95% ripening duration is recorded in 2021 (515 records) and 2022 (3,103). No 2020 record exists, so the fixed-effect mode uses the two available years.

The cross-year mode matches only 368 plants across the two years, which is why its repeat-to-repeat spread is the widest of any mode in this project.

## Split Audit

The author design contains 589 test rows across 575 plant IDs. A total of 62 test-labelled IDs retain their 2022 ripening-duration target in training.

Repeat-level outputs are under [`../tables/ripe-duration/`](../tables/ripe-duration/); author references are under [`../reference/ripe-duration/`](../reference/ripe-duration/).
