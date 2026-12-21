"""
Lab 7 - Linear regression (simple + multiple) with MAE / MSE / RMSE / R2.
  Part 1: simple linear regression (salary vs experience style; use --csv for a real file)
          python regression.py --csv Salary_Data.csv --x YearsExperience --y Salary --predict 5
          python regression.py --csv weight-height.csv --x Height --y Weight --predict 66.9
          python regression.py --csv insurance.csv --x age --y charges --predict 40
  Part 2: multiple regression on the hiring data (experience written as words) - built in.
  Part 3: one-hot encoding of a categorical column (50_Startups 'State' style) - built in.
"""
import argparse
import os

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

OUT = "outputs"
os.makedirs(OUT, exist_ok=True)


def report(y_true, y_pred):
    mse = mean_squared_error(y_true, y_pred)
    print(f"MAE={mean_absolute_error(y_true, y_pred):.3f}  MSE={mse:.3f}  RMSE={mse ** 0.5:.3f}  R2={r2_score(y_true, y_pred):.4f}")


def simple(csv, xcol, ycol, new_x):
    print("=== Simple linear regression ===")
    if csv:
        df = pd.read_csv(csv).dropna(subset=[xcol, ycol])
    else:                                   # demo data shaped like Salary_Data.csv
        r = np.random.default_rng(0)
        exp = np.round(r.uniform(1, 10.5, 30), 1)
        df = pd.DataFrame({"YearsExperience": exp, "Salary": (25000 + 9400 * exp + r.normal(0, 5000, 30)).round()})
        xcol, ycol = "YearsExperience", "Salary"
    X, y = df[[xcol]], df[ycol]                     # X must be 2-D: df[[col]]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LinearRegression().fit(X_train, y_train)
    print(f"Equation: {ycol} = {model.intercept_:.2f} + {model.coef_[0]:.2f} * {xcol}")
    report(y_test, model.predict(X_test))
    print(f"Prediction for {xcol}={new_x}:", round(model.predict(pd.DataFrame({xcol: [new_x]}))[0], 2))
    xs = X.sort_values(xcol)
    plt.scatter(X, y, s=12, label="data")
    plt.plot(xs, model.predict(xs), color="red", label="regression line")
    plt.xlabel(xcol); plt.ylabel(ycol); plt.legend(); plt.title("Simple linear regression")
    plt.savefig(f"{OUT}/simple_regression.png", bbox_inches="tight"); plt.close()


def hiring():
    print("\n=== Multiple linear regression: hiring.csv ===")
    df = pd.DataFrame({"experience": [None, None, "five", "two", "seven", "three", "ten", "eleven"],
                       "test_score(out of 10)": [8, 8, 6, 10, 9, 7, None, 7],
                       "interview_score(out of 10)": [9, 6, 7, 10, 6, 10, 7, 8],
                       "salary($)": [50000, 45000, 60000, 65000, 70000, 62000, 72000, 80000]})
    words = {"zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
             "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}
    df["experience"] = df["experience"].fillna("zero").map(words)            # no experience -> 0
    col = "test_score(out of 10)"
    df[col] = df[col].fillna(df[col].median())                                # missing test score -> median
    X = df.drop(columns="salary($)"); y = df["salary($)"]
    model = LinearRegression().fit(X, y)                                      # tiny data: train on all
    print("Coefficients:", {c: round(float(v), 2) for c, v in zip(X.columns, model.coef_)}, "Intercept:", round(model.intercept_, 2))
    cand = pd.DataFrame([[2, 9, 6], [12, 10, 10]], columns=X.columns)
    print("Candidate A (2 yrs, 9, 6):", round(model.predict(cand)[0], 2))
    print("Candidate B (12 yrs, 10, 10):", round(model.predict(cand)[1], 2))
    print("Largest coefficient per unit -> strongest influence:", X.columns[np.argmax(np.abs(model.coef_))])


def one_hot_demo():
    print("\n=== Multiple regression with a categorical column (50_Startups style) ===")
    r = np.random.default_rng(1)
    n = 50
    df = pd.DataFrame({"R&D Spend": r.uniform(0, 165000, n), "Administration": r.uniform(50000, 180000, n),
                       "Marketing Spend": r.uniform(0, 470000, n),
                       "State": r.choice(["New York", "California", "Florida"], n)})
    df["Profit"] = 50000 + 0.8 * df["R&D Spend"] + 0.03 * df["Marketing Spend"] + r.normal(0, 8000, n)
    X, y = df.drop(columns="Profit"), df["Profit"]
    ct = ColumnTransformer([("state", OneHotEncoder(drop="first"), ["State"])], remainder="passthrough")
    X = ct.fit_transform(X)            # drop_first avoids the dummy-variable trap
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LinearRegression().fit(X_train, y_train)
    report(y_test, model.predict(X_test))
    print("Feature names:", list(ct.get_feature_names_out()))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv"); ap.add_argument("--x"); ap.add_argument("--y"); ap.add_argument("--predict", type=float, default=5)
    a = ap.parse_args()
    simple(a.csv, a.x, a.y, a.predict)
    hiring()
    one_hot_demo()
