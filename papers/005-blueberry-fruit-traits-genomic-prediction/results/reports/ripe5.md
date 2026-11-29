# Ripening 5% Timing Reproduction

## Conclusion

The 2022-only, cross-year, and averaged ripening-onset setups closely match the author's 1000-repeat references. The ID-safe fixed-effect result is lower than the author reference, and the public design matrix contains direct 2022-target leakage.

| Mode | Reproduction | Author Mean | Difference | Status |
|---|---:|---:|---:|---|
| 2022 -> 2022 | 0.7312 | 0.7346 | -0.0034 | close |
| 2021 -> 2022 | 0.6928 | 0.7062 | -0.0134 | close |
| Available years -> 2022, year fixed | 0.7306 | 0.8016 | -0.0710 | lower under ID-safe split |
| Available-years mean -> mean | 0.7742 | 0.7661 | +0.0081 | close |

## Metrics

| Mode | Samples | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Heritability |
|---|---:|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 3,379 | 0.7312 | 0.0207 | 0.6916 | 35.0075 | 0.6289 |
| 2021 -> 2022 | 823 | 0.6928 | 0.0351 | 0.6749 | 44.8751 | 0.8205 |
| Three-year fixed | 3,479 model / 3,379 evaluation | 0.7306 | 0.0226 | 0.6866 | 35.0765 | 0.6016 |
| Three-year average | 3,479 | 0.7742 | 0.0111 | 0.7293 | 31.3350 | 0.6372 |

All 40 runs completed without missing predictive-ability values.

Phenotype coverage: ripening 5% is recorded in 2021 (1,001 records) and 2022 (3,706 records). No 2020 record exists, so the fixed-effect mode uses the two available years.

## Split Audit

The author design contains 696 test rows across 670 plant IDs. A total of 118 test-labelled IDs retain their 2022 ripening-5% target in training.

Repeat-level outputs are under [`../tables/ripe5/`](../tables/ripe5/); author references are under [`../reference/ripe5/`](../reference/ripe5/).
