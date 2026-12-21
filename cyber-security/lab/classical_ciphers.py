"""Lab 3 helper: Caesar, brute force, frequency analysis, columnar transposition.
Run: python3 classical_ciphers.py
"""
from collections import Counter

ENGLISH_ORDER = "ETAOINSHRDLCUMWFGYPBVKJXQZ"

def caesar(text, k):
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + k) % 26 + base))
        else:
            out.append(ch)
    return "".join(out)

def brute_force(cipher):
    for k in range(1, 26):
        print(f"key {k:2d}: {caesar(cipher, -k)}")

def frequency_guess(cipher):
    """Assume the most common letter in the ciphertext stands for E."""
    letters = [c for c in cipher.upper() if c.isalpha()]
    top = Counter(letters).most_common(1)[0][0]
    k = (ord(top) - ord('E')) % 26
    return k, caesar(cipher, -k)

def transposition_encrypt(plain, key):
    """key like [4,3,1,2]: column i gets number key[i]; read columns in order 1,2,3..."""
    n = len(key)
    plain = plain.replace(" ", "").upper()
    plain += "X" * (-len(plain) % n)
    rows = [plain[i:i + n] for i in range(0, len(plain), n)]
    return "".join("".join(r[key.index(c)] for r in rows) for c in range(1, n + 1))

def transposition_decrypt(cipher, key):
    n = len(key); nrows = len(cipher) // n
    cols = {}
    for idx, c in enumerate(range(1, n + 1)):
        cols[key.index(c)] = cipher[idx * nrows:(idx + 1) * nrows]
    return "".join(cols[j][i] for i in range(nrows) for j in range(n))

if __name__ == "__main__":
    print(caesar("Wkh vhfuhw lv vdih", -3))          # lab mid Q8 -> The secret is safe
    print(caesar("ATTACK AT DAWN", 3))               # DWWDFN DW GDZQ
    c = caesar("MEET ME AFTER THE TOGA PARTY THESE ARE SECRET MESSAGES", 7)
    print(c, "->", frequency_guess(c))
    t = transposition_encrypt("WE ARE DISCOVERED", [4, 3, 1, 2])
    print(t, "->", transposition_decrypt(t, [4, 3, 1, 2]))
