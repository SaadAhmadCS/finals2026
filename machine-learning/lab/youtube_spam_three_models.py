"""Lab Assignment 4 (Ms. Sania Umer, Fall 2026, 20 marks): YouTube spam detection.

Steps 1-12 of the assignment, in order:
 1 load and examine   2 missing values + clean text   3 TF-IDF   4 80:20 split
 5 Naive Bayes        6 Logistic Regression           7 SVM
 8 accuracy / precision / recall / F1 for all three
 9-11 charts + confusion matrix for each model
 12 comparison table + bar chart, name the best model

Run:
    python youtube_spam_three_models.py --csv Youtube-Spam-Dataset.csv
The usual YouTube Spam Collection columns are COMMENT_ID, AUTHOR, DATE, CONTENT, CLASS
(CLASS 1 = spam, 0 = not spam). If your file uses other names, pass --text and --label.
With no --csv it runs on a small built-in demo set so you can check it works.
Charts are saved in outputs/.
"""
import argparse
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (ConfusionMatrixDisplay, accuracy_score, classification_report,
                             confusion_matrix, f1_score, precision_score, recall_score)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC

DEMO_SPAM = ["Check out my channel for free gift cards!!!", "subscribe to me and win an iphone",
             "Click this link http://bit.ly/xyz to earn money fast", "FREE followers visit my page",
             "Please subscribe to my channel, I make music", "earn $500 a day from home click here",
             "visit www.cheapwatches.com best deals", "follow me on instagram for a shoutout"]
DEMO_HAM = ["This song brings back so many memories", "Love the beat in this video",
            "Who is still listening in 2026?", "Her voice is amazing", "Best music video ever made",
            "I cried at the ending of this clip", "The dance moves are incredible",
            "This is my favourite song of all time"]


def clean_text(s):
    s = str(s).lower()
    s = re.sub(r"http\S+|www\.\S+", " url ", s)   # keep the fact that a link was there
    s = re.sub(r"[^a-z0-9$ ]", " ", s)              # drop punctuation and emojis
    return re.sub(r"\s+", " ", s).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv")
    ap.add_argument("--text", default="CONTENT")
    ap.add_argument("--label", default="CLASS")
    a = ap.parse_args()
    os.makedirs("outputs", exist_ok=True)

    # 1. Load and examine
    if a.csv:
        df = pd.read_csv(a.csv, encoding="latin1")
    else:
        df = pd.DataFrame({a.text: (DEMO_SPAM + DEMO_HAM) * 5,
                           a.label: ([1] * len(DEMO_SPAM) + [0] * len(DEMO_HAM)) * 5})
    print(df.shape)
    print(df.head())
    df.info()
    print(df[a.label].value_counts())

    # 2. Missing values and text cleaning
    print("missing per column:\n", df.isnull().sum())
    df = df.dropna(subset=[a.text, a.label]).drop_duplicates(subset=[a.text])
    df["clean"] = df[a.text].apply(clean_text)
    print(df[[a.text, "clean"]].head())

    # 3. TF-IDF features
    tfidf = TfidfVectorizer(stop_words="english", max_features=3000)
    X = tfidf.fit_transform(df["clean"])
    y = df[a.label].astype(int)
    print("TF-IDF matrix:", X.shape)

    # 4. 80:20 split (stratify keeps the spam ratio the same in both parts)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    # 5-7. Three classifiers
    models = {"Naive Bayes": MultinomialNB(),
              "Logistic Regression": LogisticRegression(max_iter=1000),
              "SVM": LinearSVC()}
    rows = []
    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        # 8. Metrics
        row = {"Model": name,
               "Accuracy": accuracy_score(y_test, pred),
               "Precision": precision_score(y_test, pred, zero_division=0),
               "Recall": recall_score(y_test, pred, zero_division=0),
               "F1": f1_score(y_test, pred, zero_division=0)}
        rows.append(row)
        print(f"\n== {name} ==")
        print(classification_report(y_test, pred, target_names=["Not spam", "Spam"], zero_division=0))
        # 9-11. Confusion matrix + a bar chart of this model's metrics
        cm = confusion_matrix(y_test, pred)
        print(cm)
        fig, ax = plt.subplots(1, 2, figsize=(10, 4))
        ConfusionMatrixDisplay(cm, display_labels=["Not spam", "Spam"]).plot(ax=ax[0], cmap="Blues")
        ax[0].set_title(f"{name}: confusion matrix")
        ax[1].bar(["Accuracy", "Precision", "Recall", "F1"],
                  [row["Accuracy"], row["Precision"], row["Recall"], row["F1"]])
        ax[1].set_ylim(0, 1)
        ax[1].set_title(f"{name}: metrics")
        fig.tight_layout()
        fig.savefig(f"outputs/{name.replace(' ', '_').lower()}_performance.png")
        plt.close(fig)

    # 12. Comparison table and chart
    table = pd.DataFrame(rows).set_index("Model").round(3)
    print("\n", table)
    table.plot(kind="bar", figsize=(9, 4), ylim=(0, 1), rot=0, title="Model comparison")
    plt.tight_layout()
    plt.savefig("outputs/model_comparison.png")
    best = table["F1"].idxmax()
    print(f"\nBest model by F1-score: {best}")


if __name__ == "__main__":
    main()
