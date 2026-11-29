# Brix Prediction: 2021 to 2022

## Conclusion

The ID-matched 2021-to-2022 GBLUP experiment reached a mean predictive ability of **0.3327**, close to the paper's reported value of approximately **0.35** for its 2021 training set.

This is lower than the reproduced 2022 within-year baseline of 0.4024. The decrease is expected because measurements from a different year add environmental variation.

## Alignment Correction

The upstream script builds the 2021 training table and 2022 evaluation table separately, then compares them by row position. The two years do not contain exactly the same samples, so row positions can refer to different plants.

This reproduction explicitly matches both years by `germplasmName` before splitting. A total of 1,019 plants have 2021 Brix, 2022 Brix, and SNP data.

## Setup

| Setting | Value |
|---|---|
| Model | GBLUP (`rrBLUP::kin.blup`) |
| Training phenotype | 2021 Brix |
| Evaluation phenotype | 2022 Brix |
| ID-matched samples | 1,019 |
| SNP markers | 1,822 |
| Split | 80% train / 20% held out |
| Repeats | 10 |
| Seed | 42 |
| Samples per repeat | 815 train / 204 test |

## Results

| Repeat | Pearson | Spearman | MSE |
|---:|---:|---:|---:|
| 1 | 0.3468 | 0.2979 | 4.4672 |
| 2 | 0.3526 | 0.3124 | 4.1670 |
| 3 | 0.2853 | 0.2595 | 4.2926 |
| 4 | 0.3355 | 0.3004 | 4.7218 |
| 5 | 0.2720 | 0.2205 | 3.9366 |
| 6 | 0.3819 | 0.3302 | 4.0477 |
| 7 | 0.2489 | 0.2575 | 4.9782 |
| 8 | 0.4383 | 0.3534 | 3.8114 |
| 9 | 0.2486 | 0.1965 | 4.8282 |
| 10 | 0.4170 | 0.3471 | 3.7276 |

| Summary | Mean | Standard Deviation | Minimum | Maximum |
|---|---:|---:|---:|---:|
| Pearson predictive ability | 0.3327 | 0.0677 | 0.2486 | 0.4383 |
| Spearman correlation | 0.2876 | 0.0528 | 0.1965 | 0.3534 |
| MSE | 4.2978 | 0.4377 | 3.7276 | 4.9782 |

All 10 repeats completed. The prediction table contains 2,040 rows and no predictive-ability value is missing.

## Output Files

Small result tables are committed to GitHub:

- [`../tables/brix/cross-year-metrics.csv`](../tables/brix/cross-year-metrics.csv)
- [`../tables/brix/cross-year-predictions.csv`](../tables/brix/cross-year-predictions.csv)

The original run directory remains at `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-2021-to-2022-seed42`.

SHA-256:

- Metrics: `55A3CE8DA511EEFA33FC0CDC6DBC5C675EAED8F3F42A38D393D41D177BA36B8D`
- Predictions: `5665C3B2F27F9A838FE517C4941B67F6843877663B2ED9C16BC24A1D7C1BA212`

## Note

As in the within-year baseline, `rrBLUP` detected linear dependence and used mean imputation instead of EM imputation. The run completed normally.
