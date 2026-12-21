"""
Lab 11 - Logistic regression.
 Part 1: binary, one feature (insurance_data.csv: age -> bought_insurance), manual sigmoid check.
         python logistic_regression.py --csv insurance_data.csv
 Part 2: multiclass on sklearn's digits (8x8 images, 10 classes).
 Part 3: multiclass on Iris + predicting new flowers.
 Part 4: Titanic template (python logistic_regression.py --titanic train.csv).
"""
import argparse
import math

import numpy as np
import pandas as pd
from sklearn.datasets import load_digits, load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


def binary_insurance(csv):
    print("=== Binary logistic regression: age -> bought_insurance ===")
    if csv:
        df = pd.read_csv(csv).dropna(subset=["age", "bought_insurance"])
    else:                                    # same shape as the lab's 27-row file
        ages = [22, 25, 47, 52, 46, 56, 55, 60, 62, 61, 18, 28, 27, 29, 49, 55, 25, 58, 19, 18, 21, 26, 40, 45, 50, 54, 23]
        bought = [0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0]
        df = pd.DataFrame({"age": ages, "bought_insurance": bought})
    X, y = df[["age"]], df["bought_insurance"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0, stratify=y)
    model = LogisticRegression().fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("Confusion matrix:\n", confusion_matrix(y_test, y_pred))
    print("Probabilities [P(0), P(1)]:\n", model.predict_proba(X_test).round(3))
    w, b = model.coef_[0][0], model.intercept_[0]
    print(f"z = {b:.3f} + {w:.3f}*age ; decision boundary age = {-b / w:.1f}")
    z = b + w * 35
    p = sigmoid(z)
    print(f"Manual: age 35 -> z={z:.3f}, p={p:.3f} -> {'buys' if p >= 0.5 else 'does not buy'}")
    print("Model  : age 35 ->", model.predict_proba(pd.DataFrame({"age": [35]}))[0].round(3))


def digits_multiclass():
    print("\n=== Multiclass logistic regression on digits ===")
    d = load_digits()
    X_train, X_test, y_train, y_test = train_test_split(d.data, d.target, test_size=0.2, random_state=0, stratify=d.target)
    model = LogisticRegression(max_iter=5000).fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print("Accuracy:", round(model.score(X_test, y_test), 4))
    print("First 10 actual   :", y_test[:10])
    print("First 10 predicted:", y_pred[:10])
    print("coef_ shape:", model.coef_.shape, "(one weight vector per class: 10 x 64 pixels)")


def iris_multiclass():
    print("\n=== Multiclass logistic regression on Iris ===")
    iris = load_iris(as_frame=True)
    X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2, random_state=42, stratify=iris.target)
    model = LogisticRegression(max_iter=1000).fit(X_train, y_train)
    print("Accuracy:", round(accuracy_score(y_test, model.predict(X_test)), 4))
    print(classification_report(y_test, model.predict(X_test), target_names=iris.target_names))
    new = pd.DataFrame([[5.0, 3.4, 1.5, 0.2], [6.0, 2.7, 4.5, 1.5], [7.2, 3.0, 6.0, 2.2]], columns=iris.data.columns)
    print("New samples ->", iris.target_names[model.predict(new)].tolist())
    print("Softmax probabilities:\n", model.predict_proba(new).round(3))


def titanic(csv):
    print("\n=== Titanic (Kaggle train.csv) ===")
    df = pd.read_csv(csv)
    df = df[["Survived", "Pclass", "Sex", "Age", "Fare", "SibSp", "Parch", "Embarked"]].copy()
    df["Age"] = df["Age"].fillna(df["Age"].median())
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
    df["Sex"] = df["Sex"].map({"male": 0, "female": 1})
    df = pd.get_dummies(df, columns=["Embarked"], drop_first=True, dtype=int)
    X, y = df.drop(columns="Survived"), df["Survived"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    sc = StandardScaler()
    model = LogisticRegression(max_iter=1000).fit(sc.fit_transform(X_train), y_train)
    y_pred = model.predict(sc.transform(X_test))
    print("Accuracy:", round(accuracy_score(y_test, y_pred), 4))
    print(classification_report(y_test, y_pred))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv"); ap.add_argument("--titanic")
    a = ap.parse_args()
    binary_insurance(a.csv)
    digits_multiclass()
    iris_multiclass()
    if a.titanic:
        titanic(a.titanic)
