"""Reusable training utilities with leak-free scikit-learn pipelines."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def split_data(
    X: pd.DataFrame,
    y: pd.Series,
    test_size: float = 0.2,
    random_state: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """Stratified train/test split performed before any preprocessing to prevent leakage."""
    return train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )


def build_logistic_regression_pipeline(random_state: int = 42) -> Pipeline:
    """Create a median-imputation + standardization + Logistic Regression pipeline."""
    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            (
                "model",
                LogisticRegression(
                    max_iter=1000,
                    random_state=random_state,
                ),
            ),
        ]
    )


def build_random_forest_pipeline(random_state: int = 42) -> Pipeline:
    """Create a median-imputation + Random Forest pipeline."""
    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            (
                "model",
                RandomForestClassifier(
                    n_estimators=200,
                    random_state=random_state,
                    n_jobs=-1,
                ),
            ),
        ]
    )


def train_baseline_models(
    X_train: pd.DataFrame,
    y_train: pd.Series,
    random_state: int = 42,
) -> dict[str, Pipeline]:
    """Fit Logistic Regression and Random Forest baselines on the training split."""
    models = {
        "Logistic Regression": build_logistic_regression_pipeline(random_state=random_state),
        "Random Forest": build_random_forest_pipeline(random_state=random_state),
    }
    for name, pipeline in models.items():
        print(f"Training {name} ...")
        pipeline.fit(X_train, y_train)
    return models


def save_model(model: Any, output_path: Path) -> Path:
    """Persist a trained model/pipeline to disk with joblib."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, output_path)
    return output_path
