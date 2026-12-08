"""Final workspace verification script.

Verifies core ML/CV/DL/Astronomy imports, checks PyTorch GPU acceleration,
and executes the end-to-end NASA Kepler baseline pipeline.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    print("=== 1. Core Library Imports ===")
    import astropy
    import cv2
    import numpy as np
    import pandas as pd
    import sklearn
    import torch

    print(f"Python       : {sys.version.split()[0]} ({sys.executable})")
    print(f"numpy        : {np.__version__}")
    print(f"pandas       : {pd.__version__}")
    print(f"scikit-learn : {sklearn.__version__}")
    print(f"opencv (cv2) : {cv2.__version__}")
    print(f"torch        : {torch.__version__}")
    print(f"astropy      : {astropy.__version__}")

    print("\n=== 2. GPU Acceleration Check ===")
    cuda_active = torch.cuda.is_available()
    print(f"CUDA active  : {cuda_active}")
    if cuda_active:
        print(f"CUDA version : {torch.version.cuda}")
        print(f"GPU device   : {torch.cuda.get_device_name(0)}")
        # Quick tensor smoke test on GPU
        t = torch.tensor([1.0, 2.0, 3.0], device="cuda")
        print(f"GPU smoke    : OK (sum={t.sum().item():.1f})")
    else:
        print("GPU device   : None (running on CPU)")

    print("\n=== 3. Running End-to-End Baseline Pipeline ===")
    baseline_script = Path(__file__).resolve().parent / "train_baseline.py"
    result = subprocess.run([sys.executable, str(baseline_script)], check=False)
    if result.returncode != 0:
        print(f"\nERROR: train_baseline.py exited with code {result.returncode}")
        return result.returncode

    print("\n=== VERIFICATION PASSED (exit code 0) ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
