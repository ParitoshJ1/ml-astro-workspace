"""End-to-end astronomy baseline: NASA Kepler Exoplanet candidate classification.

Run from the workspace root:
    D:\\ml-astro-workspace\\ml-astro\\Scripts\\python.exe src\\train_baseline.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure sibling modules in src/ are importable regardless of working directory.
SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from data_loader import PROCESSED_DATA_DIR, WORKSPACE_ROOT, load_kepler_data
from evaluate import evaluate_model, print_evaluation_report
from train import save_model, split_data, train_baseline_models


def main() -> int:
    print("=== NASA Kepler Exoplanet Baseline Pipeline ===")
    X, y, feature_names, _ = load_kepler_data(auto_download=True)

    print(f"\nDataset loaded: {len(X)} rows x {len(feature_names)} features")
    class_counts = y.value_counts().sort_index()
    print(
        f"Class distribution -> 0 (FALSE POSITIVE): {class_counts.get(0, 0)}, "
        f"1 (CONFIRMED): {class_counts.get(1, 0)}"
    )

    missing_total = int(X.isna().sum().sum())
    print(f"Total missing values across features (handled inside Pipeline): {missing_total}")

    # Split BEFORE any imputation or scaling to guarantee zero data leakage.
    X_train, X_test, y_train, y_test = split_data(X, y, test_size=0.2, random_state=42)
    print(f"Train split: {len(X_train)} rows | Test split: {len(X_test)} rows")

    # Save processed splits for reproducibility and notebook reuse.
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    X_train.assign(target=y_train).to_csv(PROCESSED_DATA_DIR / "kepler_train.csv", index=False)
    X_test.assign(target=y_test).to_csv(PROCESSED_DATA_DIR / "kepler_test.csv", index=False)

    models = train_baseline_models(X_train, y_train, random_state=42)

    results = []
    for name, pipeline in models.items():
        metrics = evaluate_model(pipeline, X_test, y_test, model_name=name)
        print_evaluation_report(metrics)
        results.append((metrics["f1"], name, pipeline))

    results.sort(key=lambda item: item[0], reverse=True)
    best_f1, best_name, best_pipeline = results[0]
    model_path = WORKSPACE_ROOT / "models" / "kepler_baseline_best.joblib"
    save_model(best_pipeline, model_path)

    print(f"\nBest model: {best_name} (F1={best_f1:.4f})")
    print(f"Saved model artifact to: {model_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
