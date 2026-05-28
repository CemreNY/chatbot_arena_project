"""
Global random-seed setting and device detection for reproducibility.

Call `set_all_seeds()` at the top of every notebook. It seeds:
    - Python's `random`
    - NumPy
    - PyTorch (CPU + CUDA + MPS if available)
    - Hugging Face `transformers`
    - PYTHONHASHSEED env var

Call `get_device()` to get the best available torch device:
    - mps  (Apple Silicon M-series)
    - cuda (NVIDIA)
    - cpu  (fallback)
"""
from __future__ import annotations

import os
import random

import numpy as np

SEED: int = 42


def set_all_seeds(seed: int = SEED, verbose: bool = True) -> None:
    """Seed all known random sources. Idempotent."""
    os.environ["PYTHONHASHSEED"] = str(seed)
    # Enable MPS fallback so any unsupported op silently falls back to CPU
    # instead of raising. Recommended for any Apple Silicon project.
    os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")

    random.seed(seed)
    np.random.seed(seed)

    try:
        import torch  # noqa: WPS433
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
        if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            torch.mps.manual_seed(seed)
        # Determinism flags
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False
    except ImportError:
        pass

    try:
        from transformers import set_seed  # noqa: WPS433
        set_seed(seed)
    except ImportError:
        pass

    if verbose:
        print(f"All random seeds set to {seed}.")


def get_device(verbose: bool = True):
    """
    Return the best available torch device.

    Priority: mps (Apple Silicon) > cuda (NVIDIA) > cpu.
    """
    try:
        import torch  # noqa: WPS433
    except ImportError:
        if verbose:
            print("torch not installed; returning string 'cpu'")
        return "cpu"

    if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
        dev = torch.device("mps")
    elif torch.cuda.is_available():
        dev = torch.device("cuda")
    else:
        dev = torch.device("cpu")

    if verbose:
        print(f"Using device: {dev}")
        if str(dev) == "mps":
            print("  (Apple Silicon GPU via Metal Performance Shaders)")
    return dev


if __name__ == "__main__":
    set_all_seeds()
    get_device()
