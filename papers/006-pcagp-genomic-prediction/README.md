# PCAGP Genomic Prediction Reproduction

This project records the reproduction of PCAGP: A Parallel Convolution Attention Network for Crop Genomic Prediction.

## Current status

- Official code cloned into `source/`.
- Matching genotype and phenotype files are available under `D:\\science-data\\datasets\\pcagp`.
- Dedicated environment path: `D:\\conda_envs\\pcagp-repro`.
- Data/model smoke test passed on CUDA.
- No formal experiment has been claimed yet.

## Reproduction target

The first target is the smallest runnable official example. After the data path and genotype file are verified, we will run a smoke test, then the official-style 5-fold baseline, followed by the ablation experiments.

## Directory layout

- `source/`: upstream code and files, kept separate from our modifications.
- `scripts/`: our data preparation, validation, and experiment scripts.
- `configs/`: environment and data-location configuration.
- `results/`: metrics, logs, and analysis reports.
- `paper-notes.md`: structured reading notes.
- `reproduction-log.md`: chronological record of every run and decision.
