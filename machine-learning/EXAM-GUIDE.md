# Machine Learning Final: Exam Guide (start here)

This guide is for one goal: **the most marks in the ML final for the hours you have.**
It assumes you know nothing. Every topic is explained from the exam's point of view: how it is asked, how to answer it step by step, and what a full-marks answer looks like on the answer sheet.

Read it in this order:

1. [Part 1: The paper](#part-1-the-paper) (10 minutes). Know what is coming.
2. [Part 2: The topics](#part-2-the-topics-most-marks-first), most marks first. Do the worked answer yourself on paper, then check.
3. [Part 6: Practice questions](#part-6-practice-questions-with-answers-easy-medium-hard): Easy, Medium and Hard (tricky) for every topic. Solve them without looking.
4. [Part 7: The lab final](#part-7-the-lab-final): tested code with outputs, viva answers, full-marks checklist.
5. [Part 5: Last-night page](#part-5-last-night-revision-page) the night before.

Short on time? Go straight to [Part 4: Study plan](#part-4-study-plan) and follow "If you only have 2 hours".

Every number in this guide was checked with a script: [numericals/exam_guide_check.py](numericals/exam_guide_check.py) (`python exam_guide_check.py`).
Longer notes for each topic are in the numbered files ([01](01-ml-basics.md) to [12](12-reinforcement-learning.md)), the [formula sheet](formula-sheet.md), the [solved past papers](past-papers-solved.md) and [more practice questions](practice-questions.md).

---

## Contents

- [Part 1: The paper](#part-1-the-paper)
- [Part 2: The topics, most marks first](#part-2-the-topics-most-marks-first)
  - [Topic 1: Clustering (K-means, hierarchical, DBSCAN)](#topic-1-clustering-35-marks-in-the-last-final)
  - [Topic 2: Association rules (support, confidence, FP-growth, ECLAT)](#topic-2-association-rules-23-marks-across-both-papers)
  - [Topic 3: Decision trees (entropy, Gini, ID3)](#topic-3-decision-trees-15-marks)
  - [Topic 4: Cross-validation, overfitting and underfitting](#topic-4-cross-validation-overfitting-underfitting-12-marks)
  - [Topic 5: Confusion matrix and metrics](#topic-5-confusion-matrix-and-metrics-10-marks)
  - [Topic 6: Linear regression](#topic-6-linear-regression-10-marks-same-question-twice)
  - [Topic 7: Naive Bayes](#topic-7-naive-bayes-10-marks)
  - [Topic 8: Ensembles (max voting vs averaging)](#topic-8-ensembles-5-marks)
  - [Topics 9 to 14: taught this term, not in the pages we have](#topics-9-to-14-taught-this-term-should-know)
- [Part 3: Definitions and short questions](#part-3-definitions-and-short-questions)
- [Part 4: Study plan](#part-4-study-plan)
- [Part 5: Last-night revision page](#part-5-last-night-revision-page)
- [Part 6: Practice questions with answers (Easy, Medium, Hard)](#part-6-practice-questions-with-answers-easy-medium-hard)
- [Part 7: The lab final](#part-7-the-lab-final)

---

## Part 1: The paper

### What the final looks like

The last final by the same teacher (Terminal Fall 2024, BCS 6A) was **3 hours, 100 marks, "attempt all questions"**. There were no MCQs. Almost every question was a **hand-worked problem**: you get a small table of data and must calculate.

| Question | Marks | What was asked |
|---|---|---|
| Q1(a) | 5 | An FP-growth tree is given. Find association rules with confidence **over 75%**. |
| Q1(b) | 5 | ECLAT algorithm with minimum support 2. |
| Q2(a) | 10 | Decision tree: find the root node with ID3 (entropy and information gain), 14 rows. |
| Q2(b) | 5 | Confusion matrix from 10 test cases. Odd reg. no.: accuracy and recall. Even: F1-score. |
| Q2(c) | 5 | How does k-fold cross-validation improve the holdout method? With a diagram. |
| Q2(d) | 5 | Predict with a given equation y = −2125 + 1.08x. |
| Q2(e) | 5 | Ensembles: max voting vs averaging, with an example. |
| Q3(a) | 15 | K-means, k = 2, given starting centroids, stop after 2 iterations. |
| Q3(b) | 15 | Hierarchical clustering (bottom-up) and dendrogram. Even: complete linkage. Odd: single linkage. |
| Q3(c) | 5 | DBSCAN: core points and outliers from a distance table. |
| Page 4 | 25 | **Missing from the scan.** The paper says "Page 1 of 4", but only 3 pages exist in the shared copy. |

The midterm by the same teacher (Mid Spring 2024, 50 marks, 1.5 hours) had the same style:

| Question | Marks | What was asked |
|---|---|---|
| Q1 | 3 + 4 + 6 | Support/confidence table, FP-growth rules over 75%, ECLAT (same data as the final!) |
| Q2(a) | 5 | Gini index and entropy for 12 dogs, 18 cats, 0 monkeys, 5 sparrows |
| Q2(b) | 5 | Build a confusion matrix from a story (200 patients), then accuracy and F1 |
| Q2(c) | 5 | Define "sweet spot"; fill a bias/variance table with fit type and example |
| Q2(d) | 2 | Two differences between hold-out and k-fold, with an example |
| Q3(a) | 5 | The same linear regression equation as the final |
| Q3(b) | 10 | Naive Bayes: will "Amish" buy a computer? (14-row table) |
| Q4 | 5 | Your semester project: name, dataset, algorithms |

**Two big lessons from this:**

1. **The teacher repeats questions.** The FP-growth tree, the ECLAT table and the linear regression equation appeared in both papers with the same numbers. Learn the past papers by heart.
2. **Marks are for steps.** Every question says "find", "compute" or "apply". Show the formula, then every number in a table. A correct final answer with no working gets few marks.

### Odd and even registration numbers

In the last final, some parts had two versions:

- **Even registration number:** Manhattan distance, complete linkage, F1-score.
- **Odd registration number:** Euclidean distance, single linkage, accuracy and recall.

Check the last digit of your registration number. Practise both versions anyway: the split can change.

### How much time per mark

3 hours = 180 minutes for 100 marks, so about **1.5 minutes per mark** (keep 15 minutes to check).

- 15-mark question: about 22 minutes.
- 10-mark question: about 15 minutes.
- 5-mark question: about 7 minutes.

Start with the question you know best. Do the 5-mark "easy money" parts (linear regression, metrics) early so they are never left blank.

### Topics ranked by marks

Marks come from the two papers above. "Sure?" says how confident the ranking is for this term's final.

| Rank | Topic | Final F24 | Mid S24 | Total | Sure? |
|---|---|---|---|---|---|
| **Must know** | | | | | |
| 1 | [Clustering: K-means, hierarchical, DBSCAN](#topic-1-clustering-35-marks-in-the-last-final) | 35 | – | 35 | **High.** A third of the last final, and it is the last topic taught this term (Lecture 18). |
| 2 | [Association rules: support/confidence, FP-growth, ECLAT](#topic-2-association-rules-23-marks-across-both-papers) | 10 | 13 | 23 | **Medium.** In both papers, but this term's lecture list does not show it. If your class confirms it was skipped, move it down. |
| 3 | [Decision trees: entropy, Gini, ID3](#topic-3-decision-trees-15-marks) | 10 | 5 | 15 | **High.** In both papers. |
| 4 | [Cross-validation, overfitting, underfitting](#topic-4-cross-validation-overfitting-underfitting-12-marks) | 5 | 7 | 12 | **High.** In both papers. |
| 5 | [Confusion matrix metrics](#topic-5-confusion-matrix-and-metrics-10-marks) | 5 | 5 | 10 | **High.** In both papers. |
| 6 | [Linear regression (predict with an equation)](#topic-6-linear-regression-10-marks-same-question-twice) | 5 | 5 | 10 | **High.** Same question twice. Free marks. |
| **Should know** | | | | | |
| 7 | [Naive Bayes](#topic-7-naive-bayes-10-marks) | – | 10 | 10 | Medium-high. A 10-mark mid question; finals here repeat mid topics. |
| 8 | [Ensembles: max voting vs averaging](#topic-8-ensembles-5-marks) | 5 | – | 5 | Medium. |
| 9 | [KNN by hand](#topic-9-k-nearest-neighbours-knn) | ? | ? | – | Medium. Taught this term; the missing page 4 (25 marks) may hold it. |
| 10 | [Reinforcement learning, Q-learning](#topic-10-reinforcement-learning-and-q-learning) | ? | – | – | Medium. Quiz 4 is on it, so it was taught right before the final. |
| 11 | [Logistic regression](#topic-11-logistic-regression) | ? | – | – | Low-medium. |
| 12 | [Neural networks (perceptron, forward pass)](#topic-12-neural-networks) | ? | – | – | Low-medium. |
| 13 | [SVM](#topic-13-svm) | ? | – | – | Low-medium. |
| **If time** | | | | | |
| 14 | [Gradient descent and regularization](#topic-14-gradient-descent-and-regularization), PCA, K-medoids, ROC/AUC, regression metrics | – | – | – | Low. Learn the definitions in Part 3. |

**What we cannot know:** page 4 of the last final (25 marks) is missing. It most likely covered topics taught but not seen on pages 1 to 3: KNN, Naive Bayes, logistic regression, neural networks, SVM or reinforcement learning. That is why topics 9 to 13 are "should know", not "skip".

---

## Part 2: The topics, most marks first

Each topic follows the same order:
**In plain words** → **How it is asked** → **Method** → **Worked answer** (written the way it should look on your sheet) → **Mistakes that lose marks**.
Practice questions for every topic, graded Easy / Medium / Hard, are in [Part 6](#part-6-practice-questions-with-answers-easy-medium-hard).

---

## Topic 1: Clustering (35 marks in the last final)

**In plain words.** Clustering means putting similar things into groups when nobody has told you the groups. There are no labels and no "right answer" column. This is called **unsupervised learning**.

**Analogy.** You empty a bag of mixed coins on a table and push them into piles by size. Nobody told you the coin names; you grouped them because they look alike.

**Distance** is how we measure "alike". Two points close together are similar. You need two distances:

- **Euclidean** (straight line, like a ruler): d = √((x₁ − x₂)² + (y₁ − y₂)²)
- **Manhattan** (city blocks, like walking on streets): d = |x₁ − x₂| + |y₁ − y₂|

Example: from (1, 1) to (2, 4). Euclidean = √(1² + 3²) = √10 = 3.16. Manhattan = 1 + 3 = 4.

---

### 1A. K-means (15 marks)

**In plain words.** You decide the number of groups, **k**. Each group has a centre called a **centroid**. Repeat two steps:

1. **Assign:** put every point in the group of its nearest centroid.
2. **Update:** move each centroid to the average (mean) of the points in its group.

**Analogy.** Two ice-cream sellers on a beach. Each person walks to the nearer seller. Then each seller moves to the middle of their own customers. Repeat until nobody switches.

**How it is asked (Terminal F24 Q3a, 15 marks):**
> "Consider the database given below. Here k = 2. Find clusters using k-mean clustering. Stop after the 2nd iteration. Centroid for Cluster 01 is Individual A. Centroid for Cluster 02 is Individual C."
> Data: A(1, 1), B(1, 0), C(0, 2), D(2, 4), E(3, 5). Even reg. no. uses Manhattan, odd uses Euclidean.

**Method (write these steps):**

1. Write the starting centroids C1 and C2.
2. Make a table: each point, its distance to C1, its distance to C2, and the nearer cluster.
3. List the two clusters.
4. New centroid = mean of x values, mean of y values of each cluster. Show the division.
5. Repeat steps 2 to 4 for iteration 2.
6. Write the final clusters clearly in a box.

**Tie rule.** If a point is at the same distance from both centroids, **say what you do**. The lecture puts a tie in the first cluster (C1). Write: "Tie: assigned to C1 (lecture rule)." Examiners give marks for noticing it.

#### Worked answer: EVEN (Manhattan)

*Iteration 1:* C1 = A(1, 1), C2 = C(0, 2). d = |Δx| + |Δy|.

| Point | d to C1 (1, 1) | d to C2 (0, 2) | Cluster |
|---|---|---|---|
| A (1, 1) | 0 + 0 = 0 | 1 + 1 = 2 | C1 |
| B (1, 0) | 0 + 1 = 1 | 1 + 2 = 3 | C1 |
| C (0, 2) | 1 + 1 = 2 | 0 + 0 = 0 | C2 |
| D (2, 4) | 1 + 3 = 4 | 2 + 2 = 4 | tie → C1 |
| E (3, 5) | 2 + 4 = 6 | 3 + 3 = 6 | tie → C1 |

Clusters: C1 = {A, B, D, E}, C2 = {C}.

New centroids:
- C1 = ((1 + 1 + 2 + 3)/4, (1 + 0 + 4 + 5)/4) = (7/4, 10/4) = **(1.75, 2.5)**
- C2 = **(0, 2)** (only C)

*Iteration 2:* C1 = (1.75, 2.5), C2 = (0, 2).

| Point | d to C1 (1.75, 2.5) | d to C2 (0, 2) | Cluster |
|---|---|---|---|
| A (1, 1) | 0.75 + 1.5 = 2.25 | 1 + 1 = 2 | C2 |
| B (1, 0) | 0.75 + 2.5 = 3.25 | 1 + 2 = 3 | C2 |
| C (0, 2) | 1.75 + 0.5 = 2.25 | 0 | C2 |
| D (2, 4) | 0.25 + 1.5 = 1.75 | 2 + 2 = 4 | C1 |
| E (3, 5) | 1.25 + 2.5 = 3.75 | 3 + 3 = 6 | C1 |

Clusters: C1 = {D, E}, C2 = {A, B, C}.
New centroids: C1 = ((2 + 3)/2, (4 + 5)/2) = (2.5, 4.5); C2 = ((1 + 1 + 0)/3, (1 + 0 + 2)/3) = (0.67, 1).

> **Final answer after 2 iterations: {A, B, C} and {D, E}.**

(If you put the tied points in C2 instead, iteration 1 gives {A, B} and {C, D, E}, and iteration 2 still ends with {A, B, C} and {D, E}. Mention this in one line if you have time.)

#### Worked answer: ODD (Euclidean)

*Iteration 1:* C1 = (1, 1), C2 = (0, 2).

| Point | d to C1 | d to C2 | Cluster |
|---|---|---|---|
| A (1, 1) | 0 | √(1 + 1) = 1.41 | C1 |
| B (1, 0) | √(0 + 1) = 1.00 | √(1 + 4) = 2.24 | C1 |
| C (0, 2) | √(1 + 1) = 1.41 | 0 | C2 |
| D (2, 4) | √(1 + 9) = 3.16 | √(4 + 4) = 2.83 | C2 |
| E (3, 5) | √(4 + 16) = 4.47 | √(9 + 9) = 4.24 | C2 |

Clusters {A, B}, {C, D, E}. New C1 = (1, 0.5). New C2 = ((0 + 2 + 3)/3, (2 + 4 + 5)/3) = (1.67, 3.67).

*Iteration 2:*

| Point | d to C1 (1, 0.5) | d to C2 (1.67, 3.67) | Cluster |
|---|---|---|---|
| A | 0.50 | 2.75 | C1 |
| B | 0.50 | 3.73 | C1 |
| C | 1.80 | 2.36 | C1 |
| D | 3.64 | 0.47 | C2 |
| E | 4.92 | 1.89 | C2 |

> **Final answer: {A, B, C} and {D, E}**, centroids (0.67, 1) and (2.5, 4.5).

**Mistakes that lose marks:**
- Using the wrong distance for your registration number.
- Forgetting that the new centroid is the **mean**, even when you use Manhattan distance.
- Not mentioning a tie.
- Doing only one iteration, or doing three when the question says "stop after the 2nd".
- Not writing the final clusters at the end.

---

### 1B. Hierarchical clustering and the dendrogram (15 marks)

**In plain words.** "Bottom-up" (agglomerative) means: start with every point as its own group. Join the two closest groups. Repeat until everything is one group. A **dendrogram** is the tree drawing of these joins; the height of each join is the distance at which it happened.

**Analogy.** A family tree drawn upside down: siblings join first, then cousins, then the whole family.

**Linkage** decides the distance between two groups (each group has several points):

- **Single linkage:** the distance between the **closest** pair (minimum).
- **Complete linkage:** the distance between the **farthest** pair (maximum).
- (Average linkage: the average of all pairs.)

**How it is asked (Terminal F24 Q3b, 15 marks):**
> "Apply bottom-up approach of hierarchical clustering on the following data." A(1, 1), B(1.5, 1.5), C(5, 5), D(3, 4), E(4, 4), F(3, 3.5). "Even registration # will compute and draw dendrogram using complete linkage. Odd registration # will … use single linkage."

**Method:**

1. Compute the distance between every pair. Put them in a triangle-shaped matrix. The note at the top of Q3 says "Even registration # will use Manhattan distance where needed, odd will use Euclidean", so follow it here too and **write which distance you used**. Below: Euclidean first (odd), then the Manhattan version (even).
2. Find the smallest number in the matrix. Merge those two.
3. Write the new row for the merged group using the linkage rule (min or max of the old distances).
4. Repeat until one group is left. Keep a list: "step, merged, distance".
5. Draw the dendrogram with the heights.

#### Worked answer: distance matrix (Euclidean)

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| A | 0 | | | | | |
| B | 0.71 | 0 | | | | |
| C | 5.66 | 4.95 | 0 | | | |
| D | 3.61 | 2.92 | 2.24 | 0 | | |
| E | 4.24 | 3.54 | 1.41 | 1.00 | 0 | |
| F | 3.20 | 2.50 | 2.50 | **0.50** | 1.12 | 0 |

(Example: d(A, B) = √(0.5² + 0.5²) = √0.5 = 0.71. d(D, F) = √(0² + 0.5²) = 0.50.)

#### EVEN: complete linkage (use the maximum)

| Step | Smallest distance | Merge | New distances of the merged group |
|---|---|---|---|
| 1 | 0.50 | D + F | (DF)–A = max(3.61, 3.20) = 3.61; –B = max(2.92, 2.50) = 2.92; –C = max(2.24, 2.50) = 2.50; –E = max(1.00, 1.12) = 1.12 |
| 2 | 0.71 | A + B | (AB)–C = max(5.66, 4.95) = 5.66; –(DF) = max(3.61, 2.92) = 3.61; –E = max(4.24, 3.54) = 4.24 |
| 3 | 1.12 | (DF) + E | (DEF)–C = max(2.50, 1.41) = 2.50; –(AB) = max(3.61, 4.24) = 4.24 |
| 4 | 2.50 | C + (DEF) | (CDEF)–(AB) = max(5.66, 4.24) = 5.66 |
| 5 | 5.66 | (AB) + (CDEF) | one cluster |

Dendrogram (heights on the left):

```
5.66 |   +-------------+-----------+
     |   |                         |
2.50 |   |              +----------+----------+
     |   |              |                     |
1.12 |   |              |             +-------+------+
0.71 | +-+-+            |             |              |
0.50 | |   |            |             |          +---+---+
     | A   B            C             E          D       F
```

**EVEN with Manhattan distances** (the safest reading of the Q3 note for even numbers). Manhattan matrix: A–B 1, A–C 8, A–D 5, A–E 6, A–F 4.5, B–C 7, B–D 4, B–E 5, B–F 3.5, C–D 3, C–E 2, C–F 3.5, D–E 1, D–F 0.5, E–F 1.5. Complete linkage:

| Step | Merge | At | New distances of the merged group |
|---|---|---|---|
| 1 | D + F | 0.5 | (DF)–A = 5, –B = 4, –C = 3.5, –E = 1.5 |
| 2 | A + B | 1.0 | (AB)–C = 8, –(DF) = 5, –E = 6 |
| 3 | (DF) + E | 1.5 | (DEF)–C = 3.5, –(AB) = 6 |
| 4 | C + (DEF) | 3.5 | (CDEF)–(AB) = 8 |
| 5 | (AB) + (CDEF) | 8.0 | one cluster |

Same tree shape; dendrogram heights 0.5, 1.0, 1.5, 3.5, 8.0. Writing one line such as "Distance: Manhattan, as the note says for even registration numbers" protects your marks whichever version the checker expects.

#### ODD: single linkage (use the minimum)

| Step | Merge | At distance | Why |
|---|---|---|---|
| 1 | D + F | 0.50 | smallest in the matrix |
| 2 | A + B | 0.71 | |
| 3 | (DF) + E | 1.00 | min(D–E 1.00, F–E 1.12) |
| 4 | C + (DEF) | 1.41 | min(C–D 2.24, C–E 1.41, C–F 2.50) |
| 5 | (AB) + (CDEF) | 2.50 | min over all pairs = B–F 2.50 |

The dendrogram has the same shape, with heights 0.50, 0.71, 1.00, 1.41, 2.50.

**Cutting the dendrogram.** A horizontal line at height 2 (complete linkage) cuts 3 branches: {A, B}, {C}, {D, E, F}.

**Mistakes that lose marks:**
- Mixing up single (min) and complete (max).
- Not showing the updated distances after each merge (this is where most marks are).
- Drawing a dendrogram with no heights.
- Calculation slips in the matrix: compute each distance once, carefully, and reuse it.

---

### 1C. DBSCAN (5 marks)

**In plain words.** DBSCAN finds groups by **crowds**. Two settings:
- **ε (epsilon, Eps):** the radius, "how close counts as a neighbour".
- **MinPts:** how many points (counting itself) must be inside that radius to be a crowd.

Every point gets one of three labels:
- **Core point:** has at least MinPts points within ε (including itself).
- **Border point:** not core, but within ε of a core point.
- **Noise (outlier):** neither.

**Analogy.** At a wedding, a person with at least 3 people within arm's length is in the "middle of a crowd" (core). Someone standing next to such a person is on the edge (border). Someone alone by the wall is an outlier.

**How it is asked (Terminal F24 Q3c, 5 marks):**
> "Use the following proximity matrix to identify core points and outliers if any. Given Eps = 2.5 and MinPts = 3."

**Method:**

1. For each point, read its row and column. List every point with distance ≤ ε (include the point itself).
2. Count. Count ≥ MinPts → core.
3. For each non-core point: is one of its neighbours a core point? Yes → border. No → outlier.
4. Answer in a table, then one line: "Core: …; Outliers: …".

#### Worked answer (the matrix printed in the paper)

The scan shows three points: A–B = 2.82, A–C = 3.12, B–C = 1.5 (the diagonal is printed as 1; read it as "the point itself").

| Point | Points within 2.5 (incl. itself) | Count | ≥ 3? | Type |
|---|---|---|---|---|
| A | A | 1 | No | Outlier |
| B | B, C (1.5) | 2 | No | Outlier |
| C | C, B (1.5) | 2 | No | Outlier |

> **No core points. With no core point there can be no border points, so A, B and C are all outliers (noise).**

A bigger example with all three types is [practice 6.3](#63-dbscan) (Medium and Hard).

**Mistakes that lose marks:**
- Forgetting to count the point itself. (If the question says "excluding itself", follow the question and say so.)
- Using < ε instead of ≤ ε. Points exactly at ε count as neighbours.
- Calling a point "border" when it is only near another border point. It must be near a **core** point.

---

## Topic 2: Association rules (23 marks across both papers)

**In plain words.** Association rules find things that are **bought together**. A rule "X → Y" means "people who buy X often also buy Y".

**Analogy.** A shop notices that people who buy bread usually buy butter, so it puts them on the same shelf.

Three numbers you must know (N = number of transactions):

- **Support(X → Y)** = (transactions containing X and Y together) / N. *How common is the pair?*
- **Confidence(X → Y)** = (transactions containing X and Y) / (transactions containing X). *When X is bought, how often is Y bought too?*
- **Lift** = confidence / support(Y). Above 1 means a real link.

**The "over 75%" trap.** "Over 75%" means **more than** 0.75. A confidence of exactly 0.75 **fails**. "At least 75%" would include 0.75. Write one line saying which reading you used. This single line is worth marks in both past papers.

---

### 2A. Fill a support and confidence table (Mid S24 Q1a, 3 marks)

> Transactions: 1 {Banana, Mango}, 2 {Banana, Dates, Plum, Apricot}, 3 {Mango, Dates, Plum, Pear}, 4 {Banana, Mango, Dates, Plum}, 5 {Banana, Mango, Dates, Pear}. Fill confidence and support for three rules.

**Method:** for each rule, count transactions with **all** items of the rule (top of the fraction), and transactions with the **left side** (bottom of the confidence).

| Rule | Count of all items | Count of left side | Support | Confidence |
|---|---|---|---|---|
| {Mango, Plum} → Dates | {M, P, D} in T3, T4 = 2 | {M, P} in T3, T4 = 2 | 2/5 = **0.4** | 2/2 = **1.0** |
| Plum → {Mango, Dates} | 2 (T3, T4) | Plum in T2, T3, T4 = 3 | 2/5 = **0.4** | 2/3 = **0.67** |
| Apricot → {Pear, Plum} | 0 | Apricot in T2 = 1 | 0/5 = **0** | 0/1 = **0** |

---

### 2B. Rules from an FP-growth tree (5 marks final, 4 marks mid)

**In plain words.** An FP-growth tree is a compact drawing of all transactions. Each node is "item : count". Paths from the top (NULL) are transactions that share a beginning. You do **not** need to build the tree here; it is given. You need item counts and pair counts, then confidence.

**How it is asked (both papers):**
> "The FP-Growth tree for a dataset has been computed and depicted below, along with the frequent item set table. Determine the association rules between frequent items using confidence, considering a threshold of over 75%."
> Frequent pairs: BE 3, JC 3, BJ 3. Tree: NULL → B:4 → J:3 → C:2 → E:1; J:3 → E:1 → M:1; B:4 → E:1 → M:1; NULL → J:1 → C:1 → M:1.

**Method:**

1. Count each single item by **adding all its nodes** in the tree.
2. Each pair gives two rules (X → Y and Y → X).
3. Confidence(X → Y) = count(pair) / count(X).
4. Compare with the threshold. List the rules that pass.

#### Worked answer

Item counts from the tree:
- B = 4 (one B node)
- J = 3 (under B) + 1 (from NULL) = 4
- C = 2 + 1 = 3
- E = 1 + 1 + 1 = 3

| Rule | Confidence | Over 75%? |
|---|---|---|
| B → E | 3/4 = 0.75 | No (exactly 75%) |
| E → B | 3/3 = 1.00 | **Yes** |
| J → C | 3/4 = 0.75 | No |
| C → J | 3/3 = 1.00 | **Yes** |
| B → J | 3/4 = 0.75 | No |
| J → B | 3/4 = 0.75 | No |

> **Strong rules: E → B and C → J.** (If the threshold were "at least 75%", all six rules would pass.)

Note: the mid paper's tree prints "B:3" and "J:0" at the top, which looks like a printing slip (the B node must be at least 4 because J:3 and E:1 hang under it). If you meet that tree, use the frequent-pair table, write the item counts you used, and solve as above.

---

### 2C. ECLAT (5 marks final, 6 marks mid)

**In plain words.** ECLAT stores, for each item, the list of transaction numbers (TIDs) where it appears. The support of a group of items = how many TIDs they **share** (the intersection). Keep groups with support ≥ minimum support; build bigger groups only from kept ones.

**Analogy.** Each item has an attendance register. Two items "attended together" on the days that appear in both registers.

**How it is asked (both papers):**
> "Apply the E-Clat algorithm to the following dataset with a minimum support = 02."
> Bread {1, 4, 5, 7, 8, 9}, Butter {1, 2, 3, 4, 6, 8, 9}, Milk {3, 5, 6, 7, 8, 9}, Coke {2, 4}, Jam {1, 8}.

**Method:**
1. Level 1: write each item's TID set and support. Keep those with support ≥ 2.
2. Level 2: intersect every pair of kept items. Keep support ≥ 2, cross out the rest.
3. Level 3: join pairs that share the first item; intersect. Keep ≥ 2.
4. Continue until nothing is left. List all frequent itemsets at the end.

#### Worked answer

Level 1: Bread 6, Butter 7, Milk 6, Coke 2, Jam 2. All kept (≥ 2).

Level 2:

| Itemset | Shared TIDs | Support | Keep? |
|---|---|---|---|
| Bread, Butter | 1, 4, 8, 9 | 4 | ✓ |
| Bread, Milk | 5, 7, 8, 9 | 4 | ✓ |
| Bread, Coke | 4 | 1 | ✗ |
| Bread, Jam | 1, 8 | 2 | ✓ |
| Butter, Milk | 3, 6, 8, 9 | 4 | ✓ |
| Butter, Coke | 2, 4 | 2 | ✓ |
| Butter, Jam | 1, 8 | 2 | ✓ |
| Milk, Coke | none | 0 | ✗ |
| Milk, Jam | 8 | 1 | ✗ |
| Coke, Jam | none | 0 | ✗ |

Level 3 (only from kept pairs):

| Itemset | Shared TIDs | Support | Keep? |
|---|---|---|---|
| Bread, Butter, Milk | 8, 9 | 2 | ✓ |
| Bread, Butter, Jam | 1, 8 | 2 | ✓ |
| Bread, Milk, Jam | 8 | 1 | ✗ |
| Butter, Milk, Coke | none | 0 | ✗ |
| Butter, Milk, Jam | 8 | 1 | ✗ |
| Butter, Coke, Jam | none | 0 | ✗ |

Level 4: Bread, Butter, Milk, Jam → TID 8 → support 1 ✗. Stop.

> **Frequent itemsets:** {Bread}, {Butter}, {Milk}, {Coke}, {Jam}; {Bread, Butter}, {Bread, Milk}, {Bread, Jam}, {Butter, Milk}, {Butter, Coke}, {Butter, Jam}; {Bread, Butter, Milk}, {Bread, Butter, Jam}.

**Mistakes that lose marks (association rules):**
- Dividing by N for confidence. Confidence divides by the count of the **left side**.
- Treating 0.75 as "over 75%".
- In ECLAT, building a 3-itemset from a pair you already crossed out.
- Not listing the final frequent itemsets.

---

## Topic 3: Decision trees (15 marks)

**In plain words.** A decision tree asks one question at a time ("Is the platform Twitter?") and follows the answer down a branch until it reaches a decision (a **leaf**). The first question is the **root**. ID3 chooses each question by **information gain**: the question that makes the groups the most "pure" (all Yes or all No).

**Analogy.** The game "20 questions". A good first question ("Is it an animal?") splits the possibilities well. A bad one ("Is it a blue giraffe?") tells you almost nothing.

**Entropy** measures how mixed a group is.
- All one class → entropy 0 (pure).
- Half and half (two classes) → entropy 1 (most mixed).
- Formula: Entropy = −Σ p·log₂(p), where p is the fraction of each class.

**Information gain** of an attribute = entropy before the split − weighted average entropy after the split. The attribute with the **largest gain** is the root.

**Gini index** is another impurity measure: Gini = 1 − Σ p². Also 0 when pure.

**Calculator tip.** log₂(x) = log(x) / log(2) = log(x) / 0.3010.

Entropy values to memorise (two classes):

| Split | Entropy | | Split | Entropy |
|---|---|---|---|---|
| all one class | 0 | | 2 and 3 | 0.971 |
| 1 and 1 | 1.000 | | 3 and 4 | 0.985 |
| 1 and 2 | 0.918 | | 1 and 6 | 0.592 |
| 1 and 3 | 0.811 | | 9 and 5 | 0.940 |
| 1 and 4 | 0.722 | | 3 and 5 | 0.954 |

---

### 3A. ID3 root node (10 marks)

**How it is asked (Terminal F24 Q2a):**
> "Your dataset has 14 records with attributes related to platform, activity level, content engagement, and network strength, as well as a final decision on whether the user spent more than 2 hours ('Yes' or 'No'). Using the ID3 algorithm with Entropy and Information Gain, you need to identify the attribute that best fits as the root node of your decision tree."

The data (the paper's table):

| Day | Platform | Activity | Engagement | Strength | > 2 hrs? |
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

**Method:**
1. Count Yes and No in the whole table. Compute E(S).
2. For **each** attribute, make a small table: each value, how many rows, how many Yes/No, its entropy.
3. Weighted entropy = Σ (rows of value / total rows) × entropy of value.
4. Gain = E(S) − weighted entropy.
5. Root = attribute with the largest gain. Draw the first split.

#### Worked answer

**Step 1.** 9 Yes, 5 No.
E(S) = −(9/14)·log₂(9/14) − (5/14)·log₂(5/14) = 0.410 + 0.531 = **0.940**

**Step 2. Platform**

| Value | Rows | Yes / No | Entropy |
|---|---|---|---|
| Instagram | 5 | 2 / 3 | 0.971 |
| Twitter | 4 | 4 / 0 | 0 |
| Facebook | 5 | 3 / 2 | 0.971 |

Weighted = (5/14)(0.971) + (4/14)(0) + (5/14)(0.971) = 0.347 + 0 + 0.347 = 0.694
**Gain(Platform) = 0.940 − 0.694 = 0.246**

**Activity**

| Value | Rows | Yes / No | Entropy |
|---|---|---|---|
| High | 4 | 2 / 2 | 1.000 |
| Moderate | 6 | 4 / 2 | 0.918 |
| Low | 4 | 3 / 1 | 0.811 |

Weighted = (4/14)(1) + (6/14)(0.918) + (4/14)(0.811) = 0.286 + 0.393 + 0.232 = 0.911
**Gain(Activity) = 0.029**

**Engagement**

| Value | Rows | Yes / No | Entropy |
|---|---|---|---|
| Low | 7 | 3 / 4 | 0.985 |
| Moderate | 7 | 6 / 1 | 0.592 |

Weighted = (7/14)(0.985) + (7/14)(0.592) = 0.788
**Gain(Engagement) = 0.152**

**Strength**

| Value | Rows | Yes / No | Entropy |
|---|---|---|---|
| Weak | 8 | 6 / 2 | 0.811 |
| Strong | 6 | 3 / 3 | 1.000 |

Weighted = (8/14)(0.811) + (6/14)(1) = 0.463 + 0.429 = 0.892
**Gain(Strength) = 0.048**

**Step 3. Compare:** Platform 0.246 > Engagement 0.152 > Strength 0.048 > Activity 0.029.

> **Root node = Platform** (highest information gain, 0.246). Without rounding it is 0.247; both are fine.

First split:

```
              Platform
        /        |         \
  Instagram   Twitter    Facebook
  (2Y, 3N)    (4Y, 0N)   (3Y, 2N)
     ?          YES          ?
```

Twitter is pure, so it is a leaf "Yes". If asked for the full tree: under Instagram split on Engagement (Low → No, Moderate → Yes); under Facebook split on Strength (Weak → Yes, Strong → No). Details in [03-decision-trees](03-decision-trees.md).

---

### 3B. Gini and entropy for class counts (Mid S24 Q2a, 5 marks)

**How it is asked:**
> "You've recorded 12 dogs, 18 cats, zero monkeys, and 5 sparrows. Suppose you are constructing a Decision Tree using the ID3 algorithm … Compute both the Gini index and entropy for each class label."

**Method:** total = 35. For each class find p, then the class's entropy term −p·log₂p and its p². Add them up.

#### Worked answer

| Class | Count | p | −p·log₂p | p² |
|---|---|---|---|---|
| Dogs | 12 | 12/35 = 0.343 | 0.529 | 0.1176 |
| Cats | 18 | 18/35 = 0.514 | 0.493 | 0.2645 |
| Monkeys | 0 | 0 | 0 (0·log 0 is taken as 0) | 0 |
| Sparrows | 5 | 5/35 = 0.143 | 0.401 | 0.0204 |
| **Total** | 35 | 1 | **1.424** | 0.4025 |

> **Entropy = 1.424** (adding the rounded terms gives 1.423; both are accepted).
> **Gini = 1 − 0.4025 = 0.598.**

Entropy is above 1 because there are more than two classes (maximum for 4 classes is log₂4 = 2).

**Mistakes that lose marks (trees):**
- Skipping an attribute. The question wants the gain of **every** attribute.
- Forgetting the weights (rows of value / total rows).
- Choosing the root with the **lowest** gain. Choose the **highest**.
- Writing log₁₀ instead of log₂. Divide by log 2.
- Leaving out the "0·log 0 = 0" line for an empty class.

---

## Topic 4: Cross-validation, overfitting, underfitting (12 marks)

These are theory questions with a small example or a diagram. They are quick marks if you learn the answers below.

### 4A. Overfitting, underfitting and the sweet spot

**In plain words.**
- **Underfitting:** the model is too simple. It does badly on training data and on new data. *A student who did not study.*
- **Overfitting:** the model memorises the training data, including noise. Great on training data, bad on new data. *A student who memorised last year's answers word for word and fails when the numbers change.*
- **Good fit:** does well on both.

**Bias** = error from a model that is too simple (wrong assumptions). **Variance** = error from a model that changes a lot when the training data changes (too sensitive).

**Sweet spot:** the model complexity where test (validation) error is lowest. Bias and variance are balanced there. Simpler than that → underfit; more complex → overfit.

**How it is asked (Mid S24 Q2c, 5 marks):** "Briefly define 'sweet spot' and complete the following table."

#### Worked answer

| Bias | Variance | Fit type | Example |
|---|---|---|---|
| Low | High | **Overfitting** | A very deep decision tree: 100% training accuracy, 70% test accuracy. Or a degree-9 polynomial through 10 points. |
| Low | Low | **Good fit (sweet spot)** | Training 88%, test 86%. |
| High | Low | **Underfitting** | A straight line fitted to curved data: training 62%, test 60%. |

Sweet spot (2 lines): "The point of model complexity where validation error is lowest; bias and variance are balanced, so the model generalises best to new data."

How to fix (often asked as a follow-up):
- Overfitting: simpler model, more data, regularization, pruning a tree, early stopping, cross-validation.
- Underfitting: more complex model, more features, less regularization, train longer.

### 4B. Holdout vs k-fold cross-validation

**In plain words.**
- **Holdout:** split the data once, for example 70% training and 30% testing. Train once, test once.
- **k-fold:** cut the data into k equal parts (folds). Train k times; each time, a different fold is the test part and the other k − 1 folds train. Average the k scores.

**Analogy.** Holdout is judging a cricketer on one match. K-fold is judging them on the average of five matches: one lucky or unlucky day matters less.

**How it is asked:**
> Final F24 Q2c (5): "Briefly explain how K-fold cross validation improves the holdout method? Illustrate with the pictorial representation."
> Mid S24 Q2d (2): "Mention any two differences between Hold-out method and K-fold method along with an example."

#### Worked answer (5 marks)

**Holdout** trains once on (say) 70% and tests on the other 30%. The score depends on that one random split: a lucky split looks too good, an unlucky one too bad. And 30% of the data is never used for training.

**k-fold** improves this in four ways:
1. **Every record is used** for both training and testing (each record is tested exactly once).
2. The final score is the **average of k scores**, so it does not depend on one lucky or unlucky split (less variance).
3. The spread of the k scores shows **how reliable** the model is.
4. Better for **small datasets** and for choosing settings (hyperparameters) fairly.

Diagram (k = 5; draw boxes):

```
Fold:     1      2      3      4      5
Round 1: [TEST] [train][train][train][train]  -> score E1
Round 2: [train][TEST] [train][train][train]  -> score E2
Round 3: [train][train][TEST] [train][train]  -> score E3
Round 4: [train][train][train][TEST] [train]  -> score E4
Round 5: [train][train][train][train][TEST]   -> score E5

Final score = (E1 + E2 + E3 + E4 + E5) / 5
```

Example: 5 folds score 82%, 85%, 80%, 84%, 89% → average **84%**.

**Two differences (2-mark version):**

| | Holdout | k-fold |
|---|---|---|
| How many times trained | once | k times |
| Data used for testing | one fixed part (e.g. 30%) | every record, once |
| Example | 1,000 rows: train 700, test 300 | 1,000 rows, k = 10: ten rounds of train 900, test 100 |

**Mistakes that lose marks:** no diagram when it asks for one; saying k-fold "uses more data for testing" without saying every record is tested once; not mentioning the averaging.

---

## Topic 5: Confusion matrix and metrics (10 marks)

**In plain words.** After a model predicts, compare each prediction with the truth. Pick one class as "positive" (the thing you are looking for). Then each case is one of four types:

| | Predicted positive | Predicted negative |
|---|---|---|
| **Actually positive** | TP (true positive): found it | FN (false negative): missed it |
| **Actually negative** | FP (false positive): false alarm | TN (true negative): correctly ignored |

**Analogy.** A metal detector at an airport. TP: beeps at a knife. FN: misses a knife (dangerous). FP: beeps at a belt buckle (annoying). TN: quiet for a clean bag.

**Formulas:**
- Accuracy = (TP + TN) / total. *How many were right overall?*
- Precision = TP / (TP + FP). *When it said "positive", how often was it right?*
- Recall = TP / (TP + FN). *Of the real positives, how many did it find?*
- F1 = 2 × Precision × Recall / (Precision + Recall). *One number that balances both.*
- Specificity = TN / (TN + FP).

**How it is asked:**
> Final F24 Q2b (5): Birds are Sparrow or Not-Sparrow; a 10-row table of actual and predicted labels. "Odd registration # will compute the Accuracy and Recall. Even registration # will compute the F1-Score."
> Mid S24 Q2b (5): "The model has been tested on 200 patient cases. Out of 50 patients who had the disease, the model correctly identified 40 of them as positive. Out of the 150 patients who did not have the disease, the model correctly identified 120 of them as negative. Construct the Confusion Matrix … and calculate Accuracy and F1-Score."

**Method:**
1. Say which class is positive.
2. Label every row TP, FP, FN or TN (or read the numbers from the story).
3. Draw the 2 × 2 matrix.
4. Write each formula, then substitute, then the answer to 3 decimals.

#### Worked answer 1 (Final F24, positive = Sparrow)

Owl, Panda and Rabbit are all "Not-Sparrow".

| TID | Actual | Predicted | Type |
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

| | Pred. Sparrow | Pred. Not-Sparrow |
|---|---|---|
| Actual Sparrow | TP = 4 | FN = 2 |
| Actual Not-Sparrow | FP = 3 | TN = 1 |

- **Odd:** Accuracy = (4 + 1)/10 = **0.50**. Recall = 4/(4 + 2) = **0.667**.
- **Even:** Precision = 4/(4 + 3) = 0.571. Recall = 0.667. F1 = 2(0.571)(0.667)/(0.571 + 0.667) = **0.615**.

#### Worked answer 2 (Mid S24, positive = has the disease)

From the story: TP = 40, FN = 50 − 40 = 10, TN = 120, FP = 150 − 120 = 30.

| | Pred. disease | Pred. healthy |
|---|---|---|
| Actual disease (50) | TP = 40 | FN = 10 |
| Actual healthy (150) | FP = 30 | TN = 120 |

- Accuracy = (40 + 120)/200 = **0.80**
- Precision = 40/(40 + 30) = 0.571
- Recall = 40/50 = 0.80
- F1 = 2(0.571)(0.80)/(0.571 + 0.80) = **0.667**

**Mistakes that lose marks:**
- Swapping FP and FN. FN = **missed** positives (actual positive, predicted negative).
- Treating Owl, Panda, Rabbit as separate classes. They are all "Not-Sparrow".
- Writing only the answer. Write the formula, the numbers, then the answer.
- In a story question, not drawing the matrix (it asks you to "construct" it).

---

## Topic 6: Linear regression (10 marks, same question twice)

**In plain words.** Linear regression draws the best straight line through data so you can predict a number. The line is **y = b + w·x**: b is the starting value (intercept), w is how much y grows for each 1 step of x (slope).

**Analogy.** A taxi fare: fixed starting fee (b) plus a price per kilometre (w).

**How it is asked (Final F24 Q2d and Mid S24 Q3a, 5 marks each, identical):**
> "Emma recently bought a new car and decided to track the gallons of gas she used on five of her business trips. … Calculate the consumed gallons using the equation y = −2125 + 1.08x for 2005, 2006, 2007, 2009, and 2013."

**Method:** put each x in the equation. Show each line.

#### Worked answer

| Year (x) | y = −2125 + 1.08x | Gallons |
|---|---|---|
| 2005 | −2125 + 1.08 × 2005 = −2125 + 2165.40 | **40.40** |
| 2006 | −2125 + 2166.48 | **41.48** |
| 2007 | −2125 + 2167.56 | **42.56** |
| 2009 | −2125 + 2169.72 | **44.72** |
| 2013 | −2125 + 2174.04 | **49.04** |

Add one line: "Each extra year adds 1.08 gallons (the slope)."

**If they ask you to fit the line yourself** (possible this term):
w = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)², then b = ȳ − w·x̄. Worked in [practice 6.8](#68-linear-regression) (Medium).

**Mistakes that lose marks:** calculator slips with big numbers (1.08 × 2005 = 2165.4, not 2165.04); forgetting the minus sign on −2125; giving no units.

---

## Topic 7: Naive Bayes (10 marks)

**In plain words.** Naive Bayes picks the class that is most likely given the facts. For each class it multiplies:
**P(class) × P(fact 1 | class) × P(fact 2 | class) × …**
and chooses the class with the bigger result. "Naive" because it assumes the facts do not affect each other.

**Analogy.** A doctor guessing flu vs cold: how common each illness is, times how often each symptom appears with that illness.

"P(fact | class)" just means: **among the rows of that class, what fraction has that fact?**

**How it is asked (Mid S24 Q3b, 10 marks):**
> "Consider the following dataset and predict whether a person named AMISH can buy a computer or not. AMISH (X) = (age > 40, income = medium, student = no, credit_rating = fair)."

The table (14 rows, from the paper):

| # | Age | Income | Student | Credit | Buys |
|---|---|---|---|---|---|
| 1 | ≤30 | High | No | Fair | No |
| 2 | ≤30 | High | No | Excellent | No |
| 3 | 31–40 | High | No | Fair | Yes |
| 4 | >40 | Medium | No | Fair | Yes |
| 5 | >40 | Low | Yes | Fair | Yes |
| 6 | >40 | Low | Yes | Excellent | No |
| 7 | 31–40 | Low | Yes | Excellent | Yes |
| 8 | ≤30 | Medium | No | Fair | No |
| 9 | ≤30 | Low | Yes | Fair | Yes |
| 10 | >40 | Medium | Yes | Fair | Yes |
| 11 | ≤30 | Medium | Yes | Excellent | Yes |
| 12 | 31–40 | Medium | Yes | Excellent | Yes |
| 13 | 31–40 | High | Yes | Fair | Yes |
| 14 | >40 | Medium | No | Excellent | No |

**Method:**
1. Prior: P(Yes) = Yes rows / 14, P(No) = No rows / 14.
2. For each fact in X, count it inside the Yes rows and inside the No rows.
3. Multiply for each class.
4. The bigger product wins. (Optional: divide each by their sum to get percentages.)

#### Worked answer

**Step 1.** Yes = 9, No = 5. P(Yes) = 9/14 = 0.643, P(No) = 5/14 = 0.357.

**Step 2.**

| Fact | Count in Yes rows | P(fact | Yes) | Count in No rows | P(fact | No) |
|---|---|---|---|---|
| age > 40 | 3 (rows 4, 5, 10) | 3/9 | 2 (rows 6, 14) | 2/5 |
| income = medium | 4 (rows 4, 10, 11, 12) | 4/9 | 2 (rows 8, 14) | 2/5 |
| student = no | 2 (rows 3, 4) | 2/9 | 4 (rows 1, 2, 8, 14) | 4/5 |
| credit = fair | 6 (rows 3, 4, 5, 9, 10, 13) | 6/9 | 2 (rows 1, 8) | 2/5 |

**Step 3.**
- P(X | Yes)·P(Yes) = (9/14)(3/9)(4/9)(2/9)(6/9) = **0.0141**
- P(X | No)·P(No) = (5/14)(2/5)(2/5)(4/5)(2/5) = **0.0183**

**Step 4.** 0.0183 > 0.0141.

> **Prediction: Amish will NOT buy a computer** (No: 0.0183/(0.0183 + 0.0141) = 56%; Yes: 44%).

Note: the well-known textbook version of this table has row 12 as "student = no"; this paper prints "yes". Always use the table in **your** paper.

**Zero problem (Laplace smoothing).** If a fact never appears in a class, its fraction is 0 and the whole product becomes 0. Fix: add 1 to every count and add the number of possible values to the bottom: (count + 1)/(class rows + number of values).

**Mistakes that lose marks:** dividing by 14 instead of by the class count; forgetting the prior P(class); miscounting rows (tick rows on the question paper as you count).

---

## Topic 8: Ensembles (5 marks)

**In plain words.** An ensemble asks several models and combines their answers. A group of models usually makes fewer mistakes than one.

**Analogy.** Asking three doctors instead of one.

- **Max voting** (for classification, where the answer is a label): each model votes a class; the most common class wins.
- **Averaging** (for regression, where the answer is a number, or for probabilities): take the mean of the models' outputs.
- **Weighted averaging:** better models get bigger weights.

**How it is asked (Final F24 Q2e):** "What is the difference between Max Voting and Averaging technique? Justify your answer with the help of an example."

#### Worked answer

| | Max voting | Averaging |
|---|---|---|
| Used for | classification (labels) | regression (numbers) or probabilities |
| Combines by | the most common label (mode) | the mean |
| Example | 3 models say Spam, Not-spam, Spam → **Spam** | 3 models predict house price 3.2, 3.8, 3.5 million → (3.2 + 3.8 + 3.5)/3 = **3.5 million** |

Extra line for full marks: "Weighted averaging gives better models more say: 0.5(3.2) + 0.3(3.8) + 0.2(3.5) = 3.44. Averaging probabilities is called soft voting: 0.7, 0.4, 0.6 → 0.567 → positive."

Other ensemble words (short questions): **bagging** = same model trained on random samples in parallel, then vote/average (reduces variance; random forest is bagging of trees). **Boosting** = models trained one after another, each fixing the last one's mistakes (reduces bias). **Stacking** = a final model learns how to combine the others.

---

## Topics 9 to 14: taught this term (should know)

These did not appear on the pages we have, but they were taught this term and the missing 25 marks of the last final probably came from here. Learn the method and one example each.

### Topic 9: K-nearest neighbours (KNN)

**In plain words.** To classify a new point, find the **k closest** known points and take a majority vote of their labels.

**Analogy.** You move to a new street and want to know if it is a "cricket street". You ask your 3 nearest neighbours.

**Method:** distance from the new point to every point → sort → take the k smallest → vote.

**Worked answer.** Points: A-class (1, 2), (2, 3), (3, 1); B-class (5, 5), (6, 4), (7, 7). New point (4, 4). Euclidean.

| Point | Class | Distance to (4, 4) | Rank |
|---|---|---|---|
| (5, 5) | B | √(1 + 1) = 1.41 | 1 |
| (6, 4) | B | √(4 + 0) = 2.00 | 2 |
| (2, 3) | A | √(4 + 1) = 2.24 | 3 |
| (3, 1) | A | √(1 + 9) = 3.16 | 4 |
| (1, 2) | A | √(9 + 4) = 3.61 | 5 |
| (7, 7) | B | √(9 + 9) = 4.24 | 6 |

- k = 1 → B. k = 3 → B, B, A → **B**. k = 5 → B, B, A, A, A → **A**.
- Lesson: the answer can change with k. Use an odd k for two classes to avoid ties.

Short facts: KNN is "lazy" (no training, all work at prediction time); **scale features first** (a big-range feature like salary would dominate distance); small k overfits, large k underfits. More in [02-knn](02-knn.md).

### Topic 10: Reinforcement learning and Q-learning

**In plain words.** An **agent** learns by trial and error. It is in a **state**, takes an **action**, gets a **reward**, and moves to a new state. It learns which actions bring the most reward over time.

**Analogy.** Training a dog with treats: good action → treat (positive reward), bad action → no treat.

Words: agent, environment, state (s), action (a), reward (r), policy (the rule for choosing actions), discount γ (how much future rewards matter, 0 to 1), learning rate α.

**Q-learning update (learn this formula):**
**Q(s, a) ← Q(s, a) + α [ r + γ · max Q(s′, ·) − Q(s, a) ]**

**Worked answer.** Q(s, a) = 2, reward r = 5, best Q in the next state = 8, α = 0.1, γ = 0.9.
Q = 2 + 0.1 [5 + 0.9 × 8 − 2] = 2 + 0.1 [5 + 7.2 − 2] = 2 + 0.1 × 10.2 = **3.02**

**ε-greedy:** with probability ε pick a random action (explore), otherwise pick the best known action (exploit). With ε = 0.2 and 4 actions, the best action is chosen with probability 0.8 + 0.2/4 = **0.85**.

**Return with discount:** rewards −1, −1, −1, +10 with γ = 0.9 → −1 − 0.9 − 0.81 + 10(0.729) = **4.58**.

More (MDP, Bellman equation, a full Q-table example) in [12-reinforcement-learning](12-reinforcement-learning.md).

### Topic 11: Logistic regression

**In plain words.** Logistic regression predicts a **yes/no probability**. It computes z = b + w·x like linear regression, then squashes z into 0 to 1 with the **sigmoid**: σ(z) = 1/(1 + e^(−z)). If σ ≥ 0.5, predict class 1.

**Worked answer.** z = −4 + 0.8 × hours studied.
- 3 hours: z = −1.6, σ = 1/(1 + e^1.6) = **0.168** → fail.
- 7 hours: z = 1.6, σ = **0.832** → pass.
- Decision boundary: z = 0 → hours = 4/0.8 = **5**.

Linear vs logistic: linear predicts a number (price); logistic predicts a class probability (pass/fail). More in [06-logistic-regression](06-logistic-regression.md).

### Topic 12: Neural networks

**In plain words.** A neuron multiplies each input by a weight, adds them and a bias (z = Σwx + b), then applies an **activation function** (sigmoid, ReLU). A network is layers of neurons. Training (backpropagation) adjusts weights to reduce the error.

**Worked forward pass** (2 inputs, 2 hidden neurons, 1 output, sigmoid everywhere). Input x = (1, 0).
- h1: z = 0.5(1) − 0.4(0) + 0.1 = 0.6 → a1 = σ(0.6) = 0.646
- h2: z = 0.3(1) + 0.8(0) − 0.2 = 0.1 → a2 = σ(0.1) = 0.525
- output: z = 1.0(0.646) − 1.0(0.525) + 0.2 = 0.321 → ŷ = σ(0.321) = **0.579**
- If the true y = 1: loss = −ln(0.579) = 0.546; output error δ = ŷ − y = −0.421.

**Count parameters:** a 4-5-3 network has 4×5 + 5 + 5×3 + 3 = **43** weights and biases.
Perceptron rule: w ← w + η(y − ŷ)x. A single perceptron cannot learn XOR (not linearly separable); a hidden layer can. More in [07-neural-networks](07-neural-networks.md).

### Topic 13: SVM

**In plain words.** A support vector machine draws the line (hyperplane) that separates two classes with the **widest gap** (margin). The points touching the edge of the gap are the **support vectors**.

**Analogy.** Building the widest possible road between two villages.

- Line: w·x + b = 0. Classify a point by the sign of w·x + b.
- Margin width = 2/‖w‖.

**Worked answer.** w = (1, 1), b = −3. Point (3, 2): 3 + 2 − 3 = 2 > 0 → class +1. Point (1, 1): 1 + 1 − 3 = −1 < 0 → class −1. Margin = 2/√2 = **1.414**.
Kernel trick: when data is not separable by a line, map it to a higher dimension (kernels: linear, polynomial, RBF) where it is. C controls the trade-off: large C = few mistakes allowed (narrow margin), small C = wider margin, more mistakes allowed. More in [09-svm](09-svm.md).

### Topic 14: Gradient descent and regularization

**Gradient descent** finds the best w and b by taking small steps downhill on the error: w := w − α·(slope of the error). α is the learning rate: too big jumps around, too small is slow.
One step from w = b = 0, α = 0.01, x = [1, 2, 3], y = [3, 5, 7]: dw = −11.333, db = −5 → w = **0.113**, b = **0.05**.

**Regularization** adds a penalty for big weights to stop overfitting. Ridge (L2) shrinks weights. Lasso (L1) can make some weights exactly 0, which removes useless features. More in [05-linear-regression](05-linear-regression-gd-regularization.md).

---

## Part 3: Definitions and short questions

Write 2 to 3 lines each. Learn the bold words.

1. **Machine learning:** a computer learns patterns from data to make predictions, instead of being given fixed rules.
2. **Supervised vs unsupervised:** supervised learns from labelled data (each row has the answer, e.g. spam/not spam). Unsupervised finds patterns in data without labels (e.g. clustering customers).
3. **Classification vs regression:** classification predicts a category (Yes/No); regression predicts a number (price).
4. **Reinforcement learning:** an agent learns by trial and error from rewards and penalties.
5. **Feature and label:** features are the input columns (age, income); the label is the output we predict (buys computer).
6. **Training, validation and test sets:** training teaches the model; validation tunes settings; test measures final performance once.
7. **Overfitting:** the model memorises training data (high train accuracy, low test accuracy). Fix: simpler model, more data, regularization, pruning.
8. **Underfitting:** the model is too simple (low accuracy on both). Fix: more complex model, more features.
9. **Bias and variance:** bias is error from a too-simple model; variance is error from a model too sensitive to the training data. Good models balance both.
10. **Sweet spot:** the complexity where validation error is lowest; bias and variance are balanced.
11. **Cross-validation:** testing a model on several different splits of the data and averaging the scores.
12. **Entropy:** a measure of impurity (mixing) of a group; 0 when pure, 1 when two classes are 50/50.
13. **Information gain:** the drop in entropy after splitting on an attribute; ID3 splits on the largest gain.
14. **Gini index:** 1 − Σp²; another impurity measure (used by CART).
15. **Pruning:** cutting branches of a decision tree that do not help, to reduce overfitting.
16. **Precision vs recall:** precision = of predicted positives, how many are right; recall = of real positives, how many were found. Use recall when missing a positive is costly (disease).
17. **F1-score:** the harmonic mean of precision and recall; useful when classes are unbalanced.
18. **Why accuracy can mislead:** with 95% negative data, a model that always says "negative" gets 95% accuracy but finds no positives.
19. **Support and confidence:** support = how often items appear together; confidence = how often Y appears when X appears.
20. **Apriori principle:** if an itemset is frequent, all its subsets are frequent; if it is not frequent, none of its supersets are.
21. **FP-growth vs Apriori:** Apriori generates many candidate sets and scans the data many times; FP-growth builds a compact tree in 2 scans and needs no candidates.
22. **ECLAT:** finds frequent itemsets by intersecting TID lists (vertical data format).
23. **Centroid:** the centre (mean point) of a cluster.
24. **K-means limitations:** you must choose k, it is sensitive to the starting centroids and to outliers, and it finds round clusters only.
25. **Elbow method:** plot total within-cluster error against k; choose the k at the bend.
26. **K-medoids:** like K-means, but each centre is a real data point; more robust to outliers.
27. **Dendrogram:** the tree diagram of hierarchical clustering; join heights are join distances; cut it to get clusters.
28. **Single vs complete linkage:** single uses the closest pair of points between clusters; complete uses the farthest pair.
29. **DBSCAN advantages:** finds clusters of any shape, does not need k, and marks outliers.
30. **Core, border, noise:** core has ≥ MinPts points within ε; border is near a core point; noise is neither.
31. **Ensemble learning:** combining several models to get better predictions than any one.
32. **Bagging vs boosting:** bagging trains models in parallel on random samples (reduces variance); boosting trains them one after another, each fixing earlier mistakes (reduces bias).
33. **KNN is lazy:** it does no training; it stores the data and does all the work at prediction time.
34. **Why scale features:** distance-based methods (KNN, K-means) are dominated by features with big ranges.
35. **Naive assumption:** Naive Bayes assumes features are independent of each other given the class.
36. **Laplace smoothing:** add 1 to every count so a missing value does not make the whole probability 0.
37. **Sigmoid:** σ(z) = 1/(1 + e^(−z)); turns any number into a probability between 0 and 1.
38. **Activation function:** adds non-linearity to a neuron (sigmoid, tanh, ReLU) so networks can learn curved patterns.
39. **Backpropagation:** computing how much each weight caused the error, from the output layer back to the input, then updating weights with gradient descent.
40. **Support vectors:** the training points closest to the SVM boundary; they decide where the boundary is.
41. **Kernel trick:** computing similarity as if data were mapped to a higher dimension, without doing the mapping.
42. **Learning rate:** the step size in gradient descent; too large overshoots, too small is slow.
43. **Exploration vs exploitation:** trying new actions to learn vs using the best known action; ε-greedy balances them.
44. **Discount factor γ:** how much the agent values future rewards (0 = only now, near 1 = far future matters).
45. **PCA:** reduces the number of features by keeping the directions with the most variance.

**Mid S24 Q4 (5 marks) asked about your semester project.** Prepare three lines: the project name and its aim; the dataset and where it came from (e.g. Kaggle); the algorithms and tools (e.g. Python, scikit-learn, Decision Tree, KNN).

---

## Part 4: Study plan

### If you only have 2 hours (theory)

Do only these, in this order. Solve on paper, then check against Part 2.

| Time | Do this | Why |
|---|---|---|
| 0:00–0:30 | K-means worked answer (1A) for **your** distance. Then hide it and redo it. | 15 marks, most likely question |
| 0:30–1:00 | Hierarchical clustering (1B) for **your** linkage, with the dendrogram | 15 marks |
| 1:00–1:20 | ID3 root node (3A): the Platform table and the gain formula | 10 marks |
| 1:20–1:35 | Confusion matrix (Topic 5) both worked answers; FP-growth rules (2B) with the "over 75%" trap | 10 marks, fast |
| 1:35–1:45 | Linear regression table (Topic 6) and DBSCAN (1C) | 10 marks, nearly free |
| 1:45–2:00 | Read Part 5 (last-night page) twice | holds it all together |

### If you only have 1 hour before the lab exam

Read [7.2 the template](#72-the-template-memorise-this-order) until you can write it from memory (20 minutes), type tasks A and B once (25 minutes), then read the viva answers 1 to 16 and the checklist (15 minutes).

### Full plan (4 days, about 4 to 5 hours a day)

The date sheet is not out yet. Start this plan 4 days before the ML paper; if you have more days, repeat day 4.

**Day 1: Clustering (35 marks).**
- Read Topic 1. Do 1A, 1B, 1C worked answers without looking.
- Practice 6.1, 6.2, 6.3: Easy, Medium and Hard each.
- Do both versions (Manhattan and Euclidean, single and complete), in case the rule changes.

**Day 2: Trees, association rules, Naive Bayes (48 marks across both papers).**
- Topic 3 (3A, 3B) and practice 6.5.
- Topic 2 (2A, 2B, 2C) and practice 6.4.
- Topic 7 and practice 6.9.

**Day 3: Evaluation and theory (27 marks) plus should-know topics.**
- Topics 4, 5, 6, 8 and practice 6.6, 6.7, 6.8, 6.10.
- Learn Part 3 definitions 1 to 30.
- Topics 9 and 10 (KNN, Q-learning) with practice 6.11 and 6.12.

**Day 4: Exam rehearsal.**
- Morning: sit the Terminal F24 paper (questions in Part 1) under time: 2 hours 15 minutes for the 75 marks we have. Mark yourself with Part 2.
- Afternoon: Topics 11 to 14, practice 6.13, Part 3 definitions 31 to 45, your project lines.
- Evening: Part 7 (lab): run or read tasks A and B, and learn the viva list.
- Night: Part 5 only. Sleep.

---

## Part 5: Last-night revision page

**Paper habits**
- Attempt all questions. Formula first, then numbers in a table, then the answer in a box.
- Even reg. no.: Manhattan, complete linkage, F1. Odd: Euclidean, single linkage, accuracy and recall. Check your last digit.
- 1.5 minutes per mark. 15 marks ≈ 22 minutes.
- Do linear regression and the metrics parts early: easy marks.

**Distances**
- Euclidean √(Δx² + Δy²). Manhattan |Δx| + |Δy|.

**K-means**
- Assign to nearest centroid → new centroid = mean → repeat. Stop when the question says (2 iterations).
- Tie → say "assigned to C1 (lecture rule)". Last paper: answer {A, B, C} and {D, E}.

**Hierarchical**
- Merge closest pair → update with min (single) or max (complete) → repeat → dendrogram with heights.
- Last paper: Euclidean complete 0.50, 0.71, 1.12, 2.50, 5.66; Euclidean single 0.50, 0.71, 1.00, 1.41, 2.50; Manhattan complete (even) 0.5, 1.0, 1.5, 3.5, 8.0. Write which distance you used.

**DBSCAN**
- Count neighbours within ε **including itself**. ≥ MinPts → core. Near a core → border. Else → outlier.

**Association rules**
- Support = together / N. Confidence = together / count(left side). Lift = confidence / support(right side).
- "Over 75%" → 0.75 fails. Last paper: E → B and C → J.
- ECLAT: intersect TID lists, keep support ≥ min, build up.

**Decision trees**
- Entropy = −Σ p log₂ p. Gini = 1 − Σ p². Gain = E(S) − Σ (n_v/n) E(v). Root = largest gain.
- Must-know entropies: 9/5 → 0.940; 2/3 → 0.971; 3/4 → 0.985; 6/1 → 0.592; 1/3 → 0.811; 2/4 → 0.918.
- Last paper: root = Platform (0.246).

**Metrics**
- Accuracy (TP+TN)/N. Precision TP/(TP+FP). Recall TP/(TP+FN). F1 = 2PR/(P+R).
- FN = missed positive. FP = false alarm.

**Cross-validation and fitting**
- k-fold: every row tested once, k scores averaged, less dependence on one split. Draw the 5-row box diagram.
- Low bias + high variance = overfit. High bias + low variance = underfit. Low + low = sweet spot.

**Linear regression**
- y = −2125 + 1.08x → 40.40, 41.48, 42.56, 44.72, 49.04.
- Fit: w = Σ(x − x̄)(y − ȳ)/Σ(x − x̄)², b = ȳ − w x̄.

**Naive Bayes**
- P(class) × Π P(fact | class). Divide by the **class count**. Bigger wins. Zero count → Laplace (+1).

**Ensembles**
- Max voting = most common label (classification). Averaging = mean (regression/probabilities).

**Should-know formulas**
- Q-learning: Q ← Q + α[r + γ max Q(s′) − Q].
- Sigmoid 1/(1 + e^(−z)); class 1 if z ≥ 0.
- SVM margin 2/‖w‖. Neuron z = Σwx + b.
- KNN: k nearest, majority vote; scale first; odd k.

**Lab**
- Order: load → head/tail/shape/info/describe → missing (per column + total) → duplicates → X/y → fill + encode → split (stratify, random_state=42) → scale (fit on train only) → train → all metrics + confusion matrix → plot → compare in words.
- Scale for KNN, SVM, logistic regression, ANN; not for trees. Scale new samples with the same scaler.
- `df.columns.str.strip()`, `df[["col"]]` for one feature, `encoding="latin1"` for spam CSVs, `max_iter=1000` for LogisticRegression.
- Viva: recall for disease, F1 for unbalanced data, C and gamma in SVM, sigmoid vs softmax output.

---

## Part 6: Practice questions with answers (Easy, Medium, Hard)

Teachers set papers to separate three groups of students:

- **Easy** questions test one formula. Below-average students get these. You must never lose them.
- **Medium** questions test the full method, step by step. Average students get these if they show every step.
- **Hard (tricky)** questions hide a trap: a tie, a word like "over", a class you must choose, a zero count, a value outside the data. Top students get these because they **read slowly and check one more thing**.

For full marks you need all three. For each topic below, solve Easy → Medium → Hard on paper, then check. Every Hard answer ends with **the trick** and **how a topper spots it**.

**The topper's habit for every question:** before you calculate, underline the key words (over / at least, odd / even, stop after, including itself, positive class). After you finish, ask: "Did I answer exactly what was asked, in the form asked?"

---

### 6.1 K-means

**Easy.** Values 2, 5, 6, 12, 14, 15. k = 2, starting centroids 2 and 5. Run until nothing changes.

> Iteration 1: 2 → C1; 5, 6, 12, 14, 15 → C2 (each is closer to 5). New centroids 2 and (5 + 6 + 12 + 14 + 15)/5 = 10.4.
> Iteration 2: 2, 5, 6 → C1 (5 is 3 from 2 but 5.4 from 10.4); 12, 14, 15 → C2. New centroids 4.33 and 13.67.
> Iteration 3: no change. **Final {2, 5, 6} and {12, 14, 15}.**

**Medium.** Points A(2, 3), B(3, 3), C(6, 7), D(7, 8), E(3, 5), F(8, 6). k = 2, C1 = A, C2 = C. Do 2 iterations (a) with Manhattan, (b) with Euclidean.

> (a) Iteration 1 distances to (2, 3) / (6, 7): A 0/8, B 1/7, C 8/0, D 10/2, E 3/5, F 9/3 → {A, B, E}, {C, D, F}. New C1 = ((2 + 3 + 3)/3, (3 + 3 + 5)/3) = (2.67, 3.67); C2 = ((6 + 7 + 8)/3, (7 + 8 + 6)/3) = (7, 7).
> Iteration 2 distances to (2.67, 3.67) / (7, 7): A 1.33/9, B 1/8, C 6.67/1, D 8.67/1, E 1.67/6, F 7.67/2 → same clusters. **Final {A, B, E} and {C, D, F}.**
> (b) Euclidean, iteration 1: A 0/5.66, B 1/5, C 5.66/0, D 7.07/1.41, E 2.24/3.61, F 6.71/2.24 → same clusters, same final answer.

**Hard (tricky).** For the past-paper data A(1, 1), B(1, 0), C(0, 2), D(2, 4), E(3, 5) with C1 = A, C2 = C: after 2 iterations, has K-means **converged**? Justify. Also give the SSE (sum of squared errors) of the final clusters.

> After iteration 2 the centroids are (0.67, 1) and (2.5, 4.5). Do one more assignment check:
>
> | Point | Manhattan to C1 / C2 | Euclidean to C1 / C2 | Cluster |
> |---|---|---|---|
> | A | 0.33 / 5.0 | 0.33 / 3.81 | C1 |
> | B | 1.33 / 6.0 | 1.05 / 4.74 | C1 |
> | C | 1.67 / 5.0 | 1.20 / 3.54 | C1 |
> | D | 4.33 / 1.0 | 3.28 / 0.71 | C2 |
> | E | 6.33 / 1.0 | 4.63 / 0.71 | C2 |
>
> No point changes cluster, so the centroids stay the same: **yes, it has converged.**
> SSE = squared distances to own centroid: A 0.111 + B 1.111 + C 1.444 + D 0.5 + E 0.5 = **3.667**.
>
> **The trick:** "converged" means the next assignment changes nothing. Two iterations alone do not prove it; you must check one more round. In the original question, the trap was the **tie** for D and E in Manhattan iteration 1.
> **How a topper spots it:** a topper always writes "check: no point changed → converged" or "points changed → not converged", and writes the tie rule the moment two distances are equal.

---

### 6.2 Hierarchical clustering

**Easy.** Distances: d(1,2) = 2, d(1,3) = 6, d(1,4) = 10, d(1,5) = 9, d(2,3) = 5, d(2,4) = 9, d(2,5) = 8, d(3,4) = 4, d(3,5) = 5, d(4,5) = 3. Do single linkage.

> Merge 1+2 at 2 → (12)–3 = 5, –4 = 9, –5 = 8. Merge 4+5 at 3 → (45)–3 = min(4, 5) = 4, –(12) = 8. Merge 3+(45) at 4 → (345)–(12) = 5. Merge all at 5. **Heights 2, 3, 4, 5.**

**Medium.** Same matrix, complete linkage. Then cut the tree to get 2 clusters.

> Merge 1+2 at 2 → (12)–3 = 6, –4 = 10, –5 = 9. Merge 4+5 at 3 → (45)–3 = max(4, 5) = 5, –(12) = 10. Merge 3+(45) at 5 → (345)–(12) = 10. Merge all at 10. **Heights 2, 3, 5, 10.**
> 2 clusters: cut between 5 and 10 → **{1, 2} and {3, 4, 5}.**

**Hard (tricky).** Four points on a line: A = 0, B = 1, C = 2.2, D = 4. Do single **and** complete linkage. Do they give the same clusters?

> Distances: AB 1, AC 2.2, AD 4, BC 1.2, BD 3, CD 1.8.
> **Single:** A+B at 1 → (AB)–C = min(2.2, 1.2) = 1.2, (AB)–D = 3. Next smallest: C+(AB) at 1.2 → (ABC)–D = min(4, 3, 1.8) = 1.8. Then D joins at 1.8.
> **Complete:** A+B at 1 → (AB)–C = max(2.2, 1.2) = 2.2, (AB)–D = 4. Next smallest: **C+D at 1.8** (smaller than 2.2). Then (AB)+(CD) at max = 4.
> **No.** Single gives {A, B, C} then D (a "chain"); complete gives {A, B} and {C, D}.
>
> **The trick:** after the first merge, the new distances depend on the linkage, so the **next merge can be a different pair**. Students who copy the single-linkage order into a complete-linkage answer lose most of the marks.
> **How a topper spots it:** a topper rewrites the full updated matrix after every merge and picks the smallest number again, never assuming the order.

---

### 6.3 DBSCAN

**Easy.** 1-D points P1 = 1, P2 = 2, P3 = 3, P4 = 10. ε = 3, MinPts = 3 (including the point itself). Label each point.

> P1: {P1, P2, P3} (distances 0, 1, 2) → 3 → core. P2: {P1, P2, P3} → core. P3: {P1, P2, P3} → core. P4: {P4} → 1 → **outlier**. One cluster {P1, P2, P3}.

**Medium.** ε = 2, MinPts = 3. Distances:

| | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| P1 | 0 | 1.0 | 1.5 | 4.0 | 5.0 | 2.5 |
| P2 | | 0 | 2.0 | 3.5 | 4.5 | 3.0 |
| P3 | | | 0 | 2.0 | 6.0 | 3.5 |
| P4 | | | | 0 | 5.5 | 6.0 |
| P5 | | | | | 0 | 7.0 |
| P6 | | | | | | 0 |

> | Point | Within 2 | Count | Type |
> |---|---|---|---|
> | P1 | P1, P2, P3 | 3 | core |
> | P2 | P2, P1, P3 | 3 | core |
> | P3 | P3, P1, P2, P4 | 4 | core |
> | P4 | P4, P3 | 2 | border (near core P3) |
> | P5 | P5 | 1 | outlier |
> | P6 | P6 | 1 | outlier (2.5 is more than 2) |
>
> **Cluster {P1, P2, P3, P4}; outliers P5 and P6.**

**Hard (tricky).** ε = 2, **MinPts = 4**. Distances: P1–P2 = **2.0**, P1–P3 = 1.0, P1–P5 = 1.5, P2–P4 = 1.8, P3–P5 = 1.2; every other pair is more than 2. Label each point.

> | Point | Within 2 (≤ 2, incl. itself) | Count | Type |
> |---|---|---|---|
> | P1 | P1, P2 (exactly 2.0), P3, P5 | 4 | **core** |
> | P2 | P2, P1, P4 | 3 | border (near core P1) |
> | P3 | P3, P1, P5 | 3 | border |
> | P4 | P4, P2 | 2 | **outlier** (its only neighbour P2 is a border point, not a core point) |
> | P5 | P5, P1, P3 | 3 | border |
> | P6 | P6 | 1 | outlier |
>
> **The tricks:** (1) P1–P2 is **exactly** ε. "Within ε" means ≤, so it counts. If you use <, P1 has only 3 and **every point becomes an outlier**. (2) P4 touches P2, but P2 is only a border point, so P4 is noise. (3) If you forget to count the point itself, P1 has 3 and is no longer core.
> **How a topper spots it:** a topper circles every distance equal to ε, writes "count includes the point itself", and checks that each border point's neighbour is really a **core** point.

---

### 6.4 Association rules

Transactions: T1 {Milk, Bread}, T2 {Bread, Eggs}, T3 {Milk, Bread, Eggs}, T4 {Milk, Eggs}, T5 {Milk, Bread, Eggs, Butter}.

**Easy.** Find support and confidence of Milk → Bread and Bread → Milk.

> Both: support = 3/5 = **0.6**; confidence = 3/4 = **0.75** (Milk and Bread each appear in 4 transactions).

**Medium.** (a) Support and confidence of {Milk, Bread} → Eggs, Eggs → {Milk, Bread}, Butter → Milk; which have confidence over 60%? (b) Run ECLAT with minimum support 2.

> (a)
>
> | Rule | Support | Confidence | Over 60%? |
> |---|---|---|---|
> | {Milk, Bread} → Eggs | 2/5 = 0.4 | 2/3 = 0.667 | Yes |
> | Eggs → {Milk, Bread} | 2/5 = 0.4 | 2/4 = 0.5 | No |
> | Butter → Milk | 1/5 = 0.2 | 1/1 = 1.0 | Yes |
>
> (b) TID lists: Bread {1, 2, 3, 5} 4, Eggs {2, 3, 4, 5} 4, Milk {1, 3, 4, 5} 4, Butter {5} 1 ✗.
> Pairs: Bread–Eggs {2, 3, 5} 3 ✓, Bread–Milk {1, 3, 5} 3 ✓, Eggs–Milk {3, 4, 5} 3 ✓. Triple: Bread–Eggs–Milk {3, 5} 2 ✓.
> **Frequent: {Bread}, {Eggs}, {Milk}, the three pairs, and {Bread, Eggs, Milk}.**

**Hard (tricky).** Minimum support 40%, minimum confidence 70%. (a) Is Butter → Milk a strong rule? (b) Milk → Bread has confidence 75%. Does buying milk make bread **more** likely? Use lift.

> (a) Confidence = 1.0 passes, but support = 1/5 = 0.2 < 0.4. **Not a strong rule.** A rule must pass **both** thresholds.
> (b) Lift = confidence / support(Bread) = 0.75 / (4/5) = 0.75 / 0.8 = **0.94**. Lift < 1, so milk buyers buy bread slightly **less** often than shoppers in general (80% of all shoppers buy bread). High confidence came only from bread being popular.
>
> **The tricks:** high confidence with tiny support; and high confidence without a real link (lift below 1). In the past papers the trap was "**over** 75%": a confidence of exactly 0.75 fails.
> **How a topper spots it:** a topper checks support **and** confidence for every rule, and when asked whether X "increases" Y, computes lift.

---

### 6.5 Decision trees

**Easy.** A node has 6 apples, 3 oranges and 1 banana. Find entropy and Gini.

> p = 0.6, 0.3, 0.1. Entropy = −(0.6 log₂0.6 + 0.3 log₂0.3 + 0.1 log₂0.1) = 0.442 + 0.521 + 0.332 = **1.295**. Gini = 1 − (0.36 + 0.09 + 0.01) = **0.54**.

**Medium.** Find the root node with ID3.

| # | Weather | Wind | Play |
|---|---|---|---|
| 1 | Sunny | Weak | No |
| 2 | Sunny | Strong | No |
| 3 | Rainy | Weak | Yes |
| 4 | Rainy | Strong | No |
| 5 | Cloudy | Weak | Yes |
| 6 | Cloudy | Strong | Yes |
| 7 | Sunny | Weak | Yes |
| 8 | Rainy | Weak | Yes |

> 5 Yes, 3 No → E(S) = 0.954.
> Weather: Sunny 1Y/2N (0.918), Rainy 2Y/1N (0.918), Cloudy 2Y/0N (0). Weighted = (3/8)(0.918) + (3/8)(0.918) + 0 = 0.689. Gain = **0.266**.
> Wind: Weak 4Y/1N (0.722), Strong 1Y/2N (0.918). Weighted = (5/8)(0.722) + (3/8)(0.918) = 0.796. Gain = **0.159**.
> **Root = Weather.** Cloudy becomes a "Yes" leaf.

**Hard (tricky).** In the past-paper table (14 days), suppose "Day" (1 to 14) is also treated as an attribute. What is its information gain? Should it be the root?

> Each day value has exactly one row, so every branch is pure (entropy 0). Weighted entropy = 0, so Gain(Day) = 0.940 − 0 = **0.940**, the largest possible, larger than Platform (0.246).
> **It should not be the root.** A new user has a new day number, so the tree cannot predict anything; it has only memorised the data (overfitting). Remove ID-like columns, or use **gain ratio** (C4.5), which divides the gain by the split information to punish attributes with many values.
>
> **The trick:** information gain is biased toward attributes with many distinct values.
> **How a topper spots it:** a topper asks "would this attribute make sense for a brand-new row?" before trusting a high gain.

---

### 6.6 Cross-validation, overfitting, underfitting

**Easy.** Model A: train 99%, test 72%. Model B: train 65%, test 63%. Model C: train 90%, test 88%. Name the fit type and the bias/variance of each.

> A: overfitting (low bias, high variance). B: underfitting (high bias, low variance). C: good fit (low bias, low variance); choose C.

**Medium.** A dataset has 500 rows. Describe a holdout split and 5-fold cross-validation, and give two differences.

> Holdout: e.g. 400 rows train, 100 rows test, train once. 5-fold: 5 folds of 100; five rounds, each trains on 400 and tests on a different 100; average the 5 scores. Differences: (1) holdout trains once, k-fold trains 5 times; (2) in holdout only 100 rows are ever tested, in k-fold every row is tested once, so the score depends less on one split.

**Hard (tricky).** (a) 10-fold CV on 1,000 rows: how many models are trained, and on how many rows each? Leave-one-out on 50 rows: how many models? (b) A student scales the whole dataset with StandardScaler and then runs cross-validation. Their score is 96%. What is wrong?

> (a) 10 models, each trained on 900 rows and tested on 100. Leave-one-out on 50 rows: **50 models** (each tested on one row).
> (b) **Data leakage.** The scaler learned the mean and standard deviation from the test folds too, so the model has "seen" information from the test data. The 96% is too optimistic. Fit the scaler on the training folds only (in code: a Pipeline, or `fit_transform` on train and `transform` on test).
>
> **The trick:** any step that learns from data (scaling, imputing, TF-IDF) must learn from training data only.
> **How a topper spots it:** whenever a number looks "too good", a topper asks what the model saw before testing.

---

### 6.7 Confusion matrix metrics

**Easy.** TP = 30, FP = 10, FN = 20, TN = 40. Find accuracy, precision, recall and F1.

> Accuracy = 70/100 = **0.70**. Precision = 30/40 = **0.75**. Recall = 30/50 = **0.60**. F1 = 2(0.75)(0.60)/1.35 = **0.667**.

**Medium.** Positive = Cat.

| # | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Actual | Cat | Cat | Dog | Cat | Dog | Dog | Cat | Dog |
| Predicted | Cat | Dog | Dog | Cat | Cat | Dog | Cat | Dog |

> TP = 3 (rows 1, 4, 7), FN = 1 (row 2), FP = 1 (row 5), TN = 3 (rows 3, 6, 8). Accuracy = 6/8 = **0.75**, precision = 3/4 = 0.75, recall = 3/4 = 0.75, **F1 = 0.75**.

**Hard (tricky).** (a) In the past-paper bird table, compute F1 with **Not-Sparrow** as the positive class. (b) A disease affects 10 of 1,000 people. A model always says "healthy". Find accuracy and recall. Is it a good model?

> (a) Now TP = predicted Not-Sparrow and really not a sparrow = 1 (Rabbit). FN = not a sparrow but predicted Sparrow = 3 (Owl, Panda, Owl). FP = a sparrow predicted Not-Sparrow = 2 (rows 1, 9). TN = 4.
> Precision = 1/3 = 0.333, recall = 1/4 = 0.25, **F1 = 0.286** (with Sparrow as positive it was 0.615). Accuracy stays **0.50** either way.
> (b) Accuracy = 990/1000 = **0.99**, recall = 0/10 = **0**. It is useless: it never finds a sick person. Use recall, precision or F1 for unbalanced data.
>
> **The tricks:** precision, recall and F1 change with the choice of positive class; accuracy does not. And accuracy hides failure on rare classes.
> **How a topper spots it:** a topper writes "Positive class = …" as the first line, and checks the class counts before trusting accuracy.

---

### 6.8 Linear regression

**Easy.** Marks = 50 + 4 × (hours studied). Predict for 2, 5 and 10 hours.

> 50 + 8 = **58**; 50 + 20 = **70**; 50 + 40 = **90**.

**Medium.** x = 1, 2, 3, 4, 5; y = 3, 5, 7, 10, 11. Find the regression line and predict y at x = 6.

> x̄ = 3, ȳ = 7.2. x − x̄ = −2, −1, 0, 1, 2; y − ȳ = −4.2, −2.2, −0.2, 2.8, 3.8.
> Σ(x − x̄)(y − ȳ) = 8.4 + 2.2 + 0 + 2.8 + 7.6 = 21. Σ(x − x̄)² = 4 + 1 + 0 + 1 + 4 = 10.
> w = 21/10 = **2.1**. b = 7.2 − 2.1 × 3 = **0.9**. Line: **y = 0.9 + 2.1x**. At x = 6: y = **13.5**.

**Hard (tricky).** Using Emma's equation y = −2125 + 1.08x: (a) what does it predict for 2025? (b) What does the intercept −2125 mean? Can we trust both answers?

> (a) −2125 + 1.08 × 2025 = −2125 + 2187 = **62.0 gallons**.
> (b) The intercept is the prediction for year 0: **−2125 gallons**, which is impossible. It has no real meaning; it only places the line.
> Neither can be fully trusted: both are **extrapolation**, predicting far outside the years the line was fitted on. The line is only reliable near the data.
>
> **The trick:** the formula always gives a number, even when the number makes no sense.
> **How a topper spots it:** a topper checks whether x is inside the data range and whether the answer is physically possible.

---

### 6.9 Naive Bayes

Use the 14-row table in [Topic 7](#topic-7-naive-bayes-10-marks).

**Easy.** Find P(Yes) and P(student = yes | Yes).

> P(Yes) = 9/14 = **0.643**. Among the 9 Yes rows, student = yes in 7 (rows 5, 7, 9, 10, 11, 12, 13): P = 7/9 = **0.778**.

**Medium.** Predict for X = (age ≤ 30, income = medium, student = yes, credit = fair). Then for X = (age ≤ 30, income = high, student = no, credit = excellent).

> First: Yes: (9/14)(2/9)(4/9)(7/9)(6/9) = 0.0329. No: (5/14)(3/5)(2/5)(1/5)(2/5) = 0.0069. **Buys (Yes)**, about 83%.
> Second: Yes: (9/14)(2/9)(2/9)(2/9)(3/9) = 0.0024. No: (5/14)(3/5)(2/5)(4/5)(3/5) = 0.0411. **Does not buy (No)**, about 95%.

**Hard (tricky).** Predict for X = (age = 31–40, income = high, student = no, credit = fair). Then redo it with Laplace smoothing.

> Without smoothing: every 31–40 row is a Yes, so P(31–40 | No) = 0/5 = **0** and the whole No product is 0.
> Yes: (9/14)(4/9)(2/9)(2/9)(6/9) = 0.0094. No: 0. → Yes, with "100%" certainty from one missing count.
> **With Laplace (+1 to each count; add the number of values to the bottom: age 3, income 3, student 2, credit 2):**
> Yes: (9/14) × (4+1)/(9+3) × (2+1)/(9+3) × (2+1)/(9+2) × (6+1)/(9+2) = **0.0116**
> No: (5/14) × (0+1)/(5+3) × (2+1)/(5+3) × (4+1)/(5+2) × (2+1)/(5+2) = **0.0051**
> **Prediction: Yes** (about 70%), but now No is not impossible.
>
> **The trick:** one zero count wipes out a class. Laplace smoothing fixes it.
> **How a topper spots it:** a topper scans the counts for a 0 before multiplying, and writes "zero count → apply Laplace smoothing".

---

### 6.10 Ensembles

**Easy.** Three classifiers predict Spam, Spam, Not-spam. What does max voting give?

> Two votes for Spam → **Spam**.

**Medium.** Three models predict a price of 3.2, 3.8 and 3.5 million. Find the simple average and the weighted average with weights 0.5, 0.3, 0.2.

> Average = (3.2 + 3.8 + 3.5)/3 = **3.5**. Weighted = 0.5(3.2) + 0.3(3.8) + 0.2(3.5) = 1.6 + 1.14 + 0.7 = **3.44**.

**Hard (tricky).** Three classifiers predict (Yes, No, No) with probabilities of "Yes" 0.9, 0.3, 0.4. Combine them by hard voting and by soft voting. Why do they disagree?

> Hard (max) voting: No, No, Yes → **No**. Soft voting (average the probabilities): (0.9 + 0.3 + 0.4)/3 = 0.533 ≥ 0.5 → **Yes**.
> They disagree because hard voting ignores how **confident** each model is; the first model is very sure (0.9) while the other two are unsure (0.3, 0.4).
>
> **The trick:** the same models can give different answers depending on the combining method.
> **How a topper spots it:** a topper says which method is used, and mentions confidence when probabilities are given.

---

### 6.11 KNN

**Easy.** Points: A-class (1, 2), (2, 3), (3, 1); B-class (5, 5), (6, 4), (7, 7). Classify (4, 4) with k = 3, Manhattan.

> Distances: (5, 5) B 2, (6, 4) B 2, (2, 3) A 3, (3, 1) A 4, (1, 2) A 5, (7, 7) B 6. Three nearest: B, B, A → **B**. (With k = 5: B, B, A, A, A → **A**.)

**Medium.** Training data (x, y): (1, 10), (2, 12), (4, 20), (5, 22), (8, 40). Predict y at x = 3.5 with k = 3.

> Distances: x = 4 → 0.5, x = 2 → 1.5, x = 5 → 1.5, x = 1 → 2.5, x = 8 → 4.5. Nearest three: y = 20, 12, 22. Prediction = (20 + 12 + 22)/3 = **18**.

**Hard (tricky).** Employee P (salary 50,000, experience 2 years) is "Junior"; Q (salary 51,500, experience 9 years) is "Senior". Classify a new person (salary 51,000, experience 3) with k = 1, (a) on raw values, (b) after min-max scaling (salary range 50,000–52,000, experience range 0–10).

> (a) Raw: d(P) = √(1000² + 1²) = 1000.0005; d(Q) = √(500² + 6²) = 500.036 → nearest Q → **Senior**.
> (b) Scaled: salary (x − 50,000)/2,000, experience x/10. P (0, 0.2), Q (0.75, 0.9), new (0.5, 0.3). d(P) = √(0.5² + 0.1²) = 0.51; d(Q) = √(0.25² + 0.6²) = 0.65 → nearest P → **Junior**.
>
> **The trick:** salary has a huge range, so it decides the raw distance alone; experience (the useful feature here) is ignored. Scaling changes the answer.
> **How a topper spots it:** a topper looks at the units of each feature before computing a distance and writes "features scaled first".

---

### 6.12 Q-learning

**Easy.** Q(s, a) = 4, r = 0, max Q(s′) = 10, α = 0.5, γ = 0.8. Update Q.

> Q = 4 + 0.5[0 + 0.8 × 10 − 4] = 4 + 0.5 × 4 = **6.0**.

**Medium.** (a) Q(s, a) = 0, r = −2, max Q(s′) = 6, α = 0.2, γ = 0.9. (b) With ε = 0.2 and 4 actions, what is the chance of choosing the best action?

> (a) Q = 0 + 0.2[−2 + 0.9 × 6 − 0] = 0.2 × 3.4 = **0.68**.
> (b) 0.8 + 0.2/4 = **0.85** (the random choice can also pick the best action).

**Hard (tricky).** Q(s, a) = 5. The agent takes action a, gets reward +10 and reaches the **goal (terminal state)**. The table shows Q(goal, ·) = 8 from a bug. α = 0.5, γ = 0.9. Update Q(s, a).

> At a terminal state there is no future, so the max Q(s′) term is **0**, whatever the table says:
> Q = 5 + 0.5[10 + 0 − 5] = **7.5**. (Using the 8 would give the wrong answer 11.1.)
>
> **The trick:** future value after the end of an episode is 0.
> **How a topper spots it:** a topper reads whether s′ is terminal before writing γ·max Q(s′).

---

### 6.13 Logistic regression and neural networks

**Easy.** z = −4 + 0.8 × hours. Probability of passing at 5 hours?

> z = 0 → σ(0) = **0.5**. 5 hours is the **decision boundary**: below it the model predicts fail, above it pass.

**Medium.** Same model: probability at 3 hours and at 7 hours.

> 3 hours: z = −1.6 → σ = 1/(1 + e^1.6) = **0.168** (fail). 7 hours: z = 1.6 → σ = **0.832** (pass).

**Hard (tricky).** How many trainable parameters does a network with 4 inputs, one hidden layer of 5 neurons and 3 outputs have?

> Weights 4 × 5 = 20 plus 5 biases = 25; weights 5 × 3 = 15 plus 3 biases = 18. **Total 43.**
>
> **The trick:** students count only the weights (20 + 15 = 35) and forget a bias for every neuron. Inputs have no bias.
> **How a topper spots it:** a topper writes the rule "n_in × n_out + n_out" for each layer.

---

## Part 7: The lab final

The lab is marked separately (Ms. Sania Umer). Full marks there need three things: **code that runs, the right outputs shown, and answers to "why" in the viva.** The longer lab notes are in [lab/lab-final-prep.md](lab/lab-final-prep.md), and every code example below is in [lab/exam_guide_lab_examples.py](lab/exam_guide_lab_examples.py) (run `python exam_guide_lab_examples.py`). The outputs quoted below are what that script printed.

### 7.1 What the lab final can ask

The lab final format has not been announced. The best guide is the **lab mid (Fall 2026, 25 marks, 1 hour)**:

- **Q1:** one dataset (stroke for 6A, heart for 6B). Load it, show head/tail, info, shape, describe; count missing values per column and in total; remove duplicate rows and columns; separate X and y; fill missing values; encode text columns; 70/30 split; **Decision Tree**; accuracy, precision, recall, F1, confusion matrix, classification report; **plot the tree**.
- **Q2:** same split, scale, **KNN**, same metrics, compare with the tree.

For the final, expect the same shape with algorithms from after the mid: **SVM (Lab 13)**, Naive Bayes, linear or logistic regression, ANN with Keras, K-means. The graded tasks you have already seen are the best preview:

| Source | Task |
|---|---|
| Lab 13 activity | Iris with SVC: scale, train, report, predict the flower [5.1, 3.5, 1.4, 0.2] |
| Lab 13 task 1 | YouTube comments: spam or not, with SVM |
| Lab 13 task 2 | House price with SVR (regression) |
| Lab 13 task 3 | Social Network ads: will the customer buy? (age, gender, salary) |
| Lab Assignment 4 | YouTube spam with Naive Bayes, Logistic Regression and SVM; compare them |

**Where lab marks come from** (from the lab mid's question list; the exact split is our estimate): loading and inspecting the data, cleaning (missing values, duplicates, encoding), a correct split, the model, **every** metric asked, the confusion matrix and plot, a written comparison, and the viva. A model with a good accuracy but no cleaning steps shown loses marks; so does missing output (paste screenshots of every output).

### 7.2 The template: memorise this order

Every lab answer follows these steps. Write a comment above each one; the comments are what the examiner looks for.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             confusion_matrix, classification_report)

# 1. Load and look
df = pd.read_csv("data.csv")
df.columns = df.columns.str.strip()        # removes hidden spaces in column names
print(df.head()); print(df.tail()); print(df.shape); df.info(); print(df.describe())

# 2. Missing values and duplicates
print(df.isnull().sum()); print("total missing:", df.isnull().sum().sum())
print("duplicate rows:", df.duplicated().sum()); df = df.drop_duplicates()

# 3. X and y
X = df.drop(columns=["target"]); y = df["target"]

# 4. Fill missing values, encode text columns
num = X.select_dtypes("number").columns; cat = X.select_dtypes(exclude="number").columns
X[num] = X[num].fillna(X[num].median())
for c in cat: X[c] = X[c].fillna(X[c].mode()[0])
X = pd.get_dummies(X, columns=list(cat), drop_first=True, dtype=int)

# 5. Split (stratify keeps the class ratio the same in train and test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=42, stratify=y)

# 6. Scale: fit on train only, then transform both
sc = StandardScaler(); X_train_s = sc.fit_transform(X_train); X_test_s = sc.transform(X_test)

# 7. Train and predict
model.fit(X_train_s, y_train); y_pred = model.predict(X_test_s)

# 8. Evaluate
print(accuracy_score(y_test, y_pred), precision_score(y_test, y_pred),
      recall_score(y_test, y_pred), f1_score(y_test, y_pred))
print(confusion_matrix(y_test, y_pred)); print(classification_report(y_test, y_pred))
```

What each step means in plain words:
1. Read the file and look at it, like flipping through a register before marking it.
2. Count blanks and repeated rows; repeated rows make the model look better than it is.
3. X = the questions (input columns), y = the answer column.
4. Models only understand numbers: fill blanks, turn text categories into 0/1 columns.
5. Keep 30% aside as a test the model has never seen.
6. Put all columns on the same scale (needed for KNN, SVM, logistic regression, ANN; not for decision trees).
7. Learn from the training part, then answer the test part.
8. Compare the answers with the truth.

### 7.3 Worked task A: preprocessing + Decision Tree + KNN (the lab mid pattern)

Run on scikit-learn's built-in breast cancer data (569 patients, 30 measurements; target 1 = benign, 0 = malignant) so you can check the output. Your exam dataset will give different numbers; the steps are the same.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.neighbors import KNeighborsClassifier

df = load_breast_cancer(as_frame=True).frame
print(df.shape, df.isnull().sum().sum(), df.duplicated().sum())
X = df.drop(columns=["target"]); y = df["target"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=42, stratify=y)

dt = DecisionTreeClassifier(criterion="entropy", max_depth=4, random_state=42)
dt.fit(X_train, y_train)                  # no scaling needed for a tree
p = dt.predict(X_test)

sc = StandardScaler(); X_train_s = sc.fit_transform(X_train); X_test_s = sc.transform(X_test)
knn = KNeighborsClassifier(n_neighbors=5).fit(X_train_s, y_train)
p2 = knn.predict(X_test_s)
# plot_tree(dt, feature_names=X.columns, class_names=["malignant", "benign"], filled=True)
```

Output:

```
(569, 31) 0 0
train/test: (398, 30) (171, 30)

Decision Tree                    KNN (k=5, scaled)
accuracy : 0.953                 accuracy : 0.959
precision: 0.954                 precision: 0.939
recall   : 0.972                 recall   : 1.0
f1       : 0.963                 f1       : 0.968
[[ 59   5]                       [[ 57   7]
 [  3 104]]                       [  0 107]]

KNN without scaling, accuracy: 0.924
k=1: 0.959  k=3: 0.953  k=5: 0.959  k=7: 0.965  k=9: 0.965
```

**Write a comparison like this (this line earns marks):** "KNN (F1 0.968) did slightly better than the Decision Tree (F1 0.963). KNN needed scaling: without it accuracy fell from 0.959 to 0.924, because features with big values dominated the distance. The tree needs no scaling and is easier to explain."

How to read the confusion matrix: rows are the true class (0 then 1), columns are the predicted class. For the tree, 59 malignant were caught and 5 malignant were called benign.

### 7.4 Worked task B: Lab 13 SVM on Iris (her solved activity)

```python
from sklearn.datasets import load_iris
from sklearn.svm import SVC

iris = load_iris(as_frame=True); X, y = iris.data, iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)
sc = StandardScaler(); X_train_s = sc.fit_transform(X_train); X_test_s = sc.transform(X_test)
model = SVC()                             # default: kernel="rbf", C=1.0
model.fit(X_train_s, y_train); p = model.predict(X_test_s)
print(accuracy_score(y_test, p)); print(confusion_matrix(y_test, p))
print(classification_report(y_test, p, target_names=iris.target_names))

new = pd.DataFrame([[5.1, 3.5, 1.4, 0.2]], columns=X.columns)
print(iris.target_names[model.predict(sc.transform(new))[0]])     # scale the new flower too!
```

Output:

```
accuracy: 0.967
[[10  0  0]
 [ 0  9  1]
 [ 0  0 10]]
              precision    recall  f1-score   support
      setosa       1.00      1.00      1.00        10
  versicolor       1.00      0.90      0.95        10
   virginica       0.91      1.00      0.95        10
new flower [5.1, 3.5, 1.4, 0.2] -> setosa
kernel=linear 1.000   poly 0.900   rbf 0.967   sigmoid 0.900
grid search best: {'C': 1, 'gamma': 0.1, 'kernel': 'rbf'}  cv score 0.983  test 0.967
```

Kernel comparison and grid search (task 3 asks to compare kernels):

```python
for k in ["linear", "poly", "rbf", "sigmoid"]:
    print(k, accuracy_score(y_test, SVC(kernel=k).fit(X_train_s, y_train).predict(X_test_s)))
from sklearn.model_selection import GridSearchCV
grid = GridSearchCV(SVC(), {"C": [0.1, 1, 10], "kernel": ["linear", "rbf"], "gamma": ["scale", 0.1, 1]}, cv=5)
grid.fit(X_train_s, y_train); print(grid.best_params_, grid.best_score_)
```

For **SVR** (house price, task 2) use `from sklearn.svm import SVR`, one-hot the text columns, scale X (and y), and report MAE, RMSE and R² instead of accuracy. Full script: [lab/svm_lab13.py](lab/svm_lab13.py).

### 7.5 Worked task C: Lab Assignment 4 (YouTube spam, three models)

The real dataset is in the lab group, not here, so no output is quoted; the full tested script is [lab/youtube_spam_three_models.py](lab/youtube_spam_three_models.py).

```python
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC

df = pd.read_csv("Youtube-Spam-Dataset.csv", encoding="latin1")      # text CONTENT, label CLASS
df = df.dropna(subset=["CONTENT", "CLASS"]).drop_duplicates(subset=["CONTENT"])
df["clean"] = df["CONTENT"].str.lower().apply(lambda t: re.sub(r"[^a-z\s]", " ", t))
X = TfidfVectorizer(stop_words="english", max_features=3000).fit_transform(df["clean"])
y = df["CLASS"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
rows = []
for name, m in {"Naive Bayes": MultinomialNB(), "Logistic Regression": LogisticRegression(max_iter=1000),
                "SVM": LinearSVC()}.items():
    p = m.fit(X_train, y_train).predict(X_test)
    rows.append([name, accuracy_score(y_test, p), precision_score(y_test, p),
                 recall_score(y_test, p), f1_score(y_test, p)])
    print(name); print(confusion_matrix(y_test, p))
table = pd.DataFrame(rows, columns=["Model", "Accuracy", "Precision", "Recall", "F1"]).round(3)
print(table); print("Best by F1:", table.loc[table.F1.idxmax(), "Model"])
```

What to say: TF-IDF turns each comment into numbers (how important each word is). Naive Bayes is fastest and suits word counts; Logistic Regression gives probabilities; linear SVM usually does best on text. Choose the best model by **F1**, not only accuracy.

### 7.6 Worked task D: regression and K-means (they match the theory answers)

```python
from sklearn.linear_model import LinearRegression
df = pd.DataFrame({"x": [1, 2, 3, 4, 5], "y": [3, 5, 7, 10, 11]})
model = LinearRegression().fit(df[["x"]], df["y"])     # X must be 2-D: df[["x"]]
print(model.coef_, model.intercept_, model.predict(pd.DataFrame({"x": [6]})))

import numpy as np
from sklearn.cluster import KMeans
pts = np.array([[1, 1], [1, 0], [0, 2], [2, 4], [3, 5]])   # the past-paper points A..E
km = KMeans(n_clusters=2, init=np.array([[1, 1], [0, 2]]), n_init=1).fit(pts)
print(km.labels_, km.cluster_centers_, km.inertia_)
```

Output:

```
slope 2.1, intercept 0.9, predict x=6: 13.5      MAE 0.28  MSE 0.14  RMSE 0.374  R2 0.984
labels for A..E: [0, 0, 0, 1, 1]   centroids [[0.67, 1.0], [2.5, 4.5]]   inertia 3.667
```

These are the same answers as practice question 6.8 (Medium) and the K-means hand solution: a good viva point ("the library agrees with my hand calculation").

Naive Bayes and logistic regression on Iris (80:20): GaussianNB accuracy 0.967, LogisticRegression 0.933; `predict_proba` gives class probabilities such as [0.979, 0.021, 0.0].

### 7.7 Worked task E: ANN with Keras (Lab 12)

Not run here (TensorFlow is not installed in this checker); the tested script is [lab/ann_keras.py](lab/ann_keras.py) (heart data about 96% in its test run).

```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, Dense
model = Sequential([Input(shape=(X_train_s.shape[1],)),
                    Dense(16, activation="relu"),
                    Dense(8, activation="relu"),
                    Dense(1, activation="sigmoid")])          # 3 classes: Dense(3, activation="softmax")
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
history = model.fit(X_train_s, y_train, epochs=100, batch_size=16, validation_split=0.2)
y_pred = (model.predict(X_test_s) >= 0.5).astype(int).ravel()   # 3 classes: .argmax(axis=1)
```

Heart dataset traps: column names have trailing spaces (use `df.columns.str.strip()`); the target is 1/2, so map it to 0/1 with `y.map({1: 0, 2: 1})`.

### 7.8 Lab practice: Easy, Medium, Hard

**Easy.** Write the lines that count missing values per column, count duplicate rows, and remove them.

> `print(df.isnull().sum())`, `print(df.duplicated().sum())`, `df = df.drop_duplicates()`.

**Medium.** You get a dataset with columns Age, Gender (Male/Female), EstimatedSalary, Purchased. Train an SVM and report accuracy and F1.

> Encode Gender (`pd.get_dummies(X, columns=["Gender"], drop_first=True, dtype=int)` or LabelEncoder), split 75/25 or 70/30 with `stratify=y`, scale (Age and Salary have very different ranges), `SVC(kernel="rbf")`, then `accuracy_score` and `f1_score`, plus the confusion matrix. See `svm_lab13.py social`.

**Hard (tricky).** (a) After training the Iris SVM on scaled data, a student predicts the new flower with `model.predict([[5.1, 3.5, 1.4, 0.2]])`. What happens? (b) On the breast cancer data the tree's recall printed 0.972. The doctor says "recall for cancer". Is 0.972 the right number?

> (a) The flower is passed **without scaling**, so the model sees numbers on a different scale from its training data. Our run gives **virginica** instead of the correct **setosa**. Fix: `model.predict(sc.transform(new))`.
> (b) No. scikit-learn treats class 1 (**benign**) as positive by default. Recall for **malignant** needs `recall_score(y_test, p, pos_label=0)`, which gives **0.922**. In a medical question, cancer is the class you care about.
>
> **The tricks:** every new sample must go through the same scaler; and metrics depend on which class is "positive".
> **How a topper spots it:** a topper reuses the fitted `sc` for every prediction and sets `pos_label` when the important class is not 1.

### 7.9 Common errors in the lab and how to fix them

| Error | Cause | Fix |
|---|---|---|
| `KeyError: 'target'` | hidden spaces in column names | `df.columns = df.columns.str.strip()` |
| `ValueError: Expected 2D array` | passed `df["age"]` | use `df[["age"]]` |
| `ValueError: could not convert string to float` | a text column is still in X | encode it with `get_dummies` or LabelEncoder |
| `ValueError: Input contains NaN` | missing values not filled | `fillna` (median for numbers, mode for text) |
| `ConvergenceWarning` (LogisticRegression) | not enough iterations / unscaled data | `max_iter=1000` and scale |
| `UnicodeDecodeError` reading a CSV | file not in UTF-8 | `pd.read_csv(path, encoding="latin1")` |
| Metrics error "pos_label=1 is not a valid label" | labels are text like "Yes"/"No" | map to 0/1 or pass `pos_label="Yes"` |

### 7.10 Viva questions with model answers

1. **Why do we split the data?** To test the model on rows it has never seen, which shows how it will do on new data.
2. **What does `random_state=42` do?** Makes the random split the same every run, so results can be repeated.
3. **Why `stratify=y`?** Keeps the same class ratio in train and test; important when one class is rare.
4. **`fit_transform` vs `transform`?** `fit_transform` learns the mean and standard deviation from training data and applies them; test data only gets `transform`, so no test information leaks in.
5. **Why scale for KNN and SVM but not for a decision tree?** KNN and SVM use distances, so big-range features dominate; a tree splits one feature at a time on a threshold, so scale does not matter.
6. **Why remove duplicates?** They over-weight some rows and can appear in both train and test, making the score look better than it is.
7. **Median vs mean for missing values?** The median is not pulled by extreme values (outliers).
8. **Label encoding vs one-hot encoding?** Label encoding gives numbers 0, 1, 2 (implies an order); one-hot makes a 0/1 column per category (no false order). `drop_first=True` avoids a repeated column.
9. **Precision vs recall: which matters for stroke or cancer?** Recall: missing a sick patient (false negative) is worse than a false alarm.
10. **Why is accuracy misleading on unbalanced data?** If 95% are healthy, predicting "healthy" for everyone gives 95% accuracy and finds no patient.
11. **What is a confusion matrix?** A table of true vs predicted classes: TP, FP, FN, TN.
12. **criterion="entropy" vs "gini"?** Both measure impurity; entropy uses logarithms (information gain), Gini is slightly faster; results are usually similar.
13. **What does `max_depth` do?** Limits how deep the tree grows; prevents overfitting.
14. **How do you choose k in KNN?** Try odd values (1, 3, 5, 7 …) and keep the best validation score; small k overfits, large k underfits.
15. **What is a support vector?** A training point closest to the SVM boundary; it decides where the boundary is.
16. **What do C and gamma do in SVM?** C: large C allows fewer training mistakes (narrow margin, may overfit); small C allows more (wider margin). Gamma (RBF): large gamma makes a wiggly boundary (overfit), small gamma a smooth one.
17. **What is the kernel trick?** Separating data that is not separable by a straight line, by working as if it were mapped to a higher dimension.
18. **SVC vs SVR?** SVC classifies into categories; SVR predicts a number (house price).
19. **What is TF-IDF?** A number for each word in each document: high when the word is frequent in this document but rare in others.
20. **Why MultinomialNB for text?** It models word counts/frequencies; it is fast and works well on text.
21. **What is `predict_proba`?** The probability of each class; `predict` picks the class with probability ≥ 0.5 (for two classes).
22. **What do epochs, batch size and validation_split mean?** Epoch: one full pass over the training data. Batch size: rows per weight update. validation_split: part of the training data kept aside to watch for overfitting.
23. **Why sigmoid in the last layer for heart disease and softmax for Iris?** Two classes need one probability (sigmoid); three classes need a probability for each that sums to 1 (softmax).
24. **Training accuracy keeps rising but validation accuracy falls. What is happening?** Overfitting; use early stopping, dropout, fewer neurons or more data.
25. **What is R²?** The share of the variation in y that the model explains: 1 is perfect, 0 is no better than predicting the mean.
26. **What is GridSearchCV?** It tries every combination of settings (e.g. C, kernel, gamma) with cross-validation and keeps the best.

### 7.11 Full-marks checklist for the lab

- [ ] Comment above every step (load, inspect, missing, duplicates, X/y, encode, split, scale, train, evaluate, plot).
- [ ] Show the outputs the question asks for: head, tail, shape, info, describe, missing per column **and** total, duplicates count.
- [ ] Use `stratify=y` and `random_state=42`; state the split ratio asked (70/30 or 80/20).
- [ ] Fit the scaler on training data only; scale new samples with the same scaler.
- [ ] Report **every** metric asked: accuracy, precision, recall, F1, confusion matrix, classification report.
- [ ] Plot what is asked (tree, confusion matrix, accuracy/loss curves) and label it.
- [ ] Write 2–3 lines comparing models and naming the best, with the reason (F1 or recall when classes are unbalanced).
- [ ] Save screenshots of code and output; name the file as she asks.
- [ ] Be ready to explain every line (the viva list above).

---

*Sources: Terminal Fall 2024 and Mid Spring 2024 papers by the same teacher (read from the scans; page 4 of the terminal is missing), this term's lecture and lab notes in this folder, the lab mid paper, Lab 13 and Lab Assignment 4, and the lecture-wise plan. Theory numbers checked by [numericals/exam_guide_check.py](numericals/exam_guide_check.py); lab outputs by [lab/exam_guide_lab_examples.py](lab/exam_guide_lab_examples.py).*
