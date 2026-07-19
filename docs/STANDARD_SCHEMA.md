# Standard Schema

Each standardized record represents one participant-day.

## Required Columns

| Column | Type | Description |
|---|---|---|
| `participant_id` | string | De-identified participant identifier |
| `date` | date | Calendar date in ISO-8601 format |
| `target` | string | Prediction target, such as menstrual phase |

## Candidate Feature Columns

| Column | Unit | Signal group |
|---|---|---|
| `sleep_duration_hours` | hours | Sleep |
| `sleep_efficiency` | proportion | Sleep |
| `resting_heart_rate_bpm` | beats/min | Cardiovascular |
| `heart_rate_variability_ms` | milliseconds | Cardiovascular |
| `temperature_deviation_c` | degrees Celsius | Temperature |
| `steps` | count | Physical activity |
| `active_minutes` | minutes | Physical activity |
| `mean_glucose_mg_dl` | mg/dL | Glucose |
| `glucose_variability_mg_dl` | mg/dL | Glucose |

## Standardization Rules

1. Use one row per participant per calendar day.
2. Parse dates using ISO-8601 format.
3. Keep participant identifiers as strings.
4. Convert signal units before combining datasets.
5. Represent missing values as null/NA rather than sentinel numbers.
6. Preserve the source dataset name in `dataset`.
7. Avoid deriving features with information from future dates.
