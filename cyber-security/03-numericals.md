# Cyber Security numericals, worked step by step

This course has few numericals, but they are easy marks: **quantitative risk** came in the Spring 2026 final (10 marks), and **RSA, Diffie–Hellman, Caesar and hashing** came in the lab mid. Every answer below was checked by running it.

---

## 1. Quantitative risk

### Formulas
- Course formula: **Risk (expected annual loss) = Probability per year × Asset value**
- Long form: **SLE = AV × EF** (single loss expectancy = asset value × exposure factor)
- **ALE = SLE × ARO** (annualised loss expectancy = SLE × annual rate of occurrence)
- **Control is worth it if annual cost of control < reduction in ALE.**
- Strategies: **avoid, limit (mitigate/reduce), transfer, accept**.

### Example 1 (past final, Spring 2026)
Database value $10,000,000; probability of successful ransomware 5% per year; backup-and-recovery control costs $300,000 per year.
- Risk = 0.05 × 10,000,000 = **$500,000 per year**.
- Control $300,000 < $500,000 → **limit/mitigate** (implement the control). Net benefit ≈ $200,000/year (if the control removes most of the risk).
- Other strategy: **transfer** (cyber insurance) or avoid.

### Example 2
A web server is worth $200,000. A defacement/DoS incident destroys 30% of its value (EF = 0.3). It happens about 3 times a year.
- SLE = 200,000 × 0.3 = **$60,000**
- ALE = 60,000 × 3 = **$180,000 per year**
- A WAF + DDoS protection costs $50,000/year and cuts ARO to 0.5 → new ALE = 60,000 × 0.5 = $30,000.
- Value of control = 180,000 − 30,000 − 50,000 = **$100,000/year saved** → buy it (mitigate).

### Example 3 (when to accept)
Laptop worth $1,500, probability of theft 10%/year → risk = $150/year. A tracking-and-insurance service costs $400/year → cost > expected loss → **accept** (or use a cheaper control like a cable lock).

### Example 4 (choose a strategy)
Asset $4,000,000, probability 25% → risk $1,000,000/year. Control A costs $1.2M/year, insurance premium $250,000/year covering losses.
- Control A costs more than the risk → not worth it.
- Insurance $250,000 < $1,000,000 → **transfer** is the sensible choice (plus cheap basic controls).

---

## 2. RSA (lab mid Q10, and the lab 4 manual)

Steps: choose primes p, q → n = p·q → φ(n) = (p−1)(q−1) → choose e with 1 < e < φ(n) and gcd(e, φ(n)) = 1 → d = e⁻¹ mod φ(n) (so e·d ≡ 1 mod φ(n)) → public key (n, e), private key (n, d) → encrypt **c = mᵉ mod n**, decrypt **m = cᵈ mod n**.

### Worked: p = 17, q = 13, e = 5, m = 10
- n = 17 × 13 = **221**
- φ(n) = 16 × 12 = **192**
- gcd(5, 192) = 1, so e = 5 is valid.
- d: need 5d ≡ 1 (mod 192). 5 × 77 = 385 = 2 × 192 + 1 → **d = 77**
  - Extended Euclid: 192 = 38·5 + 2; 5 = 2·2 + 1 → 1 = 5 − 2·2 = 5 − 2(192 − 38·5) = 77·5 − 2·192 → d = 77.
- Public key **(221, 5)**, private key **(221, 77)**
- Encrypt m = 10: c = 10⁵ mod 221 = 100000 mod 221. 221 × 452 = 99,892 → 100,000 − 99,892 = **c = 108**
  - Faster by hand: 10² = 100; 10⁴ = 100² = 10000 mod 221 = 10000 − 221×45 = 10000 − 9945 = 55; 10⁵ = 55 × 10 = 550 mod 221 = 550 − 442 = **108**.
- Decrypt: 108⁷⁷ mod 221 = **10** ✔

> **Warning:** the lab 4 manual's own example prints d = 29 and ciphertext 82 for this exact question. Both are wrong (5 × 29 = 145, and 145 mod 192 ≠ 1). Use **d = 77, c = 108**, and show the check 5 × 77 mod 192 = 1.

### More practice (answers)
| p | q | e | m | n | φ(n) | d | c |
|---|---|---|---|---|---|---|---|
| 3 | 11 | 7 | 2 | 33 | 20 | 3 | 29 |
| 5 | 11 | 3 | 9 | 55 | 40 | 27 | 14 |
| 17 | 13 | 5 | 10 | 221 | 192 | 77 | 108 |

Check the first row: 2⁷ = 128, 128 mod 33 = 128 − 99 = 29. Decrypt 29³ = 24389 mod 33 = 2 ✔.

---

## 3. Diffie–Hellman key exchange (lab 7)

Public: prime **P** and generator/base **G**. Alice picks secret a, Bob picks secret b.
- Alice sends **A = Gᵃ mod P**; Bob sends **B = Gᵇ mod P**.
- Alice computes **K = Bᵃ mod P**; Bob computes **K = Aᵇ mod P**. Both equal **Gᵃᵇ mod P**.
- Security rests on the **discrete logarithm problem** (hard to get a from A). DH alone has **no authentication**, so it is open to a man-in-the-middle; fix with signatures/certificates (authenticated DH).

### Worked: G = 9, P = 23, a = 14, b = 15 (values from the lab script)
- A = 9¹⁴ mod 23. 9² = 81 mod 23 = 12; 9⁴ = 12² = 144 mod 23 = 6; 9⁸ = 36 mod 23 = 13; 9¹⁴ = 9⁸·9⁴·9² = 13·6·12 = 936 mod 23 = **16**
- B = 9¹⁵ mod 23 = 9¹⁴ · 9 = 16 · 9 = 144 mod 23 = **6**
- Alice: K = 6¹⁴ mod 23 = **9**; Bob: K = 16¹⁵ mod 23 = **9** ✔ shared key = 9

| G | P | a | b | A | B | Shared key |
|---|---|---|---|---|---|---|
| 9 | 23 | 14 | 15 | 16 | 6 | 9 |
| 2 | 19 | 14 | 15 | 6 | 12 | 11 |
| 5 | 23 | 6 | 15 | 8 | 19 | 2 |
| 19 | 67 | 14 | 15 | 55 | 40 | 15 |

(Lab point: computing `G**n % P` directly in JavaScript gives a **wrong** answer for 19¹⁵ mod 67 (65 instead of 40) because the number is bigger than 2⁵³. Use modular exponentiation with BigInt; see `lab/dh.js`.)

---

## 4. Classical ciphers (lab 3, lab mid Q8)

### Caesar / shift cipher
- Encrypt: C = (P + k) mod 26; decrypt: P = (C − k) mod 26 (A = 0 … Z = 25).
- Lab mid: decrypt "**Wkh vhfuhw lv vdih**" with k = 3 → shift each letter back 3 → "**The secret is safe**".
- "ATTACK AT DAWN", k = 3 → "**DWWDFN DW GDZQ**".
- "CYBER SECURITY", k = 7 → "**JFILY ZLJBYPAF**".
- Why insecure: only **25 possible keys** (brute force in seconds), and letter frequencies are preserved, so **frequency analysis** (E, T, A, O most common in English) breaks it even without trying keys.

### Monoalphabetic substitution
Each letter maps to another letter through a scrambled alphabet: 26! ≈ 4 × 10²⁶ keys, but still broken by frequency analysis.

### Columnar transposition (letters are rearranged, not replaced)
Plaintext "WEAREDISCOVERED", key 4312 (write in rows of 4, read columns in key order 1, 2, 3, 4):
```
key:  4 3 1 2
      W E A R
      E D I S
      C O V E
      R E D X   (X = padding)
```
Column with key 1 = A I V D, key 2 = R S E X, key 3 = E D O E, key 4 = W E C R → ciphertext **AIVD RSEX EDOE WECR**. Decrypt by writing the ciphertext back into columns in key order and reading the rows.

---

## 5. Hashing facts with numbers
- MD5 = 128 bits (32 hex chars); SHA-1 = 160 bits (40 hex); **SHA-256 = 256 bits (64 hex)**; SHA-512 = 512 bits (128 hex).
- Avalanche effect (lab 5, verified): SHA-256("Peace be upon you. How are you?") = `cb767855…44777eb9`; adding a few words gives a completely different hash `ada5ee21…dad5a522`.
- "hello" → SHA-256 `2cf24dba…938b9824`; "Hello" → `185f8db3…26381969`: one capital letter changes everything.
- Collision: two different inputs with the same hash. **MD5 collisions can be produced in seconds**, so MD5 must not be used for signatures or certificates (lab mid Q5).

---

## 6. Password keyspace and brute-force time
Keyspace = (character set size)^(length).
| Policy | Keyspace |
|---|---|
| 6 lowercase letters | 26⁶ ≈ 3.1 × 10⁸ (cracked in under 1 second at 10⁹ guesses/s) |
| 8 lowercase | 26⁸ ≈ 2.1 × 10¹¹ |
| 8 chars, all 95 printable | 95⁸ ≈ 6.6 × 10¹⁵ (≈ 7.7 days at 10¹⁰ guesses/s) |
| 12 chars, letters + digits (62) | 62¹² ≈ 3.2 × 10²¹ |

Length helps more than complexity: each extra character multiplies the keyspace by the set size. Average time to find a password = half the keyspace ÷ guesses per second. Salting stops **rainbow tables** (precomputed hashes), not slow brute force; slow hashes (bcrypt, Argon2) slow every guess.

Hashcat mask from the lab mid: one uppercase + four lowercase + one digit = `?u?l?l?l?l?d` → keyspace 26 × 26⁴ × 10 = **118,813,760**.

---

## 7. Biometric error rates (NSCT MCQ)
- **FAR** (False Acceptance Rate) = impostors accepted ÷ impostor attempts. Security failure (type II error).
- **FRR** (False Rejection Rate) = genuine users rejected ÷ genuine attempts. Convenience failure (type I error).
- **CER / EER** (Crossover/Equal Error Rate): the point where FAR = FRR. **Lower CER = more accurate system.**
- Example: 1,000 impostor attempts, 20 accepted → FAR = 2%. 500 genuine attempts, 15 rejected → FRR = 3%.

## 8. Port knocking (older deck)
With k knocks on 65,536 possible ports, combinations = 65536ᵏ. For k = 3: 65536³ ≈ **2.8 × 10¹⁴**.
