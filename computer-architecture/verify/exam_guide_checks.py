"""Checks every number used in EXAM-GUIDE.md. Run: python3 exam_guide_checks.py"""
import struct
ok = 0
def check(name, got, want):
    global ok
    assert got == want, f"{name}: got {got!r}, want {want!r}"
    ok += 1
    print(f"PASS {name}: {got}")

# ---------- performance ----------
check("T=N*S/R", 400e6 * 3 / 2e9, 0.6)
S = 0.2*5 + 0.5*4 + 0.3*3
check("weighted S", round(S, 2), 3.9)
check("T mix", round(100e6 * S / 2.6e9, 4), 0.15)
check("Amdahl 0.6 x5", round(1/((1-0.6)+0.6/5), 3), 1.923)
check("Amdahl limit 0.6", round(1/(1-0.6), 2), 2.5)

# ---------- addressing modes (past paper Q2) ----------
mem = {1000: 1000}  # not needed; assumptions below
LOC_content = 1000; R1 = 2000; R2 = 3000
assumed = {3000: 50, 2010: 70, 5000: 90}
check("mov LOC,R2", LOC_content, 1000)
check("mov (R2),R1", assumed[R2], 50)
check("mov 10(R1),R2 EA", 10 + R1, 2010)
check("mov (R1,R2),R3 EA", R1 + R2, 5000)
check("autoinc R2 after", R2 + 4, 3004)

# ---------- 2's complement ----------
def tc(n, bits=8): return n & ((1 << bits) - 1)
check("-37 8-bit 2c", format(tc(-37), '08b'), '11011011')
check("-37 1c", format(tc(-37) - 1, '08b'), '11011010')
check("-37 SM", format(0x80 | 37, '08b'), '10100101')
def add_v(a, b, bits=8):
    s = (a + b) & ((1 << bits) - 1)
    sa, sb, ss = a >> (bits-1) & 1, b >> (bits-1) & 1, s >> (bits-1) & 1
    return format(s, f'0{bits}b'), int(sa == sb and ss != sa)
check("100+60 overflow", add_v(100, 60), ('10100000', 1))
check("-100 + -60 overflow", add_v(tc(-100), tc(-60)), ('01100000', 1))
check("100 + -60", add_v(100, tc(-60)), ('00101000', 0))

# ---------- Booth: +9 x -5, 5-bit operands ----------
def booth_digits(q, bits):
    q &= (1 << bits) - 1
    prev, d = 0, []
    for i in range(bits):
        b = (q >> i) & 1
        d.append({(0,0):0,(1,1):0,(0,1):1,(1,0):-1}[(b, prev)])
        prev = b
    return d  # index i = weight 2^i
d = booth_digits(-5, 5)
check("Booth digits -5 (LSB first)", d, [-1, 0, 1, -1, 0])
check("Booth value", sum(di * 2**i for i, di in enumerate(d)), -5)
check("Booth product", sum(di * 9 * 2**i for i, di in enumerate(d)), -45)
check("-45 in 10 bits", format(tc(-45, 10), '010b'), '1111010011')
check("partials", [di * 9 * 2**i for i, di in enumerate(d) if di], [-9, 36, -72])

# ---------- restoring division 11 / 3 (4-bit) ----------
def restoring(dividend, divisor, n=4):
    A, Q, M, rows = 0, dividend, divisor, []
    for _ in range(n):
        A = (A << 1) | (Q >> (n-1)); Q = (Q << 1) & ((1 << n) - 1)
        A -= M
        if A < 0: A += M; q0 = 0
        else: q0 = 1
        Q |= q0; rows.append((A, q0))
    return Q, A, rows
q, r, rows = restoring(11, 3)
check("11/3 quotient", q, 3); check("11/3 remainder", r, 2)
check("11/3 q bits per cycle", [x[1] for x in rows], [0, 0, 1, 1])
check("11/3 A per cycle", [x[0] for x in rows], [1, 2, 2, 2])

# ---------- IEEE 754 ----------
def f2hex(x): return struct.unpack('>I', struct.pack('>f', x))[0]
def hex2f(h): return struct.unpack('>f', struct.pack('>I', h))[0]
check("-6.625", hex(f2hex(-6.625)), '0xc0d40000')
check("0x42C80000", hex2f(0x42C80000), 100.0)
check("0.1875", hex(f2hex(0.1875)), '0x3e400000')
check("FP add 9.5+2.75", 9.5 + 2.75, 12.25)
check("12.25 enc", hex(f2hex(12.25)), '0x41440000')

# ---------- memory chips ----------
check("4Mx16 from 1Mx4 chips", (4*2**20 // 2**20) * (16 // 4), 16)
check("4M address bits", (4*2**20).bit_length() - 1, 22)

# ---------- cache: 1M words, cache 4K words, block 8 words ----------
addr_bits, block_words, cache_words = 20, 8, 4096
word = 3; lines = cache_words // block_words
check("lines", lines, 512)
blk = lines.bit_length() - 1
check("direct fields", (addr_bits - blk - word, blk, word), (8, 9, 3))
check("assoc fields", (addr_bits - word, word), (17, 3))
sets = lines // 4; s = sets.bit_length() - 1
check("4-way fields", (addr_bits - s - word, s, word), (10, 7, 3))
a = 0x4A3F5
check("0x4A3F5 direct", (a >> 12, (a >> 3) & 0x1FF, a & 7), (0x4A, 0x7E, 5))
check("0x4A3F5 4-way", (a >> 10, (a >> 3) & 0x7F, a & 7), (0x128, 0x7E, 5))
check("0x4A3F5 assoc tag", a >> 3, 0x947E)

def direct_trace(refs, nblocks):
    c, out = {}, []
    for b in refs:
        i = b % nblocks
        out.append('H' if c.get(i) == b else 'M'); c[i] = b
    return out
refs = [3, 11, 3, 19, 11, 4, 3]
check("direct trace", direct_trace(refs, 8), ['M','M','M','M','M','M','M'])
def sa_trace(refs, nsets, ways):
    sets = [[] for _ in range(nsets)]; out = []
    for b in refs:
        st = sets[b % nsets]
        if b in st: out.append('H'); st.remove(b); st.append(b)
        else:
            out.append('M')
            if len(st) == ways: st.pop(0)
            st.append(b)
    return out
check("2-way LRU trace", sa_trace(refs, 4, 2), ['M','M','H','M','M','M','M'])
check("fully assoc 8", sa_trace(refs, 1, 8), ['M','M','H','M','H','M','H'])
check("t_avg", round(0.96*1 + 0.04*20, 2), 1.76)
check("two-level", round(0.9*1 + 0.1*0.8*10 + 0.1*0.2*100, 2), 3.7)

# ---------- virtual memory ----------
check("4KB offset", (4096).bit_length() - 1, 12)
check("PT entries 32-bit VA 4KB", 2**(32-12), 1048576)
va = 0x0003_2ABC
check("VPN", va >> 12, 0x32); check("offset", va & 0xFFF, 0xABC)
check("PA", (0x7 << 12) | 0xABC, 0x7ABC)

# ---------- pipelining ----------
check("non-pipe 5x100", 100 * (200+150+250+200+100), 90000)
check("pipe", (5 + 100 - 1) * 250, 26000)
check("speedup", round(90000/26000, 2), 3.46)
check("laundry-like 4 stage", (4 + 10 - 1) * 50, 650)

# ---------- CLA ----------
check("ripple 8-bit c8", 2*8, 16)

# ---------- MIPS encoding ----------
def R(rs, rt, rd, sh, fn): return (0 << 26) | (rs << 21) | (rt << 16) | (rd << 11) | (sh << 6) | fn
def I(op, rs, rt, imm): return (op << 26) | (rs << 21) | (rt << 16) | (imm & 0xFFFF)
def J(op, t): return (op << 26) | (t & 0x3FFFFFF)
check("sub $s2,$t3,$t4", hex(R(11, 12, 18, 0, 34)), '0x16c9022')
check("sw $s1,12($t0)", hex(I(43, 8, 17, 12)), '0xad11000c')
check("addi $t0,$t0,-1", hex(I(8, 8, 8, -1)), '0x2108ffff')
check("beq $t0,$t1 from 0x10 to 0x20", (0x20 - (0x10 + 4)) // 4, 3)
check("beq enc", hex(I(4, 8, 9, 3)), '0x11090003')
check("j 0x00400018 field", hex(0x00400018 >> 2), '0x100006')
check("j enc", hex(J(2, 0x00400018 >> 2)), '0x8100006')
w = 0x8D2A0010
check("decode 0x8D2A0010", (w >> 26, (w >> 21) & 31, (w >> 16) & 31, w & 0xFFFF), (35, 9, 10, 16))
check("single-cycle lw", 200+100+200+200+100, 800)
check("single-cycle R", 200+100+200+100, 600)
check("single-cycle beq", 200+100+200, 500)

# ================= practice by difficulty (section 15) =================
# control: MDRout expression is checked by reading; none numeric
# addressing hard: R1 = 1000, [996]=5, [1000]=8, [1004]=9
mem = {996: 5, 1000: 8, 1004: 9}; R1 = 1000
R1 -= 4; R0 = mem[R1]
R2 = mem[R1]; R1 += 4
R3 = mem[R1]; R1 += 4
check("auto inc/dec sequence", (R0, R2, R3, R1), (5, 5, 8, 1004))
check("P2 (d) memory indirect", {500: 900, 900: 7, 540: 25}[{500: 900}[500]], 7)
# arbitration 5, 9, 3
check("wired-OR 5|9|3", 5 | 9 | 3, 15)
def arbitrate(ids, bits=4):
    active = {i: i for i in ids}
    for _ in range(bits + 1):
        lines = 0
        for v in active.values(): lines |= v
        for i in ids:
            drive = i
            for b in range(bits - 1, -1, -1):
                if (lines >> b) & 1 and not (i >> b) & 1:
                    drive &= ~((1 << (b + 1)) - 1); break
            active[i] = drive
    lines = 0
    for v in active.values(): lines |= v
    return lines
check("arbitration 5,9,3", arbitrate([5, 9, 3]), 9)
check("arbitration 3,10", arbitrate([3, 10]), 10)
check("arbitration 5,6", arbitrate([5, 6]), 6)
# cache
check("P4 direct", (22 - 12 - 2, 12, 2), (8, 12, 2))
check("P4 2-way", (22 - 11 - 2, 11, 2), (9, 11, 2))
check("P5 t_avg", round(0.92*2 + 0.08*50, 2), 5.84)
a = 0x1234ABCD
check("byte cache fields", (a >> 14, (a >> 5) & 0x1FF, a & 31), (0x48D2, 350, 13))
check("byte cache sizes", (64*1024 // 32, 64*1024 // 32 // 4), (2048, 512))
check("miss includes cache check", round(0.9*1 + 0.1*21, 2), 3.0)
# numbers
check("+25 / -25", (format(25, '08b'), format(tc(-25), '08b')), ('00011001', '11100111'))
check("P6 -20 SM 1c 2c", (format(0x80 | 20, '08b'), format(tc(-20) - 1, '08b'), format(tc(-20), '08b')), ('10010100', '11101011', '11101100'))
check("P6 -20 + -120", add_v(tc(-20), tc(-120)), ('01110100', 1))
check("4-bit -8 + -8", add_v(8, 8, 4), ('0000', 1))
def sub_v(x, y, bits):
    """subtractor hardware: x + NOT(y) + 1, V = carry into MSB XOR carry out of MSB"""
    mask = (1 << bits) - 1; ny = ~y & mask; c = 1; cs = []
    r = 0
    for i in range(bits):
        a, b = (x >> i) & 1, (ny >> i) & 1
        r |= (a ^ b ^ c) << i; c = (a & b) | (a & c) | (b & c); cs.append(c)
    return format(r, f'0{bits}b'), cs[-2] ^ cs[-1]
check("4-bit 7 - (-8) on the subtractor", sub_v(7, 8, 4), ('1111', 1))
check("naive: 7 + (2c of -8 = 1000) looks like no overflow", add_v(7, 8, 4), ('1111', 0))
check("32-bit CLA blocks rippled c32/s31", (2*8 + 1, 2*8 + 2), (17, 18))
# Booth
def bval(d): return sum(x * 2**i for i, x in enumerate(d))
d = booth_digits(30, 6); check("Booth 011110", (d, bval(d)), ([0, -1, 0, 0, 0, 1], 30))
d = booth_digits(-3, 4); check("P7 digits", d, [-1, 1, -1, 0])
check("P7 product", (sum(x * 6 * 2**i for i, x in enumerate(d)), format(tc(-18), '08b')), (-18, '11101110'))
d = booth_digits(21, 6); check("Booth worst case 010101", (d, bval(d)), ([-1, 1, -1, 1, -1, 1], 21))
def nonrestoring(dividend, M, n=4):
    A, Q, rows = 0, dividend, []
    for _ in range(n):
        top = Q >> (n - 1); Q = (Q << 1) & ((1 << n) - 1)
        if A >= 0: A = ((A << 1) | top) - M
        else:      A = ((A << 1) | top) + M
        q0 = 1 if A >= 0 else 0; Q |= q0; rows.append((A, q0))
    if A < 0: A += M
    return Q, A, rows
q, r, rows = nonrestoring(8, 3)
check("non-restoring 8/3", (q, r, rows), (2, 2, [(-2, 0), (-1, 0), (1, 1), (-1, 0)]))
# IEEE
check("P8 -0.75", hex(f2hex(-0.75)), '0xbf400000')
check("P8 5.5", hex(f2hex(5.5)), '0x40b00000')
check("decode C1A00000", hex2f(0xC1A00000), -20.0)
check("+inf", hex2f(0x7F800000), float('inf'))
check("smallest normal", hex2f(0x00800000), 2.0**-126)
# memory
check("P9 chips", (512 // 128) * (8 // 4), 8)
check("64Kx8 from 16Kx1", (64 // 16) * (8 // 1), 32)
check("8KB page table", (2**19 * 4) // 2**20, 2)
va = 0x6123
check("VA 0x6123 8KB", (va >> 13, va & 0x1FFF), (3, 0x123))
check("PA 0x34123", hex((0x1A << 13) | 0x123), '0x34123')
# performance
check("P10", (60 + 10, (4 + 19) * 70, 20 * 180, round(3600 / 1610, 2)), (70, 1610, 3600, 2.24))
check("P11", round(1 / (0.2 + 0.8 / 10), 2), 3.57)
check("A vs B", (2.0 / 2, round(0.8 * 3 / 2.5, 2)), (1.0, 0.96))
check("Amdahl needed S", round(0.6 / (1/2 - 0.4), 6), 6.0)
check("5 instr + 1 stall", (5 + 5 - 1) + 1, 10)
# MIPS
check("slt $t0,$s1,$s2", hex(R(17, 18, 8, 0, 42)), '0x232402a')
check("bne back offset", (0x0C - (0x18 + 4)) // 4, -4)
check("bne enc", hex(I(5, 9, 10, -4)), '0x152afffc')
check("addi 0x8000 sign-ext", hex((0x8000 - 0x10000) & 0xFFFFFFFF), '0xffff8000')
check("xori enc", hex(I(14, 8, 11, 0xFFFF)), '0x390bffff')
check("xor enc", hex(R(8, 9, 10, 0, 38)), '0x1095026')
check("xor result", hex(0x0F0F ^ 0x00FF), '0xff0')
check("xori zero-ext", hex(0x0F0F ^ 0x0000FFFF), '0xf0f0')
check("xori if sign-ext (wrong)", hex(0x0F0F ^ 0xFFFFFFFF), '0xfffff0f0')

print(f"\nALL {ok} CHECKS PASSED")
