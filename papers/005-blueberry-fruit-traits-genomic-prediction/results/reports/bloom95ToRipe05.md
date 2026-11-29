# Bloom 95% to Ripening 5% Interval Reproduction

## Conclusion

The 2022-only, cross-year, and averaged setups closely match the author's references. The fixed-effect result is lower than the author reference, and the public design matrix contains direct 2022-target leakage.

| Mode | Reproduction | Author Reference | Difference | Status |
|---|---:|---:|---:|---|
| 2022 -> 2022 | 0.6104 | 0.6160 | -0.0056 | close |
| 2021 -> 2022 | 0.5362 | 0.5660 | -0.0298 | close |
| Available years -> 2022, year fixed | 0.6097 | 0.68 (1 repeat) | -0.0703 | lower under ID-safe split |
| Available-years mean -> mean | 0.6374 | 0.62 (1 repeat) | +0.0174 | close; limited reference |

## Metrics

| Mode | Samples | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Heritability |
|---|---:|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 3,336 | 0.6104 | 0.0231 | 0.5765 | 54.7260 | 0.5101 |
| 2021 -> 2022 | 703 | 0.5362 | 0.0618 | 0.5418 | 80.9609 | 0.7227 |
| Three-year fixed | 3,424 model / 3,336 evaluation | 0.6097 | 0.0226 | 0.5788 | 56.3766 | 0.4610 |
| Three-year average | 3,424 | 0.6374 | 0.0223 | 0.6166 | 51.8119 | 0.5055 |

All 40 runs completed without missing predictive-ability values.

Phenotype coverage: the bloom-95% to ripening-5% interval is recorded in 2021 (858 records) and 2022 (3,624). No 2020 record exists, so the fixed-effect mode uses the two available years.

## Split Audit

The author design contains 685 test rows across 657 plant IDs. A total of 78 test-labelled IDs retain their 2022 interval target in training.

Repeat-level outputs are under [`../tables/bloom95ToRipe05/`](../tables/bloom95ToRipe05/); author references are under [`../reference/bloom95ToRipe05/`](../reference/bloom95ToRipe05/).
