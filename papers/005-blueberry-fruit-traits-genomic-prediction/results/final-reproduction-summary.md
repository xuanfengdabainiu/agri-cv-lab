# Final Reproduction Summary

## Paper

- Title: Genomic prediction enables selection for improved fruit ripening traits in northern highbush blueberry (Vaccinium corymbosum L.) breeding populations
- DOI: https://doi.org/10.1093/g3journal/jkag271
- Author code and data: https://github.com/lilyhislop/BlueberryGenomicSelection_USDA-BI

## Scope

Reproduced:

- 18 traits x 4 prediction modes = 72 experiments, each with 10 repeated 80/20 train-test splits at seed 42, on 1,822 SNPs.
- Fruit quality: Brix, titratable acidity, pH, Brix-to-acidity ratio.
- Fruit mass and plant height.
- Bloom timing: bloom 5%, bloom 50%, bloom 95%, bloom duration.
- Ripening timing: ripening 5%, ripening 50%, ripening 95%, ripening duration.
- Derived phenology intervals: ripening 5% to 50%, ripening 50% to 95%, bloom 50% to ripening 50%, bloom 95% to ripening 5%.
- An audit of the author's public three-year design matrix for all 18 traits.

Out of scope by decision:

- GWAS. The paper also reports GWAS analyses. This project covers the genomic-prediction experiments only, and GWAS is excluded by decision rather than by oversight.

Excluded for a data reason:

- `Ripe50toHarvest`. The column exists only in the 2022 phenotype table and not in the multi-year table that the runner requires, and the author published no prediction or GWAS output for it anywhere in their repository (18,204 files, none of which match "Harvest"). It is not part of the paper's reported results.

## Method

- GBLUP through `rrBLUP` 4.6.3 on R 4.4.3, CPU only.
- Four modes per trait: 2022 only, 2021 to 2022, three-year with year fixed effect, and three-year average.
- Ten repeated 80/20 splits at seed 42 for every mode, with the split assignments committed under [`tables/`](tables/).
- Samples are matched across years by plant ID, and every selected 2022 target is removed from training. This is the ID-safe split used throughout the project.

## Outcome by Mode

| Mode | Modes with an author reference | Difference below 0.02 | Below 0.04 | Below 0.08 | 0.08 or more |
|---|---:|---:|---:|---:|---:|
| 2022 -> 2022 | 17 of 18 | 16 | 17 | 17 | 0 |
| 2021 -> 2022 | 16 of 18 | 9 | 11 | 15 | 1 |
| Three-year fixed effect | 18 of 18 | 2 | 2 | 6 | 12 |
| Three-year averaged | 18 of 18 | 13 | 17 | 18 | 0 |

Three of the four modes reproduce the paper closely. The three-year fixed-effect mode does not, and the failure is uniform rather than scattered: **the reproduction is lower than the author reference in 18 of 18 traits**, while the same trait under the averaged mode is close in 17 of 18 cases.

## Why the Fixed-Effect Mode Fails

The author published the three-year design matrix for every trait. In each one, a share of the test-labelled plant IDs keep their 2022 target in the training data, so the model can predict part of the evaluation set from the same year. The reproduction removes those rows, which lowers the fixed-effect predictive ability but leaves the heritability unchanged.

| Trait | Test rows | Test plant IDs | IDs keeping their 2022 target in training |
|---|---:|---:|---:|
| brix | 592 | 535 | 196 |
| acidity | 587 | 528 | 201 |
| ph | 591 | 531 | 209 |
| ratio | 591 | 525 | 191 |
| fruit-mass | 589 | 522 | 197 |
| height | 768 | 697 | 307 |
| bloom50 | 629 | 591 | 133 |
| bloom5 | 543 | 518 | 112 |
| bloom95 | 765 | 689 | 251 |
| bloom-duration | 517 | 488 | 107 |
| ripe50 | 732 | 655 | 284 |
| ripe5 | 696 | 670 | 118 |
| ripe95 | 664 | 592 | 237 |
| ripe-duration | 589 | 575 | 62 |
| ripe05toRipe50 | 658 | 641 | 54 |
| ripe50toRipe95 | 631 | 578 | 155 |
| bloom50ToRipe50 | 500 | 477 | 94 |
| bloom95ToRipe05 | 685 | 657 | 78 |

This is the same finding reached independently in nine earlier phases of this project, now confirmed on all 18 traits.

## Full Result Table

| Trait | Mode | Reproduced Pearson | Pearson SD | Author reference | Difference |
|---|---|---:|---:|---:|---:|
| brix | 2022 -> 2022 | 0.4024 | 0.0327 | 0.41 | -0.0076 |
| brix | 2021 -> 2022 | 0.3327 | 0.0677 | 0.35 | -0.0173 |
| brix | year fixed | 0.4201 | 0.0457 | 0.59 | -0.1699 |
| brix | averaged | 0.4558 | 0.0320 | 0.46 | -0.0042 |
| acidity | 2022 -> 2022 | 0.4613 | 0.0269 | 0.4710 | -0.0097 |
| acidity | 2021 -> 2022 | 0.3749 | 0.0362 | 0.3554 | +0.0195 |
| acidity | year fixed | 0.5044 | 0.0338 | 0.6449 | -0.1405 |
| acidity | averaged | 0.5462 | 0.0229 | 0.5624 | -0.0162 |
| ph | 2022 -> 2022 | 0.4568 | 0.0559 | 0.4594 | -0.0026 |
| ph | 2021 -> 2022 | 0.3809 | 0.0464 | 0.3871 | -0.0062 |
| ph | year fixed | 0.4824 | 0.0441 | 0.6082 | -0.1258 |
| ph | averaged | 0.5596 | 0.0343 | 0.5685 | -0.0089 |
| ratio | 2022 -> 2022 | 0.4634 | 0.0366 | - | - |
| ratio | 2021 -> 2022 | 0.3713 | 0.0577 | - | - |
| ratio | year fixed | 0.4993 | 0.0353 | 0.5992 | -0.0999 |
| ratio | averaged | 0.5725 | 0.0318 | 0.4960 | +0.0765 |
| fruit-mass | 2022 -> 2022 | 0.5973 | 0.0416 | 0.5930 | +0.0043 |
| fruit-mass | 2021 -> 2022 | 0.5612 | 0.0434 | - | - |
| fruit-mass | year fixed | 0.6317 | 0.0406 | 0.7193 | -0.0876 |
| fruit-mass | averaged | 0.6666 | 0.0143 | 0.6624 | +0.0042 |
| height | 2022 -> 2022 | 0.5897 | 0.0185 | 0.5668 | +0.0229 |
| height | 2021 -> 2022 | 0.4780 | 0.0305 | 0.4754 | +0.0026 |
| height | year fixed | 0.6294 | 0.0166 | 0.6860 | -0.0566 |
| height | averaged | 0.5906 | 0.0104 | 0.5845 | +0.0061 |
| bloom50 | 2022 -> 2022 | 0.5720 | 0.0293 | 0.5825 | -0.0105 |
| bloom50 | 2021 -> 2022 | 0.5351 | 0.0512 | 0.4589 | +0.0762 |
| bloom50 | year fixed | 0.5730 | 0.0280 | 0.5793 | -0.0063 |
| bloom50 | averaged | 0.4981 | 0.0213 | 0.4789 | +0.0192 |
| bloom5 | 2022 -> 2022 | 0.4963 | 0.0364 | 0.4889 | +0.0074 |
| bloom5 | 2021 -> 2022 | 0.3178 | 0.0765 | 0.3708 | -0.0530 |
| bloom5 | year fixed | 0.4862 | 0.0428 | 0.6674 | -0.1812 |
| bloom5 | averaged | 0.4821 | 0.0334 | 0.4734 | +0.0087 |
| bloom95 | 2022 -> 2022 | 0.4474 | 0.0442 | 0.4572 | -0.0098 |
| bloom95 | 2021 -> 2022 | 0.2800 | 0.0580 | 0.2730 | +0.0070 |
| bloom95 | year fixed | 0.4267 | 0.0382 | 0.43 (1 repeat) | -0.0033 |
| bloom95 | averaged | 0.5286 | 0.0185 | 0.5194 | +0.0092 |
| bloom-duration | 2022 -> 2022 | 0.3981 | 0.0268 | 0.4076 | -0.0095 |
| bloom-duration | 2021 -> 2022 | -0.0765 | 0.0581 | -0.0230 | -0.0535 |
| bloom-duration | year fixed | 0.3492 | 0.0413 | 0.57 (1 repeat) | -0.2208 |
| bloom-duration | averaged | 0.2609 | 0.0307 | 0.29 (1 repeat) | -0.0291 |
| ripe50 | 2022 -> 2022 | 0.7415 | 0.0202 | 0.7379 | +0.0036 |
| ripe50 | 2021 -> 2022 | 0.6499 | 0.0318 | 0.6516 | -0.0017 |
| ripe50 | year fixed | 0.7405 | 0.0164 | 0.7949 | -0.0544 |
| ripe50 | averaged | 0.7333 | 0.0242 | 0.7365 | -0.0032 |
| ripe5 | 2022 -> 2022 | 0.7312 | 0.0207 | 0.7346 | -0.0034 |
| ripe5 | 2021 -> 2022 | 0.6928 | 0.0351 | 0.7062 | -0.0134 |
| ripe5 | year fixed | 0.7306 | 0.0226 | 0.8016 | -0.0710 |
| ripe5 | averaged | 0.7742 | 0.0111 | 0.7661 | +0.0081 |
| ripe95 | 2022 -> 2022 | 0.6498 | 0.0220 | 0.6383 | +0.0115 |
| ripe95 | 2021 -> 2022 | 0.3331 | 0.0488 | 0.3463 | -0.0132 |
| ripe95 | year fixed | 0.6211 | 0.0228 | 0.7072 | -0.0861 |
| ripe95 | averaged | 0.6477 | 0.0180 | 0.6479 | -0.0002 |
| ripe-duration | 2022 -> 2022 | 0.4343 | 0.0358 | 0.4513 | -0.0170 |
| ripe-duration | 2021 -> 2022 | 0.1902 | 0.1281 | 0.2662 | -0.0760 |
| ripe-duration | year fixed | 0.4336 | 0.0321 | 0.59 (1 repeat) | -0.1564 |
| ripe-duration | averaged | 0.4504 | 0.0188 | 0.46 (1 repeat) | -0.0096 |
| ripe05toRipe50 | 2022 -> 2022 | 0.3984 | 0.0301 | 0.4007 | -0.0023 |
| ripe05toRipe50 | 2021 -> 2022 | 0.2002 | 0.0824 | 0.3424 / 0.2263 | -0.1422 / -0.0261 |
| ripe05toRipe50 | year fixed | 0.3976 | 0.0258 | 0.5368 | -0.1392 |
| ripe05toRipe50 | averaged | 0.3557 | 0.0367 | 0.3824 | -0.0267 |
| ripe50toRipe95 | 2022 -> 2022 | 0.4307 | 0.0358 | 0.4309 | -0.0002 |
| ripe50toRipe95 | 2021 -> 2022 | -0.1079 | 0.0390 | -0.0812 | -0.0267 |
| ripe50toRipe95 | year fixed | 0.3549 | 0.0412 | 0.54 (1 repeat) | -0.1851 |
| ripe50toRipe95 | averaged | 0.3582 | 0.0362 | 0.38 (1 repeat) | -0.0218 |
| bloom50ToRipe50 | 2022 -> 2022 | 0.5817 | 0.0427 | 0.5763 | +0.0054 |
| bloom50ToRipe50 | 2021 -> 2022 | 0.5280 | 0.0526 | 0.5360 | -0.0080 |
| bloom50ToRipe50 | year fixed | 0.5700 | 0.0554 | 0.73 (1 repeat) | -0.1600 |
| bloom50ToRipe50 | averaged | 0.6325 | 0.0168 | 0.67 (1 repeat) | -0.0375 |
| bloom95ToRipe05 | 2022 -> 2022 | 0.6104 | 0.0231 | 0.6160 | -0.0056 |
| bloom95ToRipe05 | 2021 -> 2022 | 0.5362 | 0.0618 | 0.5660 | -0.0298 |
| bloom95ToRipe05 | year fixed | 0.6097 | 0.0226 | 0.68 (1 repeat) | -0.0703 |
| bloom95ToRipe05 | averaged | 0.6374 | 0.0223 | 0.62 (1 repeat) | +0.0174 |

## Conclusions

1. The paper's genomic-prediction results reproduce. The within-year, cross-year, and averaged setups match the author's published references across 18 traits, with 50 of the 51 comparable modes in those three setups landing within 0.08 of the author value.
2. The paper's three-year fixed-effect result does not reproduce, and the cause is identifiable rather than mysterious. The author's public design matrix keeps the 2022 target in training for 54 to 307 test-labelled plants per trait, 2,986 plant IDs in total across the 18 traits. Removing that leakage lowers the predictive ability while leaving the three-year heritability unchanged, which is exactly the pattern observed here.
3. Cross-year prediction is the hard case. It is markedly weaker than within-year prediction for most traits, and it carries no usable signal at all for bloom duration and the ripening 50% to 95% interval, in both the reproduction and the author's own output.
4. Trait difficulty is not uniform. Ripening 50% is the easiest trait to predict (within-year 0.7415 against the author's 0.7379), and the ripening 50% to 95% interval is close to unpredictable across years.

## Limitations of This Reproduction

- The official train/val/test split was never published, so every result uses a fixed local seed-42 split of 1,822 SNPs rather than the author's exact panel.
- Four traits have only 2021 and 2022 records, so their fixed-effect mode fits two years instead of three. These are labelled `available years` throughout.
- Seven modes have only a single published author repeat instead of a 1000-repeat output, and are labelled as limited references.
- The ripening 5% to 50% trait has two published author configurations for two of its modes. Both are kept and reported; the reported difference uses the first one.
- GWAS is out of scope, so this summary covers the prediction experiments only.

## Where the Numbers Live

- This summary: [`results/final-reproduction-summary.md`](final-reproduction-summary.md)
- Full metrics table with samples, repeats, seed, Spearman, MSE, and author references: [`results/metrics.md`](metrics.md)
- Folder index: [`results/README.md`](README.md)
- Repeat-level metrics, predictions, and split assignments: [`results/tables/`](tables/), one folder per trait
- Split audits of the author's public design matrix: [`results/audits/`](audits/)
- Author reference outputs and design matrices: [`results/reference/`](reference/), one folder per trait
- Per-trait reports: [`results/reports/`](reports/)
- Process record: [`reproduction-log.md`](../reproduction-log.md)
- Paper reading notes: [`paper-notes.md`](../paper-notes.md)
