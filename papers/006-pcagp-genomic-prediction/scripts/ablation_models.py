import torch.nn as nn

from model import PCAGP


class PCAGPNoCA(PCAGP):
    """Parallel convolution model with coordinate attention removed."""

    def __init__(self, h, w):
        super().__init__(h, w)
        self.ca_block = nn.Identity()


def build_model(variant, h, w):
    if variant == "no_ca":
        return PCAGPNoCA(h, w)
    if variant == "pcagp":
        return PCAGP(h, w)
    raise ValueError(f"Unsupported model variant: {variant}")
