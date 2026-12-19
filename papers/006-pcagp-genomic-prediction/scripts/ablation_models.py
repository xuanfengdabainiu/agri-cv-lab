import torch.nn as nn

from model import PCAGP


class PCAGPNoCA(PCAGP):
    """Parallel convolution model with coordinate attention removed."""

    def __init__(self, h, w):
        super().__init__(h, w)
        self.ca_block = nn.Identity()


class PCAGPSingleKernel(PCAGP):
    """PCAGP with one convolution branch, retaining coordinate attention."""

    def __init__(self, h, w, kernel_size):
        super().__init__(h, w)
        padding = kernel_size // 2
        self.parallel_conv_layers = nn.ModuleList([
            nn.Sequential(
                nn.Conv2d(1, 48, kernel_size=kernel_size, stride=1, padding=padding, bias=True),
                nn.LeakyReLU(),
                nn.MaxPool2d((4, 4), 4),
            )
        ])


def build_model(variant, h, w):
    if variant == "no_ca":
        return PCAGPNoCA(h, w)
    if variant == "pcagp":
        return PCAGP(h, w)
    if variant.startswith("single_"):
        kernel_size = int(variant.split("_")[1])
        if kernel_size not in (3, 5, 7):
            raise ValueError(f"Unsupported kernel size: {kernel_size}")
        return PCAGPSingleKernel(h, w, kernel_size)
    raise ValueError(f"Unsupported model variant: {variant}")
