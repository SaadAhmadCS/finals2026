# 2. K-Nearest Neighbours (Lectures 3–4)

## Idea
Store the training set. To predict a query: compute its distance to every training point, take the K closest, then
- **classification:** majority vote of their labels,
- **regression:** average of their y values (or a distance-weighted average).

KNN is **instance-based, lazy, non-parametric**. Training cost ≈ O(1) (store data); prediction cost ≈ O(n) per query; memory high.

## Distances
| Metric | Formula | Note |
|---|---|---|
| Euclidean | √Σ(pᵢ − qᵢ)² | default; straight line |
| Manhattan (L1) | Σ\|pᵢ − qᵢ\| | city-block; grid/sparse data |
| Chebyshev (L∞) | max\|pᵢ − qᵢ\| | largest single difference |
| Minkowski | (Σ\|pᵢ − qᵢ\|ᵖ)^(1/p) | p=1 Manhattan, p=2 Euclidean |

## Algorithm (5 steps)
1. Choose K. 2. Compute distance from the query to every training point. 3. Sort, keep the K nearest. 4. Count labels (or average y). 5. Predict the majority class.

Ties: use odd K for 2 classes; otherwise break by smallest total distance, or by the nearest neighbour.

## Worked example 1 (lecture) — query X = (2, 3), K = 3, Euclidean
| Point | Calculation | d | Class |
|---|---|---|---|
| B (2,2) | √(0² + 1²) | 1.00 | Circle |
| A (1,1) | √(1² + 2²) | 2.24 | Circle |
| C (4,4) | √(2² + 1²) | 2.24 | Triangle |

Votes: Circle 2, Triangle 1 → **Circle**.

## Worked example 2 (lecture) — query (4, 4), Manhattan
| Point | Class | d = \|x−4\| + \|y−4\| |
|---|---|---|
| (3,3) | A | 2 |
| (2,3) | A | 3 |
| (6,5) | B | 3 |
| (7,5) | B | 4 |
| (1,2) | A | 5 |
| (2,1) | A | 5 |
| (7,7) | B | 6 |
| (8,6) | B | 6 |

K=1 → A (1:0). K=3 → A (2:1). K=5 → A (3:2). K=4 or K=8 would tie → this is why odd K is preferred.

## Worked example 3 — KNN regression, query x = 5.5, K = 3
Nearest by |5.5 − x|: (5,6) d=0.5, (6,7) d=0.5, (4,4) d=1.5.
- Plain average: ŷ = (6 + 7 + 4)/3 = **5.67**
- Weighted (wᵢ = 1/dᵢ): w = 2, 2, 0.667; Σw = 4.667; Σwy = 12 + 14 + 2.667 = 28.667 → ŷ = 28.667/4.667 = **6.14** (leans to the two closest).

## Choosing K
- **Small K** (e.g. 1): jagged boundary, sensitive to noise → low bias, high variance → overfitting. K=1 gives 100% training accuracy (each point is its own neighbour).
- **Large K**: smooth boundary → high bias, low variance → underfitting. K = n predicts the majority class always.
- K is a hyperparameter: try K = 1, 3, 5, 7, … and pick the best validation / cross-validation score. Rule of thumb K ≈ √n.

## Feature scaling (very likely a short question)
KNN uses distances, so a feature with a big range dominates. Example: applicants P (50,000, 2 yrs), Q (52,000, 9 yrs), query (51,000, 3 yrs). Raw: d(P) ≈ 1000.0005, d(Q) ≈ 1000.018 — income swamps experience. After standardising, d(P) = 1.27, d(Q) = 2.43 → P clearly nearest.
- Standardisation: z = (x − μ)/σ. Min-max: x' = (x − min)/(max − min) ∈ [0, 1].
- In code: `fit_transform` on train, only `transform` on test (no leakage).

## Curse of dimensionality
In high dimensions points become sparse and nearly equidistant, so "nearest" loses meaning; irrelevant features add noise to distances. Fix: feature selection, PCA.

## Pros / cons
+ simple, no training, naturally multiclass, works for regression too.
− slow prediction on big data, needs scaling, sensitive to noise and irrelevant features, high memory, struggles in high dimensions. KD-trees/ball trees speed up search in low dimensions.

## Exam-style questions
1. *Classify query (5, 3) with K = 3 using Manhattan on points (1,2)A, (2,3)A, (4,4)B, (6,2)B, (5,5)B, (3,1)A.* Distances: 5, 3, 2, 2, 2, 4 → three nearest (all at d = 2) are B → **B**.
2. *Why does K=1 give 100% training accuracy but poor test accuracy?* It memorises: every training point's nearest neighbour is itself (distance 0). This is overfitting.
3. *Write the weighted-KNN formula.* ŷ = Σ(wᵢyᵢ)/Σwᵢ with wᵢ = 1/dᵢ (or 1/dᵢ²).
