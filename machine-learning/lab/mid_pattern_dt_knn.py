"""
Lab mid / lab final pattern: full preprocessing -> Decision Tree -> KNN -> compare.

    python mid_pattern_dt_knn.py --csv stroke-dataset.csv --target stroke
    python mid_pattern_dt_knn.py --csv dataset_heart.csv --target "heart disease"
    python mid_pattern_dt_knn.py            # no file: makes a demo dataset with the stroke columns

Works on any CSV: numeric columns get median imputation, text columns get
most-frequent imputation + one-hot encoding.
"""
import argparse
import os

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                      # save plots to files, no window needed
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             confusion_matrix, classification_report, ConfusionMatrixDisplay)

OUT = "outputs"
os.makedirs(OUT, exist_ok=True)


def demo_stroke(n=600, seed=0):
    """Synthetic data with the Kaggle stroke dataset's columns (only for running without the file)."""
    r = np.random.default_rng(seed)
    age = r.integers(1, 82, n).astype(float)
    glucose = r.normal(105, 40, n).clip(55, 270)
    bmi = r.normal(28, 7, n).clip(12, 60)
    bmi[r.random(n) < 0.04] = np.nan                     # missing values like the real file
    hyper = (r.random(n) < 0.1 + age / 400).astype(int)
    heart = (r.random(n) < 0.05 + age / 800).astype(int)
    logit = -7 + 0.06 * age + 0.01 * glucose + 0.8 * hyper + 0.8 * heart
    stroke = (r.random(n) < 1 / (1 + np.exp(-logit))).astype(int)
    df = pd.DataFrame({
        "id": np.arange(n), "gender": r.choice(["Male", "Female", "Other"], n, p=[.45, .549, .001]),
        "age": age, "hypertension": hyper, "heart_disease": heart,
        "ever_married": np.where(age > 25, r.choice(["Yes", "No"], n, p=[.8, .2]), "No"),
        "work_type": r.choice(["Private", "Self-employed", "Govt_job", "children", "Never_worked"], n),
        "Residence_type": r.choice(["Urban", "Rural"], n), "avg_glucose_level": glucose.round(2),
        "bmi": bmi.round(1), "smoking_status": r.choice(["never smoked", "formerly smoked", "smokes", "Unknown"], n),
        "stroke": stroke})
    return pd.concat([df, df.sample(10, random_state=1)])      # add duplicate rows to remove


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv")
    ap.add_argument("--target", default="stroke")
    ap.add_argument("--k", type=int, default=5)
    args = ap.parse_args()

    # 1. Load and display -------------------------------------------------------
    df = pd.read_csv(args.csv) if args.csv else demo_stroke()
    df.columns = df.columns.str.strip()                  # heart csv has trailing spaces in names
    target = args.target.strip()
    print("First five records:\n", df.head())
    print("\nLast five records:\n", df.tail())

    # 2. Structure ---------------------------------------------------------------
    print("\nShape (rows, columns):", df.shape)
    print("Columns:", df.columns.tolist())
    print("\nData types:\n", df.dtypes)
    df.info()
    print("\nSummary statistics:\n", df.describe(include="all").T)

    # 3. Missing values -------------------------------------------------------------
    print("\nMissing values per column:\n", df.isnull().sum())
    print("Total missing values:", int(df.isnull().sum().sum()))

    # 4. Duplicate rows -------------------------------------------------------------
    dups = int(df.duplicated().sum())
    print("\nDuplicate records found:", dups)
    df = df.drop_duplicates()
    print("Duplicate records removed:", dups, "-> shape", df.shape)

    # 5. Duplicate column names / identical columns ---------------------------------
    dup_names = df.columns[df.columns.duplicated()].tolist()
    print("Duplicate column names:", dup_names)
    df = df.loc[:, ~df.columns.duplicated()]
    same_content = df.T.duplicated()
    print("Columns with identical content removed:", df.columns[same_content].tolist())
    df = df.loc[:, ~same_content.values]

    # 6. Target and features --------------------------------------------------------
    if "id" in df.columns:                              # an ID carries no information
        df = df.drop(columns="id")
    y = df[target]
    if set(y.dropna().unique()) == {1, 2}:              # heart dataset codes 1 = absent, 2 = present
        y = y.map({1: 0, 2: 1})
    X = df.drop(columns=target)
    print("\nTarget distribution:\n", y.value_counts())

    # 7. Missing values + encoding ---------------------------------------------------
    num_cols = X.select_dtypes(include="number").columns
    cat_cols = X.select_dtypes(exclude="number").columns
    X[num_cols] = X[num_cols].fillna(X[num_cols].median())
    for c in cat_cols:
        X[c] = X[c].fillna(X[c].mode()[0])
    X = pd.get_dummies(X, columns=list(cat_cols), drop_first=True, dtype=int)
    print("Missing after imputation:", int(X.isnull().sum().sum()), "| features after encoding:", X.shape[1])

    # 8. 70/30 split (stratify keeps the class ratio; stroke is very imbalanced) -----
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=42, stratify=y)
    print("Train:", X_train.shape, "Test:", X_test.shape)

    def evaluate(name, y_pred):
        print(f"\n===== {name} =====")
        print("Accuracy :", round(accuracy_score(y_test, y_pred), 4))
        print("Precision:", round(precision_score(y_test, y_pred, zero_division=0), 4))
        print("Recall   :", round(recall_score(y_test, y_pred, zero_division=0), 4))
        print("F1-score :", round(f1_score(y_test, y_pred, zero_division=0), 4))
        cm = confusion_matrix(y_test, y_pred)
        print("Confusion matrix:\n", cm)
        print(classification_report(y_test, y_pred, zero_division=0))
        ConfusionMatrixDisplay(cm).plot(cmap="Blues")
        plt.title(f"{name} confusion matrix")
        plt.savefig(f"{OUT}/{name.replace(' ', '_')}_cm.png", bbox_inches="tight")
        plt.close()
        return f1_score(y_test, y_pred, zero_division=0), accuracy_score(y_test, y_pred)

    # 9-12. Decision tree (no scaling needed) -----------------------------------------
    dt = DecisionTreeClassifier(criterion="entropy", max_depth=5, random_state=42)
    dt.fit(X_train, y_train)
    dt_scores = evaluate("Decision Tree", dt.predict(X_test))
    plt.figure(figsize=(22, 10))
    plot_tree(dt, feature_names=X.columns, class_names=[str(c) for c in dt.classes_], filled=True, fontsize=7)
    plt.savefig(f"{OUT}/decision_tree.png", bbox_inches="tight")
    plt.close()

    # Q2. KNN on the same split, with scaling (fit on train only) ---------------------
    scaler = StandardScaler()
    Xtr_s = scaler.fit_transform(X_train)
    Xte_s = scaler.transform(X_test)
    knn = KNeighborsClassifier(n_neighbors=args.k)
    knn.fit(Xtr_s, y_train)
    knn_scores = evaluate("KNN", knn.predict(Xte_s))

    # pick K with the best accuracy (show it in the viva)
    for k in [1, 3, 5, 7, 9, 11]:
        acc = KNeighborsClassifier(n_neighbors=k).fit(Xtr_s, y_train).score(Xte_s, y_test)
        print(f"K={k}: accuracy={acc:.4f}")

    # Comparison --------------------------------------------------------------------
    print("\nComparison (F1, accuracy):  DT", np.round(dt_scores, 4), " KNN", np.round(knn_scores, 4))
    better = "Decision Tree" if dt_scores[0] >= knn_scores[0] else "KNN"
    pos = y.mean()
    print(f"Better on F1: {better}. Positive class is {pos:.0%} of the data; when it is rare, accuracy is "
          "misleading (predicting the majority class for everyone already scores high), so compare recall and F1.")


if __name__ == "__main__":
    main()
