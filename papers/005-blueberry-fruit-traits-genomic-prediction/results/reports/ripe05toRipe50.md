# Ripening 5% to 50% Interval Reproduction

## Conclusion

The 2022-only and averaged setups closely match the author's 1000-repeat references. The fixed-effect result is lower than the author reference, and the public design matrix contains direct 2022-target leakage. The cross-year mode matches the author's second published configuration but stays below the first.

| Mode | Reproduction | Author Reference | Difference | Status |
|---|---:|---:|---:|---|
| 2022 -> 2022 | 0.3984 | 0.4007 | -0.0023 | close |
| 2021 -> 2022 | 0.2002 | 0.3424 / 0.2263 | -0.1422 / -0.0261 | close to the lower published configuration |
| Available years -> 2022, year fixed | 0.3976 | 0.5368 | -0.1392 | lower under ID-safe split |
| Available-years mean -> mean | 0.3557 | 0.3824 | -0.0267 | close |

## Metrics

| Mode | Samples | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Heritability |
|---|---:|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 3,179 | 0.3984 | 0.0301 | 0.3470 | 31.8010 | 0.3864 |
| 2021 -> 2022 | 442 | 0.2002 | 0.0824 | 0.2062 | 47.6953 | 0.6956 |
| Three-year fixed | 3,289 model / 3,179 evaluation | 0.3976 | 0.0258 | 0.3478 | 31.8798 | 0.3327 |
| Three-year average | 3,289 | 0.3557 | 0.0367 | 0.3371 | 29.6998 | 0.3725 |

All 40 runs completed without missing predictive-ability values.

Phenotype coverage: the 5% -> 50% ripening interval is recorded in 2021 (597 records) and 2022 (3,479). No 2020 record exists, so the fixed-effect mode uses the two available years.

The cross-year mode matches only 442 plants across the two years, which widens the repeat-to-repeat spread.

## Author Reference Configurations

The author published two 1000-repeat configurations for the 2022-only mode and two for the cross-year mode. The two 2022-only outputs agree with each other, so the first is used as the reported reference. The two cross-year outputs differ substantially, so both are reported rather than combined.

| File | Author Mean | Heritability |
|---|---:|---:|
| `../reference/ripe05toRipe50/within-2022-1000perm-metrics.csv` | 0.4007 | 0.3847 |
| `../reference/ripe05toRipe50/within-2022-alt-1000perm-metrics.csv` | 0.3984 | 0.3865 |
| `../reference/ripe05toRipe50/cross-year-1000perm-metrics.csv` | 0.3424 | 0.4272 |
| `../reference/ripe05toRipe50/cross-year-alt-1000perm-metrics.csv` | 0.2263 | 0.6765 |

The reproduction's cross-year heritability of 0.6956 is close to the second published configuration, and its predictive ability of 0.2002 is correspondingly close to that configuration's 0.2263.

## Split Audit

The author design contains 658 test rows across 641 plant IDs. A total of 54 test-labelled IDs retain their 2022 interval target in training.

Repeat-level outputs are under [`../tables/ripe05toRipe50/`](../tables/ripe05toRipe50/); author references are under [`../reference/ripe05toRipe50/`](../reference/ripe05toRipe50/).
