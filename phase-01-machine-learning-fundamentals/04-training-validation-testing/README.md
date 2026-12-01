# 04 — Training, Validation, and Testing

A model needs to be evaluated on data that was not used to fit it. Otherwise, its reported performance may be overly optimistic.

## Three common data splits

- **Training set:** Used to fit model parameters.
- **Validation set:** Used during model selection and tuning, such as choosing hyperparameters or comparing candidate models.
- **Test set:** Held back until the end for an unbiased final evaluation of the selected approach.

A possible split is 70% training, 15% validation, and 15% test. This is an example, not a universal rule. The right split depends on dataset size, class balance, time, and the problem.

## Example with 10,000 rows

| Split | Example size | Purpose |
|---|---:|---|
| Training | 7,000 | Learn patterns |
| Validation | 1,500 | Tune and compare |
| Test | 1,500 | Final evaluation |

## Avoid data leakage

Data leakage occurs when information unavailable at prediction time influences training or evaluation.

Examples:

- Using a future repayment outcome to predict today's default.
- Fitting a scaler or imputer on the full dataset before splitting.
- Accidentally including duplicate records in both train and test sets.

Fit preprocessing steps only on training data. Use a pipeline so the same transformations are applied consistently to validation, test, and production data.

## Time-series data

For time-dependent problems, a random split may let future records influence a model evaluated on the past. Use chronological splits instead: train on earlier dates, validate on later dates, and test on the latest period.

## Cross-validation

Cross-validation repeatedly trains and validates on different folds of the available training data. It can provide a more stable estimate during model selection. Keep the final test set separate.

## Check your understanding

1. Which split is used to fit model parameters?
2. Which split should be used for the final evaluation?
3. Why can fitting a scaler before splitting cause leakage?
4. Why might a time-based split be better for forecasting?
