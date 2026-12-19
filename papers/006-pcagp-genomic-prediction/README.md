# PCAGP Genomic Prediction Reproduction

This project records the reproduction of PCAGP: A Parallel Convolution Attention Network for Crop Genomic Prediction.

## Current status

- Official code cloned into `source/`.
- Matching genotype and phenotype files are available under `D:\\science-data\\datasets\\pcagp`.
- Dedicated environment path: `D:\\conda_envs\\pcagp-repro`.
- Data/model smoke test passed on CUDA.
- Completed local TW baseline and four ablations; exact paper reproduction remains unconfirmed.
- [Paper protocol audit](results/paper-protocol-audit.md) documents paper/code differences, data checks, and 150-epoch retrospective comparison.
- [Stage summary (Chinese)](results/stage-summary.md) consolidates completed experiments, findings, limitations, and next steps.
- [Experiment summary](results/experiment-summary.md) also covers the nested-validation ridge baseline.

## Reproduction target

The first target is the smallest runnable official example. After the data path and genotype file are verified, we will run a smoke test, then the official-style 5-fold baseline, followed by the ablation experiments.

## Directory layout

- `source/`: upstream code and files, kept separate from our modifications.
- `scripts/`: our data preparation, validation, and experiment scripts.
- `configs/`: environment and data-location configuration.
- `results/`: metrics, logs, and analysis reports.
- `paper-notes.md`: structured reading notes.
- `reproduction-log.md`: chronological record of every run and decision.
