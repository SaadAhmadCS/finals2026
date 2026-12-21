# ML Formula Sheet (one page)

**Distances** Euclid √Σ(pᵢ−qᵢ)² · Manhattan Σ|pᵢ−qᵢ| · Chebyshev max|pᵢ−qᵢ| · Minkowski (Σ|pᵢ−qᵢ|ᵖ)^{1/p}
**Scaling** z = (x−μ)/σ · min-max (x−min)/(max−min)

**KNN** vote of K nearest · regression ŷ = Σyᵢ/K · weighted ŷ = Σwᵢyᵢ/Σwᵢ, wᵢ = 1/dᵢ

**Entropy** −Σpⱼlog₂pⱼ (max log₂k) · **Gini** 1−Σpⱼ² (max 1−1/k) · **Gain** E(S) − Σ(|Sᵥ|/|S|)E(Sᵥ)
Two-class entropies: 1/1 1.000 · 1/2 0.918 · 1/3 0.811 · 1/4 0.722 · 2/3 0.971 · 3/4 0.985 · 9/5 0.940 · 6/1 0.592 · 5/3 0.954

**Bayes** P(c|x) = P(x|c)P(c)/P(x) · Naive: P(c|X) ∝ P(c)ΠP(xᵢ|c) · Laplace (count+1)/(N_c+|V|)
Gaussian NB: (1/√(2πσ²))·exp(−(x−μ)²/2σ²)

**Linear regression** ŷ = wx + b · w = Σ(x−x̄)(y−ȳ)/Σ(x−x̄)² · b = ȳ − wx̄ · J = (1/2m)Σ(ŷ−y)²
**Gradient descent** w := w − α(1/m)Σ(ŷ−y)x · b := b − α(1/m)Σ(ŷ−y)
**Ridge** J + λΣw² · **Lasso** J + λΣ|w| (λ → 0 overfit, λ → ∞ underfit)

**Logistic** z = w·x + b · σ(z) = 1/(1+e⁻ᶻ) · class 1 if z ≥ 0 · BCE −[y ln ŷ + (1−y)ln(1−ŷ)]
**Softmax** pₖ = e^{zₖ}/Σe^{zⱼ} · categorical CE −Σyₖ ln ŷₖ

**Neuron** z = Σwᵢxᵢ + b, a = g(z) · ReLU max(0,z) · σ′ = σ(1−σ) · tanh′ = 1−tanh²
**Perceptron rule** w ← w + η(y−ŷ)x, b ← b + η(y−ŷ)
**Backprop (sigmoid+BCE)** δ_out = ŷ−y · ∂L/∂w = δ·a_prev · δ_hidden = w·δ_out·g′(z) · θ ← θ − α∂L/∂θ
**Params per layer** n_in·n_out + n_out

**Confusion** Acc (TP+TN)/N · P TP/(TP+FP) · R TP/(TP+FN) · Spec TN/(TN+FP) · F1 2PR/(P+R) · FPR 1−Spec
**Regression** MAE (1/n)Σ|e| · MSE (1/n)Σe² · RMSE √MSE · R² 1 − Σ(y−ŷ)²/Σ(y−ȳ)²
**CV** CV_k = (1/k)ΣEᵢ · LOOCV k = N · leave-p-out C(N,p) · bias² + variance + noise

**SVM** w·x + b = 0 · margin 2/‖w‖ · hard: min ½‖w‖², yᵢ(w·xᵢ+b) ≥ 1 · soft: + CΣξᵢ · distance |w·x+b|/‖w‖
Hand method: Σⱼ αⱼ(s̃ⱼ·s̃ᵢ) = yᵢ, w̃ = Σαⱼs̃ⱼ (last entry = b)
Kernels: linear x·z · poly (x·z + r)ᵈ · RBF exp(−γ‖x−z‖²)

**K-means** J = ΣΣ‖x−μₖ‖², μₖ = mean · assign → update → repeat · K-means++ P(x) ∝ D(x)²
**Silhouette** s = (b−a)/max(a,b)
**Linkage** single min · complete max · average mean
**DBSCAN** core: ≥ MinPts within ε (incl. itself) · border: near a core · noise: neither
**PCA** covariance → eigenvectors → explained variance λᵢ/Σλ

**Association** support = count(X∪Y)/N · confidence = count(X∪Y)/count(X) · lift = conf/support(Y)
"over 75%" ⇒ conf > 0.75 (0.75 fails) · Apriori: subsets of frequent sets are frequent
FP-growth: sort by support, build tree, mine from least frequent via conditional pattern bases · ECLAT: support = |TID-set intersection|

**RL** G = Σγᵏr · V*(s) = maxₐ[R + γΣP V*(s′)] · Q(s,a) ← Q + α[r + γ max Q(s′,·) − Q] · ε-greedy: P(greedy) = 1−ε+ε/|A|
**Ensembles** hard voting = mode · averaging = mean · bagging ↓variance · boosting ↓bias
