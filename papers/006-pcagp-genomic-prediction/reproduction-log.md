# Reproduction Log

## 2026-12-11 - Project initialization

- Selected PCAGP as the first paper in the genomic-prediction series because the method and training protocol are comparatively simple and the authors provide code.
- Cloned the official repository into the local `source/` directory.
- Confirmed that the repository contains `2000_2_phe.csv` and Python source files.
- Confirmed that the genotype file referenced by `data_loader.py` (`2000gene.csv`) is absent from the repository.
- Downloaded the candidate `2000gene.csv` from a third-party Hugging Face dataset mirror to `D:\science-data\datasets\pcagp\2000gene.csv`.
- Verified SHA256: `4e6d48714796ebd5328c65c22dc44fc5c6ef6c9eec11555c9280dcfe1c35a9a1`.
- Verified shape: 2,000 samples x 33,709 SNP features; phenotype file has 2,000 rows.
- The feature count gives a 184 x 184 padded matrix and a 46 x 46 feature map after the official 4x pooling, matching the upstream model constants.
- Sample identity/order cannot be proven independently because the two CSV files have no sample IDs.
- Updated the local loader to use `PCAGP_DATA_DIR` and `PCAGP_TRAIT` instead of the author's absolute Windows path.
- Created the dedicated environment at `D:\\conda_envs\\pcagp-repro` by cloning the existing PyTorch environment and adding scikit-learn.
- Smoke test passed: genotype `(2000, 33709)`, phenotype `(2000, 1)`, matrix `(2, 1, 184, 184)`, model output `(2, 1)`, CUDA available.
- No model training was started. This is a preparation and smoke-test step, not a completed reproduction.
- Next action: run a short five-fold pilot before the full 200-epoch reproduction.
