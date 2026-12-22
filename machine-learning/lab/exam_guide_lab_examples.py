"""Runs every code example in the lab part of EXAM-GUIDE.md and prints the outputs quoted there.

    python exam_guide_lab_examples.py          # all parts
    python exam_guide_lab_examples.py svm      # only the part whose name contains "svm"

Needs: pip install scikit-learn pandas matplotlib
Uses only built-in scikit-learn datasets, so it runs with no CSV files.
"""
import sys

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (accuracy_score, classification_report, confusion_matrix,
                             f1_score, mean_absolute_error, mean_squared_error,
                             precision_score, r2_score, recall_score)
from sklearn.model_selection import GridSearchCV, cross_val_score, train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

PARTS = []


def part(fn):
    PARTS.append(fn)
    return fn


def h(t):
    print("\n" + "=" * 60 + "\n" + t + "\n" + "=" * 60)


@part
def dt_knn():
    h("Task A: preprocessing + Decision Tree + KNN (breast cancer data)")
    data = load_breast_cancer(as_frame=True)
    df = data.frame                                  # 569 rows, 30 features + 'target'
    print("shape:", df.shape)
    print("missing values in total:", df.isnull().sum().sum())
    print("duplicate rows:", df.duplicated().sum())
    df = df.drop_duplicates()
    X = df.drop(columns=["target"])
    y = df["target"]                                 # 1 = benign, 0 = malignant
    print("class counts:", y.value_counts().to_dict())
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.30, random_state=42, stratify=y)
    print("train/test:", X_train.shape, X_test.shape)

    dt = DecisionTreeClassifier(criterion="entropy", max_depth=4, random_state=42)
    dt.fit(X_train, y_train)
    p = dt.predict(X_test)
    print("\nDecision Tree")
    print("accuracy :", round(accuracy_score(y_test, p), 3))
    print("precision:", round(precision_score(y_test, p), 3))
    print("recall   :", round(recall_score(y_test, p), 3))
    print("f1       :", round(f1_score(y_test, p), 3))
    print("confusion matrix:\n", confusion_matrix(y_test, p))
    print("recall of malignant (pos_label=0):", round(recall_score(y_test, p, pos_label=0), 3))

    sc = StandardScaler()
    X_train_s = sc.fit_transform(X_train)
    X_test_s = sc.transform(X_test)
    knn = KNeighborsClassifier(n_neighbors=5)
    knn.fit(X_train_s, y_train)
    p2 = knn.predict(X_test_s)
    print("\nKNN (k=5, scaled)")
    print("accuracy :", round(accuracy_score(y_test, p2), 3))
    print("precision:", round(precision_score(y_test, p2), 3))
    print("recall   :", round(recall_score(y_test, p2), 3))
    print("f1       :", round(f1_score(y_test, p2), 3))
    print("confusion matrix:\n", confusion_matrix(y_test, p2))

    knn_raw = KNeighborsClassifier(n_neighbors=5).fit(X_train, y_train)
    print("\nKNN without scaling, accuracy:", round(accuracy_score(y_test, knn_raw.predict(X_test)), 3))
    for k in (1, 3, 5, 7, 9):
        a = accuracy_score(y_test, KNeighborsClassifier(n_neighbors=k).fit(X_train_s, y_train).predict(X_test_s))
        print(f"   k={k}: accuracy {a:.3f}")


@part
def svm():
    h("Task B: Lab 13 activity, SVM on Iris")
    iris = load_iris(as_frame=True)
    X, y = iris.data, iris.target
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y)
    sc = StandardScaler()
    X_train_s = sc.fit_transform(X_train)
    X_test_s = sc.transform(X_test)
    model = SVC()                                    # default kernel='rbf', C=1.0
    model.fit(X_train_s, y_train)
    p = model.predict(X_test_s)
    print("accuracy:", round(accuracy_score(y_test, p), 3))
    print(confusion_matrix(y_test, p))
    print(classification_report(y_test, p, target_names=iris.target_names))
    new = pd.DataFrame([[5.1, 3.5, 1.4, 0.2]], columns=X.columns)
    print("new flower [5.1, 3.5, 1.4, 0.2] ->", iris.target_names[model.predict(sc.transform(new))[0]])
    print("TRAP, same flower NOT scaled ->", iris.target_names[model.predict(new.values)[0]])
    print("support vectors per class:", model.n_support_)
    for k in ("linear", "poly", "rbf", "sigmoid"):
        a = accuracy_score(y_test, SVC(kernel=k).fit(X_train_s, y_train).predict(X_test_s))
        print(f"   kernel={k:<8} accuracy {a:.3f}")
    grid = GridSearchCV(SVC(), {"C": [0.1, 1, 10], "kernel": ["linear", "rbf"], "gamma": ["scale", 0.1, 1]}, cv=5)
    grid.fit(X_train_s, y_train)
    print("grid search best:", grid.best_params_, "cv score", round(grid.best_score_, 3),
          "test", round(grid.score(X_test_s, y_test), 3))


@part
def regression():
    h("Task C: linear regression (same data as practice P14)")
    df = pd.DataFrame({"x": [1, 2, 3, 4, 5], "y": [3, 5, 7, 10, 11]})
    model = LinearRegression().fit(df[["x"]], df["y"])
    print("slope (coef_):", round(model.coef_[0], 3), " intercept:", round(model.intercept_, 3))
    print("predict x=6:", round(model.predict(pd.DataFrame({"x": [6]}))[0], 3))
    pred = model.predict(df[["x"]])
    mse = mean_squared_error(df["y"], pred)
    print("MAE", round(mean_absolute_error(df["y"], pred), 3), "MSE", round(mse, 3),
          "RMSE", round(mse ** 0.5, 3), "R2", round(r2_score(df["y"], pred), 3))


@part
def kmeans():
    h("Task D: K-means on the past-paper points (Euclidean)")
    pts = np.array([[1, 1], [1, 0], [0, 2], [2, 4], [3, 5]])
    km = KMeans(n_clusters=2, init=np.array([[1, 1], [0, 2]]), n_init=1, max_iter=10).fit(pts)
    print("labels for A..E:", km.labels_.tolist())
    print("centroids:", np.round(km.cluster_centers_, 2).tolist())
    print("inertia (SSE):", round(km.inertia_, 3))


@part
def nb_logistic():
    h("Task E: Gaussian Naive Bayes and Logistic Regression on Iris (80:20)")
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.20, random_state=42, stratify=iris.target)
    nb = GaussianNB().fit(X_train, y_train)
    print("GaussianNB accuracy:", round(nb.score(X_test, y_test), 3))
    sc = StandardScaler().fit(X_train)
    lr = LogisticRegression(max_iter=1000).fit(sc.transform(X_train), y_train)
    print("LogisticRegression accuracy:", round(lr.score(sc.transform(X_test), y_test), 3))
    print("probabilities for first test flower:", np.round(lr.predict_proba(sc.transform(X_test[:1]))[0], 3).tolist())
    print("5-fold CV accuracy of GaussianNB:", np.round(cross_val_score(GaussianNB(), iris.data, iris.target, cv=5), 3).tolist())


if __name__ == "__main__":
    want = sys.argv[1] if len(sys.argv) > 1 else ""
    for fn in PARTS:
        if want in fn.__name__:
            fn()
