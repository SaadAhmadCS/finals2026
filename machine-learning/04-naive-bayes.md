# 4. Naive Bayes (Lecture 7)

## Probability you need
- Conditional probability: P(A|B) = P(A∩B)/P(B). Example: P(Queen | Spade) = 1/13; P(Teacher | Male) = 12/60 = 0.2 from a contingency table.
- **Bayes' theorem:** P(c|x) = P(x|c)·P(c) / P(x)
  - posterior P(c|x): what we want; likelihood P(x|c); prior P(c); evidence P(x) (same for every class, so it can be dropped when comparing).

## Naive assumption
Features are conditionally independent given the class:
P(x₁,…,xₙ | c) = Π P(xᵢ | c), so **P(c | X) ∝ P(c) · Π P(xᵢ | c)**. Predict the class with the largest score (argmax). Turns one hard joint estimate into n easy counts.

## Five-step process
1. Priors P(c) = count(c)/N. 2. Likelihoods P(xᵢ|c) for each needed feature value. 3. Laplace smoothing if any count is 0. 4. Multiply prior × likelihoods per class. 5. Pick the largest (optionally normalise: P(c|X) = score_c / Σ scores).

## Laplace (add-one) smoothing
P(xᵢ|c) = (count(xᵢ, c) + 1) / (count(c) + |V|)
- Text: count(c) = total words in class c, |V| = vocabulary size.
- Categorical attribute: |V| = number of distinct values of that attribute, count(c) = rows of class c.
Without it one unseen value gives probability 0 and wipes out the whole product.

## Worked example 1 (lecture) — text, "a very close game"
| Doc | Text | Class |
|---|---|---|
| D1 | a great game | Sports |
| D2 | the election was over | Election |
| D3 | very clean match | Sports |
| D4 | a clean but forgettable game | Sports |
| D5 | it was a close election | Election |

Priors: P(S) = 3/5 = 0.6, P(E) = 2/5 = 0.4. Sports has 11 words, Election 9, vocabulary 14.

| word | P(w\|Sports) | P(w\|Election) |
|---|---|---|
| a | (2+1)/(11+14) = 0.12 | (1+1)/(9+14) = 0.087 |
| very | (1+1)/25 = 0.08 | (0+1)/23 = 0.043 |
| close | (0+1)/25 = 0.04 | (1+1)/23 = 0.087 |
| game | (2+1)/25 = 0.12 | (0+1)/23 = 0.043 |

Sports: 0.6 × 0.12 × 0.08 × 0.04 × 0.12 = **2.76 × 10⁻⁵**
Election: 0.4 × 0.087 × 0.043 × 0.087 × 0.043 = **5.7 × 10⁻⁶** (the slide rounds to 0.09/0.04 and gets 5.2 × 10⁻⁶)
→ **Sports** (about 5× more likely).

## Worked example 2 (lecture) — buys_computer
X = (age ≤ 30, income = medium, student = yes, credit = fair), 14 records: 9 yes, 5 no.
| | yes | no |
|---|---|---|
| prior | 9/14 = 0.643 | 5/14 = 0.357 |
| age ≤ 30 | 2/9 = 0.222 | 3/5 = 0.6 |
| income medium | 4/9 = 0.444 | 2/5 = 0.4 |
| student yes | 6/9 = 0.667 | 1/5 = 0.2 |
| credit fair | 6/9 = 0.667 | 2/5 = 0.4 |

P(X|yes) = 0.222·0.444·0.667·0.667 = 0.044 → × 0.643 = **0.028**
P(X|no) = 0.6·0.4·0.2·0.4 = 0.019 → × 0.357 = **0.0069**
→ **buys_computer = yes**; normalised P(yes|X) = 0.028/(0.028+0.0069) ≈ 0.80.
(The slide uses 0.777 for 6/9 and gets 0.0328 and 0.0067; same decision.)

## Worked example 3 (lecture) — zero-probability problem
Customer risk classes I/II/III, X = (Owns home = yes, Married = no, Gender = male, Employed = yes, Credit = A). Priors 0.3, 0.3, 0.4.
- Class I: 1/3·1·**0**·1·2/3 = 0
- Class II: 2/3·2/3·1·1/3·1/3 = 4/81 → ×0.3 = 0.0148
- Class III: 1/2·**0**·0·1·1/2 = 0
→ **Class II**. Two classes became 0 because of unseen values; with Laplace smoothing they get small non-zero scores instead.

## Gaussian Naive Bayes (continuous features, used in lab 6 on Iris)
P(xᵢ|c) = (1/√(2πσ²_c)) · exp(−(xᵢ − μ_c)² / (2σ²_c)), with μ_c and σ_c the mean and std of that feature in class c.
Example: class "Healthy" ages 25, 30 → μ = 27.5, σ² = 6.25 (population) ; query age 28 → density = (1/√(2π·6.25))·e^(−0.25/12.5) = 0.160·0.980 = 0.157.

## Variants
| Variant | Features | Use |
|---|---|---|
| Gaussian | continuous | measurements (Iris) |
| Multinomial | counts | text word counts (SMS spam, IMDB) |
| Bernoulli | binary 0/1 | word present/absent |
| Categorical | categories | gender, colour, weather |

## Pros / cons
+ very fast, needs little data, handles many features and multiclass, strong text baseline.
− independence rarely true, zero-frequency problem needs smoothing, probability estimates poorly calibrated, correlated features double-count evidence.

## Practice
Spam (S) vs Ham (H), 4 emails: S: "free offer", "free money"; H: "meeting today", "offer meeting". Classify "free meeting" with Laplace.
Vocabulary {free, offer, money, meeting, today} = 5. S words = 4, H words = 4. Priors 0.5 each.
- S: P(free|S) = (2+1)/(4+5) = 3/9, P(meeting|S) = (0+1)/9 = 1/9 → 0.5·(3/9)(1/9) = 0.0185
- H: P(free|H) = 1/9, P(meeting|H) = (2+1)/9 = 3/9 → 0.5·(1/9)(3/9) = 0.0185
→ a tie; with these counts the evidence is balanced (say so, and pick by prior or more features).
