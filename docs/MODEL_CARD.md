# Model Card

## Model Purpose

The baseline models compare the predictive value of passive physiological
signal groups for a hormone-related classification target.

## Models

- Majority-class classifier
- Logistic regression
- Random forest

## Evaluation

- Macro F1
- Balanced accuracy
- Per-class precision and recall
- Confusion matrix

## Leakage Prevention

When participant identifiers exist, the pipeline uses group-aware train/test
splitting so records from one participant do not appear in both sets.

## Limitations

These models are research baselines, not medical devices. Performance on a
single dataset does not establish clinical validity or generalizability.
