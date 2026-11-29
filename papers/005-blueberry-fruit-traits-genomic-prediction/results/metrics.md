# Metrics

This is a genomic-prediction project, so object-detection fields such as mAP and image size do not apply. This project uses the non-detection exception documented in `docs/workflow.md`.

`Pearson` is the correlation between measured and predicted trait values. Higher is better. `MSE` is mean squared prediction error. Lower is better.

| Run | Date | Model | Training -> Evaluation | Samples | SNPs | Repeats | Seed | Pearson Mean | Pearson SD | Spearman Mean | MSE Mean | Paper Reference | Notes |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| brix-gblup-001 | 2026-11-23 | GBLUP | 2022 -> 2022 | 1,935 | 1,822 | 10 | 42 | 0.4024 | 0.0327 | - | - | 0.41 | Within-year 80/20 splits; close reproduction |
| brix-gblup-002 | 2026-11-23 | GBLUP | 2021 -> 2022 | 1,019 | 1,822 | 10 | 42 | 0.3327 | 0.0677 | 0.2876 | 4.2978 | 0.35 | Samples matched across years by plant ID |
| brix-gblup-003 | 2026-11-26 | GBLUP + year fixed effect | 2020–2022 -> 2022 | 2,960 | 1,822 | 10 | 42 | 0.4201 | 0.0457 | 0.4118 | 4.1328 | 0.59 | 1,935 evaluation plants; paper value not reproduced under ID-safe split |
| brix-gblup-004 | 2026-11-26 | GBLUP | 2020–2022 mean -> mean | 2,960 | 1,822 | 10 | 42 | 0.4558 | 0.0320 | 0.4401 | 3.0580 | 0.46 | Author 1000-repeat mean 0.4555; close reproduction |
| acidity-gblup-001 | 2026-11-27 | GBLUP | 2022 -> 2022 | 1,894 | 1,822 | 10 | 42 | 0.4613 | 0.0269 | 0.4672 | 0.0452 | 0.4710 | Close reproduction |
| acidity-gblup-002 | 2026-11-27 | GBLUP | 2021 -> 2022 | 979 | 1,822 | 10 | 42 | 0.3749 | 0.0362 | 0.3789 | 0.0528 | 0.3554 | ID-matched samples; close reproduction |
| acidity-gblup-003 | 2026-11-27 | GBLUP + year fixed effect | 2020–2022 -> 2022 | 2,937 | 1,822 | 10 | 42 | 0.5044 | 0.0338 | 0.5193 | 0.0431 | 0.6449 | 1,894 evaluation plants; author split leakage confirmed |
| acidity-gblup-004 | 2026-11-27 | GBLUP | 2020–2022 mean -> mean | 2,937 | 1,822 | 10 | 42 | 0.5462 | 0.0229 | 0.5657 | 0.0296 | 0.5624 | Close reproduction |
| ph-gblup-001 | 2026-11-27 | GBLUP | 2022 -> 2022 | 1,911 | 1,822 | 10 | 42 | 0.4568 | 0.0559 | 0.4591 | 0.1285 | 0.4594 | Close reproduction |
| ph-gblup-002 | 2026-11-27 | GBLUP | 2021 -> 2022 | 1,004 | 1,822 | 10 | 42 | 0.3809 | 0.0464 | 0.3867 | 0.2274 | 0.3871 | ID-matched samples; close reproduction |
| ph-gblup-003 | 2026-11-27 | GBLUP + year fixed effect | 2020–2022 -> 2022 | 2,955 | 1,822 | 10 | 42 | 0.4824 | 0.0441 | 0.4859 | 0.1438 | 0.6082 | 1,911 evaluation plants; author split leakage confirmed |
| ph-gblup-004 | 2026-11-27 | GBLUP | 2020–2022 mean -> mean | 2,955 | 1,822 | 10 | 42 | 0.5596 | 0.0343 | 0.5650 | 0.1422 | 0.5685 | Close reproduction |
| ratio-gblup-001 | 2026-11-27 | GBLUP | 2022 -> 2022 | 1,907 | 1,822 | 10 | 42 | 0.4634 | 0.0366 | 0.4760 | 218.6009 | - | Local supplemental result; author 1000-repeat reference unavailable |
| ratio-gblup-002 | 2026-11-27 | GBLUP | 2021 -> 2022 | 999 | 1,822 | 10 | 42 | 0.3713 | 0.0577 | 0.3821 | 245.1579 | - | ID-matched local supplemental result |
| ratio-gblup-003 | 2026-11-27 | GBLUP + year fixed effect | 2020–2022 -> 2022 | 2,954 | 1,822 | 10 | 42 | 0.4993 | 0.0353 | 0.5020 | 211.8349 | 0.5992 | Author split leakage confirmed |
| ratio-gblup-004 | 2026-11-27 | GBLUP | 2020–2022 mean -> mean | 2,954 | 1,822 | 10 | 42 | 0.5725 | 0.0318 | 0.5741 | 158.7508 | 0.4960 | Author SD 0.1013; point estimate differs but lies within one SD |
| fruit-mass-gblup-001 | 2026-11-27 | GBLUP | 2022 -> 2022 | 1,846 | 1,822 | 10 | 42 | 0.5973 | 0.0416 | 0.5421 | 84.2294 | 0.5930 | Close reproduction |
| fruit-mass-gblup-002 | 2026-11-27 | GBLUP | 2021 -> 2022 | 969 | 1,822 | 10 | 42 | 0.5612 | 0.0434 | 0.4795 | 90.8891 | - | ID-matched local supplemental result |
| fruit-mass-gblup-003 | 2026-11-27 | GBLUP + year fixed effect | 2020–2022 -> 2022 | 2,945 | 1,822 | 10 | 42 | 0.6317 | 0.0406 | 0.5919 | 79.3455 | 0.7193 | Author split leakage confirmed |
| fruit-mass-gblup-004 | 2026-11-27 | GBLUP | 2020–2022 mean -> mean | 2,945 | 1,822 | 10 | 42 | 0.6666 | 0.0143 | 0.6220 | 66.1570 | 0.6624 | Close reproduction |
| height-gblup-001 | 2026-11-28 | GBLUP | 2022 -> 2022 | 3,830 | 1,822 | 10 | 42 | 0.5897 | 0.0185 | 0.5839 | 332.9831 | 0.5668 | Close reproduction |
| height-gblup-002 | 2026-11-28 | GBLUP | 2021 -> 2022 | 3,604 | 1,822 | 10 | 42 | 0.4780 | 0.0305 | 0.4754 | 582.6515 | 0.4754 | ID-matched; close reproduction |
| height-gblup-003 | 2026-11-28 | GBLUP + year fixed effect | available years -> 2022 | 3,838 | 1,822 | 10 | 42 | 0.6294 | 0.0166 | 0.6226 | 365.6808 | 0.6860 | Only 2021–2022 available; author split leakage confirmed |
| height-gblup-004 | 2026-11-28 | GBLUP | available-years mean -> mean | 3,838 | 1,822 | 10 | 42 | 0.5906 | 0.0104 | 0.5848 | 258.8781 | 0.5845 | Close reproduction |
| bloom50-gblup-001 | 2026-11-28 | GBLUP | 2022 -> 2022 | 1,731 | 1,822 | 10 | 42 | 0.5720 | 0.0293 | 0.5739 | 41.7525 | 0.5825 | Close reproduction |
| bloom50-gblup-002 | 2026-11-28 | GBLUP | 2021 -> 2022 | 1,155 | 1,822 | 10 | 42 | 0.5351 | 0.0512 | 0.5072 | 63.0722 | 0.4589 | ID-matched; not close |
| bloom50-gblup-003 | 2026-11-28 | GBLUP + year fixed effect | available years -> 2022 | 3,145 | 1,822 | 10 | 42 | 0.5730 | 0.0280 | 0.5564 | 50.1075 | 0.5793 | Close; author split leakage still present |
| bloom50-gblup-004 | 2026-11-28 | GBLUP | available-years mean -> mean | 3,145 | 1,822 | 10 | 42 | 0.4981 | 0.0213 | 0.4588 | 22.0561 | 0.4789 | Close reproduction |
| bloom5-gblup-001 | 2026-11-28 | GBLUP | 2022 -> 2022 | 2,043 | 1,822 | 10 | 42 | 0.4963 | 0.0364 | 0.4889 | 29.1852 | 0.4889 | Close reproduction |
| bloom5-gblup-002 | 2026-11-28 | GBLUP | 2021 -> 2022 | 859 | 1,822 | 10 | 42 | 0.3178 | 0.0765 | 0.1747 | 36.6741 | 0.3708 | ID-matched; not close |
| bloom5-gblup-003 | 2026-11-28 | GBLUP + year fixed effect | available years -> 2022 | 2,715 | 1,822 | 10 | 42 | 0.4862 | 0.0428 | 0.4902 | 32.5530 | 0.6674 | Author split leakage confirmed |
| bloom5-gblup-004 | 2026-11-28 | GBLUP | available-years mean -> mean | 2,715 | 1,822 | 10 | 42 | 0.4821 | 0.0334 | 0.4810 | 21.3304 | 0.4734 | Close reproduction |
| bloom95-gblup-001 | 2026-11-28 | GBLUP | 2022 -> 2022 | 3,695 | 1,822 | 10 | 42 | 0.4474 | 0.0442 | 0.3567 | 27.2822 | 0.4572 | Close reproduction |
| bloom95-gblup-002 | 2026-11-28 | GBLUP | 2021 -> 2022 | 3,093 | 1,822 | 10 | 42 | 0.2800 | 0.0580 | 0.2267 | 76.2001 | 0.2730 | ID-matched; close reproduction |
| bloom95-gblup-003 | 2026-11-28 | GBLUP + year fixed effect | available years -> 2022 | 3,826 | 1,822 | 10 | 42 | 0.4267 | 0.0382 | 0.3461 | 41.7785 | 0.43 (1 repeat) | Author split leakage present; metric close |
| bloom95-gblup-004 | 2026-11-28 | GBLUP | available-years mean -> mean | 3,826 | 1,822 | 10 | 42 | 0.5286 | 0.0185 | 0.4711 | 21.1475 | 0.5194 | Close reproduction |
| bloom-duration-gblup-001 | 2026-11-29 | GBLUP | 2022 -> 2022 | 2,036 | 1,822 | 10 | 42 | 0.3981 | 0.0268 | 0.3934 | 33.2499 | 0.4076 | Close reproduction |
| bloom-duration-gblup-002 | 2026-11-29 | GBLUP | 2021 -> 2022 | 780 | 1,822 | 10 | 42 | -0.0765 | 0.0581 | -0.1095 | 122.7261 | -0.0230 | Both indicate no useful cross-year prediction |
| bloom-duration-gblup-003 | 2026-11-29 | GBLUP + year fixed effect | available years -> 2022 | 2,584 | 1,822 | 10 | 42 | 0.3492 | 0.0413 | 0.3383 | 49.8689 | 0.57 (1 repeat) | Author split leakage confirmed; limited reference |
| bloom-duration-gblup-004 | 2026-11-29 | GBLUP | available-years mean -> mean | 2,584 | 1,822 | 10 | 42 | 0.2609 | 0.0307 | 0.2773 | 37.6287 | 0.29 (1 repeat) | Close to limited author reference |
| ripe50-gblup-001 | 2026-11-29 | GBLUP | 2022 -> 2022 | 3,307 | 1,822 | 10 | 42 | 0.7415 | 0.0202 | 0.7232 | 57.3178 | 0.7379 | Close reproduction |
| ripe50-gblup-002 | 2026-11-29 | GBLUP | 2021 -> 2022 | 2,021 | 1,822 | 10 | 42 | 0.6499 | 0.0318 | 0.6710 | 122.9470 | 0.6516 | Close reproduction |
| ripe50-gblup-003 | 2026-11-29 | GBLUP + year fixed effect | 2020–2022 -> 2022 | 3,662 | 1,822 | 10 | 42 | 0.7405 | 0.0164 | 0.7217 | 75.1820 | 0.7949 | Author split leakage confirmed |
| ripe50-gblup-004 | 2026-11-29 | GBLUP | 2020–2022 mean -> mean | 3,662 | 1,822 | 10 | 42 | 0.7333 | 0.0242 | 0.7019 | 48.0984 | 0.7365 | Close reproduction |
| ripe5-gblup-001 | 2026-11-29 | GBLUP | 2022 -> 2022 | 3,379 | 1,822 | 10 | 42 | 0.7312 | 0.0207 | 0.6916 | 35.0075 | 0.7346 | Close reproduction |
| ripe5-gblup-002 | 2026-11-29 | GBLUP | 2021 -> 2022 | 823 | 1,822 | 10 | 42 | 0.6928 | 0.0351 | 0.6749 | 44.8751 | 0.7062 | ID-matched; close reproduction |
| ripe5-gblup-003 | 2026-11-29 | GBLUP + year fixed effect | available years -> 2022 | 3,479 | 1,822 | 10 | 42 | 0.7306 | 0.0226 | 0.6866 | 35.0765 | 0.8016 | Author split leakage confirmed |
| ripe5-gblup-004 | 2026-11-29 | GBLUP | available-years mean -> mean | 3,479 | 1,822 | 10 | 42 | 0.7742 | 0.0111 | 0.7293 | 31.3350 | 0.7661 | Close reproduction |
| ripe95-gblup-001 | 2026-11-29 | GBLUP | 2022 -> 2022 | 2,957 | 1,822 | 10 | 42 | 0.6498 | 0.0220 | 0.6266 | 88.5593 | 0.6383 | Close reproduction |
| ripe95-gblup-002 | 2026-11-29 | GBLUP | 2021 -> 2022 | 1,703 | 1,822 | 10 | 42 | 0.3331 | 0.0488 | 0.3154 | 250.1187 | 0.3463 | ID-matched; close reproduction |
| ripe95-gblup-003 | 2026-11-29 | GBLUP + year fixed effect | 2020–2022 -> 2022 | 3,318 | 1,822 | 10 | 42 | 0.6211 | 0.0228 | 0.5988 | 140.8026 | 0.7072 | Author split leakage confirmed |
| ripe95-gblup-004 | 2026-11-29 | GBLUP | 2020–2022 mean -> mean | 3,318 | 1,822 | 10 | 42 | 0.6477 | 0.0180 | 0.6272 | 87.5192 | 0.6479 | Close reproduction |
| ripe-duration-gblup-001 | 2026-11-29 | GBLUP | 2022 -> 2022 | 2,844 | 1,822 | 10 | 42 | 0.4343 | 0.0358 | 0.4490 | 82.3057 | 0.4513 | Close reproduction |
| ripe-duration-gblup-002 | 2026-11-29 | GBLUP | 2021 -> 2022 | 368 | 1,822 | 10 | 42 | 0.1902 | 0.1281 | 0.1542 | 85.9875 | 0.2662 | ID-matched; not close |
| ripe-duration-gblup-003 | 2026-11-29 | GBLUP + year fixed effect | available years -> 2022 | 2,944 | 1,822 | 10 | 42 | 0.4336 | 0.0321 | 0.4459 | 82.5438 | 0.59 (1 repeat) | Author split leakage confirmed; limited reference |
| ripe-duration-gblup-004 | 2026-11-29 | GBLUP | available-years mean -> mean | 2,944 | 1,822 | 10 | 42 | 0.4504 | 0.0188 | 0.4638 | 77.2106 | 0.46 (1 repeat) | Close; limited reference |
| ripe05toRipe50-gblup-001 | 2026-11-29 | GBLUP | 2022 -> 2022 | 3,179 | 1,822 | 10 | 42 | 0.3984 | 0.0301 | 0.3470 | 31.8010 | 0.4007 | Close reproduction |
| ripe05toRipe50-gblup-002 | 2026-11-29 | GBLUP | 2021 -> 2022 | 442 | 1,822 | 10 | 42 | 0.2002 | 0.0824 | 0.2062 | 47.6953 | 0.3424 / 0.2263 | Two author configurations published; close to the lower one |
| ripe05toRipe50-gblup-003 | 2026-11-29 | GBLUP + year fixed effect | available years -> 2022 | 3,289 | 1,822 | 10 | 42 | 0.3976 | 0.0258 | 0.3478 | 31.8798 | 0.5368 | Author split leakage confirmed |
| ripe05toRipe50-gblup-004 | 2026-11-29 | GBLUP | available-years mean -> mean | 3,289 | 1,822 | 10 | 42 | 0.3557 | 0.0367 | 0.3371 | 29.6998 | 0.3824 | Close reproduction |
| ripe50toRipe95-gblup-001 | 2026-11-29 | GBLUP | 2022 -> 2022 | 2,797 | 1,822 | 10 | 42 | 0.4307 | 0.0358 | 0.4157 | 65.2686 | 0.4309 | Close reproduction |
| ripe50toRipe95-gblup-002 | 2026-11-29 | GBLUP | 2021 -> 2022 | 1,226 | 1,822 | 10 | 42 | -0.1079 | 0.0390 | -0.1232 | 104.3105 | -0.0812 | Close; no useful prediction in either result |
| ripe50toRipe95-gblup-003 | 2026-11-29 | GBLUP + year fixed effect | 2020–2022 -> 2022 | 3,153 | 1,822 | 10 | 42 | 0.3549 | 0.0412 | 0.3404 | 73.8527 | 0.54 (1 repeat) | Author split leakage confirmed; limited reference |
| ripe50toRipe95-gblup-004 | 2026-11-29 | GBLUP | 2020–2022 mean -> mean | 3,153 | 1,822 | 10 | 42 | 0.3582 | 0.0362 | 0.3523 | 49.8030 | 0.38 (1 repeat) | Close; limited reference |
| bloom50ToRipe50-gblup-001 | 2026-11-29 | GBLUP | 2022 -> 2022 | 1,475 | 1,822 | 10 | 42 | 0.5817 | 0.0427 | 0.5787 | 85.7467 | 0.5763 | Close reproduction |
| bloom50ToRipe50-gblup-002 | 2026-11-29 | GBLUP | 2021 -> 2022 | 661 | 1,822 | 10 | 42 | 0.5280 | 0.0526 | 0.5195 | 97.7815 | 0.5360 | Close reproduction |
| bloom50ToRipe50-gblup-003 | 2026-11-29 | GBLUP + year fixed effect | available years -> 2022 | 2,499 | 1,822 | 10 | 42 | 0.5700 | 0.0554 | 0.5618 | 90.7381 | 0.73 (1 repeat) | Author split leakage confirmed; limited reference |
| bloom50ToRipe50-gblup-004 | 2026-11-29 | GBLUP | available-years mean -> mean | 2,499 | 1,822 | 10 | 42 | 0.6325 | 0.0168 | 0.6036 | 68.2190 | 0.67 (1 repeat) | Close; limited reference |
| bloom95ToRipe05-gblup-001 | 2026-11-29 | GBLUP | 2022 -> 2022 | 3,336 | 1,822 | 10 | 42 | 0.6104 | 0.0231 | 0.5765 | 54.7260 | 0.6160 | Close reproduction |
| bloom95ToRipe05-gblup-002 | 2026-11-29 | GBLUP | 2021 -> 2022 | 703 | 1,822 | 10 | 42 | 0.5362 | 0.0618 | 0.5418 | 80.9609 | 0.5660 | Close reproduction |
| bloom95ToRipe05-gblup-003 | 2026-11-29 | GBLUP + year fixed effect | available years -> 2022 | 3,424 | 1,822 | 10 | 42 | 0.6097 | 0.0226 | 0.5788 | 56.3766 | 0.68 (1 repeat) | Author split leakage confirmed; limited reference |
| bloom95ToRipe05-gblup-004 | 2026-11-29 | GBLUP | available-years mean -> mean | 3,424 | 1,822 | 10 | 42 | 0.6374 | 0.0223 | 0.6166 | 51.8119 | 0.62 (1 repeat) | Close; limited reference |

Detailed repeat-level metrics and predictions are committed under [`tables/`](tables/).
