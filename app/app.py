"""Streamlit dashboard for benchmark results."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Hormone Signal Benchmark", layout="wide")
st.title("Hormone Signal Benchmark")
st.caption("Research prototype — not for clinical use")

data_path = Path("data/sample/standardized_data.csv")
fallback_path = Path("data/sample/synthetic_data.csv")

selected_path = data_path if data_path.exists() else fallback_path
df = pd.read_csv(selected_path)

st.subheader("Sample Data")
st.write(f"Loaded `{selected_path}`")
st.dataframe(df.head(50), use_container_width=True)

metrics_path = Path("results/baseline_metrics.json")
if metrics_path.exists():
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    rows = []
    for model_name, values in metrics["models"].items():
        rows.append({
            "model": model_name,
            "macro_f1": values["macro_f1"],
            "balanced_accuracy": values["balanced_accuracy"],
        })
    st.subheader("Baseline Results")
    st.dataframe(pd.DataFrame(rows), use_container_width=True)
else:
    st.info("Run `python -m src.train ...` to generate benchmark results.")
