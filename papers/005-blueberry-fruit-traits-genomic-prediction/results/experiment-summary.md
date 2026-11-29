# Experiment Summary

## Reproduction Status

Status: `done`. All 18 selected traits are reproduced across the four prediction modes, and the scope statement for the project is recorded in [`final-reproduction-summary.md`](final-reproduction-summary.md). GWAS is out of scope by decision.

Three of four Brix experiments closely reproduce the paper. The corrected three-year fixed-effect experiment reproduces heritability but not predictive ability; an audit of the author's public split shows direct 2022-target leakage for 196 test-labelled plant IDs.

| Run | Training -> Evaluation | Reproduced Pearson | Paper Reference | Difference | Status |
|---|---|---:|---:|---:|---|
| brix-gblup-001 | 2022 -> 2022 | 0.4024 | 0.41 | -0.0076 | close |
| brix-gblup-002 | 2021 -> 2022 | 0.3327 | 0.35 | -0.0173 | close |
| brix-gblup-003 | 2020–2022 -> 2022, year fixed | 0.4201 | 0.59 | -0.1699 | not reproduced under ID-safe split |
| brix-gblup-004 | 2020–2022 mean -> mean | 0.4558 | 0.46 | -0.0042 | close |

Three of four acidity experiments also closely reproduce the author outputs. The fixed-effect mismatch has the same split problem.

| Run | Training -> Evaluation | Reproduced Pearson | Author Reference | Difference | Status |
|---|---|---:|---:|---:|---|
| acidity-gblup-001 | 2022 -> 2022 | 0.4613 | 0.4710 | -0.0097 | close |
| acidity-gblup-002 | 2021 -> 2022 | 0.3749 | 0.3554 | +0.0194 | close |
| acidity-gblup-003 | 2020–2022 -> 2022, year fixed | 0.5044 | 0.6449 | -0.1405 | not reproduced under ID-safe split |
| acidity-gblup-004 | 2020–2022 mean -> mean | 0.5462 | 0.5624 | -0.0162 | close |

Three of four pH experiments closely reproduce the author outputs. The fixed-effect mismatch again follows the leaky author split.

| Run | Training -> Evaluation | Reproduced Pearson | Author Reference | Difference | Status |
|---|---|---:|---:|---:|---|
| ph-gblup-001 | 2022 -> 2022 | 0.4568 | 0.4594 | -0.0026 | close |
| ph-gblup-002 | 2021 -> 2022 | 0.3809 | 0.3871 | -0.0063 | close |
| ph-gblup-003 | 2020–2022 -> 2022, year fixed | 0.4824 | 0.6082 | -0.1258 | not reproduced under ID-safe split |
| ph-gblup-004 | 2020–2022 mean -> mean | 0.5596 | 0.5685 | -0.0089 | close |

The ratio phase has two author-referenced modes and two local supplemental modes.

| Run | Training -> Evaluation | Reproduced Pearson | Author Reference | Difference | Status |
|---|---|---:|---:|---:|---|
| ratio-gblup-001 | 2022 -> 2022 | 0.4634 | - | - | local supplemental |
| ratio-gblup-002 | 2021 -> 2022 | 0.3713 | - | - | local supplemental |
| ratio-gblup-003 | 2020–2022 -> 2022, year fixed | 0.4993 | 0.5992 | -0.0999 | not reproduced under ID-safe split |
| ratio-gblup-004 | 2020–2022 mean -> mean | 0.5725 | 0.4960 | +0.0765 | within broad author variability |

Fruit mass reproduces the two available non-leaky author references closely. The cross-year mode is a local supplemental result.

| Run | Training -> Evaluation | Reproduced Pearson | Author Reference | Difference | Status |
|---|---|---:|---:|---:|---|
| fruit-mass-gblup-001 | 2022 -> 2022 | 0.5973 | 0.5930 | +0.0044 | close |
| fruit-mass-gblup-002 | 2021 -> 2022 | 0.5612 | - | - | local supplemental |
| fruit-mass-gblup-003 | 2020–2022 -> 2022, year fixed | 0.6317 | 0.7193 | -0.0876 | not reproduced under ID-safe split |
| fruit-mass-gblup-004 | 2020–2022 mean -> mean | 0.6666 | 0.6624 | +0.0041 | close |

Plant height closely reproduces the clean author references. Only 2021 and 2022 height measurements are available.

| Run | Training -> Evaluation | Reproduced Pearson | Author Reference | Difference | Status |
|---|---|---:|---:|---:|---|
| height-gblup-001 | 2022 -> 2022 | 0.5897 | 0.5668 | +0.0229 | close |
| height-gblup-002 | 2021 -> 2022 | 0.4780 | 0.4754 | +0.0026 | close |
| height-gblup-003 | available years -> 2022, year fixed | 0.6294 | 0.6860 | -0.0566 | lower under ID-safe split |
| height-gblup-004 | available-years mean -> mean | 0.5906 | 0.5845 | +0.0061 | close |

Bloom-50% timing reproduces three author references closely; the ID-matched cross-year result is higher.

| Run | Training -> Evaluation | Reproduced Pearson | Author Reference | Difference | Status |
|---|---|---:|---:|---:|---|
| bloom50-gblup-001 | 2022 -> 2022 | 0.5720 | 0.5825 | -0.0105 | close |
| bloom50-gblup-002 | 2021 -> 2022 | 0.5351 | 0.4589 | +0.0763 | not close |
| bloom50-gblup-003 | available years -> 2022, year fixed | 0.5730 | 0.5793 | -0.0063 | close despite leaky author split |
| bloom50-gblup-004 | available-years mean -> mean | 0.4981 | 0.4789 | +0.0192 | close |

Bloom-5% timing reproduces the within-year and averaged references closely; cross-year and fixed-effect results are lower.

| Run | Training -> Evaluation | Reproduced Pearson | Author Reference | Difference | Status |
|---|---|---:|---:|---:|---|
| bloom5-gblup-001 | 2022 -> 2022 | 0.4963 | 0.4889 | +0.0075 | close |
| bloom5-gblup-002 | 2021 -> 2022 | 0.3178 | 0.3708 | -0.0530 | not close |
| bloom5-gblup-003 | available years -> 2022, year fixed | 0.4862 | 0.6674 | -0.1812 | not reproduced under ID-safe split |
| bloom5-gblup-004 | available-years mean -> mean | 0.4821 | 0.4734 | +0.0087 | close |

Bloom-95% reproduces all available references closely.

| Run | Training -> Evaluation | Reproduced Pearson | Author Reference | Difference | Status |
|---|---|---:|---:|---:|---|
| bloom95-gblup-001 | 2022 -> 2022 | 0.4474 | 0.4572 | -0.0098 | close |
| bloom95-gblup-002 | 2021 -> 2022 | 0.2800 | 0.2730 | +0.0070 | close |
| bloom95-gblup-003 | available years -> 2022, year fixed | 0.4267 | 0.43 (1 repeat) | -0.0033 | close; limited reference |
| bloom95-gblup-004 | available-years mean -> mean | 0.5286 | 0.5194 | +0.0092 | close |

Bloom duration has weak cross-year predictability. The fixed-effect author reference is limited to one repeat.

| Run | Training -> Evaluation | Reproduced Pearson | Author Reference | Difference | Status |
|---|---|---:|---:|---:|---|
| bloom-duration-gblup-001 | 2022 -> 2022 | 0.3981 | 0.4076 | -0.0095 | close |
| bloom-duration-gblup-002 | 2021 -> 2022 | -0.0765 | -0.0230 | -0.0535 | no useful prediction in either result |
| bloom-duration-gblup-003 | available years -> 2022, year fixed | 0.3492 | 0.57 (1 repeat) | -0.2208 | lower under ID-safe split |
| bloom-duration-gblup-004 | available-years mean -> mean | 0.2609 | 0.29 (1 repeat) | -0.0291 | close; limited reference |

## Interpretation

- The downloaded phenotype and SNP tables support stable GBLUP analysis.
- Cross-year prediction is harder than within-year prediction.
- Adding historical records gives only a small improvement over the 2022-only baseline when every selected 2022 target is correctly hidden.
- The paper's three-year predictive ability is sensitive to its record-level split and row-indexing implementation.
- The three-year heritability result is stable: reproduced 0.4927 versus approximately 0.49 in the paper.
- Averaging years gives a clean one-row-per-plant target and closely matches the author's 1000-repeat output.
- The acidity phase independently confirms that the author's three-year fixed-effect split can inflate predictive ability.
- The pH phase provides a third independent confirmation of the same fixed-effect split issue.
- The ratio phase provides a fourth confirmation of fixed-effect target leakage.
- Fruit mass provides a fifth confirmation of the fixed-effect split problem while closely reproducing the clean within-year and averaged setups.
- Plant height provides a sixth confirmation of the fixed-effect split problem.
- Bloom-50% provides a seventh confirmation that author test labels can retain 2022 targets, even though its corrected metric remains close.
- Bloom-5% provides an eighth confirmation of the same split problem.
- Bloom-95% and bloom duration extend the split audit to all selected bloom traits.
- The ripening group extends the split audit to all selected ripening traits: 118 test IDs for ripening 5%, 237 for ripening 95%, and 62 for ripening duration.
- Ripening 95% and ripening duration are the weakest traits so far, and both have cross-year results close to useless.
- The interval traits extend the split audit to all four derived phenology intervals: 54, 155, 94, and 78 test IDs for ripening 5% to 50%, ripening 50% to 95%, bloom 50% to ripening 50%, and bloom 95% to ripening 5%.
- The interval traits are among the closest reproductions in the project.
- Across the three clean modes, 50 of the 51 comparable modes land within 0.08 of the author value, while the fixed-effect mode is lower than the author reference in 18 of 18 traits.

## Next Scope

- The Brix prediction configurations are complete.
- The core fruit-quality group is complete.
- The selected bloom-timing group is complete.
- The ripening-timing group is complete.
- The interval-trait group is complete.
- Every selected genomic-prediction trait in the paper is now reproduced, and the final summary is written.
- GWAS is excluded from this project's scope by decision.

Ripening 50% reproduces three references closely; the fixed-effect result is lower under the ID-safe split.

| Run | Reproduced Pearson | Author Reference | Status |
|---|---:|---:|---|
| ripe50-gblup-001 | 0.7415 | 0.7379 | close |
| ripe50-gblup-002 | 0.6499 | 0.6516 | close |
| ripe50-gblup-003 | 0.7405 | 0.7949 | lower under ID-safe split |
| ripe50-gblup-004 | 0.7333 | 0.7365 | close |

Ripening 5% reproduces three references closely; the fixed-effect result is lower under the ID-safe split.

| Run | Reproduced Pearson | Author Reference | Status |
|---|---:|---:|---|
| ripe5-gblup-001 | 0.7312 | 0.7346 | close |
| ripe5-gblup-002 | 0.6928 | 0.7062 | close |
| ripe5-gblup-003 | 0.7306 | 0.8016 | lower under ID-safe split |
| ripe5-gblup-004 | 0.7742 | 0.7661 | close |

Ripening 95% reproduces three references closely; the fixed-effect result is lower under the ID-safe split.

| Run | Reproduced Pearson | Author Reference | Status |
|---|---:|---:|---|
| ripe95-gblup-001 | 0.6498 | 0.6383 | close |
| ripe95-gblup-002 | 0.3331 | 0.3463 | close |
| ripe95-gblup-003 | 0.6211 | 0.7072 | lower under ID-safe split |
| ripe95-gblup-004 | 0.6477 | 0.6479 | close |

Ripening duration reproduces the within-year and averaged references. Cross-year prediction is weak in both runs, and the fixed-effect author reference exists only as a single repeat.

| Run | Reproduced Pearson | Author Reference | Status |
|---|---:|---:|---|
| ripe-duration-gblup-001 | 0.4343 | 0.4513 | close |
| ripe-duration-gblup-002 | 0.1902 | 0.2662 | not close |
| ripe-duration-gblup-003 | 0.4336 | 0.59 (1 repeat) | lower under ID-safe split; limited reference |
| ripe-duration-gblup-004 | 0.4504 | 0.46 (1 repeat) | close; limited reference |

The four interval traits reproduce the author references most closely of any group in this project. Three of the four fixed-effect modes remain lower than the author reference under the ID-safe split.

| Run | Reproduced Pearson | Author Reference | Status |
|---|---:|---:|---|
| ripe05toRipe50-gblup-001 | 0.3984 | 0.4007 | close |
| ripe05toRipe50-gblup-002 | 0.2002 | 0.3424 / 0.2263 | close to the lower published configuration |
| ripe05toRipe50-gblup-003 | 0.3976 | 0.5368 | lower under ID-safe split |
| ripe05toRipe50-gblup-004 | 0.3557 | 0.3824 | close |
| ripe50toRipe95-gblup-001 | 0.4307 | 0.4309 | close |
| ripe50toRipe95-gblup-002 | -0.1079 | -0.0812 | no useful prediction in either result |
| ripe50toRipe95-gblup-003 | 0.3549 | 0.54 (1 repeat) | lower under ID-safe split; limited reference |
| ripe50toRipe95-gblup-004 | 0.3582 | 0.38 (1 repeat) | close; limited reference |
| bloom50ToRipe50-gblup-001 | 0.5817 | 0.5763 | close |
| bloom50ToRipe50-gblup-002 | 0.5280 | 0.5360 | close |
| bloom50ToRipe50-gblup-003 | 0.5700 | 0.73 (1 repeat) | lower under ID-safe split; limited reference |
| bloom50ToRipe50-gblup-004 | 0.6325 | 0.67 (1 repeat) | close; limited reference |
| bloom95ToRipe05-gblup-001 | 0.6104 | 0.6160 | close |
| bloom95ToRipe05-gblup-002 | 0.5362 | 0.5660 | close |
| bloom95ToRipe05-gblup-003 | 0.6097 | 0.68 (1 repeat) | lower under ID-safe split; limited reference |
| bloom95ToRipe05-gblup-004 | 0.6374 | 0.62 (1 repeat) | close; limited reference |

- Model improvements begin after the selected paper traits are reproduced.
