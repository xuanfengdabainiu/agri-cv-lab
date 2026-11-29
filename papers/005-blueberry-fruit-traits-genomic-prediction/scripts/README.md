# Scripts

## Data inspection

Checks required columns, table sizes, Brix coverage, and sample overlap without fitting a model.

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\inspect_data.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\setup\data-inspection.csv
```

## Brix GBLUP baseline

Runs the prepared baseline with 10 repeated 80/20 train-test splits and seed 42.

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_brix_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-gblup-seed42 `
  10 42
```

This baseline was completed on 2026-11-23. See `results/brix-gblup-seed42.md`.

## 2021-to-2022 Brix prediction

Uses Brix measured in 2021 for training and Brix measured in 2022 for evaluation. Samples are explicitly aligned by `germplasmName` before splitting.

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_brix_2021_to_2022.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-2021-to-2022-seed42 `
  10 42
```

This experiment was completed on 2026-11-23. See `results/brix-2021-to-2022-seed42.md`.

## Three-year Brix model with year fixed effect

Uses all available 2020–2022 Brix records, hides selected 2022 records, and includes year as a fixed effect. Earlier records from a held-out plant remain available, matching the paper's repeated-record setup.

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_brix_3year_fixed.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-3year-fixed-seed42 `
  10 42
```

This experiment was completed on 2026-11-26. See `results/brix-3year-fixed-seed42.md`.

## Audit the author three-year design

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\audit_author_3year_design.R `
  papers\005-blueberry-fruit-traits-genomic-prediction\results\reference\author-3year-design-perm1.csv `
  papers\005-blueberry-fruit-traits-genomic-prediction\results\tables\author-3year-design-audit.csv
```

This audit was completed on 2026-11-26.

## Three-year averaged Brix

Calculates one mean Brix value per plant from 2020–2022, then runs 10 repeated 80/20 GBLUP splits.

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_brix_3year_average.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-3year-average-seed42 `
  10 42
```

This experiment was completed on 2026-11-26. See `results/brix-3year-average-seed42.md`.

## Reusable fruit-trait GBLUP runner

Runs one trait in one of four modes: `within-2022`, `cross-year`, `3year-fixed`, or `3year-average`.

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_trait_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  <output-dir> <long-trait> <2022-trait> <trait-slug> <mode> 10 42
```

Example trait arguments for acidity: `Acidity Acidity_2022 acidity`.

The four acidity modes were completed on 2026-11-27. See `results/acidity-reproduction.md`.

The four pH modes were completed on 2026-11-27 with trait arguments `pH pH_2022 ph`. See `results/ph-reproduction.md`.

The four ratio modes were completed on 2026-11-27 with trait arguments `Ratio Ratio_2022 ratio`. See `results/ratio-reproduction.md`.

The four fruit-mass modes were completed on 2026-11-27 with trait arguments `FruitMass FruitMass_2022 fruit-mass`. See `results/fruit-mass-reproduction.md`.

The four height modes were completed on 2026-11-28 with trait arguments `height height_2022 height`. See `results/height-reproduction.md`.

The four bloom-50% modes were completed on 2026-11-28 with trait arguments `bloom50per bloom50per_2022 bloom50`. See `results/bloom50-reproduction.md`.

The four bloom-5% modes were completed on 2026-11-28 with trait arguments `bloom5per bloom5per_2022 bloom5`. See `results/bloom5-reproduction.md`.

The four bloom-95% modes were completed on 2026-11-28 with trait arguments `bloom95per bloom95per_2022 bloom95`. See `results/bloom95-reproduction.md`.

The four bloom-duration modes completed across 2026-11-28 and 2026-11-29 with trait arguments `bloom05toBloom95 bloom05toBloom95_2022 bloom-duration`. See `results/bloom-duration-reproduction.md`.

The four ripening-50% modes were completed on 2026-11-29 with trait arguments `ripe50per ripe50per_2022 ripe50`. See `results/ripe50-reproduction.md`.

The four ripening-5% modes were completed on 2026-11-29 with trait arguments `ripe5per ripe5per_2022 ripe5`. See `results/ripe5-reproduction.md`.

The four ripening-95% modes were completed on 2026-11-29 with trait arguments `ripe95per ripe95per_2022 ripe95`. See `results/ripe95-reproduction.md`.

The four ripening-duration modes were completed on 2026-11-29 with trait arguments `ripe05toRipe95 ripe05toRipe95_2022 ripe-duration`. See `results/ripe-duration-reproduction.md`.

The four ripening 5% -> 50% interval modes were completed on 2026-11-29 with trait arguments `ripe05toRipe50 ripe05toRipe50_2022 ripe05toRipe50`. See `results/ripe05toRipe50-reproduction.md`.

The four ripening 50% -> 95% interval modes were completed on 2026-11-29 with trait arguments `ripe50toRipe95 ripe50toRipe95_2022 ripe50toRipe95`. See `results/ripe50toRipe95-reproduction.md`.

The four bloom 50% -> ripening 50% interval modes were completed on 2026-11-29 with trait arguments `bloom50ToRipe50 bloom50ToRipe50_2022 bloom50ToRipe50`. See `results/bloom50ToRipe50-reproduction.md`.

The four bloom 95% -> ripening 5% interval modes were completed on 2026-11-29 with trait arguments `bloom95ToRipe05 bloom95ToRipe05_2022 bloom95ToRipe05`. See `results/bloom95ToRipe05-reproduction.md`.
