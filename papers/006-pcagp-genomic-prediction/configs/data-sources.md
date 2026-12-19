# Data Sources

## Official repository

- Repository: https://github.com/Crop-breeding/PCAGP
- Local copy: `source/`
- Included phenotype file: `source/2000_2_phe.csv`
- Required but missing from the repository: genotype matrix referenced as `2000gene.csv`

## External data status

Verified candidate source:

- Dataset: `Mahahasuper/Deep_GS_datas`
- File: `2000gene.csv`
- URL: https://huggingface.co/datasets/Mahahasuper/Deep_GS_datas/resolve/main/2000gene.csv?download=true
- Reported remote size: about 135 MB
- Local file: `D:\science-data\datasets\pcagp\2000gene.csv`
- Verified size: 135,027,144 bytes
- Verified SHA256: `4e6d48714796ebd5328c65c22dc44fc5c6ef6c9eec11555c9280dcfe1c35a9a1`
- Verified shape: 2,000 samples x 33,709 SNP features
- Phenotype shape: 2,000 samples x 1 trait (`testw`)
- Matching model geometry: 33,709 features -> 184 x 184 padded matrix -> 46 x 46 after 4x pooling

This is a third-party mirror, not the official PCAGP repository. The shape and model geometry are consistent with the official `wheat2000` example. Row identity cannot be independently proven from the files because neither file contains sample IDs; this will be recorded as a reproducibility limitation.

Additional phenotype table: `D:/science-data/datasets/pcagp/wheat2000_phon.csv`, from the same third-party repository ([source](https://huggingface.co/datasets/Mahahasuper/Deep_GS_datas/blob/main/wheat2000_phon.csv)). SHA256 `9af6dec8056e3429249c4033591a734425203163b15aa8190aca834f6f540b6b`; 2000 rows, six traits. Its `testw` column matches all 2000 upstream phenotype values in order. This supports data provenance but does not independently establish the genotype row order.
