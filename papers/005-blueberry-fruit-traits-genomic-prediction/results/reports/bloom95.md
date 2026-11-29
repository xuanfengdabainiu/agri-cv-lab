# Bloom 95% Timing Reproduction

## Conclusion

All four bloom-95% prediction setups are close to the available author references. Only 2021 and 2022 observations are available. The public fixed-effect design matrix contains direct 2022-target leakage, although the ID-safe fixed-effect result remains close to the available one-repeat author result.

| Mode | This Reproduction | Author Reference | Difference | Status |
|---|---:|---:|---:|---|
| 2022 -> 2022 | 0.4474 | 0.4572 (1000 repeats) | -0.0098 | close |
| 2021 -> 2022 | 0.2800 | 0.2730 (1000 repeats) | +0.0070 | close |
| Available years -> 2022, year fixed | 0.4267 | 0.43 (1 repeat) | -0.0033 | close; limited author reference |
| Available-years mean -> mean | 0.5286 | 0.5194 (1000 repeats) | +0.0092 | close |

## Reproduction Metrics

| Mode | Samples | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Heritability Mean |
|---|---:|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 3,695 | 0.4474 | 0.0442 | 0.3567 | 27.2822 | 0.4779 |
| 2021 -> 2022 | 3,093 | 0.2800 | 0.0580 | 0.2267 | 76.2001 | 0.5076 |
| Available-years fixed effect | 3,826 model / 3,695 evaluation | 0.4267 | 0.0382 | 0.3461 | 41.7785 | 0.3795 |
| Available-years average | 3,826 | 0.5286 | 0.0185 | 0.4711 | 21.1475 | 0.5173 |

All 40 runs completed without missing predictive-ability values.

## Author Split Audit

| Audit Item | Count |
|---|---:|
| Total phenotype rows | 6,919 |
| Unique genotypes | 3,826 |
| Rows labelled test | 765 |
| Unique plant IDs labelled test | 689 |
| Test rows from 2021 | 338 |
| Test rows from 2022 | 427 |
| Test IDs retaining another training record | 529 |
| Test IDs retaining their 2022 bloom-95% target in training | 251 |

Repeat-level outputs are under [`../tables/bloom95/`](../tables/bloom95/); author references are under [`../reference/bloom95/`](../reference/bloom95/).
