# 11. Association Rule Mining: Apriori, FP-Growth, ECLAT (senior's slides; Q1 of both past papers)

The LWP for this term doesn't list association rules, but **every past paper by this teacher opens with them** (Mid S24 Q1, Terminal F24 Q1). Prepare them.

## Measures (N transactions, rule X → Y)
- **Support(X)** = count(X)/N (or just the count). Support(X → Y) = count(X ∪ Y)/N.
- **Confidence(X → Y)** = count(X ∪ Y)/count(X) = P(Y | X).
- **Lift(X → Y)** = Confidence/Support(Y) = P(X∪Y)/(P(X)P(Y)). > 1 positive association, = 1 independent, < 1 negative.
- A rule is "strong" if support ≥ min_sup and confidence ≥ min_conf. **Read the wording: "over 75%" means > 0.75, so a confidence of exactly 0.75 fails; "at least 75%" means ≥.**

### Market basket (Mid S24 Q1a)
| TID | Items |
|---|---|
| 1 | Banana, Mango |
| 2 | Banana, Dates, Plum, Apricot |
| 3 | Mango, Dates, Plum, Pear |
| 4 | Banana, Mango, Dates, Plum |
| 5 | Banana, Mango, Dates, Pear |

| Rule | Support | Confidence |
|---|---|---|
| {Mango, Plum} → Dates | count{M,P,D} = 2 (T3,T4) → 2/5 = **0.4** | 2/count{M,P} = 2/2 = **1.0** |
| Plum → {Mango, Dates} | 2/5 = **0.4** | 2/count{Plum} = 2/3 = **0.67** |
| Apricot → {Pear, Plum} | 0/5 = **0** | 0/1 = **0** |

## Apriori
**Apriori principle:** every subset of a frequent itemset is frequent; equivalently, if an itemset is infrequent, all its supersets are infrequent → prune candidates.
1. C₁ = all items; count; keep those ≥ min_sup → L₁.
2. Join Lₖ with itself to make Cₖ₊₁ (itemsets of size k+1 sharing k−1 items); prune any candidate with an infrequent k-subset; scan to count; keep ≥ min_sup → Lₖ₊₁.
3. Repeat until no candidates.
4. For each frequent itemset F and each non-empty subset X ⊂ F, rule X → F−X if conf = sup(F)/sup(X) ≥ min_conf.
Weakness: many candidates (C₂ can be huge) and many database scans.

### Worked (min support 2, min confidence 60%)
T1 {A,B,C}, T2 {A,C}, T3 {A,D}, T4 {B,E,F}, T5 {A,B,C,E}
- C₁: A4, B3, C3, D1✗, E2, F1✗ → L₁ = {A,B,C,E}
- C₂: AB2, AC3, AE1✗, BC2, BE2, CE1✗ → L₂ = {AB, AC, BC, BE}
- C₃: ABC (subsets AB, AC, BC all frequent) = 2 ✓; ABE pruned (AE infrequent), BCE pruned (CE) → L₃ = {ABC}
- Rules from ABC (sup 2): AB→C 2/2 = 1.0 ✓, AC→B 2/3 = 0.67 ✓, BC→A 2/2 = 1.0 ✓, A→BC 2/4 = 0.5 ✗, B→AC 2/3 ✓, C→AB 2/3 ✓.
- From pairs: A→C 0.75 ✓, C→A 1.0 ✓, B→A 0.67 ✓, A→B 0.5 ✗, B→C 0.67 ✓, C→B 0.67 ✓, B→E 0.67 ✓, E→B 1.0 ✓.

## FP-Growth (no candidate generation, 2 database scans)
1. Scan once: count items; drop items below min_sup; sort the rest by **descending support** (ties alphabetical).
2. Rewrite each transaction keeping only frequent items in that order.
3. Build the FP-tree from a NULL root: insert each transaction as a path; shared prefixes increase counts, new items start new branches with count 1. A header table links nodes of the same item.
4. Mine from the **least frequent** item upward: for item i, collect its **conditional pattern base** (the prefix paths leading to i, each with i's count on that path), sum item counts in it, keep those ≥ min_sup → frequent itemsets ending in i.
5. Make rules from the frequent itemsets with confidence.

### Lecture / past-paper example (min support 50% of 5 = 3, confidence 75%)
| TID | Items (Butter, Jam, Curd, Eggs, Milk; Nuts infrequent and removed) | ordered |
|---|---|---|
| 100 | B, J, C, E | B J C E |
| 200 | B, J, C | B J C |
| 300 | B, E, M | B E M |
| 400 | B, J, E, M | B J E M |
| 500 | J, C, M | J C M |
Supports: B 4, J 4, C 3, E 3, M 3.

FP-tree:
```
NULL
├── B:4
│   ├── J:3
│   │   ├── C:2
│   │   │   └── E:1
│   │   └── E:1
│   │       └── M:1
│   └── E:1
│       └── M:1
└── J:1
    └── C:1
        └── M:1
```
Mining (least frequent first):
| item | conditional pattern base | counts | frequent itemsets (≥3) |
|---|---|---|---|
| M | BJE:1, BE:1, JC:1 | B2, J2, E2, C1 | none (BM = 2 < 3) |
| E | BJC:1, BJ:1, B:1 | B3, J2, C1 | **BE (3)** (BJE = 2 discarded) |
| C | BJ:2, J:1 | J3, B2 | **JC (3)** |
| J | B:3 | B3 | **BJ (3)** |
| B | (top of tree, nothing above) | | |

Rules (conf = S(pair)/S(antecedent)):
| rule | confidence | > 75%? | ≥ 75%? |
|---|---|---|---|
| B → E | 3/4 = 0.75 | ✗ | ✓ |
| E → B | 3/3 = 1.00 | ✓ | ✓ |
| J → C | 3/4 = 0.75 | ✗ | ✓ |
| C → J | 3/3 = 1.00 | ✓ | ✓ |
| B → J | 3/4 = 0.75 | ✗ | ✓ |
| J → B | 3/4 = 0.75 | ✗ | ✓ |

The lecture slide says "all qualify" because it uses ≥ 75%. The **Terminal F24 paper says "over 75%"** → strictly only **E → B and C → J**. Write both and state which reading you used.

Advantages over Apriori: only 2 scans, no costly candidate generation (especially C₂), compact tree, faster with large databases and low support thresholds. Weakness: tree can be large and doesn't fit memory for huge sparse data.

## ECLAT (Equivalence CLAss Transformation)
Uses a **vertical** database (item → TID-set) and depth-first search. Support of an itemset = size of the intersection of its items' TID-sets. Extend itemsets sharing the same prefix (equivalence class) by intersecting; drop those below min_sup; recurse.

### Terminal F24 Q1(b) / Mid S24 Q1(c), min support 2
| Item | TID-set | support |
|---|---|---|
| Bread | 1,4,5,7,8,9 | 6 |
| Butter | 1,2,3,4,6,8,9 | 7 |
| Milk | 3,5,6,7,8,9 | 6 |
| Coke | 2,4 | 2 |
| Jam | 1,8 | 2 |
All five are frequent (≥ 2).

2-itemsets (intersect):
| itemset | TIDs | sup | |
|---|---|---|---|
| Bread, Butter | 1,4,8,9 | 4 | ✓ |
| Bread, Milk | 5,7,8,9 | 4 | ✓ |
| Bread, Coke | 4 | 1 | ✗ |
| Bread, Jam | 1,8 | 2 | ✓ |
| Butter, Milk | 3,6,8,9 | 4 | ✓ |
| Butter, Coke | 2,4 | 2 | ✓ |
| Butter, Jam | 1,8 | 2 | ✓ |
| Milk, Coke | – | 0 | ✗ |
| Milk, Jam | 8 | 1 | ✗ |
| Coke, Jam | – | 0 | ✗ |

3-itemsets (within prefix classes):
| itemset | TIDs | sup | |
|---|---|---|---|
| Bread, Butter, Milk | 8,9 | 2 | ✓ |
| Bread, Butter, Jam | 1,8 | 2 | ✓ |
| Bread, Milk, Jam | 8 | 1 | ✗ |
| Butter, Milk, Coke | – | 0 | ✗ |
| Butter, Milk, Jam | 8 | 1 | ✗ |
| Butter, Coke, Jam | – | 0 | ✗ |

4-itemset: Bread, Butter, Milk, Jam → TID 8 → 1 ✗. Stop.
**Frequent itemsets:** 5 singles; {Bread,Butter}, {Bread,Milk}, {Bread,Jam}, {Butter,Milk}, {Butter,Coke}, {Butter,Jam}; {Bread,Butter,Milk}, {Bread,Butter,Jam}.

ECLAT advantages: depth-first → less memory; support by intersection → no repeated database scans; usually faster than Apriori. Disadvantage: TID-sets can be long for dense data.

## Hash tree (reduce comparisons)
Candidate k-itemsets are stored in a tree; at depth d hash the d-th item (e.g. h(v) = v mod 3 → branches {1,4,7}, {2,5,8}, {3,6,9}); split a leaf when it exceeds the max leaf size. To count a transaction, hash its subsets down the tree and compare only with candidates in the reached leaves instead of all candidates.

## Short answers
- Apriori vs FP-growth: Apriori generates and tests candidates with many scans; FP-growth builds a compressed tree in 2 scans and mines without candidates.
- Why start FP mining from the least frequent item? Its prefix paths contain all items that can co-occur above it; starting from the top would miss combinations.
- Support vs confidence: support = how often the itemset appears; confidence = how often Y appears when X does.
