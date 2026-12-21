# 1. Machine Learning Basics (Lectures 1–2)

## Definitions
- **Machine learning:** a program learns from experience E on task T with performance P if P on T improves with E (Mitchell). Instead of hand-written rules, the model learns rules/parameters from data.
- **Feature (x):** an input variable. **Label/target (y):** what we predict. **Instance/example:** one row.
- **Model / hypothesis h:** the learned function x → ŷ. **Parameters** (w, b) are learned; **hyperparameters** (K in KNN, max_depth, λ, α, C, γ, number of hidden units) are chosen by us, usually with a validation set.

## Learning paradigms
| Paradigm | Data | Goal | Examples |
|---|---|---|---|
| Supervised | labelled (x, y) | learn x → y | classification (spam), regression (house price) |
| Unsupervised | only x | find structure | clustering (customer segments), association rules, PCA, anomaly detection |
| Semi-supervised | few labels + many unlabelled | use unlabelled data to help | web-page classification, medical images |
| Reinforcement | rewards from interacting | maximise cumulative reward | games, robots, RLHF |

**Classification vs regression:** classification predicts a discrete class (binary: 2 classes; multiclass: >2), regression predicts a continuous number.

## Types of learning (LWP lecture 2)
- **Inductive learning:** general rule from specific examples (all ML training). **Deductive:** apply a known general rule to a specific case.
- **Batch (offline) learning:** train on the whole dataset at once, retrain to update. **Online (incremental) learning:** update the model one example / mini-batch at a time as data streams in (good for streaming data, limited memory).
- **Instance-based learning:** store examples, compare new ones by similarity (KNN; "lazy"). **Model-based learning:** fit parameters of a model, then throw data away (linear regression, NN; "eager").
- **Parametric** (fixed number of parameters: linear/logistic regression) vs **non-parametric** (model grows with data: KNN, decision trees).

## ML workflow
Problem definition → data collection → EDA → cleaning (missing values, duplicates, outliers) → feature engineering (encoding, scaling) → train/validation/test split → train → evaluate → tune → deploy.

- **Training set:** fit parameters. **Validation set:** choose hyperparameters/model. **Test set:** report final performance once. Typical 60/20/20 or 70/15/15 or 80/20 (train/test).
- **Generalization:** performance on unseen data. Gap = E_test − E_train.

## Challenges in ML
Insufficient or non-representative data, poor-quality data (noise, missing values), irrelevant features, overfitting, underfitting, class imbalance, high dimensionality (curse of dimensionality), computational cost, interpretability.

## Bias–variance vocabulary (detailed in file 08)
- **Underfitting = high bias:** model too simple; train and test error both high.
- **Overfitting = high variance:** model too complex, memorises noise; train error low, test error high.

## Short-answer questions (2–3 marks)
1. *Difference between supervised and unsupervised learning?* Supervised uses labelled data to learn a mapping to y; unsupervised has no labels and finds structure (clusters, rules).
2. *Why is KNN called lazy?* It does no work at training time (just stores data); all computation happens at prediction.
3. *Parameter vs hyperparameter?* Parameters are learned from data by the algorithm (weights); hyperparameters are set before training and tuned on validation data.
4. *Why do we need a separate test set?* Tuning on test data leaks information and gives an optimistic estimate; the test set must stay unseen to estimate real-world performance.
5. *Online vs batch learning?* Batch trains on all data at once; online updates incrementally with each new example.
