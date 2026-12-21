# 3. Decision Trees (Lectures 5–6) — 10-mark ID3 question

## Structure
Root node (whole data) → internal/decision nodes (test one attribute) → branches (outcomes) → leaf nodes (class). Built **top-down, greedy, recursive** (Hunt's algorithm):
- all records same class → leaf with that class;
- no records → leaf with parent's majority class;
- mixed → choose the best attribute test, split, recurse.

## Impurity measures (pⱼ = fraction of class j in the node, k = number of classes)
| Measure | Formula | Pure | Max (k classes) | Used by |
|---|---|---|---|---|
| Entropy | −Σ pⱼ log₂ pⱼ | 0 | log₂ k (1 for 2 classes) | ID3, C4.5 |
| Gini | 1 − Σ pⱼ² | 0 | 1 − 1/k (0.5 for 2) | CART, sklearn default |
| Misclassification | 1 − max pⱼ | 0 | 1 − 1/k | rarely for splitting |

**Information gain:** Gain(S, A) = Entropy(S) − Σᵥ (|Sᵥ|/|S|) · Entropy(Sᵥ). Pick the attribute with the **largest gain**. With Gini pick the split with the **lowest weighted Gini** (largest Gini gain).

### Entropy values to memorise (2 classes)
| split | entropy | | split | entropy |
|---|---|---|---|---|
| 1/1 (50/50) | 1.000 | | 2/3 or 3/2 | 0.971 |
| 1/3 or 3/1 | 0.811 | | 1/4 or 4/1 | 0.722 |
| 2/4 or 4/2 | 0.918 | | 9/5 | 0.940 |
| 1/2 or 2/1 | 0.918 | | 6/1 | 0.592 |
| 3/4 or 4/3 | 0.985 | | 2/6 or 6/2 | 0.811 |
| pure | 0 | | 5/3 | 0.954 |

Calculator trick: log₂ x = ln x / ln 2 = log x / 0.3010.

## Full worked ID3 example — Terminal Fall 2024 Q2(a)
(Identical in structure to the "Play Tennis" dataset in the lecture: Platform≈Outlook, Activity≈Temperature, Engagement≈Humidity, Strength≈Wind.)

| Day | Platform | Activity | Engagement | Strength | >2 hrs? |
|---|---|---|---|---|---|
| 1 | Instagram | High | Low | Weak | No |
| 2 | Instagram | High | Low | Strong | No |
| 3 | Twitter | High | Low | Weak | Yes |
| 4 | Facebook | Moderate | Low | Weak | Yes |
| 5 | Facebook | Low | Moderate | Weak | Yes |
| 6 | Facebook | Low | Moderate | Strong | No |
| 7 | Twitter | Low | Moderate | Strong | Yes |
| 8 | Instagram | Moderate | Low | Weak | No |
| 9 | Instagram | Low | Moderate | Weak | Yes |
| 10 | Facebook | Moderate | Moderate | Weak | Yes |
| 11 | Instagram | Moderate | Moderate | Strong | Yes |
| 12 | Twitter | Moderate | Low | Strong | Yes |
| 13 | Twitter | High | Moderate | Weak | Yes |
| 14 | Facebook | Moderate | Low | Strong | No |

**Step 1 – entropy of the whole set:** 9 Yes, 5 No.
E(S) = −(9/14)log₂(9/14) − (5/14)log₂(5/14) = 0.410 + 0.530 = **0.940**

**Step 2 – gain of every attribute**

Platform:
| value | rows | Yes/No | entropy |
|---|---|---|---|
| Instagram | 5 | 2/3 | 0.971 |
| Twitter | 4 | 4/0 | 0 |
| Facebook | 5 | 3/2 | 0.971 |

weighted = 5/14·0.971 + 4/14·0 + 5/14·0.971 = 0.694 → **Gain = 0.940 − 0.694 = 0.246**

Activity:
| value | rows | Yes/No | entropy |
|---|---|---|---|
| High | 4 | 2/2 | 1.000 |
| Moderate | 6 | 4/2 | 0.918 |
| Low | 4 | 3/1 | 0.811 |

weighted = 4/14·1 + 6/14·0.918 + 4/14·0.811 = 0.911 → **Gain = 0.029**

Engagement:
| value | rows | Yes/No | entropy |
|---|---|---|---|
| Low | 7 | 3/4 | 0.985 |
| Moderate | 7 | 6/1 | 0.592 |

weighted = 0.5·0.985 + 0.5·0.592 = 0.788 → **Gain = 0.152**

Strength:
| value | rows | Yes/No | entropy |
|---|---|---|---|
| Weak | 8 | 6/2 | 0.811 |
| Strong | 6 | 3/3 | 1.000 |

weighted = 8/14·0.811 + 6/14·1 = 0.892 → **Gain = 0.048**

**Root = Platform (0.246, the largest).** (Exact arithmetic gives 0.2467; the lecture writes 0.246.)

**Step 3 – recurse (if asked for the full tree):**
- Twitter → pure Yes → leaf **Yes**.
- Instagram (2Y/3N, E = 0.971): Engagement gain 0.971 (Low → all No, Moderate → all Yes), Activity 0.571, Strength 0.020 → split on **Engagement**.
- Facebook (3Y/2N, E = 0.971): Strength gain 0.971 (Weak → all Yes, Strong → all No), others 0.020 → split on **Strength**.

```
                Platform
        /          |           \
  Instagram     Twitter      Facebook
      |            |             |
  Engagement      Yes         Strength
   /      \                   /      \
 Low   Moderate            Weak    Strong
 No      Yes               Yes       No
```
Activity is never used (lowest gain).

## Gini version of the same root split
Parent Gini = 1 − (9/14)² − (5/14)² = 0.459. Instagram 1 − 0.4² − 0.6² = 0.48, Twitter 0, Facebook 0.48. Weighted = 5/14·0.48·2 = 0.343. Gini gain = 0.116.

## Lecture mini example (transport mode 4 Bus, 3 Car, 3 Train)
Entropy = −0.4log₂0.4 − 2·0.3log₂0.3 = 0.529 + 0.521 + 0.521 = 1.571 (more than 1 because 3 classes). Gini = 1 − (0.16 + 0.09 + 0.09) = 0.66. Split on Travel cost: Cheap 5 rows E = 0.722, Standard 2 rows E = 0, Expensive 3 rows E = 0 → Gain = 1.571 − 0.5·0.722 = 1.210.

## In-class exercise (answer key)
8 records, 6A 2B: P(A) 0.75, P(B) 0.25; E = 0.811; Gini = 0.375. Split into (4A,0B) and (2A,2B): weighted entropy 0.5 → gain 0.311; weighted Gini 0.25 → Gini gain 0.125. Both positive → accept.

## Limitations of information gain
Biased toward attributes with many values (e.g. an ID column gets maximum gain — C4.5 fixes this with **gain ratio** = Gain / SplitInfo), greedy (never revisits), unstable to small data changes, costly logs, needs discretisation of continuous attributes (choose threshold that maximises gain).

## Hyperparameters (sklearn `DecisionTreeClassifier`)
`criterion` (gini/entropy), `max_depth`, `min_samples_split`, `min_samples_leaf`, `max_features`, `max_leaf_nodes`, `min_impurity_decrease`, `ccp_alpha` (cost-complexity post-pruning).

## Overfitting & pruning
- **Overfitting:** very deep tree, a leaf per record, ~100% train accuracy, low test accuracy. Fix: lower max_depth, raise min_samples_leaf/split, post-prune with ccp_alpha, use random forests.
- **Underfitting:** depth too small; both accuracies low. Fix: relax limits, better features.
- **Pre-pruning (early stopping):** stop growing during training using the limits above; fast, risk of stopping too early (horizon effect).
- **Post-pruning:** grow full tree, then cut branches that don't help validation accuracy; better trees, more cost.
- Validation error vs depth is U-shaped; pick the depth at the bottom.

## Exam checklist for the 10-mark question
1. Count classes → E(S). 2. For **every** attribute make a value table (count, Yes/No, entropy). 3. Weighted entropy → gain. 4. State root = max gain. 5. Draw the first split with each branch's class counts, mark pure branches as leaves. 6. Recurse only if asked.
