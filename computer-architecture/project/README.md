# CA Project – Single-Cycle MIPS Processor (Verilog)

Introduction to Computer Architecture (EEE341) project, BCS 6th semester.
A complete 32-bit **single-cycle MIPS processor** in Verilog: it puts together the parts built in Labs 9–13
(memories, register file, ALU and ALU control, sign extend, datapath, control unit) into one working CPU,
and adds more instructions, a function call (`jal` / `jr`), a self-checking test bench and test programs.

Group members: `<Name 1 – Reg. No.>`, `<Name 2 – Reg. No.>`, `<Name 3 – Reg. No.>` (fill in before submitting)

**Status: all 7 test benches pass (88 checks), and the Verilog matches a Python golden model on all 4 programs.**

## 1. Fastest way: EDA Playground (what we use in lab)

1. Open edaplayground.com and log in.
2. Left panel: **Testbench + Design = SystemVerilog/Verilog**, **Tools & Simulators = Icarus Verilog 12.0**.
   Tick **Open EPWave after run** if you want the waveform.
3. Copy `eda-playground/demo/design.sv` into the right pane (**design.sv**).
4. Copy `eda-playground/demo/testbench.sv` into the left pane (**testbench.sv**).
5. Click the **+** next to the file tabs, name the new file **`program.mem`**, paste `eda-playground/demo/program.mem` into it.
6. Click **Run**. The log shows one line per clock cycle (PC, machine code, assembly, what was written),
   then `ALL 26 CHECKS PASSED`.
   A warning `$readmemh ... Not enough words in the file` is normal: the program is shorter than the 256-word memory.

`eda-playground/lab13_table3/` is the same design with the Lab 13 manual's own program (Table 3, 15 checks).
To run another program, only replace `program.mem` (the design does not change).

## 2. Run on your own computer (Icarus Verilog)

```sh
sh run_all.sh          # assembles the programs, runs all 7 test benches, compares with the golden model
```
Expected output: 7 × `PASS tb_...` and 4 × `PASS golden model matches Verilog ...`.
Waveforms (`*.vcd`) are written in `sim/` and open with GTKWave.

## 3. What the processor supports

| Type | Instructions |
|---|---|
| R-type | `add sub and or nor slt sll srl jr` |
| I-type | `addi andi ori slti lui lw sw beq bne` |
| J-type | `j jal` |

20 instructions. Lab 13's processor had 10 (`add sub and or slt lw sw beq addi j`); the new ones are
`nor sll srl jr andi ori slti lui bne jal`.

## 4. Files

| Folder / file | What it is |
|---|---|
| `rtl/program_counter.v` | PC register, synchronous reset |
| `rtl/instruction_memory.v` | 256 × 32 instruction ROM loaded with `$readmemh` |
| `rtl/register_file.v` | 32 × 32 registers, 2 read ports, 1 write port, `$0` = 0 |
| `rtl/sign_extend.v` | sign extension (zero extension for `andi`, `ori`) |
| `rtl/mux.v` | `Mux2`, `Mux3` |
| `rtl/alu.v` | 32-bit ALU: and, or, add, sub, slt, nor, sll, srl, lui; Zero flag |
| `rtl/alu_control.v` | ALU control from ALUOp + funct |
| `rtl/data_memory.v` | 256 × 32 data RAM, synchronous write, asynchronous read |
| `rtl/control_unit.v` | main control unit (opcode → control signals) |
| `rtl/datapath.v` | the whole single-cycle datapath, including next-PC logic |
| `rtl/mips_cpu.v` | top level `MIPS_SingleCycle` = control unit + datapath |
| `tb/` | unit tests (ALU, control, memories) and system tests (4 programs), shared code in `tb_common.vh` |
| `programs/*.asm`, `*.mem` | test programs (assembly + machine code) |
| `tools/mips.py` | small assembler + golden-model simulator (Python 3, no libraries) |
| `tools/make_eda.py` | rebuilds the EDA Playground files from `rtl/` and `tb/` |
| `tools/plot_wave.py` | draws a waveform picture from a `.vcd` file |
| `tools/make_report.sh` | rebuilds the Word report from the Markdown |
| `eda-playground/` | ready-to-paste `design.sv`, `testbench.sv`, `program.mem` |
| `report/project_report.docx` | **project report (Word)**, same text as `project_report.md` |
| `report/figures/` | datapath diagram (`datapath.png`, source `datapath.dot`) and waveform |

## 5. Test programs and results

| Program | What it does | Result checked |
|---|---|---|
| `demo` | stores {7, −2, 15, 3, 10, 1}, calls `sum` and `sort` (bubble sort) with `jal`/`jr`, then logic/shift/`lui` tests | sorted array {−2, 1, 3, 7, 10, 15}, Mem[64] = 34, Mem[68] = 17, Mem[72] = 0x12345678; 255 cycles |
| `lab13_table3` | Lab 13 manual Task 3 program (identical machine code) | Table 3: $t0..$s3, Mem[4] = 15, Mem[8] = −3, PC = 0x48 |
| `sum_1_to_10` | Lab 13 Task 4 | Mem[12] = 55, 45 cycles |
| `factorial` | 5! with a shift-and-add multiply subroutine | Mem[0] = 120 |

Write your own program: put assembly in `programs/x.asm`, then `python3 tools/mips.py asm programs/x.asm program.mem`
(and `python3 tools/mips.py sim programs/x.asm` to see the expected registers and memory).

## 6. Viva: what to say

- **Single-cycle** means every instruction finishes in one clock cycle: fetch, decode/register read, execute, memory, write back.
  CPI = 1, but the clock period must fit the slowest instruction (`lw`: instruction memory + register read + ALU + data memory + register write).
- **Datapath vs control:** the datapath moves and computes data (PC, memories, register file, ALU, muxes);
  the control unit only looks at the opcode and sets the mux selects and write enables.
- **Two-level ALU decoding:** the main control gives ALUOp (000 add, 001 sub, 010 look at funct, 011 and, 100 or, 101 slt, 110 lui);
  the ALU control unit turns ALUOp + funct into the 4-bit ALU operation. The first three ALUOp codes are Lab 13's 00, 01, 10.
- **Muxes:** RegDst (rt / rd / $ra), ALUSrc (register / immediate), MemtoReg (ALU / memory / PC+4),
  and three next-PC muxes (branch, jump, jr).
- **beq / bne:** the ALU subtracts; Zero = 1 when equal. PCSrc = (Branch AND Zero) OR (BranchNE AND NOT Zero).
  Target = PC + 4 + (sign-extended offset × 4).
- **j / jal:** target = {PC+4[31:28], 26-bit field, 00}. `jal` also writes PC + 4 into $ra (RegDst = 10, MemtoReg = 10).
- **jr:** next PC = register rs; the control unit turns RegWrite off for it.
- **andi / ori** zero-extend the immediate, **addi / slti / lw / sw / beq** sign-extend it.
- **Register file:** reads are combinational, the write happens on the rising edge when RegWrite = 1; `$0` is always 0.
- **Memories** are `reg` arrays because they store values; writes need the write enable and the clock, reads need neither.
- **Halt:** programs end with `beq $zero, $zero, -1`, which branches to itself forever.
- **Testing:** unit tests for the ALU, control and memories; system tests check every register and memory word;
  a Python golden model runs the same program and the final state must match exactly.
- **Limitation:** single-cycle wastes time on short instructions (all wait for `lw`); pipelining fixes this.
