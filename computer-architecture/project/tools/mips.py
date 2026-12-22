#!/usr/bin/env python3
"""Tiny MIPS assembler + golden-model simulator for the CA project.

Supports exactly the 20 instructions the Verilog processor implements:
  R-type : add sub and or nor slt sll srl jr
  I-type : addi andi ori slti lui lw sw beq bne
  J-type : j jal
Labels end with ':'. Comments start with '#'. Registers: $0..$31 or names ($t0, $s1, $ra ...).

Usage:
  python3 mips.py asm  prog.asm  prog.mem      # write one hex word per line ($readmemh format)
  python3 mips.py sim  prog.asm                # run the golden model, print registers + memory
  python3 mips.py list prog.asm                # address, machine code, source (listing)
  python3 mips.py state prog.asm               # final state in the test bench's dump format
"""
import sys

REG = {'zero': 0, 'at': 1, 'v0': 2, 'v1': 3, 'a0': 4, 'a1': 5, 'a2': 6, 'a3': 7,
       't0': 8, 't1': 9, 't2': 10, 't3': 11, 't4': 12, 't5': 13, 't6': 14, 't7': 15,
       's0': 16, 's1': 17, 's2': 18, 's3': 19, 's4': 20, 's5': 21, 's6': 22, 's7': 23,
       't8': 24, 't9': 25, 'k0': 26, 'k1': 27, 'gp': 28, 'sp': 29, 'fp': 30, 'ra': 31}
NAME = {v: k for k, v in REG.items()}

R_FUNCT = {'add': 0x20, 'sub': 0x22, 'and': 0x24, 'or': 0x25, 'nor': 0x27,
           'slt': 0x2A, 'sll': 0x00, 'srl': 0x02, 'jr': 0x08}
I_OP = {'addi': 0x08, 'slti': 0x0A, 'andi': 0x0C, 'ori': 0x0D, 'lui': 0x0F,
        'lw': 0x23, 'sw': 0x2B, 'beq': 0x04, 'bne': 0x05}
J_OP = {'j': 0x02, 'jal': 0x03}


def reg(tok):
    tok = tok.strip().lstrip('$')
    if tok.isdigit():
        return int(tok)
    return REG[tok]


def imm(tok, labels=None):
    tok = tok.strip()
    if labels is not None and tok in labels:
        return labels[tok]
    return int(tok, 0)


def parse(path):
    """Return list of (address, mnemonic, operands, source_line) and the label table."""
    lines, labels, addr = [], {}, 0
    for raw in open(path):
        src = raw.split('#')[0].strip()
        while ':' in src:
            lab, src = src.split(':', 1)
            labels[lab.strip()] = addr
            src = src.strip()
        if not src:
            continue
        parts = src.replace(',', ' ').split()
        lines.append((addr, parts[0].lower(), parts[1:], raw.rstrip('\n')))
        addr += 4
    return lines, labels


def encode(addr, op, a, labels):
    if op in R_FUNCT:
        f = R_FUNCT[op]
        if op in ('sll', 'srl'):
            rd, rt, sh = reg(a[0]), reg(a[1]), imm(a[2])
            return (rt << 16) | (rd << 11) | ((sh & 31) << 6) | f
        if op == 'jr':
            return (reg(a[0]) << 21) | f
        rd, rs, rt = reg(a[0]), reg(a[1]), reg(a[2])
        return (rs << 21) | (rt << 16) | (rd << 11) | f
    if op in I_OP:
        o = I_OP[op] << 26
        if op in ('lw', 'sw'):                      # lw rt, off(rs)
            rt = reg(a[0])
            off, rs = a[1].rstrip(')').split('(')
            return o | (reg(rs) << 21) | (rt << 16) | (imm(off) & 0xFFFF)
        if op in ('beq', 'bne'):                    # beq rs, rt, label
            rs, rt = reg(a[0]), reg(a[1])
            target = imm(a[2], labels)
            off = (target - (addr + 4)) >> 2 if a[2] in labels else target
            return o | (rs << 21) | (rt << 16) | (off & 0xFFFF)
        if op == 'lui':                             # lui rt, imm
            return o | (reg(a[0]) << 16) | (imm(a[1]) & 0xFFFF)
        rt, rs = reg(a[0]), reg(a[1])               # addi rt, rs, imm
        return o | (rs << 21) | (rt << 16) | (imm(a[2]) & 0xFFFF)
    if op in J_OP:
        return (J_OP[op] << 26) | ((imm(a[0], labels) >> 2) & 0x3FFFFFF)
    raise ValueError(f'unknown instruction {op}')


def assemble(path):
    lines, labels = parse(path)
    return [(addr, encode(addr, op, a, labels), src) for addr, op, a, src in lines]


def s32(x):
    x &= 0xFFFFFFFF
    return x - (1 << 32) if x & 0x80000000 else x


def simulate(words, max_steps=10000):
    """Golden model: same behaviour as the Verilog processor (word memory of 256 words)."""
    R, M, pc, steps = [0] * 32, [0] * 256, 0, 0
    imem = {i * 4: w for i, w in enumerate(words)}
    while steps < max_steps:
        ins = imem.get(pc, 0)
        if ins == 0x1000FFFF:                        # beq $0,$0,-1 = halt loop
            break
        op, rs, rt, rd = ins >> 26, (ins >> 21) & 31, (ins >> 16) & 31, (ins >> 11) & 31
        sh, fn, im = (ins >> 6) & 31, ins & 63, ins & 0xFFFF
        se = im - 0x10000 if im & 0x8000 else im
        npc, a, b = pc + 4, R[rs], R[rt]
        w = None                                     # (register, value)
        if op == 0:
            if fn == 0x20: w = (rd, a + b)
            elif fn == 0x22: w = (rd, a - b)
            elif fn == 0x24: w = (rd, a & b)
            elif fn == 0x25: w = (rd, a | b)
            elif fn == 0x27: w = (rd, ~(a | b))
            elif fn == 0x2A: w = (rd, int(s32(a) < s32(b)))
            elif fn == 0x00: w = (rd, b << sh)
            elif fn == 0x02: w = (rd, (b & 0xFFFFFFFF) >> sh)
            elif fn == 0x08: npc = a
        elif op == 0x08: w = (rt, a + se)
        elif op == 0x0A: w = (rt, int(s32(a) < se))
        elif op == 0x0C: w = (rt, a & im)
        elif op == 0x0D: w = (rt, a | im)
        elif op == 0x0F: w = (rt, im << 16)
        elif op == 0x23: w = (rt, M[((a + se) >> 2) & 255])
        elif op == 0x2B: M[((a + se) >> 2) & 255] = b
        elif op == 0x04 and a == b: npc = pc + 4 + (se << 2)
        elif op == 0x05 and a != b: npc = pc + 4 + (se << 2)
        elif op == 0x02: npc = ((pc + 4) & 0xF0000000) | ((ins & 0x3FFFFFF) << 2)
        elif op == 0x03:
            w = (31, pc + 4)
            npc = ((pc + 4) & 0xF0000000) | ((ins & 0x3FFFFFF) << 2)
        if w and w[0] != 0:
            R[w[0]] = w[1] & 0xFFFFFFFF
        pc, steps = npc & 0xFFFFFFFF, steps + 1
    return R, M, pc, steps


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    cmd, path = sys.argv[1], sys.argv[2]
    prog = assemble(path)
    if cmd == 'asm':
        with open(sys.argv[3], 'w') as f:
            for _, w, _ in prog:
                f.write(f'{w:08X}\n')
        print(f'{len(prog)} instructions -> {sys.argv[3]}')
    elif cmd == 'list':
        for addr, w, src in prog:
            print(f'0x{addr:02X}  {w:08X}  {src.strip()}')
    elif cmd == 'sim':
        R, M, pc, steps = simulate([w for _, w, _ in prog])
        print(f'halt PC = 0x{pc:X}, instructions executed = {steps}')
        for i in range(32):
            if R[i]:
                print(f'  ${NAME[i]:<4} (r{i:<2}) = {s32(R[i]):>11}  0x{R[i]:08X}')
        for i in range(256):
            if M[i]:
                print(f'  Mem[{i*4:>3}] = {s32(M[i]):>11}  0x{M[i] & 0xFFFFFFFF:08X}')
    elif cmd == 'state':                             # same format as the test bench's dump_state
        R, M, pc, _ = simulate([w for _, w, _ in prog])
        print(f'PC {pc:08x}')
        for i in range(32):
            print(f'R{i} {R[i] & 0xFFFFFFFF:08x}')
        for i in range(256):
            if M[i] & 0xFFFFFFFF:
                print(f'M{i*4} {M[i] & 0xFFFFFFFF:08x}')
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
