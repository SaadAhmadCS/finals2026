#!/usr/bin/env python3
"""Build the EDA Playground versions (design.sv + testbench.sv + program.mem) from rtl/ and tb/.
Run from the project folder:  python3 tools/make_eda.py
"""
import os, re

ORDER = ['program_counter', 'instruction_memory', 'register_file', 'sign_extend', 'mux',
         'alu', 'alu_control', 'data_memory', 'control_unit', 'datapath', 'mips_cpu']
HEADER = """// =====================================================================================
//  Single-cycle MIPS processor - complete design in ONE file for EDA Playground
//  Paste into the design.sv pane. Add a file named program.mem (machine code, 1 word/line).
//  Simulator: Icarus Verilog 12.0. Tick "Open EPWave after run" to see the waveform.
//  Instructions: add sub and or nor slt sll srl jr | addi andi ori slti lui lw sw beq bne | j jal
// =====================================================================================
`timescale 1ns/1ps
"""


def strip_ts(text):
    return re.sub(r'^`timescale.*\n', '', text, flags=re.M)


def main():
    design = HEADER
    for name in ORDER:
        design += f'\n// ------------------------------ {name}.v ------------------------------\n'
        design += strip_ts(open(f'rtl/{name}.v').read())
    common = open('tb/tb_common.vh').read()
    for prog, tb in (('demo', 'tb_demo'), ('lab13_table3', 'tb_lab13')):
        out = f'eda-playground/{prog}'
        os.makedirs(out, exist_ok=True)
        t = open(f'tb/{tb}.v').read()
        t = t.replace('`include "tb_common.vh"', '// ---- shared test bench code (from tb_common.vh) ----\n' + common +
                      '  // ---- end of shared code ----')
        t = t.replace(f'.MEMFILE("{prog}.mem")', '.MEMFILE("program.mem")')
        t = re.sub(r'\$dumpfile\("[^"]*"\)', '$dumpfile("dump.vcd")', t)
        t = re.sub(r'\n\s*dump_state\("[^"]*"\);', '', t)       # no file output on EDA Playground
        t = '// testbench.sv - paste into the testbench pane of EDA Playground (top module: ' + tb + ')\n' + t
        open(f'{out}/design.sv', 'w').write(design)
        open(f'{out}/testbench.sv', 'w').write(t)
        open(f'{out}/program.mem', 'w').write(open(f'programs/{prog}.mem').read())
        print('wrote', out)


if __name__ == '__main__':
    main()
