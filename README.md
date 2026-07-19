# Hormone Signal Benchmark

An open and reproducible pipeline for standardizing hormonal-health
datasets and evaluating which passive physiological signals are most
informative for hormonal-state prediction.

## Project Overview

Public datasets related to women's hormonal health often use different
variable names, units, measurement frequencies, and target definitions.
These differences make it difficult for researchers to combine datasets
or compare machine-learning models fairly.

This project has two goals:

1. Standardize compatible hormonal-health and wearable variables across
   multiple datasets.
2. Evaluate which groups of physiological signals are most useful for
   predicting hormone-related states.

## Research Questions

1. Can hormonal-health datasets be transformed into a shared data schema?
2. Which passive signal groups provide the most useful information for
   hormone-related prediction tasks?
3. Do the same signal groups remain useful across different datasets?

## Candidate Signal Groups

- Sleep
- Cardiovascular signals
- Temperature
- Physical activity
- Glucose
- Combined multimodal signals

## Planned Datasets

| Dataset | Status | Participants | Signals | Target |
|---|---|---:|---|---|
| mcPHASES | Under review | TBD | Fitbit, glucose, hormones, symptoms | Menstrual phase |
| Second dataset | Searching | TBD | TBD | TBD |

Dataset files are not stored in this repository. Users must obtain them
from their original sources and comply with their licenses and data-use
agreements.

## Planned Workflow

1. Identify relevant public or accessible datasets.
2. Document their variables, populations, licenses, and target labels.
3. Map compatible variables to a shared schema.
4. Standardize names, units, dates, and measurement frequency.
5. Train reproducible baseline models.
6. Compare feature groups using the same evaluation process.
7. Publish results, documentation, and an interactive dashboard.

## Baseline Models

- Majority-class baseline
- Logistic regression
- Random forest

## Evaluation

The initial evaluation includes:

- Macro F1
- Balanced accuracy
- Per-class precision and recall
- Confusion matrix

Whenever participant identifiers are available, train and test data are
separated by participant to reduce data leakage.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python -m src.build_dataset   --input data/sample/synthetic_data.csv   --output data/sample/standardized_data.csv

python -m src.train   --input data/sample/standardized_data.csv   --output results/baseline_metrics.json
```

Launch the dashboard:

```bash
streamlit run app/app.py
```

## Repository Structure

```text
docs/       Dataset inventory, shared schema, and documentation
notebooks/  Exploratory analysis and early experiments
src/        Data standardization, feature engineering, and modeling
app/        Interactive dashboard
results/    Reproducible benchmark outputs
```

## Important Note

The included sample data are entirely synthetic and are intended only to
demonstrate the pipeline. They must not be interpreted as medical evidence
or used for clinical decision-making.
