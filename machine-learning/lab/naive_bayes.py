"""
Lab 6 - Naive Bayes.
 Part 1: Gaussian NB on Iris (numeric features).
 Part 2: Multinomial NB on text (SMS spam / YouTube spam / IMDB style).
         python naive_bayes.py --csv spam.csv --text v2 --label v1      (SMS spam, latin1)
         python naive_bayes.py --csv Youtube-Spam-Dataset.csv --text CONTENT --label CLASS
         python naive_bayes.py --csv "IMDB Dataset.csv" --text review --label sentiment
 With no --csv it uses a small built-in text sample.
"""
import argparse

import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB, MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

SAMPLE = [
    ("WINNER!! You have won a free prize, call now to claim", "spam"),
    ("Free entry in a weekly competition, text WIN to 80086", "spam"),
    ("Congratulations you won a free iPhone click the link", "spam"),
    ("URGENT your account has a cash reward claim now", "spam"),
    ("Get cheap loans now, limited offer, reply YES", "spam"),
    ("Subscribe to my channel for free giveaways", "spam"),
    ("Are we still meeting for lunch today?", "ham"),
    ("I will call you after the lecture", "ham"),
    ("Can you send me the lab manual please", "ham"),
    ("Happy birthday! See you at dinner tonight", "ham"),
    ("The ML quiz is on Monday, revise KNN", "ham"),
    ("Ok I'm on my way home now", "ham"),
    ("You have been selected for a free cash prize, call now", "spam"),
    ("Claim your free reward now, limited time offer", "spam"),
    ("Win a free holiday, text CLAIM to 80088 now", "spam"),
    ("Cheap offer, free cash bonus, reply now to win", "spam"),
    ("Check out my channel and win free gift cards", "spam"),
    ("Please bring the notes to class tomorrow", "ham"),
    ("Mom says dinner is ready, come home", "ham"),
    ("The lab is moved to room 4 today", "ham"),
    ("Thanks for the help with the assignment", "ham"),
    ("Let's study for the final together tonight", "ham"),
]


def gaussian_iris():
    print("=== Gaussian Naive Bayes on Iris ===")
    iris = load_iris(as_frame=True)
    X, y = iris.data, iris.target
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=42, stratify=y)
    gnb = GaussianNB().fit(X_train, y_train)
    y_pred = gnb.predict(X_test)
    print("Accuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")
    print(classification_report(y_test, y_pred, target_names=iris.target_names))
    # the model stores per-class mean (theta_) and variance (var_) of every feature
    print("Class means (theta_):\n", pd.DataFrame(gnb.theta_, columns=X.columns, index=iris.target_names).round(2))
    new = pd.DataFrame([[5.1, 3.5, 1.4, 0.2], [6.7, 3.0, 5.2, 2.3]], columns=X.columns)
    print("New flowers ->", iris.target_names[gnb.predict(new)])


def multinomial_text(csv, text_col, label_col):
    print("\n=== Multinomial Naive Bayes on text ===")
    if csv:
        df = pd.read_csv(csv, encoding="latin1")[[label_col, text_col]]
        df.columns = ["label", "message"]
    else:
        df = pd.DataFrame(SAMPLE, columns=["message", "label"])
    df = df.dropna().drop_duplicates()
    print(df["label"].value_counts())
    X_train, X_test, y_train, y_test = train_test_split(df["message"], df["label"], test_size=0.20,
                                                        random_state=42, stratify=df["label"])
    vec = CountVectorizer(lowercase=True, stop_words="english")   # bag of words (word counts)
    Xtr = vec.fit_transform(X_train)                               # fit vocabulary on train only
    Xte = vec.transform(X_test)
    model = MultinomialNB(alpha=1.0)                               # alpha=1 -> Laplace smoothing
    model.fit(Xtr, y_train)
    y_pred = model.predict(Xte)
    print("Accuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")
    print(classification_report(y_test, y_pred, zero_division=0))
    print("Confusion matrix:\n", confusion_matrix(y_test, y_pred))
    for msg in ["Claim your free prize now", "See you at the lecture"]:
        print(f"{msg!r} ->", model.predict(vec.transform([msg]))[0])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv"); ap.add_argument("--text", default="v2"); ap.add_argument("--label", default="v1")
    a = ap.parse_args()
    gaussian_iris()
    multinomial_text(a.csv, a.text, a.label)
