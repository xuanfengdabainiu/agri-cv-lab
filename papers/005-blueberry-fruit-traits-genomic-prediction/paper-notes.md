# Paper Notes

## 1. One-Sentence Summary

The paper uses blueberry SNP data to predict fruit quality, plant architecture, bloom timing, and ripening traits.

## 2. Problem Solved

Measuring fruit quality and ripening traits requires mature plants, repeated field work, and post-harvest measurements. The paper tests whether DNA markers can predict these traits earlier in a breeding program.

## 3. Core Method / Workflow

```text
SNP genotype data + measured fruit or ripening trait
  -> genotype filtering and relationship matrix
  -> GBLUP genomic prediction
  -> predicted trait values
  -> correlation between predicted and measured values
```

- SNP: a single DNA position that differs among plants.
- Brix: soluble solids measured in fruit juice; commonly used as a sweetness proxy.
- GBLUP: a model that uses genome-wide similarity to predict a trait.

## 4. Experiment Setup

- Crop: northern highbush blueberry.
- Genotype source: a 3K DArTag marker panel processed into SNP calls.
- Completed trait phase: Brix.
- Completed trait phases: Brix, titratable acidity, pH, and Brix-to-acidity ratio.
- Completed trait phases include fruit mass and plant height.
- Completed bloom phases: bloom 5%, bloom 50%, bloom 95%, and bloom duration.
- Completed ripening phases: ripening 5%, ripening 50%, ripening 95%, and ripening duration.
- Completed interval phases: ripening 5% to 50%, ripening 50% to 95%, bloom 50% to ripening 50%, and bloom 95% to ripening 5%.
- All 18 selected genomic-prediction traits are now reproduced. GWAS is excluded from this project's scope by decision.
- Main paper split: training data from 2021, 2022, or combined years; evaluation against 2022 observations.
- Main metric: predictive ability, calculated as the correlation between observed and predicted values.
- Paper reference range for Brix predictive ability: approximately 0.46 to 0.64, depending on the training set.
- Reproduced 2022-only baseline: mean predictive ability 0.4024 across 10 fixed-seed splits, close to the paper's approximately 0.41 value for the 2022 training set.
- Reproduced 2021-to-2022 prediction after matching samples by ID: mean predictive ability 0.3327, close to the paper's approximately 0.35 value.
- Corrected three-year model with year fixed effect: predictive ability 0.4201 versus the paper's approximately 0.59; heritability 0.4927 versus approximately 0.49.
- Three-year averaged phenotype: predictive ability 0.4558 versus author public mean 0.4555 and paper rounded value 0.46; heritability 0.5073 versus approximately 0.51.
- Acidity phase: 2022-only 0.4613, cross-year 0.3749, ID-safe three-year fixed 0.5044, and three-year average 0.5462.
- pH phase: 2022-only 0.4568, cross-year 0.3809, ID-safe three-year fixed 0.4824, and three-year average 0.5596.
- Ratio phase: 2022-only 0.4634, cross-year 0.3713, ID-safe three-year fixed 0.4993, and three-year average 0.5725.
- Fruit-mass phase: 2022-only 0.5973, cross-year 0.5612, ID-safe three-year fixed 0.6317, and three-year average 0.6666.
- Height phase: 2022-only 0.5897, cross-year 0.4780, ID-safe fixed effect 0.6294, and available-years average 0.5906.
- Bloom-50% phase: 2022-only 0.5720, cross-year 0.5351, ID-safe fixed effect 0.5730, and available-years average 0.4981.
- Bloom-5% phase: 2022-only 0.4963, cross-year 0.3178, ID-safe fixed effect 0.4862, and available-years average 0.4821.
- Bloom-95% phase: 2022-only 0.4474, cross-year 0.2800, ID-safe fixed effect 0.4267, and available-years average 0.5286.
- Bloom-duration phase: 2022-only 0.3981, cross-year -0.0765, ID-safe fixed effect 0.3492, and available-years average 0.2609.
- Ripening-50% phase: 2022-only 0.7415, cross-year 0.6499, ID-safe fixed effect 0.7405, and three-year average 0.7333.
- Ripening-5% phase: 2022-only 0.7312, cross-year 0.6928, ID-safe fixed effect 0.7306, and available-years average 0.7742.
- Ripening-95% phase: 2022-only 0.6498, cross-year 0.3331, ID-safe fixed effect 0.6211, and three-year average 0.6477.
- Ripening-duration phase: 2022-only 0.4343, cross-year 0.1902, ID-safe fixed effect 0.4336, and available-years average 0.4504.
- Ripening 5% to 50% interval phase: 2022-only 0.3984, cross-year 0.2002, ID-safe fixed effect 0.3976, and available-years average 0.3557.
- Ripening 50% to 95% interval phase: 2022-only 0.4307, cross-year -0.1079, ID-safe fixed effect 0.3549, and three-year average 0.3582.
- Bloom 50% to ripening 50% interval phase: 2022-only 0.5817, cross-year 0.5280, ID-safe fixed effect 0.5700, and available-years average 0.6325.
- Bloom 95% to ripening 5% interval phase: 2022-only 0.6104, cross-year 0.5362, ID-safe fixed effect 0.6097, and available-years average 0.6374.

## 5. Limitations

- Brix is a proxy and does not equal perceived sweetness by itself; acidity also affects taste.
- The public repository is about 5.3 GB and contains many old and intermediate files.
- The main R script contains a hard-coded author path and many analyses beyond Brix.
- The random seed is commented out, so the unmodified script does not guarantee identical train-test splits.
- The upstream cross-year code compares separately built yearly tables by row position; explicit ID matching is required to prevent different plants from being compared.
- The upstream three-year split samples phenotype rows across years. In the public first design matrix, 196 test-labelled plant IDs retain their 2022 target in training.
- The acidity design audit finds the same issue: 201 test-labelled plant IDs retain their 2022 acidity target in training.
- The pH design audit finds the same issue: 209 test-labelled plant IDs retain their 2022 pH target in training.
- The ratio design audit finds the same issue: 191 test-labelled plant IDs retain their 2022 ratio target in training.
- The fruit-mass design audit finds the same issue: 197 test-labelled plant IDs retain their 2022 fruit-mass target in training.
- The height design audit finds the same issue: 307 test-labelled plant IDs retain their 2022 height target in training.
- The bloom-50% design audit finds the same issue: 133 test-labelled plant IDs retain their 2022 target in training.
- The bloom-5% design audit finds the same issue: 112 test-labelled plant IDs retain their 2022 target in training.
- The bloom-95% and bloom-duration audits find 251 and 107 test-labelled IDs retaining their 2022 target, respectively.
- The ripening-5%, ripening-95%, and ripening-duration audits find 118, 237, and 62 test-labelled IDs retaining their 2022 target, respectively.
- The ripening-95% and ripening-duration cross-year results are close to useless in both the reproduction and the author reference, and the ripening-duration cross-year mode matches only 368 plants.
- The four interval-trait audits find 54, 155, 94, and 78 test-labelled IDs retaining their 2022 target for ripening 5% to 50%, ripening 50% to 95%, bloom 50% to ripening 50%, and bloom 95% to ripening 5% respectively.
- The ripening 50% to 95% interval has no useful cross-year prediction in either the reproduction or the author reference, and both results are negative.
- The author published two different 1000-repeat configurations for two ripening 5% to 50% modes, so a single reference value does not describe that trait completely.
- Results mainly apply to the studied breeding population.

## 6. What I Can Change

- Generalize the clean Brix scripts into a reusable per-trait prediction pipeline.
- Fix the random seed and record every split.
- Compare GBLUP with a simple machine-learning baseline later.
- Compare GBLUP with simple machine-learning baselines under the saved splits, which are now committed for every trait and mode.
