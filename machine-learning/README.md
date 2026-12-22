# Machine Learning Fundamentals (AIC354) — Final Exam & Lab Prep

> **Start here: [EXAM-GUIDE.md](EXAM-GUIDE.md)**, the exam-first guide for beginners: topics ranked by past-paper marks, step-by-step methods, answers written the way the answer sheet should look, Easy/Medium/Hard practice with the traps explained, the lab final (tested code, outputs, viva answers), a study plan and a last-night page.

Teacher: Dr. Sheraz Anjum (theory) · Ms. Sania Umer (lab) · Fall 2026, BCS 6A.
Built from: lecture slides 1–18 (this term), the lecture-wise plan (LWP), the senior's slides (Apriori, FP-growth/ECLAT, MDP), the Terminal Fall 2024 and Mid Spring 2024 papers (same teacher), lab manuals 3–13, Lab Assignment 4 and the Fall 2026 lab mid paper.

## What the final paper looks like (Terminal Fall 2024, same teacher)

3 hours, 100 marks, **almost entirely numerical**, with odd/even registration-number variants.

| Q | Marks | Asked | Where it's covered |
|---|---|---|---|
| 1a | 5 | FP-growth tree given → association rules at confidence > 75% | [11-association-rules](11-association-rules.md) |
| 1b | 5 | ECLAT with min support 2 | [11-association-rules](11-association-rules.md) |
| 2a | 10 | ID3 root node: entropy + information gain for all attributes (14 rows) | [03-decision-trees](03-decision-trees.md) |
| 2b | 5 | Confusion matrix from a table → Accuracy & Recall (odd) / **F1 (even)** | [08-evaluation-cv-ensembles](08-evaluation-cv-ensembles.md) |
| 2c | 5 | How k-fold CV improves the holdout method + diagram | [08](08-evaluation-cv-ensembles.md) |
| 2d | 5 | Predict with a given regression equation | [05-linear-regression](05-linear-regression-gd-regularization.md) |
| 2e | 5 | Max voting vs averaging (ensembles) with example | [08](08-evaluation-cv-ensembles.md) |
| 3a | 15 | K-means, k=2, given starting centroids, 2 iterations (**Manhattan for even**, Euclidean for odd) | [10-clustering](10-clustering.md) |
| 3b | 15 | Agglomerative clustering + dendrogram (**complete linkage for even**, single for odd) | [10-clustering](10-clustering.md) |
| 3c | 5 | DBSCAN core points / outliers from a proximity matrix | [10-clustering](10-clustering.md) |

For **even** registration numbers, in that paper even numbers did F1-score, Manhattan distance and complete linkage. Practise both variants anyway, the split may change.

This term also taught KNN, Naive Bayes, logistic regression, ANN/backprop, SVM and reinforcement learning (Quiz 4), which the 2024 paper didn't ask. Expect some of them. The full solution of both past papers is in [past-papers-solved.md](past-papers-solved.md).

## Files

**Theory (read in this order)**

1. [01-ml-basics.md](01-ml-basics.md) — paradigms, types of learning, workflow, bias/variance vocabulary
2. [02-knn.md](02-knn.md) — KNN classification & regression, distances, weighted KNN, scaling
3. [03-decision-trees.md](03-decision-trees.md) — entropy, information gain, Gini, ID3 full example, pruning
4. [04-naive-bayes.md](04-naive-bayes.md) — Bayes theorem, text example with Laplace smoothing, categorical example
5. [05-linear-regression-gd-regularization.md](05-linear-regression-gd-regularization.md) — least squares, cost, gradient descent, Ridge/Lasso
6. [06-logistic-regression.md](06-logistic-regression.md) — sigmoid, decision boundary, cross-entropy, softmax
7. [07-neural-networks.md](07-neural-networks.md) — perceptron, logic gates, MLP/XOR, forward pass, backprop worked example
8. [08-evaluation-cv-ensembles.md](08-evaluation-cv-ensembles.md) — confusion matrix, metrics, ROC, regression metrics, over/underfitting, CV, ensembles
9. [09-svm.md](09-svm.md) — margin, support vectors, the α-equation method, soft margin, kernels
10. [10-clustering.md](10-clustering.md) — K-means, K-medoids, hierarchical, DBSCAN, choosing K, PCA
11. [11-association-rules.md](11-association-rules.md) — support/confidence/lift, Apriori, FP-growth, ECLAT
12. [12-reinforcement-learning.md](12-reinforcement-learning.md) — agent/environment, MDP, Bellman, value iteration, Q-learning

**Exam practice**

- [past-papers-solved.md](past-papers-solved.md) — Terminal F24 and Mid S24, every question solved, both odd/even variants
- [practice-questions.md](practice-questions.md) — 40+ questions of every type with full solutions
- [formula-sheet.md](formula-sheet.md) — one page of every formula
- [numericals/solve.py](numericals/solve.py) — recomputes every numerical in these notes step by step. `python solve.py kmeans` shows one topic.

**Lab**

- [lab/lab-final-prep.md](lab/lab-final-prep.md) — what the lab exam asks, the 12-step template, every algorithm's code, viva questions
- [lab/](lab/) — tested scripts: `mid_pattern_dt_knn.py`, `naive_bayes.py`, `regression.py`, `logistic_regression.py`, `ann_keras.py`, `clustering.py`, `association_rules.py`, `text_preprocessing.py`, `svm_lab13.py` (Lab 13 SVM: Iris, Social Network, house price SVR), `youtube_spam_three_models.py` (Lab Assignment 4: NB vs Logistic Regression vs SVM)

## 3-day plan

1. **Day 1:** decision trees (ID3), confusion-matrix metrics, K-means and hierarchical by hand (these are 55 of the 100 marks in 2024). Then association rules.
2. **Day 2:** KNN, Naive Bayes, linear/logistic regression, gradient descent, ANN backprop, SVM α-method, DBSCAN.
3. **Day 3:** CV/ensembles/overfitting theory, RL/Q-learning, then the past paper under time, then the formula sheet.

Exam habits that win marks: write the formula first, show every distance/entropy in a table, keep 3 decimals, state tie-breaking rules, and for "over 75%" treat exactly 75% as **failing**.
