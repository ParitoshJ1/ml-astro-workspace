"""Reusable model evaluation utilities."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)


def evaluate_model(
    model: Any,
    X_test: pd.DataFrame,
    y_test: pd.Series,
    model_name: str,
) -> dict[str, Any]:
    """Compute binary classification metrics and confusion matrix on the test set."""
    y_pred = model.predict(X_test)
    return {
        "model_name": model_name,
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision": float(precision_score(y_test, y_pred, zero_division=0)),
        "recall": float(recall_score(y_test, y_pred, zero_division=0)),
        "f1": float(f1_score(y_test, y_pred, zero_division=0)),
        "confusion_matrix": confusion_matrix(y_test, y_pred),
    }


def print_evaluation_report(metrics: dict[str, Any]) -> None:
    """Print formatted classification metrics and confusion matrix."""
    cm: np.ndarray = metrics["confusion_matrix"]
    print(f"\n=== {metrics['model_name']} ===")
    print(f"Accuracy : {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall   : {metrics['recall']:.4f}")
    print(f"F1-Score : {metrics['f1']:.4f}")
    print("Confusion Matrix (rows=Actual [0=FP, 1=CONFIRMED], cols=Predicted):")
    print(f"  Actual 0 (False Positive): TN={cm[0, 0]:4d}  FP={cm[0, 1]:4d}")
    print(f"  Actual 1 (Confirmed)     : FN={cm[1, 0]:4d}  TP={cm[1, 1]:4d}")
