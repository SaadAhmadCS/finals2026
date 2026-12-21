# 5. Linear Regression, Gradient Descent, Regularization (Lectures 8–10)

## Model
- Simple: ŷ = f(x) = wx + b (w = slope/weight, b = intercept/bias). Lab notation: Y = a + bX + u (a intercept, b slope, u residual).
- Multiple: ŷ = w₁x₁ + w₂x₂ + … + wₙxₙ + b. **wⱼ = change in ŷ for a one-unit increase in xⱼ, all other features held constant.**
- Slope sign: positive (y rises with x), negative (falls), near zero / scattered (weak or no linear relation).
- Intercept: predicted y when every x = 0.

## Residuals and cost
- Residual eᵢ = yᵢ − ŷᵢ (positive → model under-predicted; negative → over-predicted). Graphically: vertical distance from point to line.
- Squared-error cost: **J(w,b) = (1/2m) Σ (ŷᵢ − yᵢ)²**. Squaring removes sign cancellation, punishes big errors more, gives a bowl-shaped (convex) surface with one minimum.

## Closed-form least squares (use when asked to "fit" a line by hand)
w = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)²,  b = ȳ − w·x̄

### Worked example (lecture data: hours → marks)
| x | y | x − x̄ | y − ȳ | (x−x̄)(y−ȳ) | (x−x̄)² |
|---|---|---|---|---|---|
| 1 | 50 | −2 | −14 | 28 | 4 |
| 2 | 55 | −1 | −9 | 9 | 1 |
| 3 | 65 | 0 | 1 | 0 | 0 |
| 4 | 70 | 1 | 6 | 6 | 1 |
| 5 | 80 | 2 | 16 | 32 | 4 |
| | x̄ = 3, ȳ = 64 | | | **75** | **10** |

w = 75/10 = 7.5, b = 64 − 7.5·3 = 41.5 → **ŷ = 41.5 + 7.5x**. Interpretation: 0 hours → 41.5 marks; each extra hour → +7.5 marks.
Residuals +1, −1.5, +1, −1.5, +1 (sum 0). SSE = 7.5, J = 7.5/(2·5) = **0.75**. Predict x = 6 → 86.5.

### Predicting with a given equation (Terminal F24 Q2d): y = −2125 + 1.08x
| x | ŷ |
|---|---|
| 2005 | −2125 + 2165.4 = 40.40 |
| 2006 | 41.48 |
| 2007 | 42.56 |
| 2009 | 44.72 |
| 2013 | 49.04 |

## Assumptions of linear regression
Linearity; independence of examples/errors; homoscedasticity (constant residual spread); normally distributed residuals; (multiple regression) little multicollinearity.

## Gradient descent
Repeat until convergence (update w and b **simultaneously**):
- w := w − α · ∂J/∂w, with ∂J/∂w = (1/m) Σ (ŷᵢ − yᵢ) xᵢ
- b := b − α · ∂J/∂b, with ∂J/∂b = (1/m) Σ (ŷᵢ − yᵢ)

α = learning rate. Too large → overshoots, J oscillates or grows, may diverge. Too small → very slow. Good α → J falls every iteration (learning curve flattens = converged). Try 0.001, 0.01, 0.1, 1.

### Worked one-step example (lecture data): x = [1,2,3], y = [3,5,7], w = b = 0, α = 0.01
- ŷ = [0,0,0], errors ŷ − y = [−3, −5, −7]
- J = (9 + 25 + 49)/(2·3) = 83/6 = 13.83
- ∂J/∂w = (−3·1 − 5·2 − 7·3)/3 = −34/3 = −11.333
- ∂J/∂b = (−3 − 5 − 7)/3 = −5
- w = 0 − 0.01(−11.333) = **0.1133**, b = 0 − 0.01(−5) = **0.05**
- Iteration 2: w = 0.2204, b = 0.0972, J = 12.34; it converges to w = 2, b = 1 (true line y = 2x + 1).

### GD variants
| | Batch | Stochastic (SGD) | Mini-batch |
|---|---|---|---|
| data per update | all m | 1 example | small batch (32–128) |
| speed per update | slow | very fast | fast |
| path | smooth | noisy zig-zag | mostly smooth |
| use | small/medium data | huge/streaming | most deep learning |

Vocabulary: epoch = one pass over the data; iteration = one update; m = 1000, batch 100 → 10 iterations per epoch.

## Polynomial regression
Add features x², x³, … : ŷ = w₁x + w₂x² + w₃x³ + b. Still **linear in the weights**, so trained like linear regression. Degree too low → underfit; too high → overfit. Scale features (x³ gets huge).

## Regularization (Lecture 10)
Add a penalty on weight size so the model stays simple (b is not penalised):
- **Ridge (L2):** J = (1/2m)Σ(ŷ − y)² + (λ/2m) Σ wⱼ² — shrinks all weights smoothly, almost never exactly 0, keeps all features; spreads weight across correlated features.
- **Lasso (L1):** J = (1/2m)Σ(ŷ − y)² + (λ/2m)·Σ |wⱼ| (lecture writes λΣ|wⱼ|) — can drive weights **exactly to 0 → automatic feature selection**; picks one of correlated features. Reason: |w| keeps a constant pull to 0; the L1 region has corners on the axes.
- **Elastic Net:** mixes L1 and L2.
- λ = 0 → ordinary regression (overfitting risk); λ too large → all w ≈ 0, ŷ ≈ b (underfitting). λ is a hyperparameter tuned by validation/CV.

Lecture example (house price, λ = 10): no-reg weights 42.0, 18.3, −9.7 → Ridge 31.5, 12.1, −1.8 (shrunk, noisy feature kept) → Lasso 36.2, 6.4, **0.0** (noisy "distance to coffee shop" removed).

Numerical (lecture 15–16): two models with MSE = 1.0, λ = 0.1. X: w = (5, −4, 3), Σw² = 50 → J = 1 + 0.1·50 = 6.0. Y: w = (2, −1, 1), Σw² = 6 → J = 1.6 → regularizer prefers **Y**. (With L1: Σ|w| 12 vs 4 → J 2.2 vs 1.4.)

## Short questions
1. *Residual vs cost?* Residual is one example's error; cost aggregates all errors into one number.
2. *Why square errors?* Avoid cancellation, punish large errors, convex cost.
3. *α too large?* Cost oscillates/increases, no convergence.
4. *Negative coefficient in multiple regression?* Increasing that feature (others fixed) decreases the prediction (e.g. house age −2000 per year).
5. *Why is polynomial regression "linear"?* Linear in the parameters; only features are transformed.
6. *Does GD always find the global minimum?* For linear regression yes (convex bowl); not in general (neural networks).
