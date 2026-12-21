# 10. Unsupervised Learning: Clustering (Lecture 18 + LWP) — 35 marks in 2024

## Basics
Unsupervised: only x, no labels. Uses: clustering (customer segments, Google News story groups), anomaly detection (fraud), dimensionality reduction. Challenges: no ground truth, choice of distance, scaling/dimension, unknown K, odd shapes/densities, interpretation.
Good clusters: small **intra-cluster** distance, large **inter-cluster** distance.
Methods: partitioning (K-means, K-medoids), hierarchical, density-based (DBSCAN), grid/model-based.

Distance properties: non-negativity, identity, symmetry, triangle inequality.
Distances for P1(30,70), P2(40,54), P3(80,50):
| pair | Euclidean | Manhattan | Chebyshev |
|---|---|---|---|
| P1–P2 | √356 = 18.87 | 26 | 16 |
| P1–P3 | √2900 = 53.85 | 70 | 50 |
| P2–P3 | √1616 = 40.20 | 44 | 40 |
P1, P2 most similar; P1, P3 least.

## K-means
Objective (WCSS/SSE/inertia): J = Σₖ Σ_{x∈Cₖ} ‖x − μₖ‖², μₖ = mean of cluster k.
1. Choose K, initial centroids. 2. **Assign** each point to the nearest centroid. 3. **Update** each centroid to the mean of its points. 4. Repeat until assignments stop changing (or centroids move < tolerance, or max iterations).
J never increases; always stops; reaches a **local** optimum. Cost O(n·K·t·d). Ties: state your rule (the lecture puts a tie into the lower-numbered cluster, C1).

### Terminal F24 Q3(a) data: A(1,1), B(1,0), C(0,2), D(2,4), E(3,5); K = 2; C1 = A, C2 = C

**ODD reg — Euclidean** (this is also the lecture's worked example)

Iteration 1 (C1 = (1,1), C2 = (0,2)):
| pt | d to C1 | d to C2 | cluster |
|---|---|---|---|
| A | 0.00 | 1.41 | C1 |
| B | 1.00 | 2.24 | C1 |
| C | 1.41 | 0.00 | C2 |
| D | 3.16 | 2.83 | C2 |
| E | 4.47 | 4.24 | C2 |
Clusters {A,B}, {C,D,E} → C1 = (1, 0.5), C2 = ((0+2+3)/3, (2+4+5)/3) = (1.67, 3.67).

Iteration 2:
| pt | d to C1 (1,0.5) | d to C2 (1.67,3.67) | cluster |
|---|---|---|---|
| A | 0.50 | 2.75 | C1 |
| B | 0.50 | 3.73 | C1 |
| C | 1.80 | 2.36 | C1 |
| D | 3.64 | 0.47 | C2 |
| E | 4.92 | 1.89 | C2 |
C moves → clusters **{A,B,C}, {D,E}**; C1 = (0.67, 1), C2 = (2.5, 4.5). (Iteration 3 changes nothing → converged; J = 3.67.)

**EVEN reg — Manhattan** (|Δx| + |Δy|; centroid still = mean)

Iteration 1 (C1 = (1,1), C2 = (0,2)):
| pt | d to C1 | d to C2 | cluster |
|---|---|---|---|
| A | 0 | 2 | C1 |
| B | 1 | 3 | C1 |
| C | 2 | 0 | C2 |
| D | 1+3 = 4 | 2+2 = 4 | **tie** |
| E | 2+4 = 6 | 3+3 = 6 | **tie** |
D and E are tied. Write the tie rule you use:
- Lecture convention (tie → C1): clusters {A,B,D,E}, {C} → C1 = (1.75, 2.5), C2 = (0, 2).
  Iteration 2: A: 0.75+1.5 = 2.25 vs 1+1 = 2 → C2; B: 3.25 vs 3 → C2; C: 2.25 vs 0 → C2; D: 0.25+1.5 = 1.75 vs 4 → C1; E: 1.25+2.5 = 3.75 vs 6 → C1 → **{D,E}, {A,B,C}**, C1 = (2.5, 4.5), C2 = (0.67, 1).
- Tie → C2 instead: iteration 1 gives {A,B}, {C,D,E}, C1 = (1, 0.5), C2 = (1.67, 3.67); iteration 2 (Manhattan) A 0.5 vs 3.33, B 0.5 vs 4.33, C 2.5 vs 3.33, D 4.5 vs 0.67, E 6.5 vs 2.67 → same final clusters.
Either way after 2 iterations: **{A,B,C} and {D,E}**. Mention the tie explicitly — that's where marks are.

### Lecture class activity (7 records, C1 = (1,1), C2 = (5,7), Euclidean)
Iteration 1: {1,2,3} (record 3 tie 3.61/3.61 → C1), {4,5,6,7} → C1 = (1.83, 2.33), C2 = (4.125, 5.375).
Iteration 2: record 3 → C2 → {1,2}, {3,4,5,6,7} → C1 = (1.25, 1.5), C2 = (3.9, 5.1).
Iteration 3: no change → converged. J = 0.625 + 7.90 = **8.525**.

### Choosing K
- **Elbow:** run K = 1, 2, 3…, plot WCSS vs K, pick the bend (WCSS always falls; K = n gives 0). Lecture: 4104, 2319, **609**, 545, 491 → K = 4.
- **Silhouette:** a(i) = mean distance to own cluster, b(i) = mean distance to the nearest other cluster, s(i) = (b − a)/max(a, b) ∈ [−1, 1]. Near 1 good, 0 on boundary, < 0 probably wrong cluster. Pick K with highest mean s (lecture 0.71 at K = 4).

### Initialization, scaling, outliers
- Random starts give different local optima → run several restarts, keep the lowest J.
- **K-means++:** first centroid random; each next one chosen with probability ∝ D(x)² (squared distance to nearest chosen centroid). From A: D² = 0, 1, 2, 10, 20 (sum 33) → E chosen with 60.6%.
- Scale features first (z-score or min-max): Age/Income example — raw nearest to P1 is P2 (income dominates), scaled nearest is P3.
- Mean is not robust → an outlier drags a centroid → use K-medoids, remove/cap outliers.
- Limitations: needs K, assumes spherical similar-size clusters, sensitive to init/outliers/scale; only numeric data.

## K-medoids (PAM)
Centres must be actual data points (medoids); minimizes total distance (any metric, e.g. Manhattan), robust to outliers.
1. Pick K medoids. 2. Assign each point to the nearest medoid; cost = Σ distances. 3. Try swapping a medoid with a non-medoid; keep the swap if total cost falls. 4. Repeat until no improving swap.
Example (A..E, Manhattan): medoids {A, D}: A→A 0, B→A 1, C→A 2, D 0, E→D 2 → cost **5**. Swap D↔E: {A, E}: cost 5 (no improvement) → keep {A, D}. Swap A↔B: {B, D} cost 6 (worse). Final clusters {A,B,C}, {D,E}.

## Hierarchical (agglomerative, bottom-up)
1. Each point its own cluster; compute the distance matrix. 2. Merge the two closest clusters. 3. Update distances with the linkage rule. 4. Repeat until one cluster. Draw a **dendrogram** (merge height = merge distance). Cut it horizontally to get K clusters. Divisive = top-down splitting.
- **Single linkage:** min distance between members (chains, long clusters).
- **Complete linkage:** max distance (compact clusters).
- **Average linkage:** mean of all pairwise distances. (Centroid/Ward also exist.)

### Terminal F24 Q3(b): A(1,1), B(1.5,1.5), C(5,5), D(3,4), E(4,4), F(3,3.5), Euclidean
| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| A | 0 | 0.71 | 5.66 | 3.61 | 4.24 | 3.20 |
| B | | 0 | 4.95 | 2.92 | 3.54 | 2.50 |
| C | | | 0 | 2.24 | 1.41 | 2.50 |
| D | | | | 0 | 1.00 | 0.50 |
| E | | | | | 0 | 1.12 |
| F | | | | | | 0 |

**EVEN — complete linkage (max)**
1. merge D,F at 0.50. New row (DF): to A max(3.61,3.20) = 3.61, B 2.92, C 2.50, E max(1.00,1.12) = 1.12.
2. merge A,B at 0.71. (AB): to C 5.66, to DF 3.61, to E 4.24.
3. merge (DF),E at 1.12. (DFE): to C max(2.24,2.50,1.41) = 2.50, to AB 4.24.
4. merge C,(DFE) at 2.50.
5. merge (AB),(CDEF) at 5.66.

**ODD — single linkage (min)**
1. D,F at 0.50. 2. A,B at 0.71. 3. (DF),E at min(1.00,1.12) = 1.00. 4. C,(DEF) at min(2.24,2.50,1.41) = 1.41. 5. (AB),(CDEF) at min = B–F 2.50.

Dendrogram (complete linkage; leaves ordered A B | C | E D F, merge heights on the left):
```
5.66 |   +-----------+----------+
     |   |                      |
2.50 |   |               +------+-------+
     |   |               |              |
1.12 |   |               |        +-----+-----+
0.71 | +-+-+             |        |           |
0.50 | |   |             |        |        +--+--+
     | A   B             C        E        D     F
```
(single linkage: same shape, heights 0.50, 0.71, 1.00, 1.41, 2.50. Average linkage: 0.50, 0.71, 1.06, 2.05, 3.83.)
Cut at height 2 (complete) → 3 clusters {A,B}, {C}, {D,E,F}.

## DBSCAN (density-based)
Parameters ε (radius) and MinPts.
- **Core point:** at least MinPts points (count includes itself, unless the question says otherwise — state it) within ε.
- **Border point:** fewer than MinPts neighbours but within ε of a core point.
- **Noise/outlier:** neither.
Clusters = core points that are density-connected plus their border points. Finds arbitrary shapes, number of clusters not needed, marks outliers; struggles with varying densities and high dimensions; sensitive to ε/MinPts.

### Method for a proximity-matrix question (Terminal F24 Q3c, ε = 2.5, MinPts = 3)
For each point, count entries ≤ 2.5 in its row (including the 0 to itself). ≥ 3 → core. Then each non-core point within 2.5 of a core point → border; the rest → outliers. Write a table: point | neighbours within ε | count | type.

### Worked example (ε = 2, MinPts = 3)
Points P1(1,1), P2(2,1), P3(1,2), P4(2,2), P5(3,5), P6(8,8), P7(8,9), P8(9,8), P9(5,5).
| pt | within 2 | count | type |
|---|---|---|---|
| P1–P4 | P1,P2,P3,P4 | 4 | core |
| P5 | P5, P9 | 2 | noise |
| P6–P8 | P6,P7,P8 | 3 | core |
| P9 | P5, P9 | 2 | noise |
Clusters {P1..P4}, {P6,P7,P8}; outliers P5, P9.

## Comparison
| | K-means | Hierarchical | DBSCAN |
|---|---|---|---|
| need K? | yes | no (cut dendrogram) | no |
| shapes | spherical | depends on linkage | arbitrary |
| outliers | sensitive | sensitive (single linkage chains) | labels them as noise |
| cost | fast O(nKtd) | O(n²) memory/time+ | ~O(n log n) with index |

## PCA (dimensionality reduction, LWP lectures 23–24)
Curse of dimensionality → reduce features while keeping variance. Steps: standardize → covariance matrix → eigenvalues/eigenvectors → sort by eigenvalue → keep top k (principal components) → project. Explained variance ratio = λᵢ/Σλ.
Example x = (2,3,4,5,6), y = (1,3,2,5,4): mean (4,3); covariance [[2.5, 2], [2, 2.5]]; eigenvalues 4.5, 0.5; PC1 = (0.707, 0.707) explains 4.5/5 = **90%**; projections −2.83, −0.71, −0.71, 2.12, 2.12.
Uses: visualization (2-D), preprocessing, noise removal. Limits: linear only, components hard to interpret, needs scaling.
