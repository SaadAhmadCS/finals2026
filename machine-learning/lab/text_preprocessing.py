"""
Lab 3 - EDA and text preprocessing with pandas (also the cleaning step before
Naive Bayes on SMS / YouTube / IMDB text).
    python text_preprocessing.py --csv "text preprocessing ds.csv" --col Comment
"""
import argparse

import pandas as pd

SAMPLE = pd.DataFrame({"Comment": [
    "Loved this product!!! 😍 Visit https://shop.example.com #GreatProduct",
    "@ali this is the WORST phone I bought 2 phones",
    None,
    "Loved this product!!! 😍 Visit https://shop.example.com #GreatProduct",
    "Delivery was fast,   packaging was good.",
    "Not bad... 3/5 would buy again?"],
    "Label": ["positive", "negative", "neutral", "positive", "positive", "neutral"]})


def main(csv, col):
    df = pd.read_csv(csv) if csv else SAMPLE.copy()
    # Activity 1: inspection
    print(df.head()); print(df.tail()); df.info()
    print("Shape:", df.shape)
    print("Missing per column:\n", df.isnull().sum())

    # Activity 2: missing and duplicate text
    print("Rows with missing comment:\n", df[df[col].isnull()])
    df = df.dropna(subset=[col])
    print("Duplicate comments:", int(df[col].duplicated().sum()))
    df = df.drop_duplicates(subset=[col])
    print("Rows left:", len(df))

    # Activity 3: cleaning (order matters: URLs/mentions before punctuation removal)
    s = df[col].str.lower()
    s = s.str.replace(r"http\S+|www\.\S+", "", regex=True)        # URLs
    s = s.str.replace(r"[@#]\w+", "", regex=True)                  # mentions and hashtags
    s = s.str.replace(r"\d+", "", regex=True)                      # numbers
    s = s.str.replace(r"[^\w\s]", "", regex=True)                  # punctuation, emojis, symbols
    s = s.str.replace(r"\s+", " ", regex=True).str.strip()         # extra spaces
    df["Cleaned_Comment"] = s
    print(df[[col, "Cleaned_Comment"]].to_string())

    # tokenization + stop-word removal without extra downloads
    stop = {"this", "is", "the", "i", "was", "a", "would", "not"}
    df["tokens"] = df["Cleaned_Comment"].str.split().apply(lambda t: [w for w in t if w not in stop])
    print(df[["Cleaned_Comment", "tokens"]].to_string())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv"); ap.add_argument("--col", default="Comment")
    a = ap.parse_args()
    main(a.csv, a.col)
