# Phase 01 — Exercises

Try these before looking up explanations. Use synthetic or public learning datasets only.

## Exercise 1: Identify the learning type

For each scenario, identify supervised or unsupervised learning and explain why.

1. Predict whether a transaction is fraudulent using historical fraud labels.
2. Group customers by purchasing patterns without pre-existing segment labels.
3. Predict tomorrow's electricity demand using historical demand values.

## Exercise 2: Classification or regression?

1. Predict whether a customer will default.
2. Estimate a property's sale price.
3. Predict the number of support tickets tomorrow.
4. Classify an email as spam or not spam.

## Exercise 3: Dataset splits

You have 20,000 labeled records. Propose a training/validation/test split and explain the purpose of each part. Explain why a chronological split may be needed for time-dependent data.

## Exercise 4: Diagnose model fit

A model has 98% training accuracy and 68% validation accuracy. What might this indicate? Suggest three actions.

A second model has 61% training accuracy and 60% validation accuracy. What might this indicate? Suggest two actions.

## Exercise 5: Confusion matrix

A fraud classifier produces TP=40, TN=850, FP=60, FN=50.

Calculate:
- Accuracy
- Precision
- Recall
- F1 score

Explain which error type might be especially costly in this use case.

## Exercise 6: Regression metrics

Actual house prices (lakh): 40, 50, 60.
Predictions (lakh): 44, 47, 54.

Calculate MAE and RMSE. You can verify your answer using `examples/regression_metrics.py` after adapting the values.

## Exercise 7: Feature engineering

Given monthly income, monthly debt payment, customer age, and account opening date:
- Identify possible features.
- Propose two derived features.
- Identify one possible leakage risk.
- Explain how you would keep training and inference preprocessing consistent.

## Exercise 8: Run the example

1. Create and activate a virtual environment.
2. Install `examples/requirements.txt`.
3. Run `examples/loan_default_classification.py`.
4. Record the confusion matrix and classification report.
5. Explain precision and recall in plain language.

## Reflection

Write a short paragraph answering: “What does an MLOps engineer need to understand about an ML model before deploying it?”
