# Bloom Duration Reproduction

## Conclusion

The 2022-only and averaged bloom-duration setups are close to the available author references. Cross-year prediction is negative in both analyses and has little practical value. The ID-safe fixed-effect result is lower than the available one-repeat author result, and the author design matrix contains direct target leakage.

| Mode | This Reproduction | Author Reference | Difference | Status |
|---|---:|---:|---:|---|
| 2022 -> 2022 | 0.3981 | 0.4076 (1000 repeats) | -0.0095 | close |
| 2021 -> 2022 | -0.0765 | -0.0230 (1000 repeats) | -0.0535 | both indicate no useful prediction |
| Available years -> 2022, year fixed | 0.3492 | 0.57 (1 repeat) | -0.2208 | lower under ID-safe split; limited author reference |
| Available-years mean -> mean | 0.2609 | 0.29 (1 repeat) | -0.0291 | close; limited author reference |

## Reproduction Metrics

| Mode | Samples | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Heritability Mean |
|---|---:|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 2,036 | 0.3981 | 0.0268 | 0.3934 | 33.2499 | 0.4251 |
| 2021 -> 2022 | 780 | -0.0765 | 0.0581 | -0.1095 | 122.7261 | 0.3887 |
| Available-years fixed effect | 2,584 model / 2,036 evaluation | 0.3492 | 0.0413 | 0.3383 | 49.8689 | 0.2905 |
| Available-years average | 2,584 | 0.2609 | 0.0307 | 0.2773 | 37.6287 | 0.3174 |

All 40 runs completed without missing predictive-ability values.

## Author Split Audit

| Audit Item | Count |
|---|---:|
| Total phenotype rows | 3,364 |
| Unique genotypes | 2,584 |
| Rows labelled test | 517 |
| Unique plant IDs labelled test | 488 |
| Test rows from 2021 | 226 |
| Test rows from 2022 | 291 |
| Test IDs retaining another training record | 237 |
| Test IDs retaining their 2022 bloom-duration target in training | 107 |

Repeat-level outputs are under [`../tables/bloom-duration/`](../tables/bloom-duration/); author references are under [`../reference/bloom-duration/`](../reference/bloom-duration/).
