# 6. Logistic Regression (Lecture 11)

## Why not linear regression for classes?
A line predicts values below 0 and above 1, and one far outlier tilts the line and moves the 0.5 threshold. We need an output in (0, 1) that acts like a probability.

## Model
z = w·x + b,  **ŷ = σ(z) = 1 / (1 + e⁻ᶻ)** = P(y = 1 | x)
- σ(0) = 0.5, σ(2) = 0.881, σ(−2) = 0.119, z → +∞ ⇒ 1, z → −∞ ⇒ 0.
- Predict 1 if ŷ ≥ 0.5 (⇔ z ≥ 0), else 0. The threshold is a hyperparameter (lower it for disease screening where missing a positive is costly).
- P(y = 0) = 1 − ŷ.

## Decision boundary
The boundary is where **z = 0**. Example z = x₁ + x₂ − 3 → boundary x₁ + x₂ = 3; points with x₁ + x₂ ≥ 3 → class 1. Adding polynomial features (x₁², x₂², x₁x₂) gives curved boundaries (e.g. circle x₁² + x₂² = 1). The boundary depends on the parameters, not directly on the data.

### Worked example: z = −6 + 0.15·age (bought insurance?)
| age | z | σ(z) | class |
|---|---|---|---|
| 20 | −3 | 0.047 | 0 |
| 40 | 0 | 0.5 | 1 (boundary) |
| 60 | 3 | 0.953 | 1 |
Boundary: −6 + 0.15·age = 0 → age = 40.

## Loss: binary cross-entropy (log loss)
L(ŷ, y) = −[ y·log ŷ + (1 − y)·log(1 − ŷ) ]
- y = 1: L = −log ŷ (ŷ = 0.9 → 0.105, ŷ = 0.5 → 0.693, ŷ = 0.1 → 2.303 — confident and wrong is punished ~22×).
- y = 0: L = −log(1 − ŷ) (ŷ = 0.2 → 0.223).
- Cost J = average of L over m examples (example: losses 0.105, 0.223, 0.511 → J = 0.280).
- Squared error with a sigmoid gives a **non-convex** cost (local minima); cross-entropy is **convex**, from maximum likelihood.
- Gradient (same form as linear regression): ∂J/∂wⱼ = (1/m) Σ (ŷᵢ − yᵢ) xᵢⱼ.

## Multiclass
- **Softmax:** pₖ = e^{zₖ} / Σⱼ e^{zⱼ}. Example z = (2, 1, 0): e² = 7.389, e¹ = 2.718, e⁰ = 1, sum 11.107 → p = (0.665, 0.245, 0.090). Predict the largest. With 2 classes softmax = sigmoid.
- Categorical cross-entropy: L = −Σ yₖ log ŷₖ; one-hot y = (0,1,0), ŷ = (0.2,0.7,0.1) → L = −ln 0.7 = 0.357.
- Lab terms: binary, **multinomial** (≥3 unordered classes), **ordinal** (ordered classes: poor < average < good).

## Parameters vs hyperparameters
Learned: w, b. Chosen: λ (regularization), α (learning rate), threshold, max_iter, C in sklearn (C = 1/λ).

## Linear vs logistic regression
| | Linear | Logistic |
|---|---|---|
| task | regression | classification |
| output | any real number | probability → class |
| function | linear | sigmoid of linear |
| loss | MSE | cross-entropy |
| metrics | MAE, MSE, RMSE, R² | accuracy, precision, recall, F1 |

## Practice
1. w = (2, −1), b = −1, x = (1, 0.5). z = 2 − 0.5 − 1 = 0.5 → σ = 0.622 → class 1. Loss if y = 0: −ln(0.378) = 0.974.
2. Why can't the sigmoid output 1 exactly? e⁻ᶻ > 0 for every finite z.
3. How does lowering the threshold from 0.5 to 0.3 change precision/recall? More positives predicted → recall ↑, precision usually ↓.
