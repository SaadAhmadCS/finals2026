# 7. Artificial Neural Networks (Lectures 12–13)

## Neuron
z = Σ wᵢxᵢ + b = wᵀx + b,  a = g(z) (activation). Biological analogy: dendrites = inputs, synapse strength = weights, cell body = weighted sum, firing threshold = activation, axon = output.
Worked: x = (2, 3), w = (0.5, −1), b = 1 → z = 1 − 3 + 1 = −1 → step 0, sigmoid 0.269, tanh −0.762, ReLU 0. (If b = 3, z = 1.)

## Perceptron (Rosenblatt 1958)
ŷ = 1 if z ≥ 0 else 0. One perceptron = one straight line, so it solves linearly separable problems only.

| Gate | w₁ | w₂ | b |
|---|---|---|---|
| AND | 1 | 1 | −1.5 |
| OR | 1 | 1 | −0.5 |
| NAND | −1 | −1 | 1.5 |
| NOR | −1 | −1 | 0.5 |
| NOT | −1 | – | 0.5 |
| XOR | impossible with one perceptron | | |

AND check: (1,1): z = 1 + 1 − 1.5 = 0.5 ≥ 0 → 1; (0,1): −0.5 → 0. ✓

### Perceptron learning rule
wᵢ ← wᵢ + η(y − ŷ)xᵢ, b ← b + η(y − ŷ). Weights change only on mistakes.
OR gate, η = 1, start (w₁, w₂, b) = (0, 0, 0):
| Epoch | x | before | z | ŷ | y | after |
|---|---|---|---|---|---|---|
| 1 | (0,0) | (0,0,0) | 0 | 1 | 0 | (0,0,−1) |
| 1 | (0,1) | (0,0,−1) | −1 | 0 | 1 | (0,1,0) |
| 2 | (0,0) | (0,1,0) | 0 | 1 | 0 | (0,1,−1) |
| 2 | (1,0) | (0,1,−1) | −1 | 0 | 1 | (1,1,0) |
| 3 | (0,0) | (1,1,0) | 0 | 1 | 0 | (1,1,−1) |
Epoch 4: no errors → **w = (1, 1), b = −1**.

## MLP solves XOR
h₁ = OR(x₁,x₂), h₂ = NAND(x₁,x₂), ŷ = AND(h₁,h₂).
| x₁ | x₂ | h₁ | h₂ | ŷ |
|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 | 0 |
Hidden layers create new features and combine lines into non-linear regions (pixels → edges → shapes → digits).

## Why non-linear activations
Without them layers collapse into one linear layer: a⁽²⁾ = w₂(w₁x + b₁) + b₂ = (w₂w₁)x + (w₂b₁ + b₂). Numeric: w₁=2, b₁=1, w₂=3, b₂=−1 → 6x + 2.

## Activation functions
| Function | Formula | Range | Derivative | Use | Problem |
|---|---|---|---|---|---|
| Sigmoid | 1/(1+e⁻ᶻ) | (0,1) | σ(1−σ) | binary output | saturates → vanishing gradient |
| Tanh | (eᶻ−e⁻ᶻ)/(eᶻ+e⁻ᶻ) | (−1,1) | 1 − tanh² | hidden, zero-centred | saturates |
| ReLU | max(0,z) | [0,∞) | 1 if z>0 else 0 | default hidden | dying ReLU |
| Softmax | e^{zₖ}/Σe^{zⱼ} | each (0,1), sum 1 | – | multiclass output | output layer only |
Values: σ(2) = 0.881, tanh(2) = 0.964, softmax(2,1,0) = (0.665, 0.245, 0.090).

## Architecture and parameter count
W⁽ˡ⁾ has shape n⁽ˡ⁾ × n⁽ˡ⁻¹⁾. Parameters per layer = inputs × outputs + outputs (biases).
- 2-2-1: 4 + 2 + 2 + 1 = **9**
- 3-4-1: 12 + 4 + 4 + 1 = **21**
- 784-128-10: 100,480 + 1,290 = **101,770**
- 4-8-3 (Iris): 32 + 8 + 24 + 3 = **67**

## Loss choice
| Task | Output activation | Loss |
|---|---|---|
| Regression | linear | MSE |
| Binary | sigmoid | binary cross-entropy |
| Multiclass | softmax | categorical cross-entropy |
Loss L = one example; cost J = average over examples.

## Forward + backward pass — the lecture's 2-2-1 example (learn this one)
Input x = (1, 2), target y = 1, hidden ReLU, output sigmoid, BCE loss, α = 0.5.
W⁽¹⁾ = [[0.5, 0.25], [−0.5, 0.5]], b⁽¹⁾ = (0, 0); w⁽²⁾ = (0.8, −0.4), b⁽²⁾ = 0.1.

**Forward**
- z₁⁽¹⁾ = 0.5·1 + 0.25·2 + 0 = 1.0 → a₁ = ReLU = 1.0
- z₂⁽¹⁾ = −0.5·1 + 0.5·2 + 0 = 0.5 → a₂ = 0.5
- z⁽²⁾ = 0.8·1.0 + (−0.4)·0.5 + 0.1 = 0.7 → ŷ = σ(0.7) = **0.668**
- L = −ln(0.668) = **0.403**

**Backward** (sigmoid + BCE gives δ⁽²⁾ = ŷ − y)
- δ⁽²⁾ = 0.668 − 1 = −0.332
- ∂L/∂w₁⁽²⁾ = δ⁽²⁾·a₁ = −0.332; ∂L/∂w₂⁽²⁾ = δ⁽²⁾·a₂ = −0.166; ∂L/∂b⁽²⁾ = −0.332
- Hidden error δⱼ⁽¹⁾ = wⱼ⁽²⁾·δ⁽²⁾·g′(zⱼ⁽¹⁾), ReLU g′ = 1 for z > 0:
  - δ₁⁽¹⁾ = 0.8·(−0.332)·1 = −0.265
  - δ₂⁽¹⁾ = −0.4·(−0.332)·1 = +0.133
- ∂L/∂Wⱼᵢ⁽¹⁾ = δⱼ⁽¹⁾·xᵢ:
| | ∂/∂W·1 (x₁=1) | ∂/∂W·2 (x₂=2) | ∂/∂b |
|---|---|---|---|
| h₁ | −0.265 | −0.531 | −0.265 |
| h₂ | 0.133 | 0.265 | 0.133 |

**Update** θ ← θ − α·∂L/∂θ
| param | old | grad | new |
|---|---|---|---|
| w₁⁽²⁾ | 0.8 | −0.332 | 0.966 |
| w₂⁽²⁾ | −0.4 | −0.166 | −0.317 |
| b⁽²⁾ | 0.1 | −0.332 | 0.266 |
| W₁₁ | 0.5 | −0.265 | 0.633 |
| W₁₂ | 0.25 | −0.531 | 0.515 |
| b₁ | 0 | −0.265 | 0.133 |
| W₂₁ | −0.5 | 0.133 | −0.566 |
| W₂₂ | 0.5 | 0.265 | 0.367 |
| b₂ | 0 | 0.133 | −0.066 |
New forward pass: ŷ = 0.877, L = 0.131 (was 0.403). One step already reduced the loss.

Key facts: if a ReLU unit had z ≤ 0, its g′ = 0 so all its incoming gradients are 0 ("dead" for that example). A negative gradient makes the weight **increase** (w − α·(negative)). Backprop is efficient because each layer's δ is reused by the layer before (one backward sweep ≈ cost of one forward pass). Backprop computes gradients; the optimizer (GD/SGD/Adam) applies the update.

## Training vocabulary
Epoch, batch, iteration, learning rate, optimizer (SGD; **Adam** = momentum + adaptive per-parameter learning rates, the usual default), early stopping, dropout.

## Overfitting in NNs
Fixes: more data, smaller network, L2 regularization, **dropout** (randomly zero hidden units with probability p during training; inverted dropout scales kept units by 1/(1−p): h = (2,4,6,8), mask (0,1,0,1), p = 0.5 → (0,8,0,16); all units on at test time), **early stopping** (stop when validation loss stops improving for `patience` epochs, restore best weights).

## Short questions
1. Why can't one perceptron learn XOR? XOR is not linearly separable; a perceptron draws one line.
2. Role of bias? Shifts the activation threshold so the boundary need not pass through the origin.
3. Why compute the hidden layer before the output layer? The output's inputs are the hidden activations.
4. What does softmax guarantee? Outputs positive and summing to 1.
5. Sigmoid vs ReLU in hidden layers? ReLU avoids saturation/vanishing gradients and is cheap; sigmoid saturates.
