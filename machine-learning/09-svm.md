# 9. Support Vector Machines (Lecture 17)

## Geometry
- Labels y ∈ {−1, +1}. Hyperplane **w·x + b = 0** (line in 2-D, plane in 3-D, hyperplane in n-D). w is perpendicular to it; b shifts it.
- Predict ŷ = sign(w·x + b).
- Distance of a point to the hyperplane: d = |w·x + b| / ‖w‖. Example w = (1,0), b = −3, point (5,0): |5 − 3|/1 = 2 (class +).
- Many hyperplanes separate the data; SVM picks the one with the **maximum margin** (widest empty band) → robust to noise, generalizes better, unique (convex problem).
- **Support vectors:** the points lying on the margin boundaries w·x + b = ±1. Only they determine the solution; moving other points changes nothing.
- **Margin width = 2/‖w‖** → maximizing the margin ⇔ minimizing ‖w‖.

## Hard-margin SVM
minimize ½‖w‖² subject to yᵢ(w·xᵢ + b) ≥ 1 for all i. Needs perfectly separable data; one outlier can shrink/tilt the margin.
Solution: w = Σ αᵢyᵢxᵢ (αᵢ > 0 only for support vectors); f(x) = sign(Σ αᵢyᵢ (xᵢ·x) + b). Prediction needs only dot products → kernel trick.

## Hand method used in the lecture (augmented vectors + signed α)
1. Pick support vectors by inspection (closest points of each class facing each other).
2. Augment each with a 1: s̃ = (x₁, x₂, 1).
3. For each support vector i write Σⱼ αⱼ (s̃ⱼ·s̃ᵢ) = yᵢ (α already carries the sign).
4. Solve the linear equations for α.
5. w̃ = Σ αⱼ s̃ⱼ; the last entry is b, the rest is w.

### Example 1 (lecture)
Class −1: (1,1), (2,1), (1,−1), (2,−1); class +1: (4,0), (5,1), (5,−1), (6,0).
SVs: S₁ = (2,1), S₂ = (2,−1) [class −1], S₃ = (4,0) [class +1]. Augmented: (2,1,1), (2,−1,1), (4,0,1).
Dot products: S₁·S₁ = 6, S₁·S₂ = 4, S₁·S₃ = 9, S₂·S₂ = 6, S₂·S₃ = 9, S₃·S₃ = 17.
- 6α₁ + 4α₂ + 9α₃ = −1
- 4α₁ + 6α₂ + 9α₃ = −1
- 9α₁ + 9α₂ + 17α₃ = +1
Subtract first two → α₁ = α₂. Then 10α₁ + 9α₃ = −1 and 18α₁ + 17α₃ = 1 → **α₁ = α₂ = −3.25, α₃ = 3.5**.
w̃ = −3.25(2,1,1) − 3.25(2,−1,1) + 3.5(4,0,1) = (1, 0, −3) → **w = (1, 0), b = −3**, boundary **x₁ = 3**, margin 2/‖w‖ = 2.
Classify (2,2): 2 − 3 = −1 < 0 → −1. (5,0): +2 → +1.

### Example 2 (class activity)
Class +1: (3,1), (3,−1), (6,1), (6,−1); class −1: (1,0), (0,1), (0,−1), (−1,0).
SVs: S₁ = (1,0) [−1], S₂ = (3,1), S₃ = (3,−1) [+1].
- 2α₁ + 4α₂ + 4α₃ = −1
- 4α₁ + 11α₂ + 9α₃ = +1
- 4α₁ + 9α₂ + 11α₃ = +1
→ α₁ = −3.5, α₂ = α₃ = 0.75 → w̃ = (1, 0, −2): **w = (1,0), b = −2, boundary x₁ = 2**.

## Soft margin
Real data overlaps → allow violations with slack ξᵢ ≥ 0: yᵢ(w·xᵢ + b) ≥ 1 − ξᵢ.
- ξ = 0 correct and outside margin; 0 < ξ < 1 correct but inside the margin; ξ > 1 misclassified.
- minimize ½‖w‖² + C Σξᵢ.
- **Small C:** wide margin, more violations allowed, strong regularization, may underfit (high bias).
- **Large C:** narrow margin, few violations, may overfit (high variance).
- Tune C on a log grid (0.01, 0.1, 1, 10, 100) with CV; always standardize features first.

## Nonlinear SVM and kernels
Map data with φ(x) to a higher dimension where it becomes linearly separable, fit a linear SVM there, map back → curved boundary.

### Worked (lecture): φ(x₁,x₂) = (x₁², x₂²)
Class −1: (±1, ±1) → (1,1). Class +1: (±2,0) → (4,0), (0,±2) → (0,4).
Augmented SVs (1,1,1), (4,0,1), (0,4,1):
- 3α₁ + 5α₂ + 5α₃ = −1
- 5α₁ + 17α₂ + α₃ = +1
- 5α₁ + α₂ + 17α₃ = +1
→ α₁ = −7, α₂ = α₃ = 2 → w̃ = (1, 1, −3) → **x₁² + x₂² = 3**, a circle of radius √3 ≈ 1.73. (1.5, 0): 2.25 < 3 → −1; (1.3,1.3): 3.38 > 3 → +1.

### Kernel trick
K(x, z) = φ(x)·φ(z), computed without building φ. Replace every dot product with K.
| Kernel | K(x,z) | Notes |
|---|---|---|
| Linear | x·z | many features, text |
| Polynomial | (x·z + r)ᵈ | interactions up to degree d |
| RBF / Gaussian | exp(−γ‖x − z‖²) | default for nonlinear data; small γ smooth, large γ wiggly/overfit |
| Sigmoid | tanh(κ x·z + c) | rarely used |

Checks: (2·3 + 1)² = 49 = φ(2)·φ(3) with φ(x) = (x², √2x, 1): 36 + 12 + 1 = 49. Activity: K(2.5, 4) with d = 2, r = 0 → (10)² = 100 = 2.5²·4² = 6.25·16. RBF γ = 1: e^{−(2.5−4)²} = e^{−2.25} = 0.105; γ = 2 → e^{−4.5} = 0.011.
Explicit features explode: n = 100, d = 3 → C(103, 3) = 176,851 features; RBF's feature space is infinite.

## Pros / cons
+ effective in high dimensions, convex (global optimum), kernels handle nonlinearity, stores only SVs.
− slow on very large data, sensitive to scaling, needs C/γ/kernel tuning, no direct probabilities, less interpretable.

## Short questions
1. Why only support vectors? The constraints are tight only at those points (αᵢ > 0); others have α = 0.
2. Increase C → margin narrows, fewer training errors, risk of overfitting.
3. Why can't a linear SVM separate inner-square/outer-diamond data? No straight line separates a class surrounded by another; map to (x₁², x₂²).
