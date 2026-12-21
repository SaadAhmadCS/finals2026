"""
Association rules with mlxtend (pip install mlxtend): Apriori and FP-growth on the
lecture/past-paper basket, plus a hand-written ECLAT on the TID table from the papers.
"""
from itertools import combinations

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, fpgrowth, association_rules

transactions = [["Butter", "Jam", "Curd", "Eggs"],
                ["Butter", "Jam", "Curd"],
                ["Butter", "Eggs", "Milk"],
                ["Butter", "Jam", "Eggs", "Milk"],
                ["Jam", "Curd", "Milk", "Nuts"]]

te = TransactionEncoder()
onehot = pd.DataFrame(te.fit(transactions).transform(transactions), columns=te.columns_)
print("One-hot transactions:\n", onehot.astype(int))

for name, algo in [("Apriori", apriori), ("FP-growth", fpgrowth)]:
    freq = algo(onehot, min_support=0.5, use_colnames=True)   # 50% of 5 = 2.5 -> count 3
    print(f"\n{name} frequent itemsets (support >= 50%):\n", freq.sort_values("support", ascending=False))

# 0.6/0.8 is 0.7499999... in floating point, so a tiny tolerance keeps the exact-75% rules
rules = association_rules(freq, metric="confidence", min_threshold=0.75 - 1e-9)
print("\nRules with confidence >= 75%:\n", rules[["antecedents", "consequents", "support", "confidence", "lift"]])
print("\nRules with confidence > 75% (strict, as the exam says 'over 75%'):\n",
      rules[rules["confidence"] > 0.75 + 1e-9][["antecedents", "consequents", "confidence"]])


def eclat(tidsets, min_sup):
    """Depth-first ECLAT: support = size of the TID-set intersection."""
    result = {}

    def grow(prefix, items):
        for i, (item, tids) in enumerate(items):
            if len(tids) < min_sup:
                continue
            itemset = prefix + (item,)
            result[itemset] = sorted(tids)
            suffix = [(other, tids & otids) for other, otids in items[i + 1:]]
            grow(itemset, [(o, t) for o, t in suffix if len(t) >= min_sup])

    grow((), sorted(tidsets.items()))
    return result


tid = {"Bread": {1, 4, 5, 7, 8, 9}, "Butter": {1, 2, 3, 4, 6, 8, 9}, "Milk": {3, 5, 6, 7, 8, 9},
       "Coke": {2, 4}, "Jam": {1, 8}}
print("\nECLAT (min support 2):")
for itemset, tids in sorted(eclat(tid, 2).items(), key=lambda kv: (len(kv[0]), kv[0])):
    print(f"  {set(itemset)}: TIDs {tids} support {len(tids)}")
