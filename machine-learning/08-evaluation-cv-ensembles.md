# 8. Model Evaluation, Over/Underfitting, Cross-Validation, Ensembles (Lectures 15–16 + LWP)

## Confusion matrix (binary; choose which class is "positive")
| | Predicted + | Predicted − |
|---|---|---|
| **Actual +** | TP | FN (Type II error) |
| **Actual −** | FP (Type I error) | TN |

| Metric | Formula | Meaning |
|---|---|---|
| Accuracy | (TP+TN)/N | fraction correct (misleading when classes are imbalanced) |
| Precision | TP/(TP+FP) | of predicted positives, how many are real |
| Recall / Sensitivity / TPR | TP/(TP+FN) | of real positives, how many we found |
| Specificity / TNR | TN/(TN+FP) | of real negatives, how many we found |
| FPR | FP/(FP+TN) = 1 − specificity | |
| F1 | 2PR/(P+R) | harmonic mean of P and R |
| Error rate | 1 − accuracy | |

When to prefer: **recall** when missing a positive is costly (disease, fraud); **precision** when a false alarm is costly (spam filter deleting real mail); **F1** for imbalanced data.

### Worked — Terminal F24 Q2(b), positive = Sparrow
| TID | Actual | Predicted | outcome |
|---|---|---|---|
| 1 | Sparrow | Not-Sparrow | FN |
| 2 | Sparrow | Sparrow | TP |
| 3 | Owl | Sparrow | FP |
| 4 | Sparrow | Sparrow | TP |
| 5 | Panda | Sparrow | FP |
| 6 | Owl | Sparrow | FP |
| 7 | Sparrow | Sparrow | TP |
| 8 | Sparrow | Sparrow | TP |
| 9 | Sparrow | Not-Sparrow | FN |
| 10 | Rabbit | Not-Sparrow | TN |

TP = 4, FP = 3, FN = 2, TN = 1.
- Accuracy = (4+1)/10 = **0.50**; Recall = 4/6 = **0.667** (odd reg).
- Precision = 4/7 = 0.571; **F1 = 2·0.571·0.667/(0.571+0.667) = 0.615** (even reg).
(Owl, Panda, Rabbit all count as "Not-Sparrow".)

### Multiclass
Per-class precision/recall from the matrix (rows = actual, columns = predicted). Precision of class k = diagonal / column sum; recall = diagonal / row sum. Macro average = mean over classes; weighted average = weighted by support (class size). Accuracy = trace / total.

### ROC and AUC
ROC curve plots TPR (y) against FPR (x) as the threshold moves from 1 to 0. AUC = area under it: 1 = perfect, 0.5 = random guessing. Threshold-independent; good for comparing classifiers.

## Regression metrics
- MAE = (1/n)Σ|y − ŷ| (same units, robust to outliers)
- MSE = (1/n)Σ(y − ŷ)² (punishes big errors)
- RMSE = √MSE (same units as y)
- R² = 1 − SS_res/SS_tot = 1 − Σ(y−ŷ)²/Σ(y−ȳ)² (1 perfect, 0 = predicting the mean, can be negative)

Worked: y = [3,5,2,7], ŷ = [2.5,5,4,8]: errors 0.5, 0, −2, −1 → MAE = 0.875, MSE = 1.3125, RMSE = 1.146, SS_tot = 14.75, R² = 1 − 5.25/14.75 = 0.644.

## Generalization, over- and underfitting
| | Underfitting | Good fit | Overfitting |
|---|---|---|---|
| train error | high | low | very low |
| test error | high | low | high (big gap) |
| bias/variance | high bias | balanced | high variance |
| cause | model too simple, too few features | | too complex, little/noisy data |
| fix | richer model, more features, less regularization | | simpler model, more data, regularization, dropout, early stopping, pruning, CV |

Polynomial example (lecture): degree 1 train/test MSE 0.51/0.40 (underfit), degree 2 0.17/0.13 (good), degree 9 0.00/4.81 (overfit).
Quick check (lecture): A 62/60 underfits; B 95/70 overfits (gap 25); **C 88/86 deploy** (high, small gap).
Ball example: only "spherical" → watermelon called a ball (too few features, underfit); "stitched" required → golf ball rejected (too specific, overfit).

**Bias–variance decomposition:** E[(y − f̂)²] = Bias² + Variance + σ² (irreducible noise). Simple models → high bias; complex → high variance. Training error always falls with complexity; test error is U-shaped.

## Train / validation / test
Train 60% (learn weights, "practice problems"), validation 20% (tune, "mock exam"), test 20% (report once, "final exam"). Never tune on test. Example: tree depth 3/6/12 with val 82/89/84% → pick depth 6, test once → 88%.

## Cross-validation
**Why:** one hold-out split gives a noisy score (same model 90% on one split, 78% on another), wastes data, and a lucky split can hide overfitting.

- **Hold-out:** e.g. 70/30, train once. Fast but high-variance estimate.
- **k-fold:** split into k equal folds; for i = 1..k train on k−1 folds, validate on fold i; CV = (1/k)ΣEᵢ. Every record is validated exactly once and used for training k−1 times. k = 5 or 10 typical. Example 5 folds 82, 85, 80, 84, 89 → mean **84%** (report spread too).
- **Stratified k-fold:** each fold keeps the class ratio (90/10 data, 5 folds of 20 → 2 positives in every fold). Essential for imbalanced data.
- **Time-series CV:** always train on the past, validate on the next period (expanding window). Example forecasts errors 3, 2, 1, 2 → MAE 2.0 °C.
- **LOOCV:** k = N, one point left out each time, N models; low bias but expensive and high-variance (training sets nearly identical). Use only for small data. 1000 images × 2 min = 2000 min ≈ 33 h vs 5-fold = 10 min.
- **Leave-p-out:** all C(N, p) subsets: C(5,2) = 10, C(100,2) = 4950.

**How k-fold improves on hold-out (5-mark answer):** (1) uses all data for both training and validation; (2) averages k estimates so the result does not depend on one lucky/unlucky split (lower variance); (3) gives a spread (std) to judge reliability; (4) better for small datasets and for choosing hyperparameters. Draw k rows of k boxes with the validation box moving diagonally:
```
Round 1: [VAL][trn][trn][trn][trn]  -> E1
Round 2: [trn][VAL][trn][trn][trn]  -> E2
Round 3: [trn][trn][VAL][trn][trn]  -> E3
Round 4: [trn][trn][trn][VAL][trn]  -> E4
Round 5: [trn][trn][trn][trn][VAL]  -> E5      CV = (E1+...+E5)/5
```

## Ensemble learning
Combine several models to reduce error; works best when learners are diverse.
- **Max (hard) voting** — classification: each model votes a class, majority wins. Models say Yes, No, Yes → **Yes**.
- **Averaging** — regression (or probabilities = soft voting): mean of predictions. Prices 3.2, 3.8, 3.5 → **3.50**; probabilities 0.7, 0.4, 0.6 → 0.567 → Yes. **Weighted averaging:** weights by model quality, e.g. 0.5·3.2 + 0.3·3.8 + 0.2·3.5 = 3.44.
- Difference (5-mark answer): max voting takes the mode of discrete class labels (classification); averaging takes the mean of numeric outputs or probabilities (regression or soft voting). Example table with three models and two test rows makes full marks.
- **Bagging** (bootstrap aggregating): train the same model on bootstrap samples in parallel, average/vote → reduces variance. **Random forest** = bagging of trees + random feature subset at each split.
- **Boosting:** train models sequentially, each focusing on previous errors (AdaBoost reweights misclassified points; Gradient Boosting fits residuals) → reduces bias.
- **Stacking:** a meta-model learns how to combine base models' predictions (trained on out-of-fold predictions). **Blending:** same idea using a hold-out set.

## Hyperparameter tuning
Grid search (all combinations) vs random search (sample combinations, cheaper in big spaces), both scored with cross-validation. Avoid data leakage: fit scalers/encoders on the training folds only (use a Pipeline).
