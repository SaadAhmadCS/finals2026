# 05 — Hashing (the "OR" option in Q4)

Exam: Q4 alternative in Fall 2025 and Spring 2026 finals (7 marks): table size 7, h(k) = k mod 7, build the table for (1) separate chaining, (2) linear probing, (3) double hashing with h'(k) = 5 − (k mod 5).

If you are faster at hashing than heap sort, pick this option: it is pure arithmetic.

## 1. Definitions
- **Hash table:** array of m slots; a **hash function** h(k) maps a key to a slot 0..m−1. Average O(1) search/insert/delete.
- **Collision:** two keys hash to the same slot.
- **Load factor** α = n / m (keys / slots).
- **Division method:** h(k) = k mod m (choose m prime, not a power of 2).
- **Multiplication method:** h(k) = ⌊m (kA mod 1)⌋, 0 < A < 1 (Knuth: A ≈ 0.618).

## 2. Collision resolution

| Method | Rule | Notes |
|---|---|---|
| **Separate chaining** | each slot holds a linked list; insert at the end (or head) of the list in slot h(k) | α can exceed 1; expected search Θ(1 + α) |
| **Linear probing** | try h(k), h(k)+1, h(k)+2, … (mod m) | simple; causes **primary clustering** |
| **Quadratic probing** | try h(k) + c₁i + c₂i² (mod m) | avoids primary, has secondary clustering |
| **Double hashing** | try (h(k) + i·h'(k)) mod m for i = 0, 1, 2, … | best open addressing; h'(k) must never be 0 |

Open addressing needs α ≤ 1. Expected probes for unsuccessful search ≈ 1/(1 − α).

**How to write the answer:** for every key write h(k), and for probing show the sequence of slots tried. Then draw the final table.

---

## ★ Spring 2026 Q4 (OR): m = 7, keys 23, 41, 14, 66, 29, 7, 52 (in order)

h(k) = k mod 7: 23→2, 41→6, 14→0, 66→3, 29→1, 7→0, 52→3

### 1. Separate chaining
```
0: 14 → 7
1: 29
2: 23
3: 66 → 52
4: –
5: –
6: 41
```

### 2. Linear probing
| Key | h(k) | Slots tried | Placed at |
|---|---|---|---|
| 23 | 2 | 2 | 2 |
| 41 | 6 | 6 | 6 |
| 14 | 0 | 0 | 0 |
| 66 | 3 | 3 | 3 |
| 29 | 1 | 1 | 1 |
| 7 | 0 | 0✗ 1✗ 2✗ 3✗ 4 | **4** |
| 52 | 3 | 3✗ 4✗ 5 | **5** |

Table: `[0]14 [1]29 [2]23 [3]66 [4]7 [5]52 [6]41`

### 3. Double hashing, h'(k) = 5 − (k mod 5), probe (h(k) + i·h'(k)) mod 7
| Key | h(k) | h'(k) | Slots tried | Placed at |
|---|---|---|---|---|
| 23 | 2 | 5 − 3 = 2 | 2 | 2 |
| 41 | 6 | 5 − 1 = 4 | 6 | 6 |
| 14 | 0 | 5 − 4 = 1 | 0 | 0 |
| 66 | 3 | 5 − 1 = 4 | 3 | 3 |
| 29 | 1 | 5 − 4 = 1 | 1 | 1 |
| 7 | 0 | 5 − 2 = 3 | i=0→0✗, i=1→3✗, i=2→6✗, i=3→9 mod 7=2✗, i=4→12 mod 7=5 | **5** |
| 52 | 3 | 5 − 2 = 3 | i=0→3✗, 1→6✗, 2→9 mod 7=2✗, 3→12 mod 7=5✗, 4→15 mod 7=1✗, 5→18 mod 7=4 | **4** |

Table: `[0]14 [1]29 [2]23 [3]66 [4]52 [5]7 [6]41`

---

## ★ Fall 2025 Q4 (OR): m = 7, keys 19, 26, 13, 48, 17

h(k) = k mod 7: 19→5, 26→5, 13→6, 48→6, 17→3

### 1. Separate chaining
```
0: –   1: –   2: –
3: 17
4: –
5: 19 → 26
6: 13 → 48
```

### 2. Linear probing
| Key | h | Tried | Slot |
|---|---|---|---|
| 19 | 5 | 5 | 5 |
| 26 | 5 | 5✗ 6 | 6 |
| 13 | 6 | 6✗ 0 | 0 |
| 48 | 6 | 6✗ 0✗ 1 | 1 |
| 17 | 3 | 3 | 3 |

Table: `[0]13 [1]48 [2]– [3]17 [4]– [5]19 [6]26`

### 3. Double hashing, h'(k) = 5 − (k mod 5)
| Key | h | h' | Tried | Slot |
|---|---|---|---|---|
| 19 | 5 | 5 − 4 = 1 | 5 | 5 |
| 26 | 5 | 5 − 1 = 4 | 5✗, (5+4) mod 7 = 2 | 2 |
| 13 | 6 | 5 − 3 = 2 | 6 | 6 |
| 48 | 6 | 5 − 3 = 2 | 6✗, (6+2) mod 7 = 1 | 1 |
| 17 | 3 | 5 − 2 = 3 | 3 | 3 |

Table: `[0]– [1]48 [2]26 [3]17 [4]– [5]19 [6]13`

---

## Practice (solution in [practice-problems.md](practice-problems.md))
m = 11, h(k) = k mod 11, keys 22, 1, 13, 11, 24, 33, 18, 42, 31; double hashing h'(k) = 7 − (k mod 7).
