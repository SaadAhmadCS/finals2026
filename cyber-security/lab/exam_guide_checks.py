"""Checks every number used in ../EXAM-GUIDE.md. Run: python3 exam_guide_checks.py"""

from math import gcd


def risk(prob, value):
    return prob * value


def check(label, got, want):
    ok = abs(got - want) < 1e-6 if isinstance(want, float) else got == want
    print(("OK  " if ok else "FAIL") + f" {label}: {got} (expected {want})")
    assert ok, label


# Topic 4: quantitative risk
check("past final risk 5% x 10M", risk(0.05, 10_000_000), 500_000.0)
check("past final saving", 500_000 - 300_000, 200_000)
check("worked B: risk 8% x 2.5M", risk(0.08, 2_500_000), 200_000.0)
sle = 400_000 * 0.25
check("worked C: SLE", sle, 100_000.0)
check("worked C: ALE (ARO 2)", sle * 2, 200_000.0)
check("worked C: new ALE (ARO 0.5)", sle * 0.5, 50_000.0)
check("worked C: net benefit", 200_000 - 50_000 - 60_000, 90_000.0)
check("practice 4.1: risk 10% x 2M", risk(0.10, 2_000_000), 200_000.0)
check("practice 4.2: SLE 500k x 40%", 500_000 * 0.40, 200_000.0)
check("practice 4.2: ALE (ARO 0.5)", 500_000 * 0.40 * 0.5, 100_000.0)
check("practice 4.3: laptop risk", risk(0.20, 1_000), 200.0)
check("risk matrix 4 x 5", 4 * 5, 20)
check("risk matrix 2 x 2", 2 * 2, 4)

# Topic 1: biometrics error rates and keyspace
check("FAR 30/2000 %", 30 / 2000 * 100, 1.5)
check("FRR 40/1000 %", 40 / 1000 * 100, 4.0)
check("practice FAR 5/500 %", 5 / 500 * 100, 1.0)
check("practice FRR 12/400 %", 12 / 400 * 100, 3.0)
check("4-digit PIN keyspace", 10 ** 4, 10_000)
check("8 lowercase keyspace", 26 ** 8, 208_827_064_576)
check("8 digits worst-case seconds at 1e6/s", 10 ** 8 / 10 ** 6, 100.0)
check("8 digits average seconds", 10 ** 8 / 2 / 10 ** 6, 50.0)


# Topic 5: crypto (lab-style numericals)
def caesar(text, k):
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            out.append(chr((ord(ch) - base + k) % 26 + base))
        else:
            out.append(ch)
    return "".join(out)


check("Caesar HELLO k=3", caesar("HELLO", 3), "KHOOR")
check("Caesar decrypt Wkh vhfuhw lv vdih", caesar("Wkh vhfuhw lv vdih", -3), "The secret is safe")
check("Caesar ATTACK AT DAWN k=3", caesar("ATTACK AT DAWN", 3), "DWWDFN DW GDZQ")


def rsa(p, q, e, m):
    n, phi = p * q, (p - 1) * (q - 1)
    assert gcd(e, phi) == 1
    d = pow(e, -1, phi)
    c = pow(m, e, n)
    assert pow(c, d, n) == m
    return n, phi, d, c


check("RSA 17,13,5,m=10", rsa(17, 13, 5, 10), (221, 192, 77, 108))
check("RSA 5,11,3,m=9", rsa(5, 11, 3, 9), (55, 40, 27, 14))
check("RSA 3,11,7,m=2", rsa(3, 11, 7, 2), (33, 20, 3, 29))


def dh(g, p, a, b):
    A, B = pow(g, a, p), pow(g, b, p)
    k1, k2 = pow(B, a, p), pow(A, b, p)
    assert k1 == k2
    return A, B, k1


check("DH 9,23,14,15", dh(9, 23, 14, 15), (16, 6, 9))
check("DH 5,23,6,15", dh(5, 23, 6, 15), (8, 19, 2))

# One-word section marks: 15 marks / 10 items
check("marks per one-word item", 15 / 10, 1.5)
check("marks per case-study part", 10 / 5, 2.0)
check("paper total", 10 + 15 + 20 + 10 + 15 + 10 + 20, 100)
# Part 6: lab final
check("hashcat mask ?u?l?l?l?l?d keyspace", 26 * 26 ** 4 * 10, 118_813_760)
check("3 unknown AES bytes", 256 ** 3, 16_777_216)
check("ROT13", caesar("Gur frperg cnffjbeq vf fnsr", 13), "The secret password is safe")
check("Caesar lab mid", caesar("Wkh vhfuhw lv vdih", -3), "The secret is safe")
check("keys for 10 users", 10 * 9 // 2, 45)
check("10^4 mod 221", 10 ** 4 % 221, 55)
check("550 mod 221", 550 % 221, 108)
check("5*77 = 2*192+1", 5 * 77, 2 * 192 + 1)
check("RSA L2 9^3 mod 55", 9 ** 3 % 55, 14)
check("3*27 = 2*40+1", 3 * 27, 2 * 40 + 1)
check("lab mid total", 5 * 2 + 5 * 3 + 3 * 5 + 5, 45)
check("lab topic marks add up", 13 + 12 + 8 + 7 + 5, 45)
# Part 7: easy / medium / hard
check("P7 medium risk 15% x 800k", risk(0.15, 800_000), 120_000.0)
check("P7 medium saving", 120_000 - 90_000, 30_000)
check("P7 hard risk before", risk(0.10, 1_000_000), 100_000.0)
check("P7 hard risk after", risk(0.06, 1_000_000), 60_000.0)
check("P7 hard reduction", 100_000 - 60_000, 40_000)
assert 60_000 > 40_000
print("All checks passed.")
