# Reproduction Log

## 2026-11-23: project setup and feasibility review

Goal:

- Create the paper 005 experiment structure.
- Define a small and realistic reproduction scope for the paper's Brix genomic prediction experiment.

Environment:

- OS: Windows
- Available RAM: approximately 15.2 GB
- Available D-drive space at review time: approximately 139.5 GB
- R environment: not created
- Required R packages: planned (`rrBLUP`, `GWASpoly`, `tidyverse`, `ggpubr`)

Commands:

```text
No model or analysis command was run.
```

Config Changes:

- Created the standard experiment files.
- Planned external data path: `D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction`.
- Planned run path: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction`.
- Limited the first reproduction to Brix prediction; full GWAS and other traits are outside the first stage.

Results:

- Feasibility: suitable for a reduced reproduction on this computer.
- Upstream repository: about 5.3 GB and 18,075 files.
- Essential processed inputs identified during review:
  - 2022 phenotype table: about 1.26 MB
  - multi-year phenotype table: about 1.22 MB
  - processed SNP dosage table: about 15.99 MB
  - author reproduction script: about 0.05 MB
- No data or upstream code was downloaded into this project.

Problems:

- The author script has a hard-coded Windows path.
- The author script mixes Brix prediction, other traits, and GWAS in one file.
- The random seed is commented out.
- R is not currently available from the command line.

Fixes:

- Plan a Brix-only wrapper with project-relative paths and a fixed seed.
- Download only the essential files before the first run.

Conclusion:

- A method-level Brix reproduction is feasible.
- An exact, unchanged full-paper rerun is not the first target.

Next Step:

- Obtain the paper PDF through Zotero.
- Download only the four essential upstream files.
- Create and verify the minimal R environment before running a data inspection smoke test.

## 2026-11-23: minimal data and environment preparation

Goal:

- Prepare all inputs and code needed before the first Brix prediction run.
- Avoid downloading the full 5.3 GB upstream repository.

Environment:

- OS: Windows
- Conda: `D:\miniconda3`
- Environment: `D:\conda_envs\blueberry-gs`
- R: 4.4.3
- rrBLUP: 4.6.3
- CUDA/GPU: not required

Commands:

```powershell
D:\miniconda3\Scripts\conda.exe create -y -p D:\conda_envs\blueberry-gs `
  -c conda-forge r-base=4.4 r-rrblup

$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\inspect_data.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\setup\data-inspection.csv
```

Config Changes:

- Added `configs/environment.yml`.
- Downloaded the four minimal upstream files listed in `configs/data-sources.md`.
- Added a read-only data inspection script.
- Added a prepared Brix-only GBLUP script with 10 repeated 80/20 splits and seed 42.
- Kept the fixed object-detection metrics header required by this repository; non-applicable fields remain `N/A`.
- Zotero/PDF work was paused at the user's request; no Zotero item or PDF was added.

Run Output:

- Machine-readable inspection: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\setup\data-inspection.csv`
- Stable summary: `results/data-inspection.md`

Results:

- 2022 phenotype rows: 4,368
- Multi-year phenotype rows: 9,806
- Non-missing 2022 Brix values: 2,110
- SNP markers: 1,822
- Genotyped samples: 4,494
- Samples with both Brix and SNP data: 1,935
- Brix range: 8.5 to 21.7; mean 15.2075
- `run_brix_gblup.R` passed an R syntax check.

Problems:

- Direct `conda-forge` access timed out during the first environment attempt.
- R emitted locale warnings when `C.UTF-8` was inherited on Windows.

Fixes:

- Used the configured Tsinghua conda-forge mirror to complete installation.
- Set `LC_ALL=C` in the documented run commands.

Conclusion:

- Minimal data, environment, validation, and baseline code are ready.
- No formal prediction experiment has been run, so no predictive metric is reported yet.

Next Step:

- Run `run_brix_gblup.R` for the first 10-repeat seed-42 baseline.
- Record predictive ability in this log and `results/metrics.md`.

## 2026-11-23: 2022 Brix GBLUP baseline

Goal:

- Run the first formal Brix genomic prediction baseline.
- Compare the reproduced predictive ability with the paper's 2022-training result.

Environment:

- Environment: `D:\conda_envs\blueberry-gs`
- R: 4.4.3
- rrBLUP: 4.6.3
- GPU: not required

Command:

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_brix_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-gblup-seed42 `
  10 42
```

Configuration:

- Trait: `Brix_2022`
- Model: GBLUP using `rrBLUP::kin.blup`
- Samples: 1,935
- Markers: 1,822
- Split: 80% train / 20% test
- Repeats: 10
- Seed: 42
- Per repeat: 1,548 training samples and 387 test samples

Run Output:

- Metrics: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-gblup-seed42\brix-gblup-metrics.csv`
- Predictions: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-gblup-seed42\brix-gblup-predictions.csv`
- Stable summary: `results/reports/brix-baseline.md`

Results:

- Mean predictive ability: 0.4024
- Standard deviation: 0.0327
- Minimum: 0.3671
- Maximum: 0.4590
- Completed repeats: 10/10
- Prediction rows: 3,870
- Missing predictive-ability values: 0
- Paper comparison: close to the approximately 0.41 predictive ability reported for the 2022 training set.

Problems:

- `rrBLUP::A.mat` reported linear dependence among genotype rows.

Fixes:

- `rrBLUP` automatically fell back from EM imputation to mean imputation and completed normally.
- The fallback is preserved and reported rather than hidden.

Conclusion:

- The first Brix GBLUP baseline reproduces the paper's 2022-training predictive ability closely.
- This confirms that the downloaded processed data and the reduced pipeline are usable.

Next Step:

- Reproduce the paper's 2021-to-2022 Brix prediction.
- Then test the combined three-year training setup, which the paper reports as stronger.

## 2026-11-23: ID-matched 2021-to-2022 Brix prediction

Goal:

- Train from 2021 Brix and evaluate predictions against 2022 Brix.
- Prevent cross-year sample mismatches by aligning the two years by plant ID.

Environment:

- Environment: `D:\conda_envs\blueberry-gs`
- R: 4.4.3
- rrBLUP: 4.6.3
- GPU: not required

Command:

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_brix_2021_to_2022.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-2021-to-2022-seed42 `
  10 42
```

Configuration:

- Model: GBLUP using `rrBLUP::kin.blup`
- Training phenotype: 2021 Brix
- Evaluation phenotype: 2022 Brix
- ID-matched samples: 1,019
- Markers: 1,822
- Split: 80% train / 20% held out
- Repeats: 10
- Seed: 42
- Per repeat: 815 training samples and 204 test samples

Run Output:

- Metrics: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-2021-to-2022-seed42\brix-2021-to-2022-metrics.csv`
- Predictions: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-2021-to-2022-seed42\brix-2021-to-2022-predictions.csv`
- Stable summary: `results/reports/brix-cross-year.md`

Results:

- Mean Pearson predictive ability: 0.3327
- Pearson standard deviation: 0.0677
- Pearson range: 0.2486 to 0.4383
- Mean Spearman correlation: 0.2876
- Mean MSE: 4.2978
- Completed repeats: 10/10
- Prediction rows: 2,040
- Missing predictive-ability values: 0
- Paper comparison: close to the approximately 0.35 predictive ability reported for its 2021 training set.

Problems:

- The upstream script creates 2021 and 2022 tables separately but later compares them by row position.
- Only 1,019 plants have Brix in both years and matching SNP data, so row-position comparison risks mismatching plants.
- `rrBLUP::A.mat` again detected linear dependence among genotype rows.

Fixes:

- Matched both yearly phenotype tables to genotype columns by `germplasmName` before splitting.
- Added an assertion that the aligned 2021 and 2022 ID order is identical.
- Preserved and recorded `rrBLUP`'s automatic mean-imputation fallback.

Conclusion:

- The corrected, ID-matched result remains close to the paper's reported value.
- Cross-year predictive ability is lower than the reproduced 2022 within-year result, showing the added difficulty of year-to-year variation.

Next Step:

- Reproduce the combined three-year Brix training setup with year as a fixed effect.
- Compare within-year, cross-year, and combined-year predictive ability in one table.

## 2026-11-23: result storage and metrics format correction

Goal:

- Make the experiment results directly reviewable from GitHub.
- Replace the object-detection metrics columns with genomic-prediction metrics.

Command:

```text
No model was run. Existing CSV outputs were copied from the D-drive run folders into results/tables.
```

Changes:

- Replaced the detection-oriented `metrics.md` columns with model, year direction, samples, SNPs, repeats, seed, Pearson, Spearman, MSE, and paper reference.
- Removed setup-only rows from `metrics.md`; setup history remains in this reproduction log.
- Added all four repeat-level metric and prediction CSV files under `results/tables`.
- Renamed the result-note section from `External Outputs` to `Output Files` and linked the committed CSV files.
- Clarified in `docs/workflow.md` that small result tables can be committed.

File Sizes:

- 2022 within-year metrics: 379 bytes
- 2022 within-year predictions: 165,576 bytes
- 2021-to-2022 metrics: 1,276 bytes
- 2021-to-2022 predictions: 97,097 bytes
- Total: 264,328 bytes, approximately 258 KB

Conclusion:

- These files are small and belong in GitHub.
- D-drive run folders remain the original machine outputs; GitHub now contains reviewable copies.
- `results/metrics.md` now matches the actual task instead of displaying unused mAP fields.

Next Step:

- Use the same analysis-oriented metrics columns for the combined three-year experiment.

## 2026-11-26: three-year Brix model and author split audit

Goal:

- Reproduce the combined 2020–2022 Brix model with year as a fixed effect.
- Evaluate against held-out 2022 records while preventing direct 2022-target leakage.
- Investigate any difference from the paper's approximately 0.59 predictive ability.

Environment:

- Environment: `D:\conda_envs\blueberry-gs`
- R: 4.4.3
- rrBLUP: 4.6.3
- GPU: not required
- Peak observed R working memory: approximately 2.9 GB

Command:

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_brix_3year_fixed.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-3year-fixed-seed42 `
  10 42
```

Configuration:

- Phenotype records: 4,849
- Model genotypes: 2,960
- 2022 evaluation plants: 1,935
- Markers: 1,822
- Fixed effect: year
- Split: 20% of 2022 plant IDs held out per repeat
- Repeats: 10
- Seed: 42
- Training records per repeat: 4,462
- Test plants per repeat: 387
- Earlier 2020/2021 records remain available for a held-out plant, matching the repeated-record setup.
- Every selected plant's 2022 Brix is removed from training before fitting.

Run Output:

- Metrics: `results/tables/brix/3year-fixed-metrics.csv`
- Predictions: `results/tables/brix/3year-fixed-predictions.csv`
- Assignments: `results/tables/brix/3year-fixed-assignments.csv`
- Stable summary: `results/reports/brix-three-year-fixed.md`

Results:

- Mean Pearson predictive ability: 0.4201
- Pearson standard deviation: 0.0457
- Pearson range: 0.3740 to 0.5353
- Mean Spearman correlation: 0.4118
- Mean MSE: 4.1328
- Mean heritability: 0.4927
- Completed repeats: 10/10
- Missing predictive-ability values: 0
- Paper reference: predictive ability approximately 0.59; heritability approximately 0.49
- Heritability reproduced closely; predictive ability did not reproduce under the ID-safe split.

Problems:

- `A.mat` again detected linear dependence and automatically changed EM imputation to mean imputation.
- The three-year run was substantially slower than the single-year runs because the kinship matrix expanded to 2,960 genotypes.
- The author's public 10-repeat output averages 0.579 Pearson, while the ID-safe reproduction averages 0.4201.

Author Split Audit:

- Downloaded the public 10-repeat metrics and `Perm1` design matrix from the author repository.
- Added `scripts/audit_author_3year_design.R` and generated `results/audits/brix-3year-design-audit.csv`.
- Author design rows: 4,849
- Rows labelled test: 592 across 535 plant IDs
- Test rows by year: 178 from 2020, 170 from 2021, 244 from 2022
- Test plant IDs retaining another training record: 405
- Test plant IDs retaining their 2022 Brix target in training: 196
- The upstream correlation code also uses numeric row indexes across genotype-level predictions and record-level 2022 observations.

Conclusion:

- Computer configuration is sufficient; the run used about 2.9 GB R memory and no GPU.
- The data and model reproduce the paper's heritability.
- The paper's three-year predictive ability is not supported after ensuring every held-out 2022 target is absent from training.
- The difference is documented as a split-implementation issue rather than adjusted away.

Next Step:

- Reproduce the paper's three-year averaged-phenotype setup.
- Then close the Brix reproduction with a final comparison and limitations section.

## 2026-11-26: three-year averaged Brix and Brix-scope close-out

Goal:

- Reproduce the paper's three-year averaged Brix setup.
- Compare against the author's public 1000-repeat output.
- Close the selected Brix genomic-prediction scope.

Environment:

- Environment: `D:\conda_envs\blueberry-gs`
- R: 4.4.3
- rrBLUP: 4.6.3
- GPU: not required

Command:

```powershell
$env:LC_ALL = "C"
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_brix_3year_average.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\brix-3year-average-seed42 `
  10 42
```

Configuration:

- Source phenotype records: 4,849
- One averaged Brix value per plant: 2,960
- Markers: 1,822
- Split: 80% train / 20% test
- Repeats: 10
- Seed: 42
- Per repeat: 2,368 training plants and 592 test plants
- Imputation: mean, matching the effective fallback used by `A.mat` in previous runs

Run Output:

- Metrics: `results/tables/brix/3year-average-metrics.csv`
- Predictions: `results/tables/brix/3year-average-predictions.csv`
- Assignments: `results/tables/brix/3year-average-assignments.csv`
- Stable summary: `results/reports/brix-three-year-average.md`
- Author reference: `results/reference/brix/3year-average-1000perm-metrics.csv`

Results:

- Mean Pearson predictive ability: 0.4558
- Pearson standard deviation: 0.0320
- Pearson range: 0.3904 to 0.4935
- Mean Spearman correlation: 0.4401
- Mean MSE: 3.0580
- Mean heritability: 0.5073
- Completed repeats: 10/10
- Prediction rows: 5,920
- Assignment rows: 29,600
- Missing predictive-ability values: 0
- Author public 1000-repeat Pearson mean: 0.4555
- Paper rounded references: predictive ability 0.46; heritability 0.51

Problems:

- The earlier three-year fixed-effect run spent several minutes attempting EM imputation before falling back to mean imputation.

Fixes:

- Used mean imputation directly because it is the effective method selected by `A.mat` for this linearly dependent marker matrix.
- The complete averaged-phenotype run finished in approximately 38 seconds.

Conclusion:

- The three-year averaged Brix result closely reproduces both predictive ability and heritability.
- Three of four selected Brix configurations reproduce the paper closely.
- The remaining three-year fixed-effect mismatch is explained and documented by the public split audit.
- The Brix genomic-prediction reproduction scope is complete.

Next Step:

- Begin an improvement phase only after reviewing the final summary with the advisor.
- Candidate improvement: compare GBLUP with ridge regression, Random Forest, and XGBoost on identical saved splits.

## 2026-11-26: project rename and scope expansion

Goal:

- Rename paper 005 so the directory represents the paper's broader fruit-quality and ripening-trait scope.
- Keep the completed Brix work as the first finished trait phase.

Changes:

- Renamed `papers/005-blueberry-brix-genomic-prediction` to `papers/005-blueberry-fruit-traits-genomic-prediction`.
- Renamed the external dataset directory to `D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction`.
- Renamed the external run directory to `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction`.
- Updated all repository commands and local-path references to the new name.
- Changed the README title to `Blueberry Fruit-Trait Genomic Prediction`.
- Changed the project status from `done` to `reproducing`; the Brix phase remains explicitly `done`.
- Expanded the next scope to acidity, pH, and Brix-to-acidity ratio.
- Kept Brix-specific result filenames unchanged because they accurately describe completed runs.
- Kept the `blueberry-gs` conda environment name because it is already trait-neutral.

Command:

```text
No model was run. This step only moved directories and updated project documentation and runnable paths.
```

Conclusion:

- The repository name now matches the paper-level scope.
- Existing Brix commands remain runnable from the new repository and D-drive paths.
- The Brix phase is complete; the broader paper reproduction continues.

Next Step:

- Reproduce titratable acidity with the same four training setups used for Brix.
- Then reproduce pH and Brix-to-acidity ratio.

## 2026-11-27: titratable-acidity four-mode reproduction

Goal:

- Reproduce acidity prediction in the same four modes used for Brix.
- Generalize the implementation so pH and Brix-to-acidity ratio can reuse one script.

Environment:

- Environment: `D:\conda_envs\blueberry-gs`
- R: 4.4.3
- rrBLUP: 4.6.3
- GPU: not required

Implementation:

- Added `scripts/run_trait_gblup.R`.
- Modes: `within-2022`, `cross-year`, `3year-fixed`, and `3year-average`.
- Trait arguments: `Acidity Acidity_2022 acidity`.
- All modes use 1,822 SNPs, 10 repeats, seed 42, 80/20 splits, mean imputation, and saved assignments.
- Cross-year samples are matched by `germplasmName`.
- The fixed-effect mode hides every selected plant's 2022 acidity before fitting.

Commands:

```powershell
$env:LC_ALL = "C"
$modes = @("within-2022", "cross-year", "3year-fixed", "3year-average")
foreach ($mode in $modes) {
  D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
    papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_trait_gblup.R `
    D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
    D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\acidity-$mode-seed42 `
    Acidity Acidity_2022 acidity $mode 10 42
}
```

Results:

- 2022 -> 2022: Pearson 0.4613 +/- 0.0269; author 0.4710
- 2021 -> 2022: Pearson 0.3749 +/- 0.0362; author 0.3554
- Three-year fixed effect: Pearson 0.5044 +/- 0.0338; author 0.6449
- Three-year average: Pearson 0.5462 +/- 0.0229; author 0.5624
- All 40 runs completed without missing predictive-ability values.
- Stable summary: `results/reports/acidity.md`

Author Split Audit:

- Author design rows: 4,766
- Rows labelled test: 587 across 528 plant IDs
- Test rows by year: 193 from 2020, 176 from 2021, 218 from 2022
- Test IDs retaining another training record: 382
- Test IDs retaining their 2022 acidity target in training: 201
- Audit output: `results/audits/acidity-3year-design-audit.csv`

Conclusion:

- The within-year, cross-year, and three-year-average acidity setups closely reproduce the author outputs.
- The ID-safe fixed-effect setup does not reproduce the inflated author value.
- The acidity phase independently confirms the split problem found during Brix reproduction.
- The reusable runner is ready for pH and Brix-to-acidity ratio.

Next Step:

- Reproduce pH in the four modes.
- Then reproduce Brix-to-acidity ratio.

## 2026-11-27: pH four-mode reproduction

Goal:

- Reproduce pH prediction in the same four modes used for Brix and acidity.
- Verify the reusable runner on a third fruit-quality trait.

Environment:

- Environment: `D:\conda_envs\blueberry-gs`
- R: 4.4.3
- rrBLUP: 4.6.3
- GPU: not required

Configuration:

- Script: `scripts/run_trait_gblup.R`
- Trait arguments: `pH pH_2022 ph`
- Modes: `within-2022`, `cross-year`, `3year-fixed`, and `3year-average`
- Markers: 1,822
- Repeats: 10
- Seed: 42
- Split: 80% train / 20% test
- Imputation: mean

Results:

- 2022 -> 2022: Pearson 0.4568 +/- 0.0559; author 0.4594
- 2021 -> 2022: Pearson 0.3809 +/- 0.0464; author 0.3871
- Three-year fixed effect: Pearson 0.4824 +/- 0.0441; author 0.6082
- Three-year average: Pearson 0.5596 +/- 0.0343; author 0.5685
- All 40 runs completed without missing predictive-ability values.
- Stable summary: `results/reports/ph.md`

Author Split Audit:

- Author design rows: 4,818
- Rows labelled test: 591 across 531 plant IDs
- Test rows by year: 191 from 2020, 170 from 2021, 230 from 2022
- Test IDs retaining another training record: 410
- Test IDs retaining their 2022 pH target in training: 209
- Audit output: `results/audits/ph-3year-design-audit.csv`

Conclusion:

- The within-year, cross-year, and three-year-average pH setups closely reproduce the author outputs.
- The ID-safe fixed-effect setup again does not reproduce the inflated author value.
- Brix, acidity, and pH independently confirm the same fixed-effect split issue.

Next Step:

- Reproduce Brix-to-acidity ratio in the four modes.
- Then decide whether to close the core fruit-quality group or continue to fruit mass.

## 2026-11-27: Brix-to-acidity ratio four-mode reproduction

Goal:

- Reproduce the available ratio prediction setups.
- Run within-year and cross-year modes as local supplemental analyses because author 1000-repeat references are unavailable.
- Complete the core fruit-quality trait group.

Configuration:

- Script: `scripts/run_trait_gblup.R`
- Trait arguments: `Ratio Ratio_2022 ratio`
- Modes: `within-2022`, `cross-year`, `3year-fixed`, and `3year-average`
- Markers: 1,822
- Repeats: 10
- Seed: 42
- Split: 80% train / 20% test
- Imputation: mean

Results:

- 2022 -> 2022: Pearson 0.4634 +/- 0.0366; no author 1000-repeat reference
- 2021 -> 2022: Pearson 0.3713 +/- 0.0577; no author 1000-repeat reference
- Three-year fixed effect: Pearson 0.4993 +/- 0.0353; author 0.5992
- Three-year average: Pearson 0.5725 +/- 0.0318; author 0.4960 with SD 0.1013
- All 40 runs completed without missing predictive-ability values.
- Stable summary: `results/reports/ratio.md`

Author Split Audit:

- Author design rows: 4,813
- Rows labelled test: 591 across 525 plant IDs
- Test rows by year: 185 from 2020, 180 from 2021, 226 from 2022
- Test IDs retaining another training record: 378
- Test IDs retaining their 2022 ratio target in training: 191
- Audit output: `results/audits/ratio-3year-design-audit.csv`

Conclusion:

- The fixed-effect result again does not reproduce under the ID-safe split.
- The averaged result differs from the author point estimate but lies within one author-reported standard deviation.
- The core fruit-quality group is complete: Brix, acidity, pH, and Brix-to-acidity ratio.

Next Step:

- Reproduce fruit mass.
- Then continue to plant height, bloom timing, and ripening timing.

## 2026-11-28: fruit-mass completion and archival

Goal:

- Complete the result checking, author comparison, split audit, documentation, and archival for the fruit-mass runs generated on 2026-11-27.

Configuration:

- Script: `scripts/run_trait_gblup.R`
- Trait arguments: `FruitMass FruitMass_2022 fruit-mass`
- Modes: `within-2022`, `cross-year`, `3year-fixed`, and `3year-average`
- Markers: 1,822
- Repeats: 10
- Seed: 42
- Split: 80% train / 20% test
- Imputation: mean

Results:

- 2022 -> 2022: Pearson 0.5973 +/- 0.0416; author 0.5930
- 2021 -> 2022: Pearson 0.5612 +/- 0.0434; no author 1000-repeat reference
- Three-year fixed effect: Pearson 0.6317 +/- 0.0406; author 0.7193
- Three-year average: Pearson 0.6666 +/- 0.0143; author 0.6624
- All 40 runs completed without missing predictive-ability values.
- Stable summary: `results/reports/fruit-mass.md`

Author Split Audit:

- Author design rows: 4,790
- Rows labelled test: 589 across 522 plant IDs
- Test rows by year: 192 from 2020, 193 from 2021, 204 from 2022
- Test IDs retaining another training record: 379
- Test IDs retaining their 2022 fruit-mass target in training: 197
- Audit output: `results/audits/fruit-mass-3year-design-audit.csv`

Conclusion:

- The within-year and three-year-average fruit-mass setups closely reproduce the author outputs.
- Cross-year fruit mass is a local supplemental result because no 1000-repeat author output is available.
- The ID-safe fixed-effect setup does not reproduce the inflated author value.
- Yesterday's unarchived fruit-mass runs are now fully checked and documented.

Next Step:

- Reproduce plant height.
- Then continue to bloom and ripening timing traits.

## 2026-11-28: plant-height four-mode reproduction

Goal:

- Reproduce plant-height genomic prediction and document the available-year limitation.

Configuration:

- Script: `scripts/run_trait_gblup.R`
- Trait arguments: `height height_2022 height`
- Modes: `within-2022`, `cross-year`, `3year-fixed`, and `3year-average`
- Available phenotype years: 2021 and 2022 only
- Markers: 1,822
- Repeats: 10
- Seed: 42
- Split: 80% train / 20% test
- Imputation: mean

Results:

- 2022 -> 2022: Pearson 0.5897 +/- 0.0185; author 0.5668
- 2021 -> 2022: Pearson 0.4780 +/- 0.0305; author 0.4754
- Available-years fixed effect: Pearson 0.6294 +/- 0.0166; author 10-repeat mean 0.6860
- Available-years average: Pearson 0.5906 +/- 0.0104; author 0.5845
- All 40 runs completed without missing predictive-ability values.
- Stable summary: `results/reports/height.md`

Author Split Audit:

- Author design rows: 7,442
- Rows labelled test: 768 across 697 plant IDs
- Test rows by year: 0 from 2020, 379 from 2021, 389 from 2022
- Test IDs retaining another training record: 585
- Test IDs retaining their 2022 height target in training: 307
- Audit output: `results/audits/height-3year-design-audit.csv`

Conclusion:

- The within-year, cross-year, and averaged height setups closely reproduce the author references.
- The fixed-effect result is lower under the ID-safe split.
- Height provides a sixth independent confirmation of the record-level split issue.

Next Step:

- Reproduce bloom timing traits.
- Then reproduce ripening timing traits.

## 2026-11-28: bloom-50% timing four-mode reproduction

Goal:

- Reproduce the central bloom-timing trait, defined as the date when approximately 50% of flowers are open.

Configuration:

- Script: `scripts/run_trait_gblup.R`
- Trait arguments: `bloom50per bloom50per_2022 bloom50`
- Modes: `within-2022`, `cross-year`, `3year-fixed`, and `3year-average`
- Available phenotype years: 2021 and 2022 only
- Markers: 1,822
- Repeats: 10
- Seed: 42
- Split: 80% train / 20% test
- Imputation: mean

Results:

- 2022 -> 2022: Pearson 0.5720 +/- 0.0293; author 0.5825
- 2021 -> 2022: Pearson 0.5351 +/- 0.0512; author 0.4589
- Available-years fixed effect: Pearson 0.5730 +/- 0.0280; author 0.5793
- Available-years average: Pearson 0.4981 +/- 0.0213; author 0.4789
- All 40 runs completed without missing predictive-ability values.
- Stable summary: `results/reports/bloom50.md`

Author Split Audit:

- Author design rows: 4,300
- Rows labelled test: 629 across 591 plant IDs
- Test rows by year: 0 from 2020, 382 from 2021, 247 from 2022
- Test IDs retaining another training record: 266
- Test IDs retaining their 2022 bloom-50% target in training: 133
- Audit output: `results/audits/bloom50-3year-design-audit.csv`

Conclusion:

- The within-year, fixed-effect, and averaged bloom-50% setups closely reproduce the author references.
- The ID-matched cross-year result is higher than the author reference.
- The author fixed-effect split still contains direct target leakage, although the corrected result remains close for this trait.

Next Step:

- Reproduce bloom 5%, bloom 95%, and bloom-duration traits.
- Then continue to ripening timing.

## 2026-11-28: bloom-5% timing four-mode reproduction

Goal:

- Reproduce bloom onset, defined as the date when approximately 5% of flowers are open.

Configuration:

- Script: `scripts/run_trait_gblup.R`
- Trait arguments: `bloom5per bloom5per_2022 bloom5`
- Modes: `within-2022`, `cross-year`, `3year-fixed`, and `3year-average`
- Available phenotype years: 2021 and 2022 only
- Markers: 1,822
- Repeats: 10
- Seed: 42
- Split: 80% train / 20% test
- Imputation: mean

Results:

- 2022 -> 2022: Pearson 0.4963 +/- 0.0364; author 0.4889
- 2021 -> 2022: Pearson 0.3178 +/- 0.0765; author 0.3708
- Available-years fixed effect: Pearson 0.4862 +/- 0.0428; author 0.6674
- Available-years average: Pearson 0.4821 +/- 0.0334; author 0.4734
- All 40 runs completed without missing predictive-ability values.
- Stable summary: `results/reports/bloom5.md`

Author Split Audit:

- Author design rows: 3,574
- Rows labelled test: 543 across 518 plant IDs
- Test rows by year: 0 from 2020, 257 from 2021, 286 from 2022
- Test IDs retaining another training record: 240
- Test IDs retaining their 2022 bloom-5% target in training: 112
- Audit output: `results/audits/bloom5-3year-design-audit.csv`

Conclusion:

- The within-year and averaged bloom-5% setups closely reproduce the author references.
- Cross-year and fixed-effect results are lower under ID-safe matching and splitting.

Next Step:

- Reproduce bloom 95% and bloom duration.
- Then continue to ripening timing.

## 2026-11-29: bloom-95% and bloom-duration completion

Goal:

- Complete the selected bloom-timing group and pause before ripening traits.

Bloom 95% Results:

- 2022 -> 2022: Pearson 0.4474 +/- 0.0442; author 0.4572
- 2021 -> 2022: Pearson 0.2800 +/- 0.0580; author 0.2730
- Available-years fixed effect: Pearson 0.4267 +/- 0.0382; author one-repeat 0.43
- Available-years average: Pearson 0.5286 +/- 0.0185; author 0.5194
- Design audit: 251 test-labelled IDs retain their 2022 target in training.
- Stable summary: `results/reports/bloom95.md`

Bloom Duration Results:

- 2022 -> 2022: Pearson 0.3981 +/- 0.0268; author 0.4076
- 2021 -> 2022: Pearson -0.0765 +/- 0.0581; author -0.0230
- Available-years fixed effect: Pearson 0.3492 +/- 0.0413; author one-repeat 0.57
- Available-years average: Pearson 0.2609 +/- 0.0307; author one-repeat 0.29
- Design audit: 107 test-labelled IDs retain their 2022 target in training.
- Stable summary: `results/reports/bloom-duration.md`

Conclusion:

- The selected bloom-timing group is complete: bloom 5%, 50%, 95%, and duration.
- Bloom-duration cross-year prediction has no useful predictive signal.
- Limited one-repeat author references are labelled explicitly.

Next Step:

- Pause here as requested.
- Resume later with ripening 5%, 50%, 95%, and duration.

## 2026-11-29: ripening-50% timing four-mode reproduction

Goal:

- Resume the project and reproduce the central ripening-date trait.

Results:

- 2022 -> 2022: Pearson 0.7415 +/- 0.0202; author 0.7379
- 2021 -> 2022: Pearson 0.6499 +/- 0.0318; author 0.6516
- Three-year fixed effect: Pearson 0.7405 +/- 0.0164; author 0.7949
- Three-year average: Pearson 0.7333 +/- 0.0242; author 0.7365
- All 40 runs completed without missing predictive-ability values.
- Split audit: 284 test-labelled IDs retain their 2022 target in training.
- Stable summary: `results/reports/ripe50.md`

Next Step:

- Reproduce ripening 5%, ripening 95%, and ripening duration.

## 2026-11-29: ripening-95% paused checkpoint

Goal:

- Start ripening-95% reproduction and pause on user request.

Raw Runs Completed:

- 2022 -> 2022: preliminary Pearson 0.6498
- 2021 -> 2022: preliminary Pearson 0.3331
- Three-year fixed effect: preliminary Pearson 0.6211
- Three-year average: not started

Storage:

- Completed raw outputs remain under `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe95-*-seed42`.
- No ripening-95% CSV was copied into Git because the four-mode phase is incomplete.

Pending Work:

- Run `ripe95-3year-average-seed42`.
- Check all 40 runs, hashes, and missing values.
- Download author references and design matrix.
- Audit the split, update `metrics.md`, create the result report, and commit outputs.

Conclusion:

- The current R process was stopped as requested.
- Ripening 50% remains fully complete and committed.
- Project status is `paused` until ripening-95% is resumed.

## 2026-11-29: ripening-5% four-mode reproduction

Goal:

- Finish and archive the ripening-5% trait group, which previously had raw runs only.

Environment:

- R 4.4.3 in `D:\conda_envs\blueberry-gs`, package `rrBLUP` 4.6.3.
- CPU only; no GPU is used for genomic prediction.

Commands:

```text
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_trait_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe5-<mode>-seed42 `
  ripe5per ripe5per_2022 ripe5 <mode> 10 42
```

Config Changes:

- None. The four runs already used the shared runner with 10 repeats and seed 42.

Output Folder or Generated Files:

- Raw runs: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe5-*-seed42`
- Committed copies: `results/tables/ripe5/` and `results/audits/ripe5-3year-design-audit.csv`
- Author references: `results/reference/ripe5/`
- Report: `results/reports/ripe5.md`

Results:

- 2022 -> 2022: Pearson 0.7312 +/- 0.0207; author 0.7346
- 2021 -> 2022: Pearson 0.6928 +/- 0.0351; author 0.7062
- Available-years fixed effect: Pearson 0.7306 +/- 0.0226; author 0.8016
- Available-years average: Pearson 0.7742 +/- 0.0111; author 0.7661
- All 40 runs completed without missing predictive-ability values.
- Design audit: 118 test-labelled IDs retain their 2022 target in training.

Problems:

- The four raw runs existed only on the D drive and had never been checked, audited, or committed, so the trait group had no archival record and its numbers could not be reviewed from GitHub.

Fixes:

- Checked all 40 runs for missing predictive-ability values, downloaded the author reference outputs and the public design matrix, ran the split audit, and committed the result tables together with the report.

Conclusion:

- Three of four modes reproduce the author references closely; the fixed-effect mode is lower under the ID-safe split, as in every earlier trait.

Next Step:

- Reproduce ripening 95% and ripening duration.

## 2026-11-29: ripening-95% four-mode reproduction

Goal:

- Run the missing ripening-95% averaged mode and archive all four modes.

Environment:

- R 4.4.3 in `D:\conda_envs\blueberry-gs`, package `rrBLUP` 4.6.3.
- CPU only; no GPU is used for genomic prediction.

Commands:

```text
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_trait_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe95-3year-average-seed42 `
  ripe95per ripe95per_2022 ripe95 3year-average 10 42
```

Config Changes:

- None. The three existing modes were left untouched and only the missing averaged mode was added.

Output Folder or Generated Files:

- Raw runs: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe95-*-seed42`
- Committed copies: `results/tables/ripe95/` and `results/audits/ripe95-3year-design-audit.csv`
- Author references: `results/reference/ripe95/`
- Report: `results/reports/ripe95.md`

Results:

- 2022 -> 2022: Pearson 0.6498 +/- 0.0220; author 0.6383
- 2021 -> 2022: Pearson 0.3331 +/- 0.0488; author 0.3463
- Three-year fixed effect: Pearson 0.6211 +/- 0.0228; author 0.7072
- Three-year average: Pearson 0.6477 +/- 0.0180; author 0.6479
- The averaged mode was the only missing run; it completed at 0.6477.
- All 40 runs completed without missing predictive-ability values.
- Design audit: 237 test-labelled IDs retain their 2022 target in training.

Problems:

- The averaged mode had never been run, so the trait group was one run short of complete and no part of it could be committed.

Fixes:

- Ran the missing mode, then audited all four modes, downloaded the author references and design matrix, and committed the complete group.

Conclusion:

- Three of four modes reproduce the author references closely; the fixed-effect mode is lower under the ID-safe split.

Next Step:

- Reproduce ripening duration.

## 2026-11-29: ripening-duration four-mode reproduction

Goal:

- Reproduce the 5% -> 95% ripening duration trait and close the ripening timing group.

Environment:

- R 4.4.3 in `D:\conda_envs\blueberry-gs`, package `rrBLUP` 4.6.3.
- CPU only; no GPU is used for genomic prediction.

Commands:

```text
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_trait_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe-duration-<mode>-seed42 `
  ripe05toRipe95 ripe05toRipe95_2022 ripe-duration <mode> 10 42
```

Config Changes:

- None. The trait has only 2021 and 2022 records, so the fixed-effect mode runs on the two available years and is labelled `available years`.

Output Folder or Generated Files:

- Raw runs: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe-duration-*-seed42`
- Committed copies: `results/tables/ripe-duration/` and `results/audits/ripe-duration-3year-design-audit.csv`
- Author references: `results/reference/ripe-duration/`
- Report: `results/reports/ripe-duration.md`

Results:

- 2022 -> 2022: Pearson 0.4343 +/- 0.0358; author 0.4513
- 2021 -> 2022: Pearson 0.1902 +/- 0.1281; author 0.2662
- Available-years fixed effect: Pearson 0.4336 +/- 0.0321; author one-repeat 0.59
- Available-years average: Pearson 0.4504 +/- 0.0188; author one-repeat 0.46
- All 40 runs completed without missing predictive-ability values.
- Design audit: 62 test-labelled IDs retain their 2022 target in training.
- The cross-year mode matches only 368 plants, so its repeat spread is the widest in the project.

Problems:

- The trait had no runs at all, and only 2021 and 2022 records exist, so the fixed-effect mode has no 2020 level to fit.

Fixes:

- Ran all four modes over the available years, labelled the two-year modes explicitly, and recorded the small cross-year sample size as a limitation.

Conclusion:

- The ripening timing group is complete: ripening 5%, 50%, 95%, and duration.
- Every fixed-effect mode is lower than the author reference under an ID-safe split.

Next Step:

- Next trait group: `ripe05toRipe50`, `ripe50toRipe95`, `bloom50ToRipe50`, `bloom95ToRipe05`.

## 2026-11-29: ripening 5% to 50% interval four-mode reproduction

Goal:

- Reproduce the first of the four interval traits that complete the paper's genomic-prediction scope.

Environment:

- R 4.4.3 in `D:\conda_envs\blueberry-gs`, package `rrBLUP` 4.6.3.
- CPU only; the four trait jobs were run in parallel on the 16-core machine.

Commands:

```text
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_trait_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe05toRipe50-<mode>-seed42 `
  ripe05toRipe50 ripe05toRipe50_2022 ripe05toRipe50 <mode> 10 42
```

Config Changes:

- None. The trait has only 2021 and 2022 records, so the fixed-effect mode runs on the two available years and is labelled `available years`.

Output Folder or Generated Files:

- Raw runs: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe05toRipe50-*-seed42`
- Committed copies: `results/tables/ripe05toRipe50/` and `results/audits/ripe05toRipe50-3year-design-audit.csv`
- Author references: `results/reference/ripe05toRipe50/`
- Report: `results/reports/ripe05toRipe50.md`

Results:

- 2022 -> 2022: Pearson 0.3984 +/- 0.0301; author 0.4007
- 2021 -> 2022: Pearson 0.2002 +/- 0.0824; author published 0.3424 and 0.2263
- Available-years fixed effect: Pearson 0.3976 +/- 0.0258; author 0.5368
- Available-years average: Pearson 0.3557 +/- 0.0367; author 0.3824
- All 40 runs completed without missing predictive-ability values.
- Design audit: 54 test-labelled IDs retain their 2022 target in training.

Problems:

- The author published two different 1000-repeat configurations for two of the four modes, so there was no single reference value for this trait.

Fixes:

- Kept both published configurations, compared the reproduction against both, and showed that the cross-year result matches the configuration with the higher published heritability.

Conclusion:

- The within-year and averaged modes closely reproduce the author references; the fixed-effect mode is lower under the ID-safe split.

Next Step:

- Reproduce the remaining three interval traits.

## 2026-11-29: ripening 50% to 95% interval four-mode reproduction

Goal:

- Reproduce the second interval trait.

Environment:

- R 4.4.3 in `D:\conda_envs\blueberry-gs`, package `rrBLUP` 4.6.3.
- CPU only; the four trait jobs were run in parallel on the 16-core machine.

Commands:

```text
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_trait_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe50toRipe95-<mode>-seed42 `
  ripe50toRipe95 ripe50toRipe95_2022 ripe50toRipe95 <mode> 10 42
```

Config Changes:

- None. This trait has 2020, 2021, and 2022 records, so all three years are used by the fixed-effect and averaged modes.

Output Folder or Generated Files:

- Raw runs: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\ripe50toRipe95-*-seed42`
- Committed copies: `results/tables/ripe50toRipe95/` and `results/audits/ripe50toRipe95-3year-design-audit.csv`
- Author references: `results/reference/ripe50toRipe95/`
- Report: `results/reports/ripe50toRipe95.md`

Results:

- 2022 -> 2022: Pearson 0.4307 +/- 0.0358; author 0.4309
- 2021 -> 2022: Pearson -0.1079 +/- 0.0390; author -0.0812
- Three-year fixed effect: Pearson 0.3549 +/- 0.0412; author one-repeat 0.54
- Three-year average: Pearson 0.3582 +/- 0.0362; author one-repeat 0.38
- All 40 runs completed without missing predictive-ability values.
- Design audit: 155 test-labelled IDs retain their 2022 target in training.

Problems:

- None. The author published one 1000-repeat output per mode, so every mode has a direct reference.

Fixes:

- No fix was needed.

Conclusion:

- The within-year mode matches the author reference to within 0.0002, and cross-year prediction is useless in both the reproduction and the author output.

Next Step:

- Reproduce the remaining two interval traits.

## 2026-11-29: bloom 50% to ripening 50% interval four-mode reproduction

Goal:

- Reproduce the third interval trait.

Environment:

- R 4.4.3 in `D:\conda_envs\blueberry-gs`, package `rrBLUP` 4.6.3.
- CPU only; the four trait jobs were run in parallel on the 16-core machine.

Commands:

```text
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_trait_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\bloom50ToRipe50-<mode>-seed42 `
  bloom50ToRipe50 bloom50ToRipe50_2022 bloom50ToRipe50 <mode> 10 42
```

Config Changes:

- None. The trait has only 2021 and 2022 records, so the fixed-effect mode runs on the two available years and is labelled `available years`.

Output Folder or Generated Files:

- Raw runs: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\bloom50ToRipe50-*-seed42`
- Committed copies: `results/tables/bloom50ToRipe50/` and `results/audits/bloom50ToRipe50-3year-design-audit.csv`
- Author references: `results/reference/bloom50ToRipe50/`
- Report: `results/reports/bloom50ToRipe50.md`

Results:

- 2022 -> 2022: Pearson 0.5817 +/- 0.0427; author 0.5763
- 2021 -> 2022: Pearson 0.5280 +/- 0.0526; author 0.5360
- Available-years fixed effect: Pearson 0.5700 +/- 0.0554; author one-repeat 0.73
- Available-years average: Pearson 0.6325 +/- 0.0168; author one-repeat 0.67
- All 40 runs completed without missing predictive-ability values.
- Design audit: 94 test-labelled IDs retain their 2022 target in training.

Problems:

- This is the narrowest 2022 sample of any selected trait, because both interval endpoints must be measured in the same season.

Fixes:

- Recorded the reduced sample size in the report so the wider repeat spread is not read as a modelling problem.

Conclusion:

- The within-year, cross-year, and averaged modes closely reproduce the author references; the fixed-effect mode is lower under the ID-safe split.

Next Step:

- Reproduce the last interval trait.

## 2026-11-29: bloom 95% to ripening 5% interval four-mode reproduction

Goal:

- Reproduce the last interval trait and complete the genomic-prediction scope of the paper.

Environment:

- R 4.4.3 in `D:\conda_envs\blueberry-gs`, package `rrBLUP` 4.6.3.
- CPU only; the four trait jobs were run in parallel on the 16-core machine.

Commands:

```text
D:\miniconda3\Scripts\conda.exe run -p D:\conda_envs\blueberry-gs Rscript `
  papers\005-blueberry-fruit-traits-genomic-prediction\scripts\run_trait_gblup.R `
  D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction `
  D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\bloom95ToRipe05-<mode>-seed42 `
  bloom95ToRipe05 bloom95ToRipe05_2022 bloom95ToRipe05 <mode> 10 42
```

Config Changes:

- None. The trait has only 2021 and 2022 records, so the fixed-effect mode runs on the two available years and is labelled `available years`.

Output Folder or Generated Files:

- Raw runs: `D:\science-data\runs\blueberry-fruit-traits-genomic-prediction\bloom95ToRipe05-*-seed42`
- Committed copies: `results/tables/bloom95ToRipe05/` and `results/audits/bloom95ToRipe05-3year-design-audit.csv`
- Author references: `results/reference/bloom95ToRipe05/`
- Report: `results/reports/bloom95ToRipe05.md`

Results:

- 2022 -> 2022: Pearson 0.6104 +/- 0.0231; author 0.6160
- 2021 -> 2022: Pearson 0.5362 +/- 0.0618; author 0.5660
- Available-years fixed effect: Pearson 0.6097 +/- 0.0226; author one-repeat 0.68
- Available-years average: Pearson 0.6374 +/- 0.0223; author one-repeat 0.62
- All 40 runs completed without missing predictive-ability values.
- Design audit: 78 test-labelled IDs retain their 2022 target in training.

Problems:

- None. The author published one output per mode, so every mode has a direct reference.

Fixes:

- No fix was needed.

Conclusion:

- All three clean modes closely reproduce the author references; the fixed-effect mode is lower under the ID-safe split.
- The four interval traits complete the selected genomic-prediction scope of the paper.

Next Step:

- Write the final reproduction summary and record the scope decisions for the project.

## 2026-11-29: final reproduction summary and scope close-out

Goal:

- Write the final reproduction summary for the project and record the scope decisions.

Environment:

- No training or evaluation command was run in this step; this is a documentation-only close-out.

Commands:

```text
No model or analysis command was run.
```

Config Changes:

- None. No training configuration, dataset, split, or weight was changed.

Output Folder or Generated Files:

- Added: `results/final-reproduction-summary.md`
- Updated: `README.md`, `paper-notes.md`, `results/experiment-summary.md`, `docs/experiment-index.md`
- Added: this log entry

Results:

- Every number in the summary was recomputed from `results/metrics.md` and the committed repeat-level tables rather than copied by hand.
- Scope confirmed by counting the committed rows: 18 traits x 4 modes = 72 experiments, 69 of them with a numeric author reference.
- Mode-level outcome: within-year 17 of 17 comparable modes within 0.04 of the author value, cross-year 15 of 16 within 0.08, three-year averaged 18 of 18 within 0.08, three-year fixed effect only 6 of 18 within 0.08 and below the author reference in 18 of 18.
- The three clean modes together put 50 of the 51 comparable modes within 0.08 of the author value.
- Split audit totals across all 18 traits: 2,986 test-labelled plant IDs keep their 2022 target in training, ranging from 54 for ripening 5% to 50% to 307 for plant height.

Problems:

- Two scope questions were still open. GWAS had been deferred rather than decided, and `Ripe50toHarvest` was listed as a possible trait without confirmation.

Fixes:

- Recorded GWAS as out of scope by decision. Confirmed that `Ripe50toHarvest` exists only in the 2022 phenotype table and that the author published no output for it anywhere in their repository, so it is excluded with the reason recorded.
- Corrected the trait count from 20 to 18 across the project documents after recounting the committed metric rows.

Conclusion:

- The genomic-prediction scope of the paper is reproduced, audited, and summarized. The project status moves to `done` with the scope stated in the summary.

Next Step:

- The reproduction project is closed. Any further work on this paper is a separate decision.

## 2026-11-29: results folder reorganization

Goal:

- Make the results folder navigable now that it holds 18 traits and 345 files.

Environment:

- No training or evaluation command was run in this step; no number changed.

Commands:

```text
No model or analysis command was run.
```

Config Changes:

- None. No training configuration, dataset, split, or weight was changed, and no result file was edited apart from the link paths inside the Markdown reports.

Output Folder or Generated Files:

- Added: `results/README.md` as the index of the folder
- Moved: the 21 per-trait reports into `results/reports/`, renamed by trait
- Moved: the 214 result tables into `results/tables/<trait>/`, one folder per trait
- Moved: the 18 split audits out of `results/tables/` into `results/audits/`
- Moved: the 87 author reference files into `results/reference/<trait>/`, one folder per trait
- Updated: `README.md`, `scripts/README.md`, `configs/data-sources.md`, `results/final-reproduction-summary.md`, and every link inside the moved reports

Results:

- The folder went from 21 loose Markdown files plus two mixed folders to 5 top-level documents, 18 trait folders under `tables/`, 18 under `reference/`, 18 audits, and 21 reports grouped in one place.
- Every one of the 345 moved files was relocated with `git mv`, so the history follows them.
- All 87 author reference files kept their recorded SHA-256 values; the values were not recomputed because the file contents did not change.

Problems:

- The three data folders used overlapping naming. The result tables and the split audits both started with `author-`, and the author reference files also started with `author-`, so the same prefix meant different things in two folders.
- Three traits had author reference files named with the old first-phase convention, for example `author-ripe50-within-1000.csv` instead of `author-ripe50-within-2022-1000perm-metrics.csv`.
- The four Brix reports were named after their mode with a `-seed42` suffix, while every other trait used a single `<trait>-reproduction.md` file.

Fixes:

- Split the three data folders by role: our own tables, the split audits, and the author's files.
- Renamed every file to a mode-based name inside a per-trait folder, and renamed the reports by trait.
- Rewrote every link and every path mentioned in the documentation, then checked that each one resolves.

Conclusion:

- The results folder is now organised by trait and by role, with a single index that explains the layout.

Next Step:

- None. This was a documentation-only change.
