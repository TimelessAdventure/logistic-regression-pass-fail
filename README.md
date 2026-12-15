# Student Pass or Fail Predictor using Logistic Regression

A Python script that trains a `scikit-learn` Logistic Regression classifier on a sample student dataset and predicts whether a new student will pass or fail based on interactive CLI input.

## Features

- Builds an in-memory training dataset with `pandas`.
- Fits a binary `LogisticRegression` model on three numeric features:
  - `hour_studied`
  - `attendance_percentage`
  - `revou_score`
- Accepts interactive user input via the terminal and prints a `Pass` or `Fail` prediction.

## Requirements

- Python 3.8+
- `pandas`
- `scikit-learn`

Install dependencies:

```bash
pip install pandas scikit-learn
