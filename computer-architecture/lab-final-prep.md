# Computer Architecture (EEE 341 style) – Lab Final Prep

Lab final: **Tuesday 22 December 2026** (announced by the lab instructor on 11 December).
Focus: **Labs 9 to 13** (memory, register file, ALU and execute unit, single‑cycle datapath, control unit and complete MIPS processor), plus the basics from Labs 1 to 8 that those labs are built on.

Every piece of Verilog in this file and in [`lab/`](lab/) was compiled and simulated with Icarus Verilog 12 (the same simulator EDA Playground offers). All test benches print **PASS**. Run them all with `sh lab/run_all.sh`.

**What the lab instructor stressed in the CA (Lab) group (19–20 Dec Q&A)** — expect these in the viva:
- A **decoder** generates all minterms of its inputs (that is why it is the register file's write‑enable generator: exactly one output is 1).
- A **multiplexer** picks the ALU's second input: **rt** for `add`, the **sign‑extended Instr[15:0]** for `addi` (that mux is ALUSrc).
- Memories are declared `reg` because they **store** values.
- **Writing** needs the write enable (WE) **and** the clock edge; **reading** needs neither (asynchronous read).
- An 8‑bit unsigned cell holds **0 to 255** (signed: −128 to +127).
- The CA **project** is the single‑cycle MIPS processor of the Lab 13 manual, in Verilog only (no hardware). `lab/lab13-processor/mips_all_in_one.v` + `mips_tb.v` + `program.mem` is exactly that, in the EDA Playground layout (design.sv / testbench.sv / program.mem).

---

## Contents

1. [How to use this the night before](#1-how-to-use-this-the-night-before)
2. [Exam-day setup (EDA Playground / Vivado)](#2-exam-day-setup)
3. [Verilog you must be able to write from memory](#3-verilog-you-must-be-able-to-write-from-memory)
4. [Labs 1–8 in one page](#4-labs-18-in-one-page)
5. [Lab 9 – Memory (ROM, RAM, data memory)](#5-lab-9--memory)
6. [Lab 10 – Register file](#6-lab-10--register-file)
7. [Lab 11 – ALU, ALU control, sign extend, execute unit](#7-lab-11--alu-alu-control-sign-extend-execute-unit)
8. [Lab 12 – Single-cycle datapath](#8-lab-12--single-cycle-datapath)
9. [Lab 13 – Control unit and complete processor](#9-lab-13--control-unit-and-complete-processor)
10. [MIPS encoding cheat sheet + hand assembly](#10-mips-encoding-cheat-sheet)
11. [Practice lab-final tasks with solutions](#11-practice-lab-final-tasks-with-solutions)
12. [Viva questions (short answers)](#12-viva-questions)
13. [Mistakes that cost marks](#13-mistakes-that-cost-marks)

File map:

| Folder | What is inside |
|---|---|
| `lab/lab01-08-basics/` | full adder, 8:1 mux, 4‑bit add/sub (dataflow + structural, V and Z), 4‑bit ALU with invert controls and flags, overflow in 3 styles, shift register, 32‑bit register |
| `lab/lab09-memory/` | Fibonacci ROM (case), 64×32 ROM ($readmemh), 16×8 RAM, 256×32 DataMemory |
| `lab/lab10-register-file/` | 4×8 structural register file, 32×32 `RegisterFile`, ROM + register file top, write‑through version |
| `lab/lab11-alu-execute/` | `ALU`, `ALUControlUnit`, `SignExtend`, `ExecuteUnit` |
| `lab/lab12-datapath/` | `ProgramCounter`, `InstructionMemory`, `FetchUnit`, `Datapath` (branch + jump), `program.mem` |
| `lab/lab13-processor/` | `ControlUnit`, `MIPS_SingleCycle`, **`mips_all_in_one.v`** (whole CPU in one file for EDA Playground), test programs (Table 3, sum 1..10, 6×7) |
| `lab/lab13-processor/extended/` | Processor extended with **bne, andi, ori, nor, sll** (likely "modify the processor" task) |

---

## 1. How to use this the night before

1. Read section 3 once. Every lab task is built from those 10 patterns.
2. For Labs 9 to 13, **type** the main module yourself without looking, then compare. Typing it once is what makes it stick in a lab exam.
3. Memorise the control table (section 9) and the ALU control table (section 7). They come up in the lab task, the viva and the theory paper.
4. Do two practice tasks from section 11 on EDA Playground, timed (aim for 30 minutes each).
5. Read section 12 (viva) last.

---

## 2. Exam-day setup

**EDA Playground**
- Left pane = testbench (`testbench.sv`), right pane = design (`design.sv`). Plain Verilog works in `.sv` files.
- Tools & Simulators: **Icarus Verilog 12**. Tick **Open EPWave after run** for the waveform.
- For a waveform you need this in the test bench `initial` block:
  ```verilog
  $dumpfile("dump.vcd"); $dumpvars(0, tb_name);
  ```
- A memory file (`program.mem`, `rom_init.hex`): click the **+** tab in the design pane, name it exactly as in `$readmemh("program.mem", mem);`, paste one hex word per line.
- Several modules can sit in one design file; that is the easiest way in an exam (see `mips_all_in_one.v`).

**Vivado**
- Add the `.mem`/`.hex` file as a **simulation source**, or use a full path with forward slashes, otherwise memory stays `X`.
- Set the test bench as the simulation top.

**Before you call the examiner:** it compiles, every output is driven (no `X`/`Z` in the wave), the test bench prints expected vs got, and the waveform shows clock, inputs and outputs with readable radix (hex/signed).

---

## 3. Verilog you must be able to write from memory

```verilog
// 1. Combinational, dataflow
assign y = sel ? b : a;                     // 2:1 mux
assign z = (result == 32'd0);               // zero flag   (or  ~|result)

// 2. Combinational, behavioral (always @(*), assign every output on every path)
always @(*) begin
  y = 0;                                    // default -> no latch
  case (sel)
    2'b00: y = a & b;
    2'b01: y = a | b;
    default: y = 0;
  endcase
end

// 3. Flip-flop / register with sync reset and enable (non-blocking <=)
always @(posedge clk)
  if (rst)     q <= 0;
  else if (en) q <= d;

// 4. Memory = array of registers
reg [31:0] mem [0:255];                     // 256 words of 32 bits
always @(posedge clk) if (we) mem[addr] <= din;   // sync write
assign dout = mem[addr];                          // async read

// 5. Load memory from file
initial $readmemh("program.mem", mem);

// 6. Sign / zero extension, replication, concatenation
assign sext = {{16{imm[15]}}, imm};
assign zext = {16'b0, imm};
assign jaddr = {pc_plus4[31:28], instr[25:0], 2'b00};

// 7. Signed compare (slt)
assign lt = ($signed(a) < $signed(b)) ? 32'd1 : 32'd0;

// 8. Parameterised module + instance by name
module Register #(parameter WIDTH = 8) (output reg [WIDTH-1:0] Q, input [WIDTH-1:0] D, input clk, rst, en);
Register #(32) pc (.Q(pc_q), .D(next_pc), .clk(clk), .rst(rst), .en(1'b1));

// 9. Test bench skeleton
`timescale 1ns/1ps
module tb;
  reg clk = 0, rst;  /* inputs are reg */  wire [31:0] out;  /* outputs are wire */
  dut uut (.clk(clk), .rst(rst), .out(out));
  always #10 clk = ~clk;                    // period 20
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    rst = 1; @(negedge clk) rst = 0;        // change inputs at the falling edge
    repeat (10) @(negedge clk);
    $display("out = %h", out);
    $finish;
  end
endmodule

// 10. Self-checking line
if (got === exp) $display("PASS"); else $display("FAIL got %h exp %h", got, exp);
```

Rules worth saying in the viva:
- `wire` is driven by `assign` or a module output; `reg` is assigned inside `always`/`initial`. `reg` does **not** always mean a flip‑flop.
- Clocked logic: `<=` (non‑blocking). Combinational `always @(*)`: `=` (blocking).
- `always @(*)` puts every signal read into the sensitivity list automatically.
- Missing `default`/missing assignment in a combinational `always` → **latch**.
- `&`, `|`, `~` are bitwise (vectors). `&&`, `||`, `!` are logical (true/false). Not interchangeable.
- `===` compares `x`/`z` too; use it in checks so an `X` result is reported as FAIL.

---

## 4. Labs 1–8 in one page

Code: `lab/lab01-08-basics/basics.v` (test bench checks all 512 add/sub cases and the Lab 6 table).

**Modeling styles** (Labs 1–5): *gate level/structural* (`and`, `xor`, instances), *dataflow* (`assign`), *behavioral* (`always`, `case`, `if`).

**Full adder (gate level)**
```verilog
module full_adder (output Sum, Cout, input A, B, Cin);
  wire x1, x2, x3;
  xor (x1, A, B);  xor (Sum, x1, Cin);
  and (x2, A, B);  and (x3, x1, Cin);
  or  (Cout, x2, x3);
endmodule
```

**8:1 mux (Lab 3)**: `assign Y = D[S];` or the chain of `?:`. Boolean: Y = Σ (minterm of S2S1S0)·Di.

**4‑bit adder/subtractor (Lab 4)**: S=0 add, S=1 subtract. `Bx = B ^ {4{S}}`, carry‑in = S, so A + ~B + 1 = A − B.
- `V = C3 ^ C4` (carry into MSB xor carry out) = `(A3 & Bx3 & ~R3) | (~A3 & ~Bx3 & R3)`.
- `Z = ~(R0 | R1 | R2 | R3)`.
- Carry‑out alone is **unsigned** overflow; V is **signed** overflow. 4‑bit signed range is −8 … +7.

**4‑bit ALU (Lab 5)**: control `{A_invert, B_invert, Op}`: 0000 AND, 0001 OR, 0010 ADD, 0011 XOR, 1100 NOR (= ~A & ~B), 1101 NAND (= ~A | ~B), 0110 SUB (= A + ~B + 1). This is exactly the MIPS ALU control idea: bit 2 (`B_invert`) also acts as carry‑in.

**Flags (Lab 6)**: Z from the result; V only for ADD/SUB, 0 for logic.
- Add: `V = ~(A3 ^ B3) & (A3 ^ S3)` (same sign in, different sign out).
- Sub A−B: `V = (A3 ^ B3) & (A3 ^ D3)`.
- Test table: 3+2=0101 V0; 7+1=1000 **V1**; −8+(−1)=0111 **V1**; 3−3=0000 **Z1**; −8−1=0111 **V1**; 0101 AND 1010 = 0000 Z1.

**Sequential (Lab 8)**: shift register `Q <= {SI, Q[3:1]}` (shift right); 32‑bit register: reset > enable > hold.
- Clock with 70 % duty, period 10 ns: `always begin clk = 1; #7; clk = 0; #3; end`
- 1 GHz: period 1 ns → `` `timescale 1ns/1ps `` and `always #0.5 clk = ~clk;`
- f = 1/T. 20 ns period → 50 MHz.

---

## 5. Lab 9 – Memory

Concepts: n address lines → 2ⁿ words; capacity = 2ⁿ × m bits. ROM: address in, data out (combinational). RAM: plus data in + write enable. **Synchronous write, asynchronous read** (same as register file and data memory later).

### Task 1 – 16×8 ROM with Fibonacci (case statement)
`lab/lab09-memory/rom_16x8.v`
```verilog
module ROM_16x8 (output reg [7:0] data, input [3:0] addr);
  always @(*)
    case (addr)
      4'h0: data = 8'h00;  4'h1: data = 8'h01;  4'h2: data = 8'h01;  4'h3: data = 8'h02;
      4'h4: data = 8'h03;  4'h5: data = 8'h05;  4'h6: data = 8'h08;  4'h7: data = 8'h0D;
      4'h8: data = 8'h15;  4'h9: data = 8'h22;  4'hA: data = 8'h37;  4'hB: data = 8'h59;
      4'hC: data = 8'h90;  4'hD: data = 8'hE9;  4'hE: data = 8'h79;  4'hF: data = 8'h62;
      default: data = 8'h00;
    endcase
endmodule
```
**Comment on the last two entries** (asked in the report): F(14) = 377 = 0x179 and F(15) = 610 = 0x262 need 9–10 bits, so an 8‑bit word keeps only the low byte: 0x79 (121) and 0x62 (98). The table is *truncated*, so they look smaller than F(13) = 233.

### Task 2 – 64×32 instruction ROM with `$readmemh`
```verilog
module ROM_64x32 (output [31:0] data, input [5:0] addr);
  reg [31:0] mem [0:63];
  integer i;
  initial begin
    for (i = 0; i < 64; i = i + 1) mem[i] = 32'h0;   // unused words = 0 (else X)
    $readmemh("rom_init.hex", mem);
  end
  assign data = mem[addr];
endmodule
```
`rom_init.hex`: `20080005 2009000A 01095020 01285822 01096024 01096825 0109702A AC0A0000 8C0F0000` (one per line). Reading an unused address (e.g. 40) gives `00000000` because of the zero loop; without it you would see `xxxxxxxx`. The simulator warning "not enough words in the file" is harmless.

### Task 3 – 16×8 RAM
```verilog
module RAM_16x8 (output [7:0] dout, input [7:0] din, input [3:0] addr, input clk, we);
  reg [7:0] mem [0:15];
  always @(posedge clk) if (we) mem[addr] <= din;
  assign dout = mem[addr];
endmodule
```
Test bench (`ram_16x8_tb.v`) does (a) write `{i,i}` to location i, (b) read back with PASS/FAIL, (c) `we=0` while din changes → no change, (d) shows value changes only at the rising edge (old value 77 before the edge, C3 after).

### Task 4 – 256×32 data memory (used again in Labs 12/13)
```verilog
module DataMemory (output [31:0] ReadData, input [31:0] Address, WriteData,
                   input clk, MemWrite, MemRead);
  reg [31:0] mem [0:255];
  integer i;
  initial for (i = 0; i < 256; i = i + 1) mem[i] = 0;
  always @(posedge clk) if (MemWrite) mem[Address[9:2]] <= WriteData;
  assign ReadData = MemRead ? mem[Address[9:2]] : 32'h0;
endmodule
```
Why `Address[9:2]`: MIPS addresses bytes, a word is 4 bytes, so bits [1:0] are the byte offset (always 00 for aligned words) and 256 words need 8 bits → [9:2]. Byte address 0x08 → word 2, 0x0C → word 3.

**Home assignment answers**
1. Volatile loses data when power is off (SRAM, DRAM). Non‑volatile keeps it (ROM, Flash).
2. 2¹² = 4096 words × 4 bytes = **16 KB**. 1 KB data memory = 256 words → bits **[9:2]**; [1:0] select a byte inside the word.
3. Asynchronous read: output follows the address with no clock (maps to distributed/LUT RAM). Synchronous read: output updates at a clock edge (Block RAM).
4. `$readmemh` loads hex text into an array (`$readmemb` binary). `@addr` lines move the load address; unlisted locations stay **X**.

---

## 6. Lab 10 – Register file

Rules: (1) two **asynchronous** reads, (2) **synchronous** write at posedge when RegWrite = 1, (3) **$0 is always 0**, writes ignored, (4) read and write of the same register in one cycle → old value during the cycle, new after the edge.

### Task 2 – 32×32 `RegisterFile` (the one you reuse everywhere)
```verilog
module RegisterFile (
  output [31:0] ReadData1, ReadData2,
  input  [31:0] WriteData,
  input  [4:0]  ReadReg1, ReadReg2, WriteReg,
  input         RegWrite, clk, rst
);
  reg [31:0] regs [0:31];
  integer i;
  always @(posedge clk) begin
    if (rst)
      for (i = 0; i < 32; i = i + 1) regs[i] <= 32'b0;
    else if (RegWrite && WriteReg != 5'd0)
      regs[WriteReg] <= WriteData;
  end
  assign ReadData1 = (ReadReg1 == 5'd0) ? 32'b0 : regs[ReadReg1];
  assign ReadData2 = (ReadReg2 == 5'd0) ? 32'b0 : regs[ReadReg2];
endmodule
```
`register_file_tb.v` performs checks (a)–(g) with PASS/FAIL (all pass: reset, A5A50000+i, both ports ascending/descending, $0 stays 0, RegWrite=0 hold, read‑during‑write old→new, same register on both ports).

### Task 1 – 4×8 structural version
Four `Register #(8)` + `Decoder_2to4` (outputs = load enables, enabled by RegWrite) + two `Mux4to1_8` (one per read port). See `regfile_4x8_structural.v`. Draw: WriteData goes to all four D inputs; decoder picks which one loads; each mux picks which Q goes out.

### Task 4 – ROM + register file
`ReadReg1 = instr[25:21]` (rs), `ReadReg2 = instr[20:16]` (rt). With $t0=5, $t1=10 the outputs are:

| addr | instr | rs, rt | ReadData1, ReadData2 | why |
|---|---|---|---|---|
| 0 | addi $t0,$zero,5 | 0, 8 | 0, 5 | I‑type: rs=$zero; rt is the *destination* $t0 |
| 1 | addi $t1,$zero,10 | 0, 9 | 0, 10 | same |
| 2 | add $t2,$t0,$t1 | 8, 9 | **5, 10** | both sources |
| 3 | sub $t3,$t1,$t0 | 9, 8 | 10, 5 | order swapped |
| 4–6 | and/or/slt | 8, 9 | 5, 10 | |
| 7 | sw $t2,0($zero) | 0, 10 | 0, 0 | $t2 not written yet in this lab |
| 8 | lw $t7,0($zero) | 0, 15 | 0, 0 | rt = destination $t7 |

**Home assignment answers**
1. R‑type reads rs and rt and writes rd in the same instruction → 2 read + 1 write port. 32 registers = 2⁵ → 5‑bit numbers.
2. Reads async so both operands are ready in the same cycle; write sync so the result is stored once, at the end of the cycle. With a level‑sensitive write, `add $t0,$t0,$t1` would keep feeding the new $t0 back through the ALU while the clock is high and add $t1 again and again.
3. 32 (really 31, $0 is constant) 32‑bit registers with enable, one 5‑to‑32 decoder, two 32‑bit 32:1 muxes. A 32:1 mux = 31 2:1 muxes per bit → 31 × 32 = 992 per port → **1984** 1‑bit 2:1 muxes.
4. Before the edge: old value; after: new value. Write‑through: add a bypass `(RegWrite && WriteReg==ReadReg1) ? WriteData : regs[ReadReg1]` (file `register_file_writethrough.v`), or write in the first half of the cycle and read in the second. Needed in a **pipelined** processor (write‑back and decode happen in the same cycle).

---

## 7. Lab 11 – ALU, ALU control, sign extend, execute unit

### ALU table (memorise)
| ALUControl | Op | Used by |
|---|---|---|
| 0000 | AND | and |
| 0001 | OR | or |
| 0010 | add | add, addi, lw, sw |
| 0110 | sub | sub, beq |
| 0111 | slt (signed) | slt |

### ALU control table (memorise)
| ALUOp | funct | ALUControl | instr |
|---|---|---|---|
| 00 | x | 0010 | lw, sw, addi |
| 01 | x | 0110 | beq |
| 10 | 100000 | 0010 | add |
| 10 | 100010 | 0110 | sub |
| 10 | 100100 | 0000 | and |
| 10 | 100101 | 0001 | or |
| 10 | 101010 | 0111 | slt |

```verilog
module ALU (output reg [31:0] Result, output Zero,
            input [31:0] A, B, input [3:0] ALUControl);
  always @(*)
    case (ALUControl)
      4'b0000: Result = A & B;
      4'b0001: Result = A | B;
      4'b0010: Result = A + B;
      4'b0110: Result = A - B;
      4'b0111: Result = ($signed(A) < $signed(B)) ? 32'd1 : 32'd0;
      default: Result = 32'd0;
    endcase
  assign Zero = (Result == 32'd0);
endmodule

module ALUControlUnit (output reg [3:0] ALUControl, input [1:0] ALUOp, input [5:0] funct);
  always @(*)
    case (ALUOp)
      2'b00: ALUControl = 4'b0010;
      2'b01: ALUControl = 4'b0110;
      2'b10: case (funct)
               6'b100000: ALUControl = 4'b0010;
               6'b100010: ALUControl = 4'b0110;
               6'b100100: ALUControl = 4'b0000;
               6'b100101: ALUControl = 4'b0001;
               6'b101010: ALUControl = 4'b0111;
               default:   ALUControl = 4'b0000;
             endcase
      default: ALUControl = 4'b0000;
    endcase
endmodule

module SignExtend (output [31:0] out, input [15:0] in);
  assign out = {{16{in[15]}}, in};     // 0005->00000005, 7FFF->00007FFF, 8000->FFFF8000, FFF8->FFFFFFF8
endmodule
```

### Task 4 – ExecuteUnit
```verilog
module ExecuteUnit (output [31:0] ALUResult, output Zero, input [31:0] instr,
                    input clk, rst, RegWrite, RegDst, ALUSrc, input [1:0] ALUOp);
  wire [31:0] rd1, rd2, signimm, srcB;  wire [4:0] writereg;  wire [3:0] aluctl;
  assign writereg = RegDst ? instr[15:11] : instr[20:16];
  assign srcB     = ALUSrc ? signimm : rd2;
  RegisterFile   rf (.ReadData1(rd1), .ReadData2(rd2), .WriteData(ALUResult),
                     .ReadReg1(instr[25:21]), .ReadReg2(instr[20:16]), .WriteReg(writereg),
                     .RegWrite(RegWrite), .clk(clk), .rst(rst));
  SignExtend     se (.out(signimm), .in(instr[15:0]));
  ALUControlUnit ac (.ALUControl(aluctl), .ALUOp(ALUOp), .funct(instr[5:0]));
  ALU            alu(.Result(ALUResult), .Zero(Zero), .A(rd1), .B(srcB), .ALUControl(aluctl));
endmodule
```
Results (simulated): addi 5, addi 10, add 15, sub 5, and 0, or 15, slt 1. Controls: addi → RegDst 0, ALUSrc 1, ALUOp 00; R‑type → RegDst 1, ALUSrc 0, ALUOp 10.

**Home assignment answers**
1. `sub $s0,$t3,$t1`: op 000000, rs 01011 ($t3=11), rt 01001 ($t1=9), rd 10000 ($s0=16), shamt 00000, funct 100010 → **0x01698022**.
   `addi $t2,$t0,-8`: op 001000, rs 01000, rt 01010, imm 1111111111111000 → **0x210AFFF8**.
2. I‑format has no rd field; the low 16 bits hold the immediate, so the destination sits in rt.
3. Without `$signed`, −1 = 0xFFFFFFFF is the biggest unsigned number, so `slt` of −1 < 1 gives 0 (wrong).
4. Multi‑level decoding: the main control only looks at the opcode; all R‑types share opcode 0, so funct is decoded by a small separate unit. Smaller, faster, easier to extend.

---

## 8. Lab 12 – Single-cycle datapath

Next PC = PC + 4, or for a taken beq: **PC + 4 + (SignImm << 2)**. Memories are 256 words, addressed by `addr[9:2]`. Data memory read is asynchronous (lw must read memory and write the register in the same cycle).

```verilog
module ProgramCounter (output reg [31:0] PC, input [31:0] NextPC, input clk, rst);
  always @(posedge clk) if (rst) PC <= 0; else PC <= NextPC;
endmodule

module InstructionMemory (output [31:0] instr, input [31:0] addr);
  reg [31:0] mem [0:255];
  initial $readmemh("program.mem", mem);
  assign instr = mem[addr[9:2]];
endmodule

module Datapath (
  output [31:0] PC, Instr, ALUResult, WriteData,
  output        Zero,
  input         clk, rst,
  input         RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump,
  input  [1:0]  ALUOp
);
  wire [31:0] PCPlus4, BranchTarget, JumpTarget, PCAfterBranch, NextPC;
  wire [31:0] ReadData1, ReadData2, SignImm, SrcB, MemReadData;
  wire [4:0]  WriteReg;  wire [3:0] ALUControl;  wire PCSrc;

  ProgramCounter    pcreg (.PC(PC), .NextPC(NextPC), .clk(clk), .rst(rst));
  InstructionMemory imem  (.instr(Instr), .addr(PC));
  assign PCPlus4  = PC + 32'd4;

  assign WriteReg = RegDst ? Instr[15:11] : Instr[20:16];
  RegisterFile rf (.ReadData1(ReadData1), .ReadData2(ReadData2), .WriteData(WriteData),
                   .ReadReg1(Instr[25:21]), .ReadReg2(Instr[20:16]), .WriteReg(WriteReg),
                   .RegWrite(RegWrite), .clk(clk), .rst(rst));
  SignExtend se (.out(SignImm), .in(Instr[15:0]));

  assign SrcB = ALUSrc ? SignImm : ReadData2;
  ALUControlUnit ac  (.ALUControl(ALUControl), .ALUOp(ALUOp), .funct(Instr[5:0]));
  ALU            alu (.Result(ALUResult), .Zero(Zero), .A(ReadData1), .B(SrcB), .ALUControl(ALUControl));

  DataMemory dmem (.ReadData(MemReadData), .Address(ALUResult), .WriteData(ReadData2),
                   .clk(clk), .MemWrite(MemWrite), .MemRead(MemRead));
  assign WriteData = MemtoReg ? MemReadData : ALUResult;      // back to register file

  assign BranchTarget  = PCPlus4 + (SignImm << 2);
  assign PCSrc         = Branch & Zero;
  assign PCAfterBranch = PCSrc ? BranchTarget : PCPlus4;
  assign JumpTarget    = {PCPlus4[31:28], Instr[25:0], 2'b00};  // Lab 13
  assign NextPC        = Jump ? JumpTarget : PCAfterBranch;
endmodule
```
For Lab 12 itself tie `Jump` to 0. Note the data memory gets `ReadData2` (rt) as its write data for `sw`.

### Table 1 completed (X = don't care)
| Instr | RegDst | ALUSrc | MemtoReg | RegWrite | MemRead | MemWrite | Branch | ALUOp | Jump |
|---|---|---|---|---|---|---|---|---|---|
| R‑type | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 10 | 0 |
| addi | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 00 | 0 |
| lw | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 00 | 0 |
| sw | X | 1 | X | 0 | 0 | 1 | 0 | 00 | 0 |
| beq | X | 0 | X | 0 | 0 | 0 | 1 | 01 | 0 |
| j | X | X | X | 0 | 0 | 0 | 0 | XX | 1 |

### Simulated trace (Tasks 3–4, `datapath_tb.v`)
```
PC=00 addi $t0 -> 5        PC=1C sw  $t2,4  -> addr 4, Mem[4]=15
PC=04 addi $t1 -> 10       PC=20 lw  $t7,4  -> 15
PC=08 add  $t2 -> 15       PC=24 beq $t7,$t2 -> Zero=1, TAKEN -> PC=2C (index 10 skipped)
PC=0C sub  $t3 -> 5        PC=2C beq $t0,$t1 -> 5-10=-5, Zero=0, NOT taken
PC=10 and  $t4 -> 0        PC=30 addi $s1 -> 7
PC=14 or   $t5 -> 15       Result: Mem[4]=15, $t7=15, $s0=0, $s1=7
PC=18 slt  $t6 -> 1
```

**Home assignment answers**
1. One instruction per cycle needs an instruction fetch *and* a data access in the same cycle; one single‑port memory cannot do both (structural hazard).
2. beq at 0x24, imm FFFC (−4): 0x24 + 4 + (−4 × 4) = 0x28 − 0x10 = **0x18**.
3. **lw**: instruction memory → register file read → ALU (address) → data memory → MemtoReg mux → register file write.
4. sw would also write a register: WriteReg would be rt (or rd, it is X) and the ALU result (the address) would be written into it, destroying that register.

---

### Opcode and funct reference (the "MIPS machine language" sheet shared in the CA lab group, 11 Dec)

R-type: op 0, fields op(6) rs(5) rt(5) rd(5) shamt(5) funct(6). I-type: op rs rt imm(16). J-type: op target(26). All values decimal.

| Instr | Fmt | op | funct | | Instr | Fmt | op | funct |
|---|---|---|---|---|---|---|---|---|
| add | R | 0 | 32 | | addi | I | 8 | |
| addu | R | 0 | 33 | | addiu | I | 9 | |
| sub | R | 0 | 34 | | andi | I | 12 | |
| subu | R | 0 | 35 | | ori | I | 13 | |
| and | R | 0 | 36 | | slti | I | 10 | |
| or | R | 0 | 37 | | sltiu | I | 11 | |
| slt | R | 0 | 42 | | lw | I | 35 | |
| sltu | R | 0 | 43 | | sw | I | 43 | |
| sll | R | 0 | 0 (rs = 0, shamt used) | | lui | I | 15 | (rs = 0) |
| srl | R | 0 | 2 | | beq | I | 4 | |
| mult / multu | R | 0 | 24 / 25 | | bne | I | 5 | |
| div / divu | R | 0 | 26 / 27 | | j | J | 2 | |
| mfhi / mflo | R | 0 | 16 / 18 | | jal | J | 3 | |
| jr | R | 0 | 8 | | mfc0 | R | 16 | 0 |

Worked encodings (checked with a script): `lw $t0, 8($s1)` → op 35, rs 17, rt 8, imm 8 → **0x8E280008**; `add $t0, $t1, $t2` → 0, 9, 10, 8, 0, 32 → **0x012A4020**; `beq $t0, $t1, -3` → 4, 8, 9, 0xFFFD → **0x1109FFFD**; `sll $t0, $t1, 2` → 0, 0, 9, 8, 2, 0 → **0x00094080**. Note that for beq/bne the sheet puts the register being compared in rs and the other in rt (beq $1, $2 is rs = 1, rt = 2), while for addi/lw the destination is rt.

## 9. Lab 13 – Control unit and complete processor

```verilog
module ControlUnit (
  output reg       RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump,
  output reg [1:0] ALUOp,
  input      [5:0] opcode
);
  always @(*) begin
    RegDst = 0; ALUSrc = 0; MemtoReg = 0; RegWrite = 0;     // safe defaults
    MemRead = 0; MemWrite = 0; Branch = 0; Jump = 0; ALUOp = 2'b00;
    case (opcode)
      6'b000000: begin RegDst = 1; RegWrite = 1; ALUOp = 2'b10; end              // R-type
      6'b001000: begin ALUSrc = 1; RegWrite = 1; end                             // addi
      6'b100011: begin ALUSrc = 1; MemtoReg = 1; RegWrite = 1; MemRead = 1; end  // lw
      6'b101011: begin ALUSrc = 1; MemWrite = 1; end                             // sw
      6'b000100: begin Branch = 1; ALUOp = 2'b01; end                            // beq
      6'b000010: begin Jump = 1; end                                             // j
      default: ;
    endcase
  end
endmodule

module MIPS_SingleCycle (output [31:0] PC, Instr, ALUResult, WriteData, input clk, rst);
  wire RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump, Zero;
  wire [1:0] ALUOp;
  ControlUnit cu (.RegDst(RegDst), .ALUSrc(ALUSrc), .MemtoReg(MemtoReg), .RegWrite(RegWrite),
                  .MemRead(MemRead), .MemWrite(MemWrite), .Branch(Branch), .Jump(Jump),
                  .ALUOp(ALUOp), .opcode(Instr[31:26]));
  Datapath dp (.PC(PC), .Instr(Instr), .ALUResult(ALUResult), .WriteData(WriteData), .Zero(Zero),
               .clk(clk), .rst(rst), .RegDst(RegDst), .ALUSrc(ALUSrc), .MemtoReg(MemtoReg),
               .RegWrite(RegWrite), .MemRead(MemRead), .MemWrite(MemWrite), .Branch(Branch),
               .Jump(Jump), .ALUOp(ALUOp));
endmodule
```
Hierarchical names used by the test bench: `uut.dp.rf.regs[8]` ($t0), `uut.dp.dmem.mem[1]` (byte address 4).

### Task 3 – full program (19 instructions, `lab13-processor/program.mem`)
Indices 13–18: `2112FFF8 addi $s2,$t0,-8`, `0240982A slt $s3,$s2,$zero`, `08000011 j 0x44`, `20100063 (skipped)`, `AC120008 sw $s2,8($zero)`, `1000FFFF beq $zero,$zero,-1` (halts at 0x48).

Test bench `mips_tb.v` → **all 15 checks PASS**: $t0 5, $t1 10, $t2 15, $t3 5, $t4 0, $t5 15, $t6 1, $t7 15, $s0 0, $s1 7, $s2 −3, $s3 1, Mem[4] 15, Mem[8] −3, PC 0x48.

Explaining the beq and j cycles in the waveform:
- **beq at 0x24**: ALU does $t7 − $t2 = 0 → Zero = 1 → PCSrc = 1 → next PC = 0x28 + 1×4 = 0x2C.
- **beq at 0x2C**: 5 − 10 = −5 (0xFFFFFFFB) → Zero = 0 → PC + 4 = 0x30.
- **j at 0x3C**: target field 0x000011 → {0000, 0x000011, 00} = 0x44 → index 16 skipped.
- **beq at 0x48** with offset −1: 0x4C − 4 = 0x48 → stays forever (halt).

### Task 4 – sum 1..10 (your own program, `sum_program.mem`)
```
addr  machine   assembly                     notes
0x00  20080000  addi $t0,$zero,0             sum = 0
0x04  20090001  addi $t1,$zero,1             i = 1
0x08  200A000B  addi $t2,$zero,11            limit = 11
0x0C  112A0003  loop: beq $t1,$t2,done       offset = (0x1C - 0x10)/4 = 3
0x10  01094020  add  $t0,$t0,$t1             sum += i
0x14  21290001  addi $t1,$t1,1               i++
0x18  08000003  j loop                       0x0C >> 2 = 3
0x1C  AC08000C  done: sw $t0,12($zero)       Mem[12] = 55
0x20  1000FFFF  beq $zero,$zero,-1           halt
```
Simulated: **Mem[12] = 55**, halt reached after **45 clock cycles** = 3 (setup) + 10 × 4 (loop body) + 1 (final beq) + 1 (sw).

To run: copy `sum_program.mem` over `program.mem` (no hardware change).

**Home assignment answers**
1. An unknown opcode must not change registers or memory, and full default assignment prevents latches.
2. Stuck at 0: RegDst → R‑type writes rt instead of rd; ALUSrc → addi/lw/sw use a register instead of the immediate; MemtoReg → lw writes the address instead of the data; RegWrite → no instruction can write a register; MemRead → lw loads 0; MemWrite → sw does nothing; Branch → beq never taken; Jump → j falls through.
3. Clock period = slowest instruction (lw) = 200 + 100 + 200 + 200 + 100 = **800 ps** (1.25 GHz). R‑type needs only 600 ps (no data memory), beq 500 ps, but everyone waits 800 ps. Single‑cycle wastes time on short instructions → motivation for multicycle and pipelining.
4. bne: opcode 000101; add a control signal BranchNE (ALUOp 01); `PCSrc = (Branch & Zero) | (BranchNE & ~Zero)`. Done in `extended/mips_extended.v`.

---

## 10. MIPS encoding cheat sheet

```
R: | op 6 | rs 5 | rt 5 | rd 5 | shamt 5 | funct 6 |
I: | op 6 | rs 5 | rt 5 |      immediate 16         |
J: | op 6 |             address 26                  |
```

| Register | Number | | Register | Number |
|---|---|---|---|---|
| $zero | 0 | | $t0–$t7 | 8–15 |
| $at | 1 | | $s0–$s7 | 16–23 |
| $v0–$v1 | 2–3 | | $t8–$t9 | 24–25 |
| $a0–$a3 | 4–7 | | $gp $sp $fp $ra | 28 29 30 31 |

| Instr | opcode (funct) | | Instr | opcode |
|---|---|---|---|---|
| add | 0 (0x20 = 100000) | | addi | 0x08 = 001000 |
| sub | 0 (0x22 = 100010) | | andi | 0x0C = 001100 |
| and | 0 (0x24 = 100100) | | ori | 0x0D = 001101 |
| or | 0 (0x25 = 100101) | | slti | 0x0A = 001010 |
| nor | 0 (0x27 = 100111) | | lw | 0x23 = 100011 |
| slt | 0 (0x2A = 101010) | | sw | 0x2B = 101011 |
| sll | 0 (0x00) | | beq | 0x04 = 000100 |
| srl | 0 (0x02) | | bne | 0x05 = 000101 |
| jr | 0 (0x08) | | j / jal | 0x02 / 0x03 |

**Branch offset** = (target − (PC + 4)) / 4. **Jump field** = target >> 2 (26 bits).
R‑type order in assembly is `rd, rs, rt`; in the machine word it is `rs, rt, rd`.

Worked example, `add $t2,$t0,$t1`:
```
000000 01000 01001 01010 00000 100000
0000 0001 0000 1001 0101 0000 0010 0000 = 0x01095020
```
Worked example, `lw $t7,4($zero)`: 100011 00000 01111 0000000000000100 = **0x8C0F0004**.
Worked example, `beq $t7,$t2,+1`: 000100 01111 01010 0000000000000001 = **0x11EA0001**.

Decoding goes the other way: write the hex as binary, cut it 6‑5‑5‑5‑5‑6 (or 6‑5‑5‑16).

---

## 11. Practice lab-final tasks with solutions

Every solution below was simulated. Try each one first, then compare.

**P1. Design an 8×4 RAM (3‑bit address, 4‑bit data) with sync write and async read and show a write happens only at the rising edge.**
Same as `RAM_16x8` with `reg [3:0] mem [0:7]; input [2:0] addr; input [3:0] din; output [3:0] dout`. Test: set we=1, change din just before and after an edge, show dout changes only at the edge.

**P2. Write a 4‑bit ALU with ops: 00 add, 01 sub, 10 and, 11 or, plus Zero and Overflow.**
```verilog
module alu_p2 (output reg [3:0] Y, output reg V, output Z, input [3:0] A, B, input [1:0] op);
  always @(*) begin
    V = 0;
    case (op)
      2'b00: begin Y = A + B; V = ~(A[3]^B[3]) & (A[3]^Y[3]); end
      2'b01: begin Y = A - B; V =  (A[3]^B[3]) & (A[3]^Y[3]); end
      2'b10: Y = A & B;
      2'b11: Y = A | B;
    endcase
  end
  assign Z = ~|Y;
endmodule
```

**P3. Make the register file write‑through.** → `lab10-register-file/register_file_writethrough.v` (bypass mux on each read port, $0 check first).

**P4. Add `bne` to the processor.** Control: opcode 000101 → `BranchNE = 1, ALUOp = 01`. Datapath: `PCSrc = (Branch & Zero) | (BranchNE & ~Zero)`. Tested in `extended/`.

**P5. Add `andi` and `ori`.** They need **zero extension** (`{16'b0, imm}`) and their own ALU operation, so widen ALUOp to 3 bits (011 → AND, 100 → OR) and add a control signal `ZeroExt`. `ori $t1,$zero,0xF0F0` must give 0x0000F0F0 (sign extension would wrongly give 0xFFFFF0F0). Tested in `extended/`.

**P6. Add `nor` and `sll` (R‑type).** ALU control: funct 100111 → 1100 (`~(A|B)`); funct 000000 → shift code; ALU gets `shamt = Instr[10:6]` and computes `B << shamt` (sll shifts **rt**). Tested: `nor $t3,$t0,$zero` = 0xFFFFFFFA, `sll $t4,$t0,3` = 40.

**P7. Hand‑assemble and run: multiply 6 × 7 by repeated addition, store at byte address 16.**
```
20080006 addi $t0,$zero,6        11200003 loop: beq $t1,$zero,done (+3)
20090007 addi $t1,$zero,7        01485020 add  $t2,$t2,$t0
200A0000 addi $t2,$zero,0        2129FFFF addi $t1,$t1,-1
08000003 j loop                  AC0A0010 done: sw $t2,16($zero)
1000FFFF halt
```
Simulated: Mem[16] = **42** after 33 cycles (`multiply_program.mem`).

**P8. Fill the control signals for `lw $s0, 8($t1)` and give the value on every mux.**
RegDst 0 (write rt = $s0), ALUSrc 1 (B = 8), ALUControl 0010 (add $t1 + 8), MemRead 1, MemtoReg 1 (write memory data), RegWrite 1, MemWrite 0, Branch 0, Jump 0. PC ← PC + 4.

**P9. What does the processor do with `0x1109FFFE` at PC 0x40 if $t0 = $t1?**
beq $t0,$t1,−2 → taken → 0x44 + (−2 × 4) = **0x3C**.

**P10. Write a test bench that stops the simulation when the processor reaches the halt loop and prints how many cycles it took.**
```verilog
rst = 1; @(negedge clk) rst = 0;
while (PC != 32'h20) begin @(negedge clk); cycles = cycles + 1; end
$display("halt after %0d cycles, Mem[12] = %0d", cycles, uut.dp.dmem.mem[3]);
```

**P11. Instruction memory shows `xxxxxxxx`. Why?** The `.mem` file was not found (name/path, not added as a simulation source) or the PC points past the program (unlisted locations are X). Fix the file name or initialise memory to 0 before `$readmemh`.

**P12. Design a 3‑to‑8 decoder with enable (used as the write decoder of an 8‑register file).**
```verilog
module dec3to8 (output reg [7:0] Y, input [2:0] A, input En);
  always @(*) begin Y = 8'b0; if (En) Y[A] = 1'b1; end
endmodule
```

---

## 12. Viva questions

- **Single‑cycle CPI?** 1. Clock period = longest path (lw).
- **Why separate instruction and data memory?** Both accessed in one cycle.
- **Why does PC increase by 4?** Byte addressing, 32‑bit (4‑byte) instructions.
- **Why shift the branch offset left by 2?** The offset counts words; addresses are bytes.
- **What is `Zero` used for?** beq: ALU subtracts, Zero = 1 means equal → branch.
- **What does RegDst select?** Destination register: rt (I‑type, lw) or rd (R‑type).
- **ALUSrc?** Second ALU operand: register rt or sign‑extended immediate.
- **MemtoReg?** What is written back: ALU result or memory data (lw).
- **Why is $0 hardwired to 0?** Gives a constant 0 for moves, compares and addressing (`lw $t7,4($zero)`).
- **Why ALUOp + funct (two‑level control)?** Main control only decodes the opcode; smaller and faster logic.
- **Why sign‑extend and not zero‑extend for addi/lw/beq?** Offsets and constants can be negative. andi/ori zero‑extend.
- **Blocking vs non‑blocking?** `=` updates at once, in order; `<=` evaluates all right sides then updates together — use `<=` in clocked blocks to avoid race conditions.
- **What is a latch and why avoid it?** Level‑sensitive storage inferred when an output is not assigned on every path of a combinational block; causes unexpected state/timing problems.
- **Why reset synchronous?** It is evaluated at the clock edge, so it is in step with the rest of the design (manual's choice); asynchronous reset uses `posedge clk or negedge rst`.
- **What is `$readmemh`/`$display`/`$monitor`/`$finish`?** Load memory from hex file / print once / print on every change / end simulation.
- **What is a test bench?** A module with no ports that drives inputs, instantiates the design (uut) and checks outputs.
- **Structural vs behavioral?** Structural connects instances/gates; behavioral describes what happens with `always`/`case`.
- **What changes to add `jal`?** Write PC+4 to $ra (31): extra mux inputs for WriteReg (31) and WriteData (PC+4), control signal for jal, plus Jump = 1.
- **What changes to add `jr`?** NextPC mux input = ReadData1, control from funct 001000.

---

## 13. Mistakes that cost marks

- Forgetting `$signed` in slt.
- Using `Address[7:0]` instead of `Address[9:2]` for word‑addressed memory.
- Writing to $0 (missing `WriteReg != 0`).
- No `default` in a `case` → latch; or `always @(a or b)` missing a signal → simulation mismatch.
- Using `=` in a clocked block, or `<=` with `#` delays mixed up in the test bench.
- Changing test bench inputs exactly at the rising edge (race). Change them at the **falling edge** (`@(negedge clk)`), as the manuals do.
- Port connected by position in the wrong order. Connect **by name** (`.ReadData1(rd1)`).
- `program.mem` not in the simulation directory → all instructions `x`.
- Mixing up R‑type assembly order (rd, rs, rt) with the machine field order (rs, rt, rd).
- Branch offset counted from PC instead of **PC + 4**.
- Forgetting `$finish` (simulation never ends) or `$dumpvars` (no waveform in EPWave).
