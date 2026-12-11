# Paper Notes

## One-sentence summary

PCAGP uses parallel 3x3, 5x5, and 7x7 convolutions with coordinate attention to predict crop phenotypes from SNP genotype matrices.

## Problem

The paper studies whether a parallel convolutional network can learn genotype-phenotype relationships more effectively than statistical, machine-learning, and other deep-learning baselines.

## Core workflow

SNP vector -> square genotype matrix with padding -> parallel convolutions -> feature concatenation -> coordinate attention -> fully connected layers -> phenotype prediction.

## Experiments

The paper evaluates four crop datasets with five-fold cross-validation, compares PCAGP with eight baseline methods, tests different training-population sizes, and performs convolution/attention ablations.

## Reproduction risks

- The public repository contains only a minimal phenotype file and does not contain the genotype matrix referenced by `data_loader.py`.
- The upstream loader contains an author-specific absolute Windows path.
- The upstream script evaluates the held-out fold every epoch and saves the best epoch, so the exact evaluation protocol must be documented carefully.
- Genotype vectors are reshaped into square matrices, which introduces an artificial adjacency structure that should be recorded as a methodological limitation.

## What we can change later

- Replace the hard-coded data path with a project configuration.
- Add deterministic seeds and repeatable fold logging.
- Add a true validation split inside each training fold for model selection.
- Compare the original square reshaping with genomic-order-preserving layouts or shuffled-marker controls.
