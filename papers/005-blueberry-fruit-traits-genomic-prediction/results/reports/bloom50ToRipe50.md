# Bloom 50% to Ripening 50% Interval Reproduction

## Conclusion

The 2022-only, cross-year, and averaged setups closely match the author's references. The fixed-effect result is lower than the author reference, and the public design matrix contains direct 2022-target leakage.

| Mode | Reproduction | Author Reference | Difference | Status |
|---|---:|---:|---:|---|
| 2022 -> 2022 | 0.5817 | 0.5763 | +0.0054 | close |
| 2021 -> 2022 | 0.5280 | 0.5360 | -0.0080 | close |
| Available years -> 2022, year fixed | 0.5700 | 0.73 (1 repeat) | -0.1600 | lower under ID-safe split |
| Available-years mean -> mean | 0.6325 | 0.67 (1 repeat) | -0.0375 | close; limited reference |

## Metrics

| Mode | Samples | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Heritability |
|---|---:|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 1,475 | 0.5817 | 0.0427 | 0.5787 | 85.7467 | 0.6053 |
| 2021 -> 2022 | 661 | 0.5280 | 0.0526 | 0.5195 | 97.7815 | 0.7853 |
| Three-year fixed | 2,499 model / 1,475 evaluation | 0.5700 | 0.0554 | 0.5618 | 90.7381 | 0.5198 |
| Three-year average | 2,499 | 0.6325 | 0.0168 | 0.6036 | 68.2190 | 0.5493 |

All 40 runs completed without missing predictive-ability values.

Phenotype coverage: the bloom-50% to ripening-50% interval is recorded in 2021 (1,824 records) and 2022 (1,607). No 2020 record exists, so the fixed-effect mode uses the two available years. This is the narrowest 2022 sample of any selected trait, because both endpoints must be measured in the same season.

## Split Audit

The author design contains 500 test rows across 477 plant IDs. A total of 94 test-labelled IDs retain their 2022 interval target in training.

Repeat-level outputs are under [`../tables/bloom50ToRipe50/`](../tables/bloom50ToRipe50/); author references are under [`../reference/bloom50ToRipe50/`](../reference/bloom50ToRipe50/).
