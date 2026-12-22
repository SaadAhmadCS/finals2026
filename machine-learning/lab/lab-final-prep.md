# ML Lab Final Prep (Ms. Sania Umer)

## What the lab exam looks like
The Fall 2026 lab mid (25 marks, 1 hour) gave one dataset and two questions: **Q1 full preprocessing + Decision Tree + metrics + tree plot; Q2 same split + scaling + KNN + compare.** Expect the final to follow the same shape with a post-mid algorithm: Naive Bayes, linear/logistic regression, ANN (Keras), or clustering. "Understanding is part of exam" means a viva on every line. Submission is a PDF/Word with code + output screenshots, named the way she asks (course, lab and your registration number).

Labs this term: 1–2 Python/NumPy/pandas · 3 EDA, matplotlib, text preprocessing · 4 Decision Tree (Social_Network_Ads, titanic, car evaluation) · 5 KNN (Iris, Social_Network_Ads, mobile price) · 6 Naive Bayes (Gaussian Iris, Multinomial SMS spam, IMDB, YouTube spam) · 7 Linear regression (salary, 50_Startups, Canada income, hiring, height-weight, insurance) · 11 Logistic regression (insurance age, digits, Titanic, Iris) · 12 ANN with Keras (heart, diabetes, Iris) · 13 SVM (Iris activity; graded tasks: YouTube spam, house price SVR, Social Network) · Lab Assignment 4 (YouTube spam with Naive Bayes, Logistic Regression and SVM, due 17 Dec, 20 marks). Both are read in full and solved below.

## Run the scripts in this folder
`pip install pandas scikit-learn matplotlib seaborn tensorflow mlxtend`. Every script runs with no arguments on built-in or demo data and accepts the real CSV (see each file's top comment). Plots are saved in `outputs/`.

| Script | Covers | Tested result (demo data) |
|---|---|---|
| `mid_pattern_dt_knn.py` | the whole mid pattern; `--csv stroke-dataset.csv --target stroke` or `--csv dataset_heart.csv --target "heart disease"` | runs end to end; tree + confusion matrices saved |
| `naive_bayes.py` | Gaussian NB (Iris), Multinomial NB text (`--csv spam.csv --text v2 --label v1`) | Iris 91% |
| `regression.py` | simple + multiple regression, MAE/MSE/RMSE/R², one-hot `State`, hiring.csv | hiring: A = 53,205.97, B = 92,002.18 |
| `logistic_regression.py` | binary (age → insurance) with manual sigmoid, digits, Iris, `--titanic train.csv` | digits 95.8%, Iris 96.7% |
| `ann_keras.py` | Keras binary (`--heart`, `--diabetes`) + Iris softmax, accuracy/loss plots | binary 96.5%, Iris 96.7% |
| `clustering.py` | K-means by hand + sklearn, elbow, silhouette, dendrograms, DBSCAN | reproduces the past-paper answers |
| `association_rules.py` | Apriori, FP-growth (mlxtend), ECLAT | reproduces the past-paper answers |
| `text_preprocessing.py` | lab 3 text cleaning | |
| `svm_lab13.py` | Lab 13: `iris` (her solved activity), `social` (Task 3, with kernel comparison and grid search), `house` (Task 2, SVR) | Iris 96.7%; demo Social 96%; demo house R² 0.92 |
| `youtube_spam_three_models.py` | Lab Assignment 4 and Lab 13 Task 1: cleaning, TF-IDF, 80:20, NB vs LR vs SVM, metrics, confusion matrices, comparison chart | runs end to end on demo data; real file not tested |

## The 12-step template (memorise this order)
```python
import pandas as pd, numpy as np, matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             confusion_matrix, classification_report, ConfusionMatrixDisplay)

df = pd.read_csv("data.csv")
df.columns = df.columns.str.strip()          # 1 clean column names
print(df.head()); print(df.tail())           # 2 first/last five
print(df.shape); print(df.columns.tolist()); print(df.dtypes); df.info(); print(df.describe())
print(df.isnull().sum()); print(df.isnull().sum().sum())          # 3 missing per column + total
print(df.duplicated().sum()); df = df.drop_duplicates()            # 4 duplicate rows
df = df.loc[:, ~df.columns.duplicated()]                           # 5 duplicate column names
X = df.drop(columns=["target", "id"], errors="ignore"); y = df["target"]   # 6 X / y
num = X.select_dtypes("number").columns; cat = X.select_dtypes(exclude="number").columns
X[num] = X[num].fillna(X[num].median())                            # 7 impute
for c in cat: X[c] = X[c].fillna(X[c].mode()[0])
X = pd.get_dummies(X, columns=list(cat), drop_first=True, dtype=int)  #   encode
X_train, X_test, y_train, y_test = train_test_split(                # 8 split
    X, y, test_size=0.30, random_state=42, stratify=y)
sc = StandardScaler(); X_train_s = sc.fit_transform(X_train); X_test_s = sc.transform(X_test)  # 9 scale
model.fit(X_train_s, y_train); y_pred = model.predict(X_test_s)    # 10 train + predict
print(accuracy_score(y_test, y_pred), precision_score(y_test, y_pred),  # 11 evaluate
      recall_score(y_test, y_pred), f1_score(y_test, y_pred))
print(confusion_matrix(y_test, y_pred)); print(classification_report(y_test, y_pred))
ConfusionMatrixDisplay(confusion_matrix(y_test, y_pred)).plot(); plt.show()   # 12 visualise
```

## The model line for each algorithm
```python
from sklearn.tree import DecisionTreeClassifier, plot_tree
model = DecisionTreeClassifier(criterion="entropy", max_depth=5, random_state=42)   # no scaling needed
plt.figure(figsize=(20, 10)); plot_tree(model, feature_names=X.columns, class_names=["No", "Yes"], filled=True)

from sklearn.neighbors import KNeighborsClassifier
model = KNeighborsClassifier(n_neighbors=5)            # scaling required

from sklearn.naive_bayes import GaussianNB, MultinomialNB
model = GaussianNB()                                   # numeric features
from sklearn.feature_extraction.text import CountVectorizer
vec = CountVectorizer(); Xtr = vec.fit_transform(X_train_text); Xte = vec.transform(X_test_text)
model = MultinomialNB()                                # text counts

from sklearn.linear_model import LinearRegression, LogisticRegression
model = LinearRegression(); print(model.coef_, model.intercept_)   # metrics: MAE, MSE, RMSE, R2
model = LogisticRegression(max_iter=1000); model.predict_proba(X_test)

from sklearn.cluster import KMeans
km = KMeans(n_clusters=3, n_init=10, random_state=42).fit(X_scaled); km.labels_; km.inertia_

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, Dense
model = Sequential([Input(shape=(n_features,)), Dense(16, activation="relu"), Dense(8, activation="relu"),
                    Dense(1, activation="sigmoid")])          # multiclass: Dense(3, activation="softmax")
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
# multiclass with integer labels: loss="sparse_categorical_crossentropy"; one-hot labels: "categorical_crossentropy"
history = model.fit(X_train_s, y_train, epochs=100, batch_size=16, validation_split=0.2)
y_pred = (model.predict(X_test_s) >= 0.5).astype(int).ravel()   # multiclass: .argmax(axis=1)
plt.plot(history.history["accuracy"]); plt.plot(history.history["val_accuracy"]); plt.savefig("ANN_Accuracy.png")
```

## Dataset-specific traps
- **Heart (`dataset_heart.csv`):** column names have trailing spaces (`"sex "`, `"heart disease  "`) → `df.columns.str.strip()`. Target is coded 1/2 → `y.map({1: 0, 2: 1})`. All features numeric.
- **Stroke:** drop `id`; `bmi` has missing values (median); categorical `gender, ever_married, work_type, Residence_type, smoking_status`; target `stroke` is ~5% positive → use `stratify=y` and judge by recall/F1, not accuracy.
- **Diabetes:** encode `gender` and `smoking_history`; many duplicate rows.
- **Social_Network_Ads:** `Gender` needs LabelEncoder; Age vs EstimatedSalary scales differ hugely → scale for KNN.
- **SMS spam (`spam.csv`):** `encoding="latin1"`, columns `v1` (label) and `v2` (text).
- **Hiring.csv:** experience is written in words with blanks (→ 0); one test score missing (→ median).
- **Canada per capita income:** single feature `year`; predict 2020 with `model.predict([[2020]])` (DataFrame with the same column name avoids the warning).
- `X` must be 2-D: `df[["age"]]`, not `df["age"]`.
- Fit the scaler/vectorizer/encoder on **training data only**, then transform test (no data leakage).

## Viva questions (short answers)
1. *Why scale for KNN but not for decision trees?* KNN uses distances; trees split one feature at a time on thresholds, so scale doesn't matter.
2. *Why `stratify=y`?* Keeps the class ratio the same in train and test, important for imbalanced targets.
3. *What does `random_state` do?* Makes the split reproducible.
4. *fit_transform vs transform?* fit learns mean/std (or vocabulary) from training data; transform applies them. Test data only gets transform.
5. *Precision vs recall for stroke?* Recall matters more: missing a stroke patient (FN) is worse than a false alarm.
6. *Why accuracy is misleading here?* 95% "no stroke" → predicting all negatives gives 95% accuracy with 0 recall.
7. *criterion="entropy" vs "gini"?* Both measure impurity; entropy uses logs (information gain), Gini is faster; results usually similar.
8. *How to choose K?* Try odd K values, pick the best validation accuracy/F1; small K overfits, large K underfits.
9. *LabelEncoder vs OneHotEncoder?* LabelEncoder gives integers (fine for target or ordered categories); one-hot makes a 0/1 column per category so no false order; `drop_first` avoids the dummy-variable trap.
10. *What is R²?* Fraction of variance in y explained by the model; 1 perfect, 0 = mean predictor.
11. *Why sigmoid output and binary cross-entropy for heart disease?* Two classes → one probability; BCE is the matching loss.
12. *What do epochs, batch size and validation_split mean?* Full passes over training data; samples per weight update; fraction of training data held out to watch overfitting.
13. *What does EarlyStopping(patience=10, restore_best_weights=True) do?* Stops when validation loss hasn't improved for 10 epochs and keeps the best weights.
14. *Training accuracy rises but validation accuracy falls?* Overfitting; use early stopping, dropout, fewer units, regularization.
15. *Why `drop_duplicates`?* Duplicate rows bias training and can leak into the test set.
16. *Why does Multinomial NB need CountVectorizer?* NB needs numeric counts; the vectorizer builds a vocabulary and counts words per message.
17. *What does `alpha=1` in MultinomialNB mean?* Laplace smoothing.
18. *What is `predict_proba`?* Class probabilities; `predict` applies the 0.5 threshold.
19. *coef_ shape for digits?* (10, 64): one weight per pixel for each of the 10 classes.
20. *Parameters in Dense(16) after 13 inputs?* 13×16 + 16 = 224.


## Lab 13: Support Vector Machine (her manual, read in full)

What her manual expects you to explain in the viva, in her words:
- **SVM** is supervised, mainly for classification (also regression). It finds the decision boundary with the **largest margin** between classes.
- **Hyperplane:** a point with one feature, a line with two, a plane with three, a hyperplane beyond that. The hyperplane is the boundary itself; "decision boundary" describes its job of deciding the class.
- **Margin:** distance from the boundary to the nearest training points; larger margins usually generalise better.
- **Support vectors:** the training points closest to the boundary (or inside the margin or on the wrong side). Moving them moves the boundary; moving far-away points does not.
- **Types:** SVC (categories, e.g. spam), SVR (numbers, e.g. house price), One-Class SVM (anomaly detection). Binary is natural; multiclass (Iris, digits) is handled with several boundaries.
- **Kernels:** linear (start here; good for high-dimensional sparse text), polynomial (depends on degree), RBF (flexible non-linear, controlled by gamma), sigmoid (validate before trusting). The **kernel trick** works with similarities that correspond to a higher-dimensional space without building those features. "There is no single best kernel": choose by validation.
- **Why scale:** margins and kernels depend on distances, so salary (30,000–300,000) would swamp age (18–60). Fit the scaler on the training set only, then transform train and test (and any new sample) with it.
- **Regularization (C):** trades margin width against training errors. **Grid search:** try combinations of C, kernel and gamma with cross-validation and keep the best.
- Her 10-step workflow: define problem → inspect data → prepare (clean, encode) → split → scale → choose SVC/SVR/One-Class → train → tune with CV → evaluate on test → predict new data.

Her solved activity (Iris): 80:20 stratified split, `StandardScaler`, default `SVC()`, accuracy + classification report + confusion matrix, then predict the flower [5.1, 3.5, 1.4, 0.2] (answer: setosa). `svm_lab13.py iris` reproduces it.

Graded tasks: **Task 1** YouTube spam vs ham with SVM (text → TF-IDF → `LinearSVC`, see `youtube_spam_three_models.py`); **Task 2** house price SVR from property type, location, area, bedrooms, bathrooms, age, parking and furnishing (one-hot the text columns, scale X **and** y for SVR, report MAE/RMSE/R²); **Task 3** Social Network purchase prediction from age, gender and estimated salary (encode Gender, scale, compare kernels).

## Lab Assignment 4: YouTube spam with three models (her PDF, read in full)

Her 13 steps: load and examine; handle missing values and clean the comment text; TF-IDF; 80:20 split; Naive Bayes; Logistic Regression; SVM; accuracy, precision, recall and F1 for all three; charts plus a confusion matrix for each model; a comparison table and chart naming the best model; submit code with output screenshots as a PDF.

`youtube_spam_three_models.py --csv Youtube-Spam-Dataset.csv` does all of it in that order (text column `CONTENT`, label `CLASS`; change with `--text`/`--label`). Viva points: MultinomialNB suits word counts/TF-IDF and is fastest; Logistic Regression gives probabilities; linear SVM usually wins on sparse text; compare on **F1** as well as accuracy because spam and ham counts may differ; `stratify=y` keeps the spam ratio equal in train and test; fit TF-IDF on the data before splitting is acceptable for a lab, but fitting it on the training part only is the stricter answer.
