---
title: "Design and Verification of a 32-bit Single-Cycle MIPS Processor in Verilog"
subtitle: "Introduction to Computer Architecture (EEE341) – Semester Project"
---

| | |
|---|---|
| **Course** | Introduction to Computer Architecture (EEE341), BCS 6th semester |
| **Instructors** | Fasih-ur-Rehman (theory), Kamran Hashmi (lab) |
| **Group member 1** | `<Name – Registration No.>` |
| **Group member 2** | `<Name – Registration No.>` |
| **Group member 3** | `<Name – Registration No.>` |
| **Submission date** | `<date>` |
| **Tools** | Verilog HDL, Icarus Verilog 12.0, EDA Playground, EPWave / GTKWave, Python 3 |

## Abstract

This project designs, implements and verifies a 32-bit single-cycle processor for a subset of the MIPS
instruction set. It combines the building blocks developed in Labs 9 to 13 (instruction and data memory,
register file, ALU, ALU control, sign extension, single-cycle datapath and the main control unit) into one
working CPU, and extends the Lab 13 processor from 10 to 20 instructions, including logical immediates,
shifts, `lui`, `bne`, and the subroutine instructions `jal` and `jr`. The design was verified with unit test
benches for each major block, self-checking system test benches that run four complete programs (among them
a bubble sort that calls two subroutines), and a Python golden model whose final register and memory state
must match the Verilog exactly. All 88 checks pass and the golden model matches on every program.

## 1. Objectives

1. Build a complete single-cycle MIPS processor in Verilog from the modules of Labs 9–13.
2. Support R-type, I-type and J-type instructions: arithmetic, logic, shifts, memory access, branches,
   jumps and function calls.
3. Design the main control unit and the ALU control unit, and document the control signals in a control table.
4. Verify the processor with self-checking test benches and test programs whose results are known in advance.
5. Analyse the processor's timing and the limits of the single-cycle approach.

## 2. Background

**MIPS instruction formats.** Every instruction is 32 bits long:

| Format | Fields (bits) | Used by |
|---|---|---|
| R | opcode (6) · rs (5) · rt (5) · rd (5) · shamt (5) · funct (6) | add, sub, and, or, nor, slt, sll, srl, jr |
| I | opcode (6) · rs (5) · rt (5) · immediate (16) | addi, andi, ori, slti, lui, lw, sw, beq, bne |
| J | opcode (6) · address (26) | j, jal |

**Single-cycle execution.** Each instruction goes through all five steps – instruction fetch, decode and
register read, execute, memory access and write back – within one clock cycle. The state elements (PC,
register file, data memory) are written on the rising clock edge; everything between them is combinational.
The CPI is therefore 1, but the clock period must be long enough for the slowest instruction.

## 3. Implemented instruction set

| Instruction | Type | Opcode / funct | Operation |
|---|---|---|---|
| add rd, rs, rt | R | 0 / 0x20 | rd = rs + rt |
| sub rd, rs, rt | R | 0 / 0x22 | rd = rs − rt |
| and rd, rs, rt | R | 0 / 0x24 | rd = rs AND rt |
| or rd, rs, rt | R | 0 / 0x25 | rd = rs OR rt |
| nor rd, rs, rt | R | 0 / 0x27 | rd = NOT (rs OR rt) |
| slt rd, rs, rt | R | 0 / 0x2A | rd = (rs < rt) signed ? 1 : 0 |
| sll rd, rt, sh | R | 0 / 0x00 | rd = rt << shamt |
| srl rd, rt, sh | R | 0 / 0x02 | rd = rt >> shamt (logical) |
| jr rs | R | 0 / 0x08 | PC = rs |
| addi rt, rs, imm | I | 0x08 | rt = rs + sign-extended imm |
| slti rt, rs, imm | I | 0x0A | rt = (rs < imm) signed ? 1 : 0 |
| andi rt, rs, imm | I | 0x0C | rt = rs AND zero-extended imm |
| ori rt, rs, imm | I | 0x0D | rt = rs OR zero-extended imm |
| lui rt, imm | I | 0x0F | rt = imm << 16 |
| lw rt, off(rs) | I | 0x23 | rt = Mem[rs + off] |
| sw rt, off(rs) | I | 0x2B | Mem[rs + off] = rt |
| beq rs, rt, off | I | 0x04 | if rs == rt: PC = PC + 4 + off × 4 |
| bne rs, rt, off | I | 0x05 | if rs ≠ rt: PC = PC + 4 + off × 4 |
| j target | J | 0x02 | PC = {PC+4[31:28], target, 00} |
| jal target | J | 0x03 | $ra = PC + 4; PC = {PC+4[31:28], target, 00} |

The ten instructions of the Lab 13 processor are add, sub, and, or, slt, lw, sw, beq, addi and j.
This project adds nor, sll, srl, jr, andi, ori, slti, lui, bne and jal.

## 4. Design

### 4.1 Block diagram

The full-page diagram on the next page (turned sideways) shows every component, the data paths in black and the control signals in blue dashed lines. The same picture is in `report/figures/datapath.png`.

![Single-cycle MIPS datapath (black) and control signals (blue dashed)](figures/datapath_rotated.png){height=23cm}

### 4.2 Modules

| Module (file) | Description |
|---|---|
| `ProgramCounter` (program_counter.v) | 32-bit register; loads NextPC on the rising edge; synchronous reset to 0. |
| `InstructionMemory` (instruction_memory.v) | 256 × 32 ROM, loaded from `program.mem` with `$readmemh`; word index = PC[9:2]; combinational read. |
| `RegisterFile` (register_file.v) | 32 × 32 registers; two combinational read ports (rs, rt); one write port written on the rising edge when RegWrite = 1; register $0 always reads 0. |
| `SignExtend` (sign_extend.v) | Extends the 16-bit immediate to 32 bits: sign extension, or zero extension when ZeroExt = 1 (andi, ori). |
| `Mux2`, `Mux3` (mux.v) | Parameterised 2:1 and 3:1 multiplexers. |
| `ALU` (alu.v) | 32-bit ALU: AND, OR, ADD, SUB, SLT, NOR, SLL, SRL, LUI; Zero output for branches. |
| `ALUControlUnit` (alu_control.v) | Converts ALUOp (from the main control) and funct into the 4-bit ALU operation. |
| `DataMemory` (data_memory.v) | 256 × 32 RAM; synchronous write when MemWrite = 1; combinational read when MemRead = 1. |
| `ControlUnit` (control_unit.v) | Main control: decodes the opcode (and funct for jr) into all control signals. |
| `Datapath` (datapath.v) | Connects all components; contains the RegDst, ALUSrc and MemtoReg muxes and the next-PC logic. |
| `MIPS_SingleCycle` (mips_cpu.v) | Top level: ControlUnit + Datapath. |

### 4.3 Multiplexers and next-PC logic

| Mux | Select | Inputs |
|---|---|---|
| RegDst | RegDst (2 bits) | 00 rt (I-type), 01 rd (R-type), 10 register 31 ($ra, for jal) |
| ALUSrc | ALUSrc | 0 register rt, 1 extended immediate |
| MemtoReg | MemtoReg (2 bits) | 00 ALU result, 01 data memory, 10 PC + 4 (jal) |
| Branch | PCSrc = (Branch · Zero) + (BranchNE · Zero') | PC + 4 or branch target PC + 4 + (imm << 2) |
| Jump | Jump | previous result or jump target {PC+4[31:28], address, 00} |
| JumpReg | JumpReg | previous result or register rs (jr) |

## 5. Control unit

### 5.1 Main control table

Abbreviations: RD = RegDst, AS = ALUSrc, MtR = MemtoReg, RW = RegWrite, MR = MemRead, MW = MemWrite,
Br = Branch, BNE = BranchNE, J = Jump, JR = JumpReg, ZE = ZeroExt. `jr` is an R-type instruction (opcode 000000)
recognised by funct = 001000.

| Instr. | Opcode | RD | AS | MtR | RW | MR | MW | Br | BNE | J | JR | ZE | ALUOp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-type | 000000 | 01 | 0 | 00 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 010 |
| jr | 000000 | 00 | 0 | 00 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 010 |
| lw | 100011 | 00 | 1 | 01 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 000 |
| sw | 101011 | 00 | 1 | 00 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 000 |
| beq | 000100 | 00 | 0 | 00 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 001 |
| bne | 000101 | 00 | 0 | 00 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 001 |
| addi | 001000 | 00 | 1 | 00 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 000 |
| slti | 001010 | 00 | 1 | 00 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 101 |
| andi | 001100 | 00 | 1 | 00 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 011 |
| ori | 001101 | 00 | 1 | 00 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 100 |
| lui | 001111 | 00 | 1 | 00 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 110 |
| j | 000010 | 00 | 0 | 00 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 000 |
| jal | 000011 | 10 | 0 | 10 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 000 |

Any other opcode keeps every signal at 0, so an unknown instruction changes no register or memory word.
Assigning defaults at the start of the `always @(*)` block also prevents latches.

### 5.2 ALU control table

| ALUOp | Instructions | funct | ALU operation | ALUControl |
|---|---|---|---|---|
| 000 | lw, sw, addi | – | add | 0010 |
| 001 | beq, bne | – | subtract | 0110 |
| 010 | R-type | 100000 / 100010 / 100100 / 100101 | add / sub / and / or | 0010 / 0110 / 0000 / 0001 |
| 010 | R-type | 100111 / 101010 | nor / slt | 1100 / 0111 |
| 010 | R-type | 000000 / 000010 | sll / srl | 0011 / 0100 |
| 011 | andi | – | and | 0000 |
| 100 | ori | – | or | 0001 |
| 101 | slti | – | set on less than | 0111 |
| 110 | lui | – | B << 16 | 0101 |

The first three ALUOp values are Lab 13's 2-bit codes 00, 01 and 10 with a leading 0, and the first five
ALUControl codes are the Lab 11 codes, so the design stays compatible with the lab modules.

### 5.3 How the main instruction types flow through the datapath

- **R-type (add):** read rs and rt → ALU (operation from funct) → write the result into rd.
- **lw:** read rs → ALU adds the sign-extended offset → data memory read → write into rt.
- **sw:** read rs and rt → ALU computes the address → rt is written into data memory on the clock edge.
- **beq / bne:** read rs and rt → ALU subtracts → Zero decides whether PC = PC + 4 + offset × 4.
- **j:** PC = {PC+4[31:28], 26-bit address, 00}.
- **jal:** same as j, and PC + 4 is written into $ra (register 31).
- **jr:** PC = value of register rs; nothing is written.

## 6. Verification

### 6.1 Method

1. **Unit test benches** test the ALU (12 cases, including wrap-around and signed compare), the control
   unit together with the ALU control (all 20 instructions plus an unknown opcode), and the register file
   and data memory (write only on the clock edge, $0 stays 0, RegWrite/MemRead behaviour).
2. **System test benches** load a program, reset the CPU, run until the halt instruction
   `beq $zero, $zero, -1`, print a cycle-by-cycle trace with the disassembled instruction, and compare every
   result register and memory word with the expected value (PASS/FAIL per check).
3. **Golden model:** a Python instruction-set simulator (`tools/mips.py`) runs the same machine code. The
   test benches write the final PC, all 32 registers and the data memory to a file, and the script requires
   an exact match.

### 6.2 Test programs

| Program | Description | Expected result | Cycles |
|---|---|---|---|
| lab13_table3 | Lab 13 manual's 19-instruction program (same machine code) | $t0=5, $t1=10, $t2=15, $t3=5, $t4=0, $t5=15, $t6=1, $t7=15, $s0=0, $s1=7, $s2=−3, $s3=1, Mem[4]=15, Mem[8]=−3 | 16 |
| sum_1_to_10 | Lab 13 Task 4: 1 + 2 + … + 10 | Mem[12] = 55 | 45 |
| factorial | 5! with a shift-and-add multiply subroutine | Mem[0] = 120 | 127 |
| demo | stores {7, −2, 15, 3, 10, 1}; `jal sum`; `jal sort` (bubble sort); range; logic/shift tests | array {−2, 1, 3, 7, 10, 15}, Mem[64]=34, Mem[68]=17, Mem[72]=0x12345678 | 255 |

### 6.3 Results

| Test bench | Checks | Result |
|---|---|---|
| tb_alu | 12 | all pass |
| tb_control | 21 | all pass |
| tb_memories | 6 | all pass |
| tb_lab13 | 15 | all pass |
| tb_sum | 4 | all pass |
| tb_factorial | 4 | all pass |
| tb_demo | 26 | all pass |
| Golden model comparison | 4 programs (PC, 32 registers, data memory) | identical |

Console output of the Lab 13 program (from `tb_lab13`):

```
cycle  PC        instr     assembly                      | write-back
    0  00000000  20080005  addi $t0, $zero, 5    | $t0 <= 5
    1  00000004  2009000a  addi $t1, $zero, 10   | $t1 <= 10
    2  00000008  01095020  add  $t2, $t0, $t1    | $t2 <= 15
    3  0000000c  01285822  sub  $t3, $t1, $t0    | $t3 <= 5
    4  00000010  01096024  and  $t4, $t0, $t1    | $t4 <= 0
    5  00000014  01096825  or   $t5, $t0, $t1    | $t5 <= 15
    6  00000018  0109702a  slt  $t6, $t0, $t1    | $t6 <= 1
    7  0000001c  ac0a0004  sw   $t2, 4($zero)    | Mem[4] <= 15
    8  00000020  8c0f0004  lw   $t7, 4($zero)    | $t7 <= 15
    9  00000024  11ea0001  beq  $t7, $t2, 1      | PC -> 0000002c
   10  0000002c  11090001  beq  $t0, $t1, 1
   11  00000030  20110007  addi $s1, $zero, 7    | $s1 <= 7
   12  00000034  2112fff8  addi $s2, $t0, -8     | $s2 <= -3
   13  00000038  0240982a  slt  $s3, $s2, $zero  | $s3 <= 1
   14  0000003c  08000011  j    0x00000044       | PC -> 00000044
   15  00000044  ac120008  sw   $s2, 8($zero)    | Mem[8] <= -3
HALT reached at PC = 0x00000048 after 16 clock cycles (1 instruction per cycle)
ALL 15 CHECKS PASSED
```

### 6.4 Waveform

![Waveform of the Lab 13 program: PC, instruction, write-back data, ALU result and control signals](figures/waveform_lab13.png)

Reading the waveform: the PC advances by 4 each cycle; at PC = 0x24 (`beq $t7, $t2`) the ALU result is 0,
Zero and PCSrc go high and the next PC is 0x2C, so the instruction at 0x28 is skipped. At 0x2C the
subtraction gives 0xFFFFFFFB, Zero = 0 and the branch is not taken. At 0x3C the `j` instruction raises
Jump and the PC moves to 0x44, skipping 0x40. MemWrite is high exactly for the two `sw` instructions.

## 7. Timing analysis

Using typical component delays (memory access 200 ps, register file read or write 100 ps, ALU 200 ps,
adders and multiplexers ignored):

| Instruction | Instr. memory | Reg. read | ALU | Data memory | Reg. write | Total |
|---|---|---|---|---|---|---|
| R-type, addi, andi, ori, slti, lui | 200 | 100 | 200 | – | 100 | 600 ps |
| lw | 200 | 100 | 200 | 200 | 100 | **800 ps** |
| sw | 200 | 100 | 200 | 200 | – | 700 ps |
| beq, bne | 200 | 100 | 200 | – | – | 500 ps |
| jr | 200 | 100 | – | – | – | 300 ps |
| j | 200 | – | – | – | – | 200 ps |
| jal | 200 | – | – | – | 100 | 300 ps |

The clock period must cover the slowest instruction, `lw`: 800 ps, i.e. 1.25 GHz. Every other instruction
also takes 800 ps, which wastes time; the demo program's 255 instructions take 255 × 0.8 ns = 204 ns.
This is the main weakness of the single-cycle design and the motivation for multicycle and pipelined
processors, where the clock period is set by the slowest stage instead of the slowest instruction.

## 8. How to run

**EDA Playground:** select Icarus Verilog 12.0, paste `eda-playground/demo/design.sv` into the design pane and
`eda-playground/demo/testbench.sv` into the testbench pane, add a file `program.mem` with the contents of
`eda-playground/demo/program.mem`, tick "Open EPWave after run" and click Run.

**Local:** `sh run_all.sh` assembles all programs, runs the seven test benches and the golden-model comparison.

**New programs:** write assembly in a `.asm` file and run `python3 tools/mips.py asm file.asm program.mem`;
`python3 tools/mips.py sim file.asm` prints the expected registers and memory.

## 9. Conclusion

A complete 32-bit single-cycle MIPS processor was designed in Verilog by combining the Lab 9–13 modules and
extending the instruction set from 10 to 20 instructions, including subroutine calls with `jal` and `jr`.
The two-level control (main control + ALU control) kept the design simple to extend: each new instruction
needed only a row in the control table and, where necessary, one new mux input or ALU operation. Unit tests,
self-checking system tests with four programs and an independent golden model all agree, so the processor
executes every implemented instruction correctly.

**Possible extensions:** a 5-stage pipeline with forwarding and hazard detection; byte and half-word loads and
stores; `mult`/`div` with HI/LO registers; exceptions for overflow and undefined instructions.

## Appendix A – Demo program (assembly and machine code)

```
addr  code      assembly
0x00  20100000  addi $s0, $zero, 0        # base address of the array
0x04  20080007  addi $t0, $zero, 7
0x08  AE080000  sw   $t0, 0($s0)
0x0C  2008FFFE  addi $t0, $zero, -2
0x10  AE080004  sw   $t0, 4($s0)
0x14  2008000F  addi $t0, $zero, 15
0x18  AE080008  sw   $t0, 8($s0)
0x1C  20080003  addi $t0, $zero, 3
0x20  AE08000C  sw   $t0, 12($s0)
0x24  2008000A  addi $t0, $zero, 10
0x28  AE080010  sw   $t0, 16($s0)
0x2C  20080001  addi $t0, $zero, 1
0x30  AE080014  sw   $t0, 20($s0)
0x34  20110006  addi $s1, $zero, 6        # n = 6
0x38  0C000021  jal  sum                  # $v0 = 34
0x3C  AC020040  sw   $v0, 64($zero)
0x40  0C00002A  jal  sort
0x44  8E120000  lw   $s2, 0($s0)          # min = -2
0x48  8E130014  lw   $s3, 20($s0)         # max = 15
0x4C  0272A022  sub  $s4, $s3, $s2        # range = 17
0x50  AC140044  sw   $s4, 68($zero)
0x54  3C091234  lui  $t1, 0x1234
0x58  35295678  ori  $t1, $t1, 0x5678     # 0x12345678
0x5C  312A00FF  andi $t2, $t1, 0x00FF     # 0x78
0x60  000A5900  sll  $t3, $t2, 4          # 0x780
0x64  00096402  srl  $t4, $t1, 16         # 0x1234
0x68  014BA825  or   $s5, $t2, $t3        # 0x7F8
0x6C  00006827  nor  $t5, $zero, $zero    # -1
0x70  012DB024  and  $s6, $t1, $t5        # 0x12345678
0x74  29AE0000  slti $t6, $t5, 0          # 1
0x78  2A8F000A  slti $t7, $s4, 10         # 0
0x7C  AC160048  sw   $s6, 72($zero)
0x80  1000FFFF  done: beq $zero, $zero, done   # halt
0x84  00001020  sum:  add  $v0, $zero, $zero
0x88  00004020        add  $t0, $zero, $zero
0x8C  02004820        add  $t1, $s0, $zero
0x90  8D2A0000  sumlp: lw  $t2, 0($t1)
0x94  004A1020        add  $v0, $v0, $t2
0x98  21290004        addi $t1, $t1, 4
0x9C  21080001        addi $t0, $t0, 1
0xA0  1511FFFB        bne  $t0, $s1, sumlp
0xA4  03E00008        jr   $ra
0xA8  2228FFFF  sort: addi $t0, $s1, -1
0xAC  1100000F  outer: beq $t0, $zero, sortret
0xB0  00004820        add  $t1, $zero, $zero
0xB4  02005020        add  $t2, $s0, $zero
0xB8  0128582A  inner: slt $t3, $t1, $t0
0xBC  11600009        beq  $t3, $zero, nextps
0xC0  8D4C0000        lw   $t4, 0($t2)
0xC4  8D4D0004        lw   $t5, 4($t2)
0xC8  01AC702A        slt  $t6, $t5, $t4
0xCC  11C00002        beq  $t6, $zero, noswap
0xD0  AD4D0000        sw   $t5, 0($t2)
0xD4  AD4C0004        sw   $t4, 4($t2)
0xD8  21290001  noswap: addi $t1, $t1, 1
0xDC  214A0004        addi $t2, $t2, 4
0xE0  0800002E        j    inner
0xE4  2108FFFF  nextps: addi $t0, $t0, -1
0xE8  0800002B        j    outer
0xEC  03E00008  sortret: jr $ra
```

## Appendix B – Source files

All Verilog source, test benches, programs and scripts are in the project folder:
`rtl/` (11 design modules), `tb/` (7 test benches), `programs/` (4 programs), `tools/` (assembler,
golden model, EDA Playground builder, waveform plotter), `eda-playground/` (ready-to-paste files).
