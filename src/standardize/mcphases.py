"""Standardization helpers for the mcPHASES dataset."""

from __future__ import annotations

import pandas as pd

COLUMN_MAP = {
    "participant": "participant_id",
    "day": "date",
    "sleep_hours": "sleep_duration_hours",
    "sleep_eff": "sleep_efficiency",
    "resting_hr": "resting_heart_rate_bpm",
    "hrv": "heart_rate_variability_ms",
    "temp_delta": "temperature_deviation_c",
    "step_count": "steps",
    "active_mins": "active_minutes",
    "mean_glucose": "mean_glucose_mg_dl",
    "glucose_sd": "glucose_variability_mg_dl",
    "phase": "target",
}


def standardize_mcphases(df: pd.DataFrame) -> pd.DataFrame:
    """Map mcPHASES-like columns into the shared participant-day schema."""
    standardized = df.rename(columns=COLUMN_MAP).copy()
    standardized["dataset"] = "mcPHASES"
    standardized["participant_id"] = standardized["participant_id"].astype(str)
    standardized["date"] = pd.to_datetime(standardized["date"], errors="raise").dt.date
    return standardized
