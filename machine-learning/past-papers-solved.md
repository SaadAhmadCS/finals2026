# Past Papers — Fully Solved

Same teacher (Prof. Dr. Sheraz Anjum). Numbers checked with `numericals/solve.py`.

---

## Terminal Examination Fall 2024 (BCS 6A, 9 Jan 2025) — 100 marks, 3 hours

### Q1(a) FP-Growth (5) — rules at confidence over 75%
Given tree/table: frequent pairs BE 3, JC 3, BJ 3; item supports B 4, J 4, C 3, E 3 (M 3).
| Rule | Confidence | > 75%? |
|---|---|---|
| B → E | 3/4 = 0.75 | No |
| E → B | 3/3 = 1.00 | **Yes** |
| J → C | 3/4 = 0.75 | No |
| C → J | 3/3 = 1.00 | **Yes** |
| B → J | 3/4 = 0.75 | No |
| J → B | 3/4 = 0.75 | No |
**Strong rules: E → B and C → J.** (If the threshold were "≥ 75%" all six pass; write this line too.)
Show how supports come from the tree: S(E) = sum of E nodes = 1 + 1 + 1 = 3; S(BE) = E nodes under B = 3; S(B) = 4; S(J) = 3 (under B) + 1 = 4; etc. Full tree and conditional pattern bases: [11-association-rules](11-association-rules.md#lecture--past-paper-example-min-support-50-of-5--3-confidence-75).

### Q1(b) ECLAT, min support 2 (5)
TID-sets: Bread {1,4,5,7,8,9}, Butter {1,2,3,4,6,8,9}, Milk {3,5,6,7,8,9}, Coke {2,4}, Jam {1,8} — all frequent.
2-itemsets kept: Bread∩Butter {1,4,8,9} 4; Bread∩Milk {5,7,8,9} 4; Bread∩Jam {1,8} 2; Butter∩Milk {3,6,8,9} 4; Butter∩Coke {2,4} 2; Butter∩Jam {1,8} 2. Pruned: Bread-Coke 1, Milk-Coke 0, Milk-Jam 1, Coke-Jam 0.
3-itemsets kept: {Bread,Butter,Milk} {8,9} 2; {Bread,Butter,Jam} {1,8} 2. Pruned: {Bread,Milk,Jam} 1, {Butter,Milk,Coke} 0, {Butter,Milk,Jam} 1, {Butter,Coke,Jam} 0.
4-itemset {Bread,Butter,Milk,Jam} {8} 1 → stop.

### Q2(a) ID3 root node (10)
E(S) = 0.940 (9 Yes, 5 No). Gains: **Platform 0.246**, Activity 0.029, Engagement 0.152, Strength 0.048 → **root = Platform**. Full tables: [03-decision-trees](03-decision-trees.md#full-worked-id3-example--terminal-fall-2024-q2a).

### Q2(b) Performance metrics (5)
TP 4, FP 3, FN 2, TN 1 (positive = Sparrow; Owl/Panda/Rabbit = Not-Sparrow).
- Odd: Accuracy = 5/10 = **0.50**, Recall = 4/6 = **0.667**.
- Even: Precision = 4/7 = 0.571, Recall 0.667, **F1 = 2(0.571)(0.667)/(1.238) = 0.615**.

### Q2(c) K-fold vs holdout (5)
Holdout trains once on e.g. 70% and tests on 30%: the score depends on that one random split (noisy, lucky splits hide overfitting) and 30% of data never trains. K-fold splits into k folds; each fold is the validation set once while the other k−1 train; the k scores are averaged (CV = ΣEᵢ/k). Every record is used for both training and validation, the estimate has lower variance, and the spread shows reliability. Draw the 5-row diagram from [08](08-evaluation-cv-ensembles.md#cross-validation).

### Q2(d) Linear regression (5)
y = −2125 + 1.08x: 2005 → **40.40**, 2006 → **41.48**, 2007 → **42.56**, 2009 → **44.72**, 2013 → **49.04** gallons.
(Each extra year adds 1.08 gallons = the slope.)

### Q2(e) Max voting vs averaging (5)
Max voting (classification): each model predicts a class; the most frequent class wins. Example: models predict Spam, Not-spam, Spam → **Spam**.
Averaging (regression, or probabilities = soft voting): take the mean of the models' outputs. Example: house price 3.2, 3.8, 3.5 (million) → **3.5**; probabilities 0.7, 0.4, 0.6 → 0.567 → positive. Weighted averaging gives better models larger weights. Key difference: mode of discrete labels vs mean of numbers.

### Q3(a) K-means, k = 2, C1 = A(1,1), C2 = C(0,2), stop after 2 iterations (15)
Even (Manhattan): iteration 1 has ties for D (4 vs 4) and E (6 vs 6); with the lecture's tie → C1 rule: {A,B,D,E},{C} → C1 (1.75,2.5), C2 (0,2); iteration 2 → **{A,B,C}, {D,E}**, new centroids (0.67, 1) and (2.5, 4.5).
Odd (Euclidean): iteration 1 {A,B},{C,D,E} → C1 (1,0.5), C2 (1.67,3.67); iteration 2 → **{A,B,C}, {D,E}**, centroids (0.67,1), (2.5,4.5).
Full distance tables: [10-clustering](10-clustering.md#terminal-f24-q3a-data-a11-b10-c02-d24-e35-k--2-c1--a-c2--c).

### Q3(b) Agglomerative clustering (15)
Points A(1,1), B(1.5,1.5), C(5,5), D(3,4), E(4,4), F(3,3.5).
- Even, complete linkage: D+F 0.50 → A+B 0.71 → (DF)+E 1.12 → C+(DEF) 2.50 → all 5.66.
- Odd, single linkage: D+F 0.50 → A+B 0.71 → (DF)+E 1.00 → C+(DEF) 1.41 → all 2.50.
Show the distance matrix, each updated matrix, and the dendrogram ([10-clustering](10-clustering.md#terminal-f24-q3b-a11-b1515-c55-d34-e44-f335-euclidean)).

### Q3(c) DBSCAN, ε = 2.5, MinPts = 3 (5)
The scanned proximity matrix is only partly legible in the Drive copy, so here is the method to apply to the real numbers:
1. For each row, list the points with distance ≤ 2.5 (include the point itself, distance 0).
2. Count ≥ 3 → **core**.
3. Not core but within 2.5 of some core point → **border**.
4. Otherwise → **outlier (noise)**.
Present it as a table (point | ε-neighbours | count | type). A full example is in [practice-questions](practice-questions.md#q24-dbscan-from-a-proximity-matrix).

---

## Mid-Term Spring 2024 (BCS 6A) — Q1 (13 marks), the extracted part

### Q1(a) Market basket table (3)
| Rule | Support | Confidence |
|---|---|---|
| {Mango, Plum} → Dates | 2/5 = 0.4 | 2/2 = 1.0 |
| Plum → {Mango, Dates} | 2/5 = 0.4 | 2/3 = 0.67 |
| Apricot → {Pear, Plum} | 0 | 0/1 = 0 |

### Q1(b) FP-growth rules, confidence over 75% (4)
Same frequent pairs BE, JC, BJ (count 3). Read item counts from that tree; with B = 4, J = 4, C = 3, E = 3 the strong rules are **E → B, C → J** (the 0.75 rules fail "over 75%").

### Q1(c) ECLAT min support 2 (6)
Same TID table as the Terminal (the fifth item is printed "Garph"/Jam with TIDs {1,8}) → same answer as Terminal Q1(b).

The rest of the mid paper (pages 2–3) wasn't in the extracted text. This term's midterm (17/33) covered the pre-mid topics: intro, KNN, decision trees, Naive Bayes, linear regression.

---

## Lab Mid Fall 2026 (BCS 6A, 25 marks, 1 hour) — what was asked
Stroke Prediction dataset: load, head/tail, info/shape/dtypes/describe, missing values per column + total, remove duplicate rows (report count), remove duplicate columns, separate X/y (target `stroke`), impute missing (bmi), encode categoricals, 70/30 split, Decision Tree → accuracy/precision/recall/F1, confusion matrix, classification report, plot the tree; Q2: same split, scale, KNN, same metrics, compare with the tree. (6B got the same on the heart dataset.) A full tested solution is [lab/mid_pattern_dt_knn.py](lab/mid_pattern_dt_knn.py).
