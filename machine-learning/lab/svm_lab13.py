"""Lab 13 (Ms. Sania Umer): Support Vector Machine. Solved activity + the three graded tasks.

  python svm_lab13.py iris   [--csv Iris.csv]                      Activity 1: SVC on Iris
  python svm_lab13.py social [--csv Social_Network_dataset.csv]    Task 3: will the customer purchase?
  python svm_lab13.py house  [--csv "house price dataset.csv" --target Price]   Task 2: SVR
  Task 1 (YouTube spam with SVM) is in youtube_spam_three_models.py.

With no --csv each part runs on built-in or generated demo data. Plots go to outputs/.
Column names: Iris.csv uses SepalLengthCm ... Species. Social_Network uses Gender, Age,
EstimatedSalary, Purchased. For the house file, every text column is one-hot encoded and
every other column except --target is used as a feature, so check the target's name first.
"""
import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.metrics import (ConfusionMatrixDisplay, accuracy_score, classification_report,
                             confusion_matrix, mean_absolute_error, mean_squared_error, r2_score)
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.svm import SVC, SVR


def save_cm(y_test, y_pred, labels, title, path):
    cm = confusion_matrix(y_test, y_pred, labels=labels)
    print(cm)
    ConfusionMatrixDisplay(cm, display_labels=labels).plot(cmap="Blues", values_format="d")
    plt.title(title)
    plt.tight_layout()
    plt.savefig(path)
    plt.close()


def iris(csv):
    if csv:
        df = pd.read_csv(csv)
        X = df[["SepalLengthCm", "SepalWidthCm", "PetalLengthCm", "PetalWidthCm"]]
        y = df["Species"]
    else:
        d = load_iris(as_frame=True)
        X = d.data
        X.columns = ["SepalLengthCm", "SepalWidthCm", "PetalLengthCm", "PetalWidthCm"]
        y = d.target.map(dict(enumerate(d.target_names)))
    print(X.describe(), "\nmissing:", X.isnull().sum().sum())
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    scaler = StandardScaler()                      # fit on train only, then transform both
    X_train_s, X_test_s = scaler.fit_transform(X_train), scaler.transform(X_test)
    model = SVC()                                  # default: RBF kernel, C=1
    model.fit(X_train_s, y_train)
    y_pred = model.predict(X_test_s)
    print("SVM accuracy:", accuracy_score(y_test, y_pred))
    print(classification_report(y_test, y_pred, zero_division=0))
    save_cm(y_test, y_pred, model.classes_, "SVM confusion matrix (Iris)", "outputs/svm_iris_cm.png")
    new = pd.DataFrame([[5.1, 3.5, 1.4, 0.2]], columns=X.columns)
    print("New flower ->", model.predict(scaler.transform(new))[0])   # same scaler for new data


def social(csv):
    if csv:
        df = pd.read_csv(csv)
    else:
        rng = np.random.default_rng(0)
        n = 400
        age = rng.integers(18, 60, n)
        sal = rng.integers(15000, 150000, n)
        buy = ((age > 40) | (sal > 100000)).astype(int)
        df = pd.DataFrame({"Gender": rng.choice(["Male", "Female"], n), "Age": age,
                           "EstimatedSalary": sal, "Purchased": buy})
    df = df.drop(columns=[c for c in df.columns if c.lower() in ("user id", "userid", "user_id")])
    df["Gender"] = LabelEncoder().fit_transform(df["Gender"])    # Female 0, Male 1
    X, y = df[["Gender", "Age", "EstimatedSalary"]], df["Purchased"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    scaler = StandardScaler()       # essential: salary is ~1000x larger than age
    X_train_s, X_test_s = scaler.fit_transform(X_train), scaler.transform(X_test)

    print("Kernel comparison:")
    for k in ["linear", "poly", "rbf", "sigmoid"]:
        acc = accuracy_score(y_test, SVC(kernel=k).fit(X_train_s, y_train).predict(X_test_s))
        print(f"  {k:8s} {acc:.3f}")

    grid = GridSearchCV(SVC(), {"kernel": ["linear", "rbf"], "C": [0.1, 1, 10], "gamma": ["scale", 0.1, 1]}, cv=5)
    grid.fit(X_train_s, y_train)
    print("Best parameters (5-fold CV):", grid.best_params_)
    y_pred = grid.predict(X_test_s)
    print("Test accuracy:", accuracy_score(y_test, y_pred))
    print(classification_report(y_test, y_pred, zero_division=0))
    save_cm(y_test, y_pred, [0, 1], "SVM: purchased?", "outputs/svm_social_cm.png")
    new = pd.DataFrame([[1, 30, 87000]], columns=X.columns)   # a 30-year-old man earning 87,000
    print("Will he purchase?", grid.predict(scaler.transform(new))[0])


def house(csv, target):
    if csv:
        df = pd.read_csv(csv)
    else:
        rng = np.random.default_rng(1)
        n = 300
        df = pd.DataFrame({"PropertyType": rng.choice(["House", "Flat"], n),
                           "Location": rng.choice(["City", "Suburb", "Rural"], n),
                           "Area": rng.integers(500, 4000, n), "Bedrooms": rng.integers(1, 6, n),
                           "Bathrooms": rng.integers(1, 4, n), "Age": rng.integers(0, 40, n),
                           "Parking": rng.integers(0, 3, n),
                           "Furnishing": rng.choice(["Furnished", "Semi", "Unfurnished"], n)})
        df[target] = (df.Area * 900 + df.Bedrooms * 200000 - df.Age * 15000
                      + (df.Location == "City") * 1500000 + rng.normal(0, 200000, n))
    print(df.head(), "\nmissing:\n", df.isnull().sum())
    df = df.dropna()
    y = df[target]
    X = pd.get_dummies(df.drop(columns=[target]), drop_first=True)   # one-hot the text columns
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    sx, sy = StandardScaler(), StandardScaler()   # SVR needs the target scaled too
    X_train_s, X_test_s = sx.fit_transform(X_train), sx.transform(X_test)
    y_train_s = sy.fit_transform(y_train.values.reshape(-1, 1)).ravel()
    model = SVR(kernel="rbf", C=10, epsilon=0.1)
    model.fit(X_train_s, y_train_s)
    y_pred = sy.inverse_transform(model.predict(X_test_s).reshape(-1, 1)).ravel()
    print(f"MAE  {mean_absolute_error(y_test, y_pred):,.0f}")
    print(f"RMSE {mean_squared_error(y_test, y_pred) ** 0.5:,.0f}")
    print(f"R2   {r2_score(y_test, y_pred):.3f}")
    plt.scatter(y_test, y_pred, s=12)
    lo, hi = y_test.min(), y_test.max()
    plt.plot([lo, hi], [lo, hi], "r--")
    plt.xlabel("Actual price"); plt.ylabel("Predicted price"); plt.title("SVR: actual vs predicted")
    plt.tight_layout(); plt.savefig("outputs/svr_house.png"); plt.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("part", choices=["iris", "social", "house"])
    ap.add_argument("--csv")
    ap.add_argument("--target", default="Price")
    a = ap.parse_args()
    os.makedirs("outputs", exist_ok=True)
    {"iris": lambda: iris(a.csv), "social": lambda: social(a.csv),
     "house": lambda: house(a.csv, a.target)}[a.part]()
