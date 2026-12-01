# 07 — Feature Engineering

Feature engineering is the process of preparing and transforming raw data into useful input variables for a machine-learning model.

## Features and target

Suppose a dataset contains:

| Salary | Monthly loan payment | Age | Defaulted |
|---:|---:|---:|---|
| 50,000 | 20,000 | 30 | No |
| 30,000 | 18,000 | 45 | Yes |

Possible features are salary, monthly loan payment, and age. The target is `Defaulted`.

## Example: derive a debt-to-income ratio

`debt_to_income = monthly_debt_payment / monthly_income`

For income 50,000 and monthly debt payment 20,000:

`debt_to_income = 20,000 / 50,000 = 0.40` (40%)

This derived feature may provide a useful signal. Whether it improves a model must be tested.

## Common techniques

| Technique | Purpose |
|---|---|
| Missing-value handling | Deal with absent values |
| Categorical encoding | Represent categories numerically |
| Scaling | Put numeric features on comparable scales |
| Feature extraction | Derive useful variables from raw data |
| Feature selection | Retain useful variables and remove unhelpful ones |
| Date/time features | Derive day, month, elapsed time, or seasonality |

Not every algorithm needs scaling. Tree-based models often need it less than distance-based or gradient-based methods.

## Data leakage warning

Only use information that would be available at prediction time. Do not create a feature using future events or an outcome that occurs after the prediction point.

Learn preprocessing parameters (such as imputation values and scaling statistics) from training data only. Apply the fitted transformation to validation, test, and production data.

## Training-serving consistency

MLOps teams must ensure the feature transformations used in training are the same as those used for inference. Inconsistent transformations can cause training-serving skew and unreliable predictions.

## Check your understanding

1. What is the difference between a feature and a target?
2. Give an example of a feature derived from two existing columns.
3. Why can future information create data leakage?
4. Why should training and inference use consistent transformations?
