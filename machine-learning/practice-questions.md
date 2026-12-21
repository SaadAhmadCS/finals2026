# Practice Questions with Full Solutions

Grouped by the paper's question types. Try each before reading the solution. All numbers verified by script.

---

## A. Decision trees

### Q1. ID3 root node (loan approval)
| # | Income | Student | Credit | Approve |
|---|---|---|---|---|
| 1 | Low | No | Good | No |
| 2 | Low | Yes | Good | Yes |
| 3 | High | No | Good | Yes |
| 4 | High | No | Bad | No |
| 5 | Medium | Yes | Bad | Yes |
| 6 | Medium | No | Good | Yes |
| 7 | Low | No | Bad | No |
| 8 | High | Yes | Good | Yes |

**Solution.** 5 Yes / 3 No → E(S) = −(5/8)log₂(5/8) − (3/8)log₂(3/8) = 0.424 + 0.531 = **0.954**.
- Income: Low (1Y,2N) 0.918; Medium (2Y) 0; High (2Y,1N) 0.918 → weighted 3/8·0.918·2 = 0.689 → gain **0.266**
- Student: Yes (3Y) 0; No (2Y,3N) 0.971 → weighted 5/8·0.971 = 0.607 → gain **0.348**
- Credit: Good (4Y,1N) 0.722; Bad (1Y,2N) 0.918 → weighted 0.451 + 0.344 = 0.796 → gain **0.159**
**Root = Student.** Student = Yes → leaf Yes. (Gini check: weighted Gini Student 0.300 < Income 0.333 < Credit 0.367 → same choice.)

### Q2. Short
(a) Entropy of a node with 4 classes equally likely? log₂4 = 2. (b) Max Gini for 3 classes? 1 − 1/3 = 0.667. (c) Why is "Customer ID" a bad split even though its gain is maximal? One record per branch → pure leaves that don't generalize; use gain ratio. (d) Pre- vs post-pruning? See [03](03-decision-trees.md#overfitting--pruning).

---

## B. KNN

### Q3. 3-D KNN, query (3, 4, 2), K = 3, Euclidean
| Point | Class | d |
|---|---|---|
| (4,4,1) | Red | √(1+0+1) = 1.414 |
| (3,3,3) | Red | √(0+1+1) = 1.414 |
| (2,5,3) | Blue | √(1+1+1) = 1.732 |
| (1,2,1) | Red | 3.000 |
| (5,6,4) | Blue | 3.464 |
| (6,2,2) | Blue | 3.606 |
K = 3 → Red, Red, Blue → **Red**. K = 1 is a tie at 1.414 (both Red, so still Red).

### Q4. Why must features be scaled for KNN, and how? Distances are dominated by large-range features; standardize (z = (x−μ)/σ) or min-max, fitting on training data only.

---

## C. Naive Bayes

### Q5. Play? for (Outlook = Sunny, Temp = Hot)
| Outlook | Temp | Play |
|---|---|---|
| Sunny | Hot | No |
| Sunny | Mild | No |
| Rainy | Mild | Yes |
| Cloudy | Hot | Yes |
| Rainy | Cool | Yes |
| Sunny | Cool | Yes |
| Cloudy | Mild | Yes |
| Rainy | Hot | No |

**Without smoothing:** P(Yes) = 5/8, P(No) = 3/8.
Yes: 5/8 · P(Sunny|Yes) 1/5 · P(Hot|Yes) 1/5 = **0.025**; No: 3/8 · 2/3 · 2/3 = **0.167** → **No**.
**With Laplace** (3 values per attribute): Yes: 5/8·(1+1)/(5+3)·(1+1)/(5+3) = 0.625·0.25·0.25 = 0.039; No: 3/8·(2+1)/(3+3)·(2+1)/6 = 0.375·0.5·0.5 = 0.094 → **No**.

### Q6. When does Laplace smoothing change the decision? When a class has a zero count for one of the query's values (the raw product is 0 for that class).

---

## D. Linear regression and gradient descent

### Q7. Fit y on x: x = 1, 2, 3, 4; y = 2, 3, 5, 6
x̄ = 2.5, ȳ = 4. Σ(x−x̄)(y−ȳ) = (−1.5)(−2) + (−0.5)(−1) + (0.5)(1) + (1.5)(2) = 3 + 0.5 + 0.5 + 3 = 7; Σ(x−x̄)² = 2.25 + 0.25 + 0.25 + 2.25 = 5.
w = 7/5 = **1.4**, b = 4 − 1.4·2.5 = **0.5** → ŷ = 0.5 + 1.4x. Predict x = 5 → **7.5**.
Fitted 1.9, 3.3, 4.7, 6.1 → MSE = (0.01 + 0.09 + 0.09 + 0.01)/4 = 0.05; R² = 1 − 0.2/10 = **0.98**.

### Q8. One gradient-descent step
x = [1, 2], y = [2, 4], start w = 1, b = 0, α = 0.1, J = (1/2m)Σ(ŷ − y)².
ŷ = [1, 2], errors = [−1, −2]; J = (1 + 4)/4 = 1.25.
∂J/∂w = (−1·1 + −2·2)/2 = −2.5; ∂J/∂b = (−1 − 2)/2 = −1.5.
w = 1 − 0.1(−2.5) = **1.25**; b = 0 − 0.1(−1.5) = **0.15**.

### Q9. Ridge vs Lasso, which removes a useless feature? Lasso (L1) can set its weight exactly to 0; Ridge only shrinks it.

---

## E. Logistic regression

### Q10. z = −4 + 0.8·hours. Probability of passing after 3 h and 7 h? Boundary?
3 h: z = −1.6, σ = 1/(1+e^{1.6}) = **0.168** → fail. 7 h: z = 1.6 → **0.832** → pass. Boundary z = 0 → **5 hours**.

### Q11. Cross-entropy for y = 1, ŷ = 0.832 → −ln 0.832 = 0.184; for y = 0, ŷ = 0.832 → −ln 0.168 = 1.784.

---

## F. Evaluation

### Q12. TP 40, FP 10, FN 20, TN 30
Accuracy 70/100 = **0.70**; Precision 40/50 = **0.80**; Recall 40/60 = **0.667**; Specificity 30/40 = **0.75**; F1 = 2(0.8)(0.667)/1.467 = **0.727**.

### Q13. 3-class confusion matrix (rows actual, columns predicted)
| | Cat | Dog | Bird |
|---|---|---|---|
| Cat | 50 | 3 | 2 |
| Dog | 5 | 40 | 5 |
| Bird | 0 | 4 | 41 |
Accuracy = 131/150 = **0.873**. Precision Cat 50/55 = 0.909, Dog 40/47 = 0.851, Bird 41/48 = 0.854. Recall Cat 50/55 = 0.909, Dog 40/50 = 0.80, Bird 41/45 = 0.911. Macro precision = 0.871.

### Q14. Regression metrics, y = [3,5,2,7], ŷ = [2.5,5,4,8]
MAE 0.875, MSE 1.3125, RMSE 1.146, R² 0.644 (see [08](08-evaluation-cv-ensembles.md#regression-metrics)).

### Q15. Train 98%, test 71% → overfitting (high variance). Fix: simpler model, regularization, more data, pruning, CV.
### Q16. Train 64%, test 62% → underfitting (high bias). Fix: richer model, more features, less regularization.

### Q17. 10-fold CV on 1,000 rows: each fold has 100; each model trains on 900; 10 models; every row validated once.

### Q18. Ensemble: three classifiers predict (Yes, Yes, No) and probabilities (0.55, 0.6, 0.2). Hard voting → Yes. Soft voting → mean 0.45 → **No**. They differ because the third model is very confident. (Good "max voting vs averaging" example.)

---

## G. Neural networks

### Q19. Perceptron learns AND (η = 1, start 0,0,0, step z ≥ 0 → 1)
| ep | x | z | ŷ | y | new (w₁,w₂,b) |
|---|---|---|---|---|---|
| 1 | (0,0) | 0 | 1 | 0 | (0,0,−1) |
| 1 | (1,1) | −1 | 0 | 1 | (1,1,0) |
| 2 | (0,0) | 0 | 1 | 0 | (1,1,−1) |
| 2 | (0,1) | 0 | 1 | 0 | (1,0,−2) |
| 2 | (1,1) | −1 | 0 | 1 | (2,1,−1) |
| 3 | (0,1) | 0 | 1 | 0 | (2,0,−2) |
| 3 | (1,0) | 0 | 1 | 0 | (1,0,−3) |
| 3 | (1,1) | −2 | 0 | 1 | (2,1,−2) |
| 4 | (1,0) | 0 | 1 | 0 | (1,1,−3) |
| 4 | (1,1) | −1 | 0 | 1 | (2,2,−2) |
| 5 | (0,1) | 0 | 1 | 0 | (2,1,−3) |
Epoch 6: no errors → **w = (2, 1), b = −3** (check (1,1): 0 → 1; (1,0): −1 → 0).

### Q20. Forward pass + one backprop step, sigmoid everywhere, y = 1
x = (0.5, 1.0); W⁽¹⁾ = [[0.2, 0.4], [−0.3, 0.1]], b⁽¹⁾ = (0.1, 0.2); w⁽²⁾ = (0.5, −0.6), b⁽²⁾ = 0.05.
- z₁ = 0.2·0.5 + 0.4·1 + 0.1 = 0.6 → a₁ = σ(0.6) = 0.646
- z₂ = −0.3·0.5 + 0.1·1 + 0.2 = 0.15 → a₂ = 0.537
- z⁽²⁾ = 0.5·0.646 − 0.6·0.537 + 0.05 = 0.050 → ŷ = **0.513**; BCE = −ln 0.513 = 0.668
- δ⁽²⁾ = ŷ − y = −0.487; ∂L/∂w⁽²⁾ = δ·a = (−0.315, −0.262)
- δ⁽¹⁾ = w⁽²⁾·δ⁽²⁾·a(1−a): δ₁ = 0.5(−0.487)(0.646·0.354) = −0.056; δ₂ = −0.6(−0.487)(0.537·0.463) = +0.073
- ∂L/∂W⁽¹⁾ = δ ⊗ x = [[−0.028, −0.056], [0.036, 0.073]]

### Q21. Parameters of a 5-10-10-3 network? 5·10+10 + 10·10+10 + 10·3+3 = 60 + 110 + 33 = **203**.

---

## H. SVM

### Q22. Support vectors (1,1) class −1; (3,3) and (4,1) class +1. Find w, b.
Augmented: (1,1,1), (3,3,1), (4,1,1). Dot products: 3, 7, 6 / 19, 16 / 18.
- 3α₁ + 7α₂ + 6α₃ = −1
- 7α₁ + 19α₂ + 16α₃ = +1
- 6α₁ + 16α₂ + 18α₃ = +1
→ α₁ = −3.278, α₂ = 1.167, α₃ = 0.111 → w̃ = (0.667, 0.333, −2) → **w = (2/3, 1/3), b = −2**, i.e. 2x₁ + x₂ = 6. Check: (1,1) → −1, (3,3) → +1, (4,1) → +1 ✓. Margin = 2/‖w‖ = 2/0.745 = 2.68.

### Q23. Effect of increasing γ in RBF? More local similarity → wigglier boundary → overfitting risk.

---

## I. Clustering

### Q24. DBSCAN from a proximity matrix (ε = 2.2, MinPts = 4, count includes itself)
| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| A | 0 | 1.2 | 2.0 | 3.5 | 4.1 | 6.0 |
| B | 1.2 | 0 | 1.5 | 3.0 | 3.8 | 5.5 |
| C | 2.0 | 1.5 | 0 | 2.2 | 2.9 | 5.1 |
| D | 3.5 | 3.0 | 2.2 | 0 | 1.0 | 4.2 |
| E | 4.1 | 3.8 | 2.9 | 1.0 | 0 | 3.9 |
| F | 6.0 | 5.5 | 5.1 | 4.2 | 3.9 | 0 |

| pt | within 2.2 | count | type |
|---|---|---|---|
| A | A, B, C | 3 | border (C is core) |
| B | A, B, C | 3 | border |
| C | A, B, C, D | 4 | **core** |
| D | C, D, E | 3 | border (near C) |
| E | D, E | 2 | **outlier** (no core within 2.2) |
| F | F | 1 | **outlier** |
One cluster {C, A, B, D}; outliers E, F.

### Q25. 1-D K-means: 2, 4, 10, 12, 3, 20, 30, 11, 25; K = 2; initial centroids 2 and 4
- It 1: {2,3} (3 is a tie 1 vs 1 → C1), {4,10,12,20,30,11,25} → 2.5, 16
- It 2: {2,3,4}, {10,11,12,20,25,30} → 3, 18
- It 3: {2,3,4,10}, {11,12,20,25,30} → 4.75, 19.6
- It 4: {2,3,4,10,11,12}, {20,25,30} → 7, 25
- It 5: no change → **{2,3,4,10,11,12} and {20,25,30}**, SSE = 150.

### Q26. Hierarchical from a matrix: d(1,2) = 2, d(1,3) = 6, d(1,4) = 10, d(2,3) = 5, d(2,4) = 9, d(3,4) = 4
- Single: {1,2} at 2 → {3,4} at 4 → all at min(6,10,5,9) = **5**.
- Complete: {1,2} at 2 → {3,4} at 4 → all at max = **10**.
- Average: {1,2} at 2 → {3,4} at 4 → all at (6+10+5+9)/4 = **7.5**.

### Q27. K-medoids vs K-means? Medoid is an actual data point and minimizes sum of distances (robust to outliers, any distance); K-means uses means and squared Euclidean.

### Q28. Elbow vs silhouette? Elbow: bend in WCSS vs K. Silhouette: s = (b−a)/max(a,b), pick K with highest mean.

---

## J. Association rules

### Q29. Apriori, min support 2
T1 {Milk, Bread, Butter}, T2 {Bread, Butter}, T3 {Milk, Bread}, T4 {Milk, Butter, Eggs}, T5 {Bread, Butter, Eggs}, T6 {Milk, Bread, Butter}
- L₁: Bread 5, Butter 5, Milk 4, Eggs 2
- C₂: Bread-Butter 4, Bread-Milk 3, Butter-Milk 3, Butter-Eggs 2, Bread-Eggs 1 ✗, Milk-Eggs 1 ✗
- C₃: {Bread, Butter, Milk} 2 ✓ ({Bread,Butter,Eggs} pruned: Bread-Eggs infrequent)
- Rules from {Bread, Butter, Milk}: Bread,Butter → Milk 2/4 = 0.5; Bread,Milk → Butter 2/3 = 0.67; Butter,Milk → Bread 2/3 = 0.67; Milk → Bread,Butter 2/4 = 0.5. With min confidence 60%: keep the two 0.67 rules.
- Lift(Bread → Butter) = (4/6)/((5/6)(5/6)) = 0.96 (slightly negative association).

### Q30. Build the FP-tree for: T1 {a,b}, T2 {b,c,d}, T3 {a,c,d,e}, T4 {a,d,e}, T5 {a,b,c} with min support 3
Counts: a 4, b 3, c 3, d 3, e 2 ✗. Order a, b, c, d (ties alphabetical). Ordered: T1 a b; T2 b c d; T3 a c d; T4 a d; T5 a b c.
Tree: a:4 → {b:2 → c:1}, {c:1 → d:1}, {d:1}; b:1 → c:1 → d:1.
Pattern bases: d: {a c:1, a:1, b c:1} → a2, c2, b1 → no frequent pair with d. c: {a b:1, a:1, b:1} → a2, b2 → none. b: {a:2} → none. **Only the single items are frequent.**

---

## K. Reinforcement learning

### Q31. Q(s,a) = 2, r = 5, max Q(s′,·) = 8, α = 0.1, γ = 0.9
Q ← 2 + 0.1[5 + 0.9·8 − 2] = 2 + 0.1(10.2) = **3.02**.

### Q32. ε-greedy with ε = 0.2 and 4 actions: probability of choosing the greedy action = 0.8 + 0.2/4 = **0.85**; each other action 0.05.

### Q33. Return for rewards −1, −1, −1, +10 with γ = 0.9: −1 − 0.9 − 0.81 + 7.29 = **4.58**.

---

## L. Short theory (2–5 marks each)
34. Instance-based vs model-based learning. 35. Lazy vs eager. 36. Bias–variance trade-off with a diagram. 37. Stratified k-fold and when to use it. 38. Why cross-entropy and not MSE for logistic regression. 39. Role of activation functions. 40. Hard vs soft margin. 41. Kernel trick. 42. Bagging vs boosting. 43. Apriori principle. 44. Advantages of FP-growth over Apriori. 45. Markov property. 46. Exploration vs exploitation. 47. Dropout and early stopping.
Answers are in the topic files (search the heading in each).
