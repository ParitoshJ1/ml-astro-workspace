"""Data loading utilities for the NASA Kepler Exoplanet (KOI) dataset."""

from __future__ import annotations

import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = WORKSPACE_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = WORKSPACE_ROOT / "data" / "processed"
DEFAULT_KOI_PATH = RAW_DATA_DIR / "kepler_koi.csv"

FEATURE_COLUMNS = [
    "koi_period",
    "koi_time0bk",
    "koi_impact",
    "koi_duration",
    "koi_depth",
    "koi_prad",
    "koi_teq",
    "koi_insol",
    "koi_model_snr",
    "koi_steff",
    "koi_slogg",
    "koi_srad",
    "koi_kepmag",
]

TARGET_COLUMN = "koi_disposition"

NASA_TAP_BASE_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
NASA_KOI_QUERY = (
    "select kepoi_name,koi_disposition,"
    + ",".join(FEATURE_COLUMNS)
    + " from cumulative where koi_disposition in ('CONFIRMED','FALSE POSITIVE')"
)


def build_nasa_koi_url() -> str:
    """Return the NASA Exoplanet Archive TAP CSV download URL."""
    params = urllib.parse.urlencode({"query": NASA_KOI_QUERY, "format": "csv"})
    return f"{NASA_TAP_BASE_URL}?{params}"


def download_kepler_koi(
    output_path: Path = DEFAULT_KOI_PATH,
    force: bool = False,
    timeout: int = 60,
) -> Path:
    """Download the Kepler Objects of Interest (KOI) table from NASA Exoplanet Archive.

    Args:
        output_path: Destination CSV path (defaults to ``data/raw/kepler_koi.csv``).
        force: If True, re-download even if the file already exists.
        timeout: HTTP timeout in seconds.

    Returns:
        Path to the downloaded CSV file.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if output_path.exists() and not force:
        return output_path

    url = build_nasa_koi_url()
    print(f"Downloading NASA Kepler KOI dataset to {output_path} ...")
    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "ml-astro-workspace/1.0 (Python urllib)"},
        )
        with urllib.request.urlopen(req, timeout=timeout) as response:
            content = response.read()
        if not content or b"koi_disposition" not in content[:500]:
            raise RuntimeError("Unexpected response format from NASA Exoplanet Archive.")
        output_path.write_bytes(content)
        print(f"Saved {len(content) / 1024:.1f} KB to {output_path}")
        return output_path
    except (urllib.error.URLError, TimeoutError, RuntimeError) as exc:
        raise RuntimeError(
            "Failed to download the NASA Kepler KOI dataset automatically.\n"
            f"Reason: {exc}\n\n"
            "Manual fallback instructions:\n"
            f"1. Open this URL in your browser:\n   {url}\n"
            f"2. Save the downloaded CSV file to:\n   {output_path}\n"
            "3. Re-run `python src/train_baseline.py`."
        ) from exc


def load_kepler_data(
    csv_path: Path = DEFAULT_KOI_PATH,
    auto_download: bool = True,
) -> tuple[pd.DataFrame, pd.Series, list[str], pd.DataFrame]:
    """Load the Kepler KOI dataset and return features, binary labels, feature names, and raw df.

    Target encoding:
        1 -> CONFIRMED exoplanet
        0 -> FALSE POSITIVE
    """
    csv_path = Path(csv_path)
    if not csv_path.exists():
        if auto_download:
            download_kepler_koi(output_path=csv_path)
        else:
            raise FileNotFoundError(
                f"Dataset not found at {csv_path}. Run `python src/data_loader.py` first."
            )

    df = pd.read_csv(csv_path)
    df = df[df[TARGET_COLUMN].isin(["CONFIRMED", "FALSE POSITIVE"])].copy()

    X = df[FEATURE_COLUMNS].copy()
    y = (df[TARGET_COLUMN] == "CONFIRMED").astype(int)
    return X, y, list(FEATURE_COLUMNS), df


if __name__ == "__main__":
    saved_path = download_kepler_koi()
    X, y, features, _ = load_kepler_data(saved_path, auto_download=False)
    print(f"Loaded {len(X)} rows, {len(features)} features.")
    print("Class balance (1=CONFIRMED, 0=FALSE POSITIVE):")
    print(y.value_counts().to_string())
