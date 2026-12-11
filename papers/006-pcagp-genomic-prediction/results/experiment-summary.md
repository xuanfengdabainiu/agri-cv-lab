# Experiment Summary

The matching genotype matrix has been downloaded and verified by checksum, shape, and model geometry. No training result is available yet. The remaining data limitation is that sample identity/order cannot be independently proven because the public CSV files do not contain sample IDs.

The first five-fold pilot completed successfully with two epochs per fold. The mean best PCC was 0.4104 and the mean best MSE was 0.02635. This confirms that the training loop, GPU path, cross-validation, and metric export work; it is not sufficient to compare with the paper's reported results.

The first formal baseline attempt was manually stopped. It completed Fold 1 and Fold 2, and reached epoch 155 of Fold 3, but did not complete all five folds and did not produce an aggregate metrics file. The partial values are retained in the run log for traceability, not treated as final results.

The resumable formal baseline completed all five folds at 200 epochs per fold. The mean best PCC was 0.6139 and the mean best MSE was 0.01555. Fold best PCC values ranged from 0.5628 to 0.6447. The aggregate result is available at `D:\\science-data\\runs\\pcagp\\formal-002-5fold-e200\\metrics.csv`.
