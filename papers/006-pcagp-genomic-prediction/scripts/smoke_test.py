import os
import sys

import torch

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_DIR = os.path.join(PROJECT_DIR, "source")
sys.path.insert(0, SOURCE_DIR)

from data_loader import load_data, snp_to_matrix
from model import PCAGP


def main():
    X, y = load_data()
    x_tensor = torch.from_numpy(X.astype("float32")[:2])
    matrix = snp_to_matrix(x_tensor)
    model = PCAGP(matrix.shape[2], matrix.shape[3])
    with torch.no_grad():
        output = model(matrix)

    print(f"genotype_shape={X.shape}")
    print(f"phenotype_shape={y.shape}")
    print(f"matrix_shape={tuple(matrix.shape)}")
    print(f"output_shape={tuple(output.shape)}")
    print(f"device={'cuda' if torch.cuda.is_available() else 'cpu'}")
    print("SMOKE TEST PASSED")


if __name__ == "__main__":
    main()
