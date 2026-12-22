#!/usr/bin/env python3
"""Draw a waveform picture from a VCD file (like EPWave / GTKWave). Needs matplotlib.
Usage: python3 tools/plot_wave.py sim/lab13.vcd report/figures/waveform_lab13.png [max_ns]
"""
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

WANT = ['clk', 'rst', 'uut.PC', 'uut.Instr', 'uut.dp.RegWrite', 'uut.WriteData',
        'uut.ALUResult', 'uut.dp.Zero', 'uut.dp.PCSrc', 'uut.dp.Jump', 'uut.dp.MemWrite']


def parse_vcd(path):
    ids, scope, changes, t, width = {}, [], {}, 0, {}
    with open(path) as f:
        for line in f:
            tok = line.split()
            if not tok:
                continue
            if tok[0] == '$scope':
                scope.append(tok[2])
            elif tok[0] == '$upscope':
                scope.pop()
            elif tok[0] == '$var':
                name = '.'.join(scope[1:] + [tok[4]])
                ids.setdefault(tok[3], []).append(name)
                width[name] = int(tok[2])
            elif tok[0].startswith('#'):
                t = int(tok[0][1:])
            elif tok[0][0] in 'b':
                for n in ids.get(tok[1], []):
                    changes.setdefault(n, []).append((t, tok[0][1:]))
            elif tok[0][0] in '01xz' and len(tok) == 1:
                for n in ids.get(tok[0][1:], []):
                    changes.setdefault(n, []).append((t, tok[0][0]))
    return changes, width


def main():
    vcd, out = sys.argv[1], sys.argv[2]
    tmax = int(sys.argv[3]) * 1000 if len(sys.argv) > 3 else 170000   # ps
    ch, width = parse_vcd(vcd)
    fig, ax = plt.subplots(figsize=(18, 0.62 * len(WANT) + 1))
    for row, name in enumerate(WANT):
        y = len(WANT) - row - 1
        ev = [(t, v) for t, v in ch.get(name, []) if t <= tmax] + [(tmax, None)]
        bus = width.get(name, 1) > 1
        ax.text(-1500, y + 0.35, name.replace('uut.dp.', '').replace('uut.', ''), ha='right', va='center', fontsize=9)
        for (t0, v), (t1, _) in zip(ev, ev[1:]):
            if t1 <= t0:
                continue
            if bus:
                if not set(v) <= {'0', '1'}:
                    txt = 'x'
                elif name.endswith('Instr'):
                    txt = f'{int(v, 2):08X}'
                else:
                    txt = f'{int(v, 2):X}'
                ax.plot([t0, t1], [y + 0.1, y + 0.1], color='#1b7f3b', lw=1)
                ax.plot([t0, t1], [y + 0.6, y + 0.6], color='#1b7f3b', lw=1)
                ax.plot([t0, t0], [y + 0.1, y + 0.6], color='#1b7f3b', lw=1)
                if t1 - t0 >= 9000:
                    ax.text((t0 + t1) / 2, y + 0.35, txt, ha='center', va='center', fontsize=6.5)
            else:
                lvl = y + (0.6 if v == '1' else 0.1)
                ax.plot([t0, t1], [lvl, lvl], color='#1b7f3b', lw=1.2)
                ax.plot([t0, t0], [y + 0.1, y + 0.6], color='#1b7f3b', lw=0.6, alpha=0.5)
    ax.set_xlim(-20000, tmax); ax.set_ylim(-0.3, len(WANT))
    ax.set_yticks([]); ax.set_xlabel('time (ps)   - one instruction per 10 ns clock cycle')
    for s in ('left', 'right', 'top'):
        ax.spines[s].set_visible(False)
    ax.set_title('Waveform: Lab 13 Table 3 program on the single-cycle MIPS (values in hex)')
    fig.savefig(out, dpi=140, bbox_inches='tight')
    print('saved', out)


if __name__ == '__main__':
    main()
