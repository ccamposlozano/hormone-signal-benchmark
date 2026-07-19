"""Feature-group definitions and preprocessing."""

from __future__ import annotations

FEATURE_GROUPS = {
    "sleep": ["sleep_duration_hours", "sleep_efficiency"],
    "cardiovascular": [
        "resting_heart_rate_bpm",
        "heart_rate_variability_ms",
    ],
    "temperature": ["temperature_deviation_c"],
    "activity": ["steps", "active_minutes"],
    "glucose": ["mean_glucose_mg_dl", "glucose_variability_mg_dl"],
}

FEATURE_GROUPS["combined"] = [
    feature
    for group, features in FEATURE_GROUPS.items()
    if group != "combined"
    for feature in features
]


def available_features(columns: list[str], group: str = "combined") -> list[str]:
    """Return requested features that are present in the input data."""
    if group not in FEATURE_GROUPS:
        raise ValueError(f"Unknown feature group: {group}")
    return [feature for feature in FEATURE_GROUPS[group] if feature in columns]
