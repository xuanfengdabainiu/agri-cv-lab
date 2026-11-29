# Blueberry Fruit-Trait Genomic Prediction

## Goal

Reproduce the paper's genomic-prediction experiments for blueberry fruit quality and ripening traits using SNP genotype data.

The completed phases cover the core fruit-quality group, fruit mass, plant height, the selected bloom-timing traits, the ripening-timing group, and the four derived phenology intervals. Every selected genomic-prediction trait in the paper is now reproduced, and the final summary is written.

## Paper

- Title: Genomic prediction enables selection for improved fruit ripening traits in northern highbush blueberry (Vaccinium corymbosum L.) breeding populations
- DOI: https://doi.org/10.1093/g3journal/jkag271
- Code and data: https://github.com/lilyhislop/BlueberryGenomicSelection_USDA-BI
- Local data path: `D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction`
- Local run path: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction`

## Status

`done`

All 18 selected traits are complete across the four prediction modes, and the scope statement is in [`results/final-reproduction-summary.md`](results/final-reproduction-summary.md). GWAS is excluded from this project's scope by decision.

## Progress

1. Minimal phenotype, genotype, and author-code inputs are prepared.
2. Four Brix prediction setups are complete with saved splits and outputs.
3. Titratable acidity is complete with four prediction setups.
4. pH is complete with four prediction setups.
5. Brix-to-acidity ratio is complete with four prediction setups.
6. The author's three-year fixed-effect split has been audited for all four core fruit-quality traits.
7. Fruit mass is complete with four prediction setups.
8. Plant height is complete with four prediction setups.
9. Bloom 50% timing is complete with four prediction setups.
10. Bloom 5% timing is complete with four prediction setups.
11. Bloom 95% timing and bloom duration are complete.
12. Ripening 50% is complete with four prediction setups.
13. Ripening 5% is complete with four prediction setups.
14. Ripening 95% is complete with four prediction setups.
15. Ripening duration is complete with four prediction setups.
16. The author's three-year fixed-effect split has been audited for every selected trait.
17. The four interval traits are complete with four prediction setups each.
18. The author's three-year fixed-effect split has been audited for all 18 traits, and every one shows the same 2022-target leakage.
19. GWAS is excluded from this project's scope by decision.
20. The final reproduction summary is written.

## Quick Start

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_brix_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-gblup-seed42 `
  10 42
```

See [`scripts/README.md`](scripts/README.md) for the inspection command and output descriptions.

## Brix Results

- Data inspection: [`results/data-inspection.md`](results/data-inspection.md)
- Brix GBLUP baseline: [`results/reports/brix-baseline.md`](results/reports/brix-baseline.md)
- 2021-to-2022 prediction: [`results/reports/brix-cross-year.md`](results/reports/brix-cross-year.md)
- Three-year model and split audit: [`results/reports/brix-three-year-fixed.md`](results/reports/brix-three-year-fixed.md)
- Three-year averaged Brix: [`results/reports/brix-three-year-average.md`](results/reports/brix-three-year-average.md)
- Current experiment summary: [`results/experiment-summary.md`](results/experiment-summary.md)
- Experiment metrics: [`results/metrics.md`](results/metrics.md)
- Repeat-level metrics and predictions: [`results/tables/`](results/tables/)
- Mean predictive ability: **0.4024**, close to the paper's approximately **0.41** result for its 2022 training set.
- ID-matched 2021-to-2022 predictive ability: **0.3327**, close to the paper's approximately **0.35** result.
- ID-safe three-year predictive ability: **0.4201**, below the paper's approximately **0.59**; the author split audit found direct 2022-target leakage.
- Three-year averaged predictive ability: **0.4558**, closely matching the author's 1000-repeat **0.4555** and paper's rounded **0.46**.

## Final Summary

- Scope, method, outcome, and the complete 18-trait by 4-mode table: [`results/final-reproduction-summary.md`](results/final-reproduction-summary.md)
- Three of the four modes reproduce the paper closely. The three-year fixed-effect mode does not, because the author's public design matrix keeps the 2022 target in training for 54 to 307 test-labelled plants per trait.

## Acidity Results

- Phase report: [`results/reports/acidity.md`](results/reports/acidity.md)
- 2022 -> 2022 Pearson: **0.4613** vs author **0.4710**
- 2021 -> 2022 Pearson: **0.3749** vs author **0.3554**
- ID-safe three-year fixed Pearson: **0.5044** vs author **0.6449**
- Three-year average Pearson: **0.5462** vs author **0.5624**

## pH Results

- Phase report: [`results/reports/ph.md`](results/reports/ph.md)
- 2022 -> 2022 Pearson: **0.4568** vs author **0.4594**
- 2021 -> 2022 Pearson: **0.3809** vs author **0.3871**
- ID-safe three-year fixed Pearson: **0.4824** vs author **0.6082**
- Three-year average Pearson: **0.5596** vs author **0.5685**

## Brix-to-Acidity Ratio Results

- Phase report: [`results/reports/ratio.md`](results/reports/ratio.md)
- 2022 -> 2022 Pearson: **0.4634**; author 1000-repeat reference unavailable
- 2021 -> 2022 Pearson: **0.3713**; author 1000-repeat reference unavailable
- ID-safe three-year fixed Pearson: **0.4993** vs author **0.5992**
- Three-year average Pearson: **0.5725** vs author **0.4960**; author SD **0.1013**

## Fruit Mass Results

- Phase report: [`results/reports/fruit-mass.md`](results/reports/fruit-mass.md)
- 2022 -> 2022 Pearson: **0.5973** vs author **0.5930**
- 2021 -> 2022 Pearson: **0.5612**; author 1000-repeat reference unavailable
- ID-safe three-year fixed Pearson: **0.6317** vs author **0.7193**
- Three-year average Pearson: **0.6666** vs author **0.6624**

## Plant Height Results

- Phase report: [`results/reports/height.md`](results/reports/height.md)
- 2022 -> 2022 Pearson: **0.5897** vs author **0.5668**
- 2021 -> 2022 Pearson: **0.4780** vs author **0.4754**
- ID-safe fixed-effect Pearson: **0.6294** vs author 10-repeat **0.6860**
- Available-years average Pearson: **0.5906** vs author **0.5845**

## Bloom 50% Results

- Phase report: [`results/reports/bloom50.md`](results/reports/bloom50.md)
- 2022 -> 2022 Pearson: **0.5720** vs author **0.5825**
- 2021 -> 2022 Pearson: **0.5351** vs author **0.4589**
- ID-safe fixed-effect Pearson: **0.5730** vs author **0.5793**
- Available-years average Pearson: **0.4981** vs author **0.4789**

## Bloom 5% Results

- Phase report: [`results/reports/bloom5.md`](results/reports/bloom5.md)
- 2022 -> 2022 Pearson: **0.4963** vs author **0.4889**
- 2021 -> 2022 Pearson: **0.3178** vs author **0.3708**
- ID-safe fixed-effect Pearson: **0.4862** vs author **0.6674**
- Available-years average Pearson: **0.4821** vs author **0.4734**

## Bloom 95% Results

- Phase report: [`results/reports/bloom95.md`](results/reports/bloom95.md)
- 2022 -> 2022 Pearson: **0.4474** vs author **0.4572**
- 2021 -> 2022 Pearson: **0.2800** vs author **0.2730**
- ID-safe fixed-effect Pearson: **0.4267** vs author one-repeat **0.43**
- Available-years average Pearson: **0.5286** vs author **0.5194**

## Bloom Duration Results

- Phase report: [`results/reports/bloom-duration.md`](results/reports/bloom-duration.md)
- 2022 -> 2022 Pearson: **0.3981** vs author **0.4076**
- 2021 -> 2022 Pearson: **-0.0765** vs author **-0.0230**
- ID-safe fixed-effect Pearson: **0.3492** vs author one-repeat **0.57**
- Available-years average Pearson: **0.2609** vs author one-repeat **0.29**

## Ripening 50% Results

- Phase report: [`results/reports/ripe50.md`](results/reports/ripe50.md)
- 2022 -> 2022 Pearson: **0.7415** vs author **0.7379**
- 2021 -> 2022 Pearson: **0.6499** vs author **0.6516**
- ID-safe fixed-effect Pearson: **0.7405** vs author **0.7949**
- Three-year average Pearson: **0.7333** vs author **0.7365**

## Ripening 5% Results

- Phase report: [`results/reports/ripe5.md`](results/reports/ripe5.md)
- 2022 -> 2022 Pearson: **0.7312** vs author **0.7346**
- 2021 -> 2022 Pearson: **0.6928** vs author **0.7062**
- ID-safe fixed-effect Pearson: **0.7306** vs author **0.8016**
- Available-years average Pearson: **0.7742** vs author **0.7661**

## Ripening 95% Results

- Phase report: [`results/reports/ripe95.md`](results/reports/ripe95.md)
- 2022 -> 2022 Pearson: **0.6498** vs author **0.6383**
- 2021 -> 2022 Pearson: **0.3331** vs author **0.3463**
- ID-safe fixed-effect Pearson: **0.6211** vs author **0.7072**
- Three-year average Pearson: **0.6477** vs author **0.6479**

## Ripening Duration Results

- Phase report: [`results/reports/ripe-duration.md`](results/reports/ripe-duration.md)
- 2022 -> 2022 Pearson: **0.4343** vs author **0.4513**
- 2021 -> 2022 Pearson: **0.1902** vs author **0.2662**
- ID-safe fixed-effect Pearson: **0.4336** vs author one-repeat **0.59**
- Available-years average Pearson: **0.4504** vs author one-repeat **0.46**

## Ripening 5% to 50% Interval Results

- Phase report: [`results/reports/ripe05toRipe50.md`](results/reports/ripe05toRipe50.md)
- 2022 -> 2022 Pearson: **0.3984** vs author **0.4007**
- 2021 -> 2022 Pearson: **0.2002** vs author **0.3424 / 0.2263** (two published configurations)
- ID-safe fixed-effect Pearson: **0.3976** vs author **0.5368**
- Available-years average Pearson: **0.3557** vs author **0.3824**

## Ripening 50% to 95% Interval Results

- Phase report: [`results/reports/ripe50toRipe95.md`](results/reports/ripe50toRipe95.md)
- 2022 -> 2022 Pearson: **0.4307** vs author **0.4309**
- 2021 -> 2022 Pearson: **-0.1079** vs author **-0.0812**
- ID-safe fixed-effect Pearson: **0.3549** vs author one-repeat **0.54**
- Three-year average Pearson: **0.3582** vs author one-repeat **0.38**

## Bloom 50% to Ripening 50% Interval Results

- Phase report: [`results/reports/bloom50ToRipe50.md`](results/reports/bloom50ToRipe50.md)
- 2022 -> 2022 Pearson: **0.5817** vs author **0.5763**
- 2021 -> 2022 Pearson: **0.5280** vs author **0.5360**
- ID-safe fixed-effect Pearson: **0.5700** vs author one-repeat **0.73**
- Available-years average Pearson: **0.6325** vs author one-repeat **0.67**

## Bloom 95% to Ripening 5% Interval Results

- Phase report: [`results/reports/bloom95ToRipe05.md`](results/reports/bloom95ToRipe05.md)
- 2022 -> 2022 Pearson: **0.6104** vs author **0.6160**
- 2021 -> 2022 Pearson: **0.5362** vs author **0.5660**
- ID-safe fixed-effect Pearson: **0.6097** vs author one-repeat **0.68**
- Available-years average Pearson: **0.6374** vs author one-repeat **0.62**

## Results Layout

The `results/` folder is organised by purpose. See [`results/README.md`](results/README.md) for the full index.

```text
results/
|- README.md                    index of everything below
|- metrics.md                   canonical table, one row per experiment
|- final-reproduction-summary.md project conclusion
|- experiment-summary.md        running summary
|- data-inspection.md           input check
|- reports/                     one report per trait
|- tables/<trait>/              our repeat-level metrics, predictions, assignments
|- audits/                      split audit per trait
|- reference/<trait>/           the author's published outputs
`- figures/
```

## Repository Rules

- Keep downloaded data under `D:\science-data\datasets`.
- Keep generated runs under `D:\science-data\runs`.
- Commit small CSV result tables so experiments can be reviewed from GitHub.
- Do not commit the full upstream repository or large generated files.
- Update `reproduction-log.md` and `results/metrics.md` for every run.
