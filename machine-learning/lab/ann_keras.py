"""
Lab 12 - Artificial Neural Networks with TensorFlow/Keras.
 Part 1: binary - heart disease (dataset_heart.csv) or diabetes_prediction_dataset.csv
         python ann_keras.py --heart dataset_heart.csv
         python ann_keras.py --diabetes diabetes_prediction_dataset.csv
 Part 2: multiclass - Iris with softmax (sklearn's copy, or --iris Iris.csv)
With no files it uses sklearn's breast-cancer data for the binary part.
Install once:  pip install tensorflow
"""
import argparse
import os

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, Dense
from tensorflow.keras.callbacks import EarlyStopping

tf.random.set_seed(42)
np.random.seed(42)
OUT = "outputs"
os.makedirs(OUT, exist_ok=True)


def plot_history(history, prefix):
    for metric in ["accuracy", "loss"]:
        plt.figure(figsize=(7, 4))
        plt.plot(history.history[metric], label=f"training {metric}")
        plt.plot(history.history[f"val_{metric}"], label=f"validation {metric}")
        plt.xlabel("Epoch"); plt.ylabel(metric); plt.legend(); plt.grid(True)
        plt.title(f"ANN {metric}")
        plt.savefig(f"{OUT}/{prefix}_ANN_{metric.capitalize()}.png", bbox_inches="tight")
        plt.close()


def load_binary(heart, diabetes):
    if heart:
        df = pd.read_csv(heart)
        df.columns = df.columns.str.strip()                 # "heart disease  " -> "heart disease"
        y = df["heart disease"].map({1: 0, 2: 1})           # 1 = absent, 2 = present
        X = df.drop(columns="heart disease")
    elif diabetes:
        df = pd.read_csv(diabetes).drop_duplicates()
        y = df["diabetes"]
        X = pd.get_dummies(df.drop(columns="diabetes"), columns=["gender", "smoking_history"], drop_first=True, dtype=int)
    else:
        d = load_breast_cancer(as_frame=True)
        X, y = d.data, d.target
    return X, y


def binary(heart, diabetes):
    print("=== Binary ANN (sigmoid output, binary cross-entropy) ===")
    X, y = load_binary(heart, diabetes)
    print("X shape:", X.shape, "| class counts:", y.value_counts().to_dict())
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    sc = StandardScaler()
    X_train = sc.fit_transform(X_train)
    X_test = sc.transform(X_test)
    model = Sequential([
        Input(shape=(X_train.shape[1],)),
        Dense(16, activation="relu"),
        Dense(8, activation="relu"),
        Dense(1, activation="sigmoid"),
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    model.summary()
    hist = model.fit(X_train, y_train, epochs=100, batch_size=16, validation_split=0.2, verbose=0,
                     callbacks=[EarlyStopping(monitor="val_loss", patience=10, restore_best_weights=True)])
    print("Epochs run:", len(hist.history["loss"]))
    loss, acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"Test loss {loss:.4f}  Test accuracy {acc:.4f}")
    y_pred = (model.predict(X_test, verbose=0) >= 0.5).astype(int).ravel()
    print(f"Accuracy {accuracy_score(y_test, y_pred):.4f}  Precision {precision_score(y_test, y_pred):.4f}  "
          f"Recall {recall_score(y_test, y_pred):.4f}  F1 {f1_score(y_test, y_pred):.4f}")
    print("Confusion matrix:\n", confusion_matrix(y_test, y_pred))
    plot_history(hist, "binary")


def multiclass(iris_csv):
    print("\n=== Multiclass ANN on Iris (softmax output, sparse categorical cross-entropy) ===")
    if iris_csv:
        df = pd.read_csv(iris_csv)
        X = df[["SepalLengthCm", "SepalWidthCm", "PetalLengthCm", "PetalWidthCm"]]
        le = LabelEncoder()
        y = le.fit_transform(df["Species"])                 # text labels -> 0, 1, 2
        names = le.classes_
    else:
        d = load_iris(as_frame=True)
        X, y, names = d.data, d.target.values, d.target_names
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    sc = StandardScaler()
    X_train = sc.fit_transform(X_train)
    X_test = sc.transform(X_test)
    model = Sequential([Input(shape=(4,)), Dense(8, activation="relu"), Dense(3, activation="softmax")])
    # integer labels -> sparse_categorical_crossentropy ; one-hot labels -> categorical_crossentropy
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    print("Parameters:", model.count_params(), "(4*8+8 + 8*3+3 = 67)")
    hist = model.fit(X_train, y_train, epochs=150, batch_size=8, validation_split=0.2, verbose=0)
    loss, acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"Test accuracy {acc:.4f}")
    y_pred = model.predict(X_test, verbose=0).argmax(axis=1)        # class with highest softmax probability
    print(classification_report(y_test, y_pred, target_names=[str(n) for n in names]))
    plot_history(hist, "iris")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--heart"); ap.add_argument("--diabetes"); ap.add_argument("--iris")
    a = ap.parse_args()
    binary(a.heart, a.diabetes)
    multiclass(a.iris)
