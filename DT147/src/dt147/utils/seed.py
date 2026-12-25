"""Global seed configuration for reproducible execution."""

import os
import random
from typing import Any, Dict

import numpy as np


def set_global_seed(seed: int) -> Dict[str, Any]:
    """Set global seed across random, numpy, hash seed, and torch (if installed).

    Args:
        seed: Integer seed value.

    Returns:
        Dict detailing the seeded libraries and the configured seed.
    """
    if not isinstance(seed, int):
        raise TypeError(f"Seed must be an integer, got {type(seed).__name__}")

    # Standard library
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)

    # Numpy
    np.random.seed(seed)

    seeded_libraries = ["random", "os.environ['PYTHONHASHSEED']", "numpy"]

    # Optional torch support
    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
            torch.backends.cudnn.deterministic = True
            torch.backends.cudnn.benchmark = False
        seeded_libraries.append("torch")
    except ImportError:
        pass

    return {
        "seed": seed,
        "seeded_libraries": seeded_libraries,
        "status": "configured",
    }
