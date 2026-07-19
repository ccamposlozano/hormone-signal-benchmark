"""Train reproducible baseline models."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupShuffleSplit, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from src.evaluate import evaluate_predictions
from src.features import available_features


def split_data(df: pd.DataFrame, test_size: float = 0.25, random_state: int = 42):
    """Use participant-level splitting when identifiers are available."""
    if "participant_id" in df.columns and df["participant_id"].nunique() > 1:
        splitter = GroupShuffleSplit(
            n_splits=1, test_size=test_size, random_state=random_state
        )
        train_idx, test_idx = next(
            splitter.split(df, groups=df["participant_id"])
        )
        return df.iloc[train_idx], df.iloc[test_idx]

    return train_test_split(
        df,
        test_size=test_size,
        random_state=random_state,
        stratify=df["target"],
    )


def train_models(df: pd.DataFrame) -> dict:
    features = available_features(df.columns.tolist())
    if not features:
        raise ValueError("No recognized benchmark features were found.")
    if "target" not in df.columns:
        raise ValueError("Input data must contain a 'target' column.")

    train_df, test_df = split_data(df)
    X_train, y_train = train_df[features], train_df["target"]
    X_test, y_test = test_df[features], test_df["target"]

    preprocessing = ColumnTransformer(
        [(
            "numeric",
            Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler()),
            ]),
            features,
        )]
    )

    models = {
        "majority_class": DummyClassifier(strategy="most_frequent"),
        "logistic_regression": Pipeline([
            ("preprocessing", preprocessing),
            ("model", LogisticRegression(max_iter=2000, random_state=42)),
        ]),
        "random_forest": Pipeline([
            ("preprocessing", preprocessing),
            ("model", RandomForestClassifier(
                n_estimators=300,
                random_state=42,
                class_weight="balanced",
            )),
        ]),
    }

    results = {
        "features": features,
        "train_rows": len(train_df),
        "test_rows": len(test_df),
        "models": {},
    }

    for name, model in models.items():
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)
        results["models"][name] = evaluate_predictions(y_test, predictions)

    return results


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    frame = pd.read_csv(args.input)
    metrics = train_models(frame)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(f"Wrote metrics to {args.output}")
