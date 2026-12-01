# 03 — Classification vs Regression

Both are common supervised-learning tasks. The key difference is the type of target being predicted.

## Classification

Classification predicts a class or category.

Examples:

- Fraud / not fraud.
- Spam / not spam.
- Loan default / no default.
- Support ticket category.

A classifier may output a score or probability for each class. A decision threshold converts a score into a predicted class. The threshold should be selected with the real costs of false positives and false negatives in mind.

## Regression

Regression predicts a numeric quantity.

Examples:

- House price.
- Monthly sales.
- Energy consumption.
- Delivery duration.

## Comparison

| Classification | Regression |
|---|---|
| Categorical target | Numeric target |
| Fraud / not fraud | Transaction amount |
| Spam / not spam | House price |
| Often evaluated with precision, recall, F1, ROC-AUC | Often evaluated with MAE, RMSE, R² |

## Example

If the question is “Will this customer default?” it is classification.

If the question is “How much will this customer spend next month?” it is regression.

## Check your understanding

For each task, identify classification or regression:

1. Predict tomorrow's temperature.
2. Detect a fraudulent transaction.
3. Predict a property's selling price.
4. Categorize a customer support request.
