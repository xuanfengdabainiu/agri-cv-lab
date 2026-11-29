# Results Index

Every result of the paper 005 reproduction lives in this folder. It is organised by purpose: project-level documents at the top, one report per trait, and the supporting data separated by who produced it.

## Top-Level Files

| File | What it holds |
|---|---|
| [`metrics.md`](metrics.md) | The canonical table. One row per experiment, with samples, repeats, seed, Pearson, Spearman, MSE, the author reference, and the outcome note. Start here. |
| [`final-reproduction-summary.md`](final-reproduction-summary.md) | The project conclusion: scope, method, outcome by mode, the complete 18-trait by 4-mode table, and the split-leakage finding. |
| [`experiment-summary.md`](experiment-summary.md) | The running summary, kept up to date after every trait phase. |
| [`data-inspection.md`](data-inspection.md) | The first check of the downloaded phenotype, genotype, and environment inputs. |

## `reports/`

One Markdown report per trait, covering its four prediction modes, the author comparison, and the split audit.

| Trait | Report |
|---|---|
| Brix | [`brix-baseline.md`](reports/brix-baseline.md), [`brix-cross-year.md`](reports/brix-cross-year.md), [`brix-three-year-fixed.md`](reports/brix-three-year-fixed.md), [`brix-three-year-average.md`](reports/brix-three-year-average.md) |
| Titratable acidity | [`reports/acidity.md`](reports/acidity.md) |
| pH | [`reports/ph.md`](reports/ph.md) |
| Brix-to-acidity ratio | [`reports/ratio.md`](reports/ratio.md) |
| Fruit mass | [`reports/fruit-mass.md`](reports/fruit-mass.md) |
| Plant height | [`reports/height.md`](reports/height.md) |
| Bloom 50% | [`reports/bloom50.md`](reports/bloom50.md) |
| Bloom 5% | [`reports/bloom5.md`](reports/bloom5.md) |
| Bloom 95% | [`reports/bloom95.md`](reports/bloom95.md) |
| Bloom duration | [`reports/bloom-duration.md`](reports/bloom-duration.md) |
| Ripening 50% | [`reports/ripe50.md`](reports/ripe50.md) |
| Ripening 5% | [`reports/ripe5.md`](reports/ripe5.md) |
| Ripening 95% | [`reports/ripe95.md`](reports/ripe95.md) |
| Ripening duration | [`reports/ripe-duration.md`](reports/ripe-duration.md) |
| Ripening 5% to 50% | [`reports/ripe05toRipe50.md`](reports/ripe05toRipe50.md) |
| Ripening 50% to 95% | [`reports/ripe50toRipe95.md`](reports/ripe50toRipe95.md) |
| Bloom 50% to ripening 50% | [`reports/bloom50ToRipe50.md`](reports/bloom50ToRipe50.md) |
| Bloom 95% to ripening 5% | [`reports/bloom95ToRipe05.md`](reports/bloom95ToRipe05.md) |

Brix is the only trait documented per mode rather than per trait, because it was the first phase and each mode was produced by its own script.

## `tables/`

Our own result tables, one folder per trait. Each folder holds the repeat-level `metrics.csv`, `predictions.csv`, and `assignments.csv` for each prediction mode.

The four mode names are `within-2022`, `cross-year`, `3year-fixed`, and `3year-average`.

## `audits/`

The split audit for each trait: how many test-labelled plant IDs in the author's public three-year design matrix keep their 2022 target in the training data. One file per trait, named `<trait>-3year-design-audit.csv`.

## `reference/`

The author's own published outputs, one folder per trait: the per-mode metric tables and the public three-year design matrix. File names carry the number of author repeats, for example `within-2022-1000perm-metrics.csv` or `fixed-1perm-metrics.csv`.

## `figures/`

Result figures. Currently holds only the placeholder file.

## Note on the Brix Tables

The Brix tables were produced by the first-phase scripts, so their columns differ from the shared runner used for the other 17 traits. Brix metrics files carry only `Run`, `Seed`, `TrainN`, `TestN`, and `PredictiveAbility`, and its prediction files use mode-specific column names. The values are equivalent; the shape is not.
