# Computer Architecture: Exam-First Guide (start here)

Course: Introduction to Computer Architecture (EEE341). Theory: Fasih ur Rehman. Lab: Kamran Hashmi.
Goal: get the most marks in the **theory final** and the **lab evaluation + project viva**, starting from zero.

This guide assumes you know nothing. Every topic has the same five parts:
**what it is** (plain words) → **how it is asked** → **method** (steps) → **worked answer** (as you would write it on the answer sheet) → **mistakes that lose marks**.

Every number in this guide was checked by a script: [`verify/exam_guide_checks.py`](verify/exam_guide_checks.py) (113 checks pass). Every piece of Verilog was compiled and simulated with Icarus Verilog 12, and the live-change example passes [`verify/test_xor_extension.sh`](verify/test_xor_extension.sh).

**Aim: full marks in both theory and lab.** The paper mixes easy, medium and hard (tricky) questions to separate students, so section 15 gives an Easy, a Medium and a Hard question for every topic, and section 16 does the same for every lab. Each Hard question explains the trap and how a topper spots it.
Deeper notes, if you have extra time: [theory-final-prep.md](theory-final-prep.md) (all 28 lectures, 30 more solved questions), [lab-final-prep.md](lab-final-prep.md) (all lab code), [project/README.md](project/README.md) (your MIPS project).

## Contents

1. [What the paper looks like](#1-what-the-paper-looks-like)
2. [The real past paper, solved (Spring 2026 mid, same teacher)](#2-the-real-past-paper-solved)
3. [Single-bus datapath and control sequences](#3-single-bus-datapath-and-control-sequences) (highest marks)
4. [Hardwired vs microprogrammed control](#4-hardwired-vs-microprogrammed-control)
5. [Addressing modes](#5-addressing-modes)
6. [Interrupts, ISR, stack, DMA, bus arbitration](#6-interrupts-isr-stack-dma-bus-arbitration)
7. [Cache memory (mapping, hit/miss, average time)](#7-cache-memory)
8. [Number systems, overflow, adders](#8-number-systems-overflow-adders)
9. [Multiplication (Booth) and division](#9-multiplication-booth-and-division)
10. [Floating point (IEEE 754)](#10-floating-point-ieee-754)
11. [Memory chips and virtual memory](#11-memory-chips-and-virtual-memory)
12. [Performance, pipelining, Amdahl's law](#12-performance-pipelining-amdahls-law)
13. [Basic structure, registers, condition codes (short questions)](#13-basic-structure-registers-condition-codes)
14. [MIPS and the single-cycle processor (theory side)](#14-mips-and-the-single-cycle-processor)
15. [Practice by difficulty: Easy, Medium, Hard (tricky)](#15-practice-by-difficulty-easy-medium-hard-tricky)
16. [Lab evaluation (probably Monday 28 Dec): full-marks checklist, lab-by-lab Easy/Medium/Hard, live changes](#16-lab-evaluation)
17. [Project viva: 2-minute presentation, easy to hard questions](#17-project-viva)
18. [Study plan for 2 hours](#18-study-plan-for-2-hours)
19. [Last-night list (one page)](#19-last-night-list)

---

## 1. What the paper looks like

### What we actually have

The classmate Drive has **no past final and no quiz** for this course. It has **one real paper by the same teacher**:

**Spring 2026 midterm, BCS 6C, Fasih ur Rehman, 13 April 2026, 50 marks, 90 minutes** (photo of page 1):

| Q | Topic | Marks |
|---|---|---|
| 1 | Why condition codes are used; describe three | 4 |
| 2 | Name the addressing mode of 6 instructions and give the result (LOC, R1, R2 given) | 6 |
| 3 | ISR call vs subroutine call; use of the stack in both | 7 |
| 4 | Draw the single-bus processor; list the primitive operations; control sequence for each | 8 |

Page 2 (the other 25 marks) is not in the photo.

**What this tells you about his style:**
- Questions are **short and direct**, 4 to 8 marks each. Many are "explain + small example" or "do this calculation step by step".
- He asks for **diagrams** (single bus) and **sequences** (control steps). Drawing them neatly is free marks.
- He writes "make suitable assumptions and mention them clearly". When a value is missing, **write your assumption in one line and carry on**. Leaving it blank gets zero.
- Everything follows the Hamacher book (the course's textbook), so the notation is Hamacher's: `Move source, destination`, `R1out`, `Zin`, `WMFC`, `T = N × S / R`.

### What the final will probably cover

The final covers the whole course, usually with more weight on the part after the mid. The table ranks topics by **marks you can expect** (my estimate for a 50-mark paper, based on the mid above, how many lectures each topic got, and which topics give numerical questions in this book). Study from the top.

| Rank | Topic | Lectures | Likely marks | Why |
|---|---|---|---|---|
| 1 | Single-bus datapath, **control sequences**, hardwired / microprogrammed control | 9–13 | 8–10 | 8 marks in the mid; 5 lectures |
| 2 | **Cache**: mapping fields, hit/miss trace, average access time | 25–27 | 6–8 | numerical, always asked in Hamacher courses |
| 3 | **Arithmetic**: 2's complement, overflow, Booth, division, CLA delays | 14–20 | 6–8 | 7 lectures, all numerical |
| 4 | **Interrupts**, ISR vs subroutine, DMA, bus arbitration | 5–8 | 5–7 | 7 marks in the mid |
| 5 | **Addressing modes** | 3–4 | 4–6 | 6 marks in the mid |
| 6 | **IEEE 754** floating point | 21–22 | 4–6 | easy numerical |
| 7 | Memory chips, **virtual memory**, TLB | 23–24, 27–28 | 4–6 | numerical |
| 8 | Performance `T = N·S/R`, **pipelining**, hazards, Amdahl | 2, extra | 4–6 | numerical |
| 9 | Condition codes, registers, buses, basic structure | 1–3 | 2–4 | short questions |
| 10 | Single-cycle MIPS (encoding, control signals) | lab | 0–5 | linked to the lab; may appear |

Asaan alfaaz mein: top 5 topics = roughly 30–35 marks. Full marks ke liye har topic ke easy, medium aur hard (tricky) teeno qisam ke sawal practice karo (section 15).

**How each question is likely graded.** Easy (definition, one step): about a third of the paper; everyone who studied gets it. Medium (the lecture's method, several steps): most of the paper. Hard (the same method with a twist: bytes instead of words, a negative offset, values that carry over between lines, the most negative number): a few questions, and they decide the A. The traps that come up again and again are listed under each Hard question in section 15.

---

## 2. The real past paper, solved

Write these exactly like this on the answer sheet. Similar questions will come again.

### Q1. Why are condition codes used? Describe any three. (4)

**Answer.**
Condition codes (also called status flags) are bits in the processor's **status register**. After an arithmetic or logic instruction, the processor sets them to **record facts about the result**. A later **conditional branch** instruction tests these bits to decide whether to jump. Without them, the processor could not make decisions such as "repeat the loop while the count is not zero".

| Flag | Name | Set to 1 when | Example |
|---|---|---|---|
| N | Negative | the result is negative (sign bit = 1) | 3 − 5 = −2 → N = 1 |
| Z | Zero | the result is zero | 5 − 5 = 0 → Z = 1 (used by "branch if equal") |
| V | Overflow | a signed (2's complement) overflow happened | 0111 + 0001 = 1000 in 4 bits → V = 1 |
| C | Carry | there is a carry out of the most significant bit | 1111 + 0001 → C = 1 |

Example of use: `Decrement R2` then `Branch>0 LOOP` repeats the loop until R2 becomes 0 (the branch reads Z and N).

### Q2. Addressing modes (6)

*Given: contents of LOC, R1 and R2 are 1000, 2000 and 3000. Give the mode and the value of the second operand after each instruction.*

**Write the assumptions first (this is what he asked for):**
1. The format is `Move source, destination`, so the **second operand is the destination**.
2. Each instruction starts from the original values (LOC = 1000, R1 = 2000, R2 = 3000).
3. Memory contents: [3000] = 50, [2010] = 70, [5000] = 90.
4. Words are 4 bytes (so autoincrement adds 4).

| Instruction | Addressing mode (of the source) | Effective address | Result |
|---|---|---|---|
| `mov LOC, R2` | Absolute (direct) | LOC | R2 = [LOC] = **1000** |
| `mov (R2), R1` | Register indirect | [R2] = 3000 | R1 = [3000] = **50** |
| `mov #20, R1` | Immediate | none (operand is in the instruction) | R1 = **20** |
| `mov 10(R1), R2` | Index (offset + register) | 10 + 2000 = 2010 | R2 = [2010] = **70** |
| `mov (R1,R2), R3` | Base with index | 2000 + 3000 = 5000 | R3 = [5000] = **90** |
| `mov (R2)+, R0` | Autoincrement | [R2] = 3000, then R2 = 3004 | R0 = **50**, R2 becomes **3004** |

The destination in every line uses **register mode**.

### Q3. ISR vs subroutine; use of the stack (7)

**Answer.**

| | Subroutine | Interrupt service routine (ISR) |
|---|---|---|
| Who starts it | the program itself, with a `Call` instruction | a hardware signal (interrupt request) from a device |
| When | at a planned point in the program | at any time, between any two instructions |
| Relation to the running program | part of the same program | may have nothing to do with the running program |
| What must be saved | return address (PC); registers by agreement | PC **and** the status register (PS), and **every register the ISR uses** |
| Return | `Return` (pops PC) | `Return-from-interrupt` (pops PC and PS, interrupts enabled again) |
| Interrupts | unchanged | usually disabled on entry so the same request does not interrupt again |

**Use of the stack in a subroutine call**
1. `Call` pushes the return address (the updated PC) onto the stack and jumps to the subroutine.
2. The subroutine pushes the registers it will change, and parameters can also be passed on the stack.
3. Before returning it pops those registers.
4. `Return` pops the return address into PC.
Because the stack is last-in-first-out, **nested calls** (A calls B, B calls C) return in the right order.

**Use of the stack in an ISR**
1. When the interrupt is accepted, the processor pushes **PC and PS** onto the stack automatically.
2. The ISR pushes every register it uses (the interrupted program did not expect to be stopped, so nothing it holds may change).
3. At the end the ISR pops those registers, and `Return-from-interrupt` pops PS and PC, so the program continues exactly where it stopped.
4. With **nested interrupts** (a higher-priority device interrupts the ISR), each one's PC and PS sit on the stack in order.

### Q4. Single-bus architecture, primitive operations, control sequences (8)

**Diagram (draw this, label every box):**

```
          Internal processor bus  (only ONE transfer per clock step)
 ════╤══════╤══════╤══════╤═══════╤════════╤══════════╤═════════════╤═══
     │      │      │      │       │        │          │             │
   ┌─┴─┐  ┌─┴─┐  ┌─┴─┐  ┌─┴─┐  ┌──┴───┐  ┌─┴─┐    ┌───┴───┐      ┌──┴──┐
   │PC │  │MAR│  │MDR│  │IR │  │R0 ..  │  │ Y │    │ TEMP  │      │  Z  │
   └───┘  └─┬─┘  └─┬─┘  └─┬─┘  │R(n-1)│  └─┬─┘    └───────┘      └──▲──┘
            │      │      │    └──────┘    │                         │
   address lines   │  ┌───┴──────────┐  ┌──┴──┐  constant 4          │
   to memory  data lines│ instruction  │  │ MUX │◄─────────          │
              to memory │ decoder and  │  └──┬──┘  Select            │
                        │ control logic│     │A          B (from bus)│
                        └──────────────┘   ┌─┴───────────┴─┐         │
                          control signals  │      ALU      ├─────────┘
                                           └───────────────┘
```

PC = address of the next instruction. IR = the current instruction. MAR = address sent to memory. MDR = data going to or coming from memory. Y holds one ALU input. Z holds the ALU output. The MUX gives the ALU either Y or the constant 4 (used to add 4 to PC).

**The four primitive operations** (every instruction is made of these):
1. Transfer a word from one register to another.
2. Do an arithmetic or logic operation and store the result in a register.
3. Fetch (read) a word from memory into a register.
4. Store (write) a word from a register into memory.

**Control sequence for each:**

1. Register transfer, R1 → R4: `R1out, R4in` (one step).
2. ALU operation, R3 ← R1 + R2:
   - Step 1: `R1out, Yin`
   - Step 2: `R2out, SelectY, Add, Zin`
   - Step 3: `Zout, R3in`
3. Fetch from memory, `Move (R1), R2`:
   - Step 1: `R1out, MARin, Read`
   - Step 2: `MDRinE, WMFC` (wait for the memory to finish)
   - Step 3: `MDRout, R2in`
4. Store to memory, `Move R2, (R1)`:
   - Step 1: `R1out, MARin`
   - Step 2: `R2out, MDRin, Write`
   - Step 3: `MDRoutE, WMFC`

---

## 3. Single-bus datapath and control sequences

**What it is.** The processor is a set of registers joined by **one shared bus**. Every instruction is carried out as a list of small **steps**. In each step the control unit turns on some **control signals**: `Riout` puts register Ri on the bus, `Riin` loads the bus into Ri, `Read`/`Write` start a memory access, `WMFC` waits until memory is done, `Add`/`Sub` tell the ALU what to do, `End` finishes the instruction.

**Rule to remember:** only **one register can put data on the bus in a step** (one `out` per step). Many registers can load it (`in`).

**How it is asked:** "Write the control sequence for instruction X", "Draw the single-bus organization", "Why do we need registers Y and Z?", "Explain WMFC".

### Method (works for any instruction)

1. **Steps 1–3 are always the fetch** (copy them exactly):
   - 1: `PCout, MARin, Read, Select4, Add, Zin` → send PC to memory; at the same time the ALU computes PC + 4.
   - 2: `Zout, PCin, Yin, WMFC` → PC = PC + 4 (Yin keeps a copy, needed by branches); wait for memory.
   - 3: `MDRout, IRin` → the instruction goes into IR.
2. If an operand is in memory: put its address in MAR with `Read`, then later use `MDRout` (with a `WMFC` in between).
3. For an ALU operation: first operand → `Yin`; second operand on the bus with `SelectY, Add/Sub, Zin`; then `Zout, Rdestin`.
4. Put `End` in the last step.
5. Try to do the "wait" (WMFC) in a step that also does useful work.

### Worked answer 1: `Add (R3), R1` (R1 ← R1 + [R3]), from the lecture

| Step | Control signals | What happens |
|---|---|---|
| 1 | PCout, MARin, Read, Select4, Add, Zin | fetch starts; Z = PC + 4 |
| 2 | Zout, PCin, Yin, WMFC | PC updated; wait for instruction |
| 3 | MDRout, IRin | instruction in IR |
| 4 | R3out, MARin, Read | address of operand sent to memory |
| 5 | R1out, Yin, WMFC | R1 into Y while waiting |
| 6 | MDRout, SelectY, Add, Zin | Z = R1 + [R3] |
| 7 | Zout, R1in, End | result into R1 |

### Worked answer 2: `Sub R1, R2` (R2 ← R2 − R1)

Steps 1–3 fetch. 4: `R2out, Yin`. 5: `R1out, SelectY, Sub, Zin`. 6: `Zout, R2in, End`.
(Y must hold the number we subtract **from**: R2 − R1, so R2 goes into Y.)

### Worked answer 3: `Move R5, (R7)` (store R5 at the address in R7)

Steps 1–3 fetch. 4: `R7out, MARin`. 5: `R5out, MDRin, Write`. 6: `MDRoutE, WMFC, End`.

### Worked answer 4: unconditional branch, and branch if negative

| Step | Branch | Branch<0 (BRN) |
|---|---|---|
| 1–3 | fetch | fetch |
| 4 | Offset-field-of-IRout, Add, Zin | Offset-field-of-IRout, Add, Zin, **If N = 0 then End** |
| 5 | Zout, PCin, End | Zout, PCin, End |

Y already holds the **updated PC** (from step 2), so step 4 computes new PC = PC + offset.

### Three-bus version (for "compare" questions)

Register file with 2 output ports (bus A, bus B) and 1 input port (bus C), plus a separate PC incrementer. `Add R4, R5, R6`:
1 `PCout, R=B, MARin, Read, IncPC` · 2 `WMFC` · 3 `MDRoutB, R=B, IRin` · 4 `R4outA, R5outB, SelectA, Add, R6in, End`.
**4 steps instead of 6** because both operands travel at once. Cost: more wires and a 3-port register file.

### Mistakes that lose marks
- Two `out` signals in one step (bus conflict).
- Forgetting `WMFC` before using `MDRout`.
- Forgetting `End`, or writing the fetch differently from the lecture.
- For Sub, putting the wrong operand in Y.
- Writing English sentences instead of the signal names. Use the signal names; add one short comment per step.

---

## 4. Hardwired vs microprogrammed control

**What it is.** The control unit is the part that **produces the control signals** of section 3 at the right step. There are two ways to build it.

**Hardwired control.** A **step counter** counts T1, T2, T3, … A **decoder** turns the IR's opcode into one line per instruction (ADD, BR, BRN, …). Logic gates combine them: a signal is 1 when "(step) AND (instruction)" matches a row of the control sequences.

**How it is asked:** "Write the logic expression for Zin / End / Yin / MARin" or "compare hardwired and microprogrammed control".

**Method for an equation:** look at every control sequence you know; for each step where the signal appears, write `Tstep · INSTRUCTION`; OR them all. Fetch steps appear in every instruction, so they have no instruction name.

**Worked answer** (using Add (R3),R1 and Branch from section 3):
- `Zin = T1 + T6·ADD + T4·BR`
- `End = T7·ADD + T5·BR + (T5·N + T4·N')·BRN`
- `Yin = T2 + T5·ADD`
- `MARin = T1 + T4·ADD`
- `PCin = T2 + T5·BR + T5·N·BRN`

**Microprogrammed control.** Each step's signals are stored as a row of bits called a **control word (microinstruction)**. The rows for one instruction form a **microroutine**; all of them form the **microprogram**, kept in a ROM called the **control store**. A **micro-program counter (μPC)** reads one row per clock. When a new instruction enters IR, a **starting-address generator** loads the μPC with the start of its microroutine. Idea by Wilkes (1951).

**Worked answer: control words for `Add (R3),R1`** (1 = signal on; Select: 1 = constant 4, 0 = Y)

| Step | PCin | PCout | MARin | Read | MDRout | IRin | Yin | Select | Add | Zin | Zout | R1out | R1in | R3out | WMFC | End |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| 3 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 6 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |

**Comparison (write 4 points for 4 marks):**

| Point | Hardwired | Microprogrammed |
|---|---|---|
| Speed | faster (only gates) | slower (reads control store every step) |
| Changing / adding instructions | redesign the circuit | just change the microprogram |
| Design of a large instruction set | hard, messy logic | systematic, easy |
| Typical use | RISC processors (MIPS) | CISC processors |

Extra terms: **horizontal** microcode = one bit per signal (wide, fast); **vertical** = signals that never occur together are packed into coded fields (narrow, needs decoders). A **next-address field** in each microinstruction avoids separate branch microinstructions.

**Mistakes:** forgetting the fetch terms (T1, T2) in Zin/Yin; writing `T5·BRN` for End without the N condition.

---

## 5. Addressing modes

**What it is.** An instruction must say **where its operand is**. The "addressing mode" is the rule for finding it. The **effective address (EA)** is the memory address where the operand finally is.

**How it is asked:** exactly like past paper Q2 (6 marks): instructions + register values → name the mode and give the result. Sometimes "give an example use of each mode".

**Table to memorise**

| Mode | Written as | EA | Typical use |
|---|---|---|---|
| Immediate | `#20` | no EA; value is in the instruction | constants |
| Register | `R1` | no EA; value is in R1 | fast temporary values |
| Absolute (direct) | `LOC` | EA = LOC | global variables |
| Register indirect | `(R1)` | EA = [R1] | pointers |
| Memory indirect | `(LOC)` | EA = [LOC] | pointer kept in memory |
| Index | `X(R1)` | EA = X + [R1] | arrays, fields of a record |
| Base with index | `(R1,R2)` | EA = [R1] + [R2] | 2-D arrays |
| Base with index and offset | `X(R1,R2)` | EA = X + [R1] + [R2] | arrays of records |
| Relative | `X(PC)` | EA = X + [PC] | branches |
| Autoincrement | `(R1)+` | EA = [R1], **then** R1 = R1 + 4 | pop, walk through an array |
| Autodecrement | `-(R1)` | R1 = R1 − 4 **first**, then EA = [R1] | push |

**Method:** (1) identify the mode from the brackets; (2) compute EA; (3) read memory at EA (assume a value if not given, and say so); (4) for auto modes, also write the new register value.

**Worked answer:** see past paper Q2 in section 2. Another set: R1 = 1000, R2 = 20, [1000] = 1500, [1020] = 2000, [1500] = 3000.
`Move (1000), R0` → memory indirect, EA = [1000] = 1500 → R0 = **3000**.
`Move (R1,R2), R0` → EA = 1020 → R0 = **2000**.
`Move -(R1), R0` → R1 = 996, EA = 996 → R0 = [996] (assume a value).

**Mistakes:** mixing up immediate `#1000` (value 1000) and absolute `1000` (contents of address 1000); forgetting that autodecrement changes the register **before** use and autoincrement **after**; not writing assumptions.

---

## 6. Interrupts, ISR, stack, DMA, bus arbitration

### Interrupts

**What it is.** Instead of the processor checking a device again and again (polling, which wastes time), the device sends an **interrupt request** when it is ready. The processor finishes the current instruction, saves PC and PS, runs the **ISR**, then continues the program.

**Steps of an interrupt (write these 5 for a "describe" question):**
1. The device raises an interrupt request (IRQ).
2. The processor finishes the current instruction, then saves PC and PS (on the stack).
3. Interrupts are disabled (the IE bit in PS is cleared).
4. The ISR runs; it tells the device its request was seen, so the device removes the request.
5. PS and PC are restored (interrupts enabled again) and the program continues.

**Interrupt latency** = the delay from the request to the start of the ISR (time to save registers). Saving less keeps it small.

**Why disable interrupts in the ISR?** If the device's request is still active, it would interrupt the ISR again and again forever. Three ways: the first ISR instruction disables interrupts; the processor disables them automatically on entry; use an **edge-triggered** request line.

**Many devices: how does the processor know which one?**
- **Polling:** the ISR checks each device's status (IRQ) bit in order. Simple, slow; priority = checking order.
- **Vectored interrupts:** the device sends a code that points to its own ISR address. Fast.
- **Priority:** each device has a priority level; the processor accepts only requests with priority higher than the current one, so a high-priority device can interrupt a low-priority ISR (**nesting**).
- **Daisy chain:** one acknowledge line passes from device to device; the first requesting device in the chain keeps it. Few wires; priority is fixed by position.

**Exceptions:** any event that interrupts normal execution: I/O interrupts, errors (illegal opcode, divide by zero), debugging (trace, breakpoint), privilege exception (user program runs a privileged instruction).

### DMA (direct memory access)

**What it is.** A **DMA controller** moves a whole block of data between a device (like a disk) and memory **without the processor moving each word**. The processor only starts it by writing **the start address, the word count and the direction (read/write)** into the controller. When finished, the controller raises an interrupt.
- **Cycle stealing:** DMA takes single memory cycles in between the processor's.
- **Burst (block) mode:** DMA keeps the bus for the whole block.
- DMA devices get **higher bus priority** than the processor because they lose data if they wait; the processor can wait.

### Bus arbitration

**What it is.** When two devices want the bus at once, someone must decide who gets it. The winner is the **bus master**.
- **Centralized:** one arbiter. The device asserts **BR** (bus request); the arbiter replies **BG** (bus grant), passed along a daisy chain; the device waits until **BBSY** (bus busy) is off, then asserts BBSY and uses the bus.
- **Distributed:** each device puts its ID on shared lines (wired-OR). Starting from the most significant bit, a device that sees a 1 where its own bit is 0 stops driving that bit and all lower bits. **The highest ID wins.**

**Worked answer:** devices 6 (0110) and 5 (0101). Lines = 0110 OR 0101 = 0111. Device 5 sees bit 1 = 1 but its own bit 1 = 0, so it drops bits 1 and 0. Lines = 0110 → **device 6 wins**.

### Synchronous vs asynchronous bus (short question)
- **Synchronous:** one common clock; every transfer takes a fixed time chosen for the **slowest** device. Simple, but slow devices slow everyone.
- **Asynchronous:** **handshake** with Master-ready and Slave-ready signals. Adapts to each device's speed; needs two round trips per transfer.

**Mistakes:** saying the ISR is "called by the program"; forgetting that PS (status) is also saved; saying DMA needs the processor for each word.

---

## 7. Cache memory

**What it is.** Main memory is slow. A **cache** is a small, fast memory between the processor and main memory that keeps **copies of recently used blocks**. It works because of **locality of reference**:
- **Temporal:** something used now will probably be used again soon (loops).
- **Spatial:** things near it will probably be used soon (arrays), so we bring a whole **block** (several words).

A **hit** = the word is in the cache. A **miss** = it is not, so the block is brought from main memory.

**How it is asked:** (a) "give the tag / block (or set) / word fields" for direct, associative, set-associative; (b) "show hits and misses for this sequence"; (c) average access time; (d) write-through vs write-back.

### Method for the address fields

1. **Word field** = log₂(words per block). (If the memory is **byte**-addressed and the block size is in bytes, use bytes.)
2. **Number of cache lines** = cache size ÷ block size.
3. **Direct mapped:** block field = log₂(lines); tag = the rest.
4. **Set associative (k-way):** sets = lines ÷ k; set field = log₂(sets); tag = the rest.
5. **Fully associative:** no block/set field; tag = address bits − word bits.
6. Address bits = log₂(memory size).

### Worked answer (fields)

*Main memory 1M words (word-addressed), cache 4K words, block = 8 words. Give the fields for direct, fully associative and 4-way set-associative. Where does address 4A3F5 (hex) go?*

- Address bits: 1M = 2²⁰ → **20 bits**. Word field: 8 = 2³ → **3 bits**.
- Lines = 4096 / 8 = **512** = 2⁹.
- **Direct:** block 9 bits, tag 20 − 9 − 3 = **8** → `Tag 8 | Block 9 | Word 3`.
- **Associative:** `Tag 17 | Word 3`.
- **4-way:** sets = 512 / 4 = 128 = 2⁷ → `Tag 10 | Set 7 | Word 3`.

Address 4A3F5 = `0100 1010 0011 1111 0101`
- Direct: tag `01001010` = 4A (74), block `001111110` = 126, word `101` = 5.
- 4-way: tag `0100101000` = 128 hex (296), set `1111110` = 126, word 5.
- Associative: tag `01001010001111110` = 947E hex, word 5.

### Worked answer (hit/miss trace)

*Cache of 8 blocks. Memory blocks referenced in order: 3, 11, 3, 19, 11, 4, 3. Count hits for direct mapped, 2-way set associative (LRU) and fully associative (LRU).*

**Direct mapped** (cache block = j mod 8):

| Ref | 3 | 11 | 3 | 19 | 11 | 4 | 3 |
|---|---|---|---|---|---|---|---|
| goes to line | 3 | 3 | 3 | 3 | 3 | 4 | 3 |
| result | M | M (replaces 3) | M (replaces 11) | M | M | M | M |

**0 hits.** 3, 11 and 19 all fight for line 3 (conflict misses).

**2-way, 4 sets** (set = j mod 4; 3, 11, 19 all go to set 3):
3 M · 11 M (set 3 = {3, 11}) · 3 **H** · 19 M (replaces 11, the least recently used) · 11 M (replaces 3) · 4 M (set 0) · 3 M (replaces 19) → **1 hit**.

**Fully associative (8 blocks):** 3 M · 11 M · 3 **H** · 19 M · 11 **H** · 4 M · 3 **H** → **3 hits**.

Lesson to write: more associativity → fewer conflict misses, but more comparators (cost).

### Average access time
`t_avg = h × C + (1 − h) × M` where h = hit rate, C = cache time, M = miss penalty.
Example: h = 0.96, C = 1 cycle, M = 20 cycles → 0.96 + 0.04 × 20 = **1.76 cycles**.
Two levels: `t_avg = h1·C1 + (1 − h1)·h2·C2 + (1 − h1)(1 − h2)·M`. With h1 = 0.9, C1 = 1, h2 = 0.8, C2 = 10, M = 100: 0.9 + 0.8 + 2 = **3.7 cycles**.

### Write policies and bits
- **Write-through:** write cache and main memory together. Simple; more memory traffic.
- **Write-back:** write only the cache and set the **dirty bit**; write the block to memory when it is replaced. Less traffic; more complex.
- **Valid bit:** 1 when the line holds a real block (0 at power-on).
- **Replacement** (associative / set-associative only): LRU (least recently used), FIFO, random. Direct mapped needs no choice.
- Reduce miss penalty: **load-through** (send the needed word to the processor first), **write buffers**.

**Mistakes:** using bytes when the question says words (or the reverse); forgetting that direct-mapped needs no replacement policy; in a trace, forgetting to update LRU order on a hit.

---

## 8. Number systems, overflow, adders

**Representations of a negative number −N in n bits:**
- **Sign-magnitude:** first bit = sign (1 = negative), rest = size. Has +0 and −0.
- **1's complement:** flip every bit. Also has two zeros.
- **2's complement:** flip every bit and add 1. **One zero**, and addition works with normal adders. Range: −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1 (8 bits: −128 to +127).

**Worked answer:** −37 in 8 bits. 37 = 00100101.
Sign-magnitude **10100101**; 1's complement **11011010**; 2's complement **11011011**.

**Overflow** happens only when two numbers of the **same sign** give a result with the **other sign**. Rule: `V = (carry into MSB) XOR (carry out of MSB)`.

| Sum (8-bit) | Binary | Signed result | Overflow? |
|---|---|---|---|
| 100 + 60 | 01100100 + 00111100 = 10100000 | −96 (wrong; true 160 > 127) | **yes** |
| −100 + (−60) | 10011100 + 11000100 = (1)01100000 | +96 (wrong) | **yes** |
| 100 + (−60) | 01100100 + 11000100 = (1)00101000 | 40 | no (ignore the carry out) |

Subtraction: X − Y = X + (2's complement of Y).

**Full adder:** s = x ⊕ y ⊕ c; c_out = xy + xc + yc.

**Ripple-carry adder delays** (n bits): last carry c_n after **2n** gate delays; last sum after **2n − 1**; overflow after **2n + 2**. 8-bit: c8 at 16.

**Carry lookahead (CLA):** G_i = x_i·y_i (generate), P_i = x_i + y_i (propagate), c_(i+1) = G_i + P_i·c_i. Expanded so every carry comes straight from G, P and c0:
c1 = G0 + P0c0; c2 = G1 + P1G0 + P1P0c0; … All carries after **3** gate delays, all sums after **4**.
16-bit: four 4-bit CLA blocks in ripple → c16 at **9**, s15 at **10**. Two-level (blocked) lookahead → c16 at **5**, s15 at **8**.

**Mistakes:** calling a carry-out "overflow" (in 2's complement they are different things); forgetting the +1 in 2's complement.

---

## 9. Multiplication (Booth) and division

### Booth's algorithm (signed multiplication)

**What it is.** A way to multiply 2's complement numbers that treats positive and negative multipliers the same way and skips runs of 1s.

**Method:**
1. Write the multiplier Q in n bits; put an imaginary 0 to the right of the last bit.
2. Look at each pair (current bit, bit to its right), going right to left:

| Pair | Recoded digit | Do |
|---|---|---|
| 0 0 | 0 | nothing |
| 0 1 | +1 | add M |
| 1 0 | −1 | subtract M |
| 1 1 | 0 | nothing |

3. Each non-zero digit gives a partial product = ±M shifted left by its position. Sign-extend partial products to 2n bits and add.

**Worked answer: +9 × −5 with 5-bit operands.**
M = +9 = 01001, −M = 10111. Q = −5 = 11011 (implied 0 on the right).
Pairs from the right: bit0 (1,0) → −1; bit1 (1,1) → 0; bit2 (0,1) → +1; bit3 (1,0) → −1; bit4 (1,1) → 0.
Recoded multiplier: **0 −1 +1 0 −1** (check: −8 + 4 − 1 = −5 ✓).

```
 −M × 1   =  −9  = 11111 10111
 +M × 4   = +36  = 00001 00100
 −M × 8   = −72  = 11101 11000
 sum      = −45  = 11110 10011
```
Product = **1111010011 = −45** ✓.

### Restoring division

**Method** (A = n+1 bits = 0, Q = dividend, M = divisor), repeat n times:
1. Shift A and Q left by one (Q's top bit moves into A).
2. A = A − M.
3. If A is negative: set q0 = 0 and **restore** A = A + M. Else set q0 = 1.
At the end: **Q = quotient, A = remainder**.

**Worked answer: 11 ÷ 3** (Q = 1011, M = 00011)

| Cycle | After shift (A, Q) | A − M | Sign | q0 | A after | Q after |
|---|---|---|---|---|---|---|
| 1 | 00001, 011_ | 11110 | − | 0 (restore) | 00001 | 0110 |
| 2 | 00010, 110_ | 11111 | − | 0 (restore) | 00010 | 1100 |
| 3 | 00101, 100_ | 00010 | + | 1 | 00010 | 1001 |
| 4 | 00101, 001_ | 00010 | + | 1 | 00010 | 0011 |

Quotient = 0011 = **3**, remainder = 00010 = **2** ✓.

**Non-restoring** (no restore step): if A ≥ 0, shift and subtract M; if A < 0, shift and add M; q0 = 1 if the new A ≥ 0. At the end, if A < 0, add M once to fix the remainder. Same answer, fewer operations.

**Mistakes:** forgetting the implied 0 in Booth; not sign-extending partial products; in division, forgetting to shift **before** subtracting.

---

## 10. Floating point (IEEE 754)

**What it is.** A way to store real numbers like scientific notation, in binary: value = (−1)^S × 1.M × 2^(E′ − 127).
Single precision = 32 bits: **S** (1 bit sign) | **E′** (8 bits, exponent + 127) | **M** (23 bits, the fraction after the leading 1). The leading 1 is not stored (**hidden bit**) because the number is always normalized.

### Method to encode
1. Convert to binary (whole part by dividing by 2, fraction by multiplying by 2).
2. Move the point so there is exactly one 1 before it: 1.xxx × 2^e.
3. S = sign; E′ = e + 127 in 8 bits; M = the bits after the point, padded with zeros to 23.
4. Group into 4-bit groups and write hex.

**Worked answer: −6.625**
6.625 = 110.101₂ = 1.10101 × 2².
S = 1; E′ = 2 + 127 = 129 = 10000001; M = 10101000…0.
`1 10000001 10101000000000000000000` = 1100 0000 1101 0100 0000 … = **C0D40000** (hex).

**Worked answer: 0.1875** = 0.0011₂ = 1.1 × 2⁻³ → S 0, E′ 124 = 01111100, M 1000… → **3E400000**.

**Decode 42C80000:** `0 10000101 1001000…` → e = 133 − 127 = 6 → 1.1001₂ × 2⁶ = 1100100₂ = **100**.

**Special values:** E′ = 0 and M = 0 → ±0. E′ = 0, M ≠ 0 → denormal (very small numbers). E′ = 255, M = 0 → ±∞. E′ = 255, M ≠ 0 → NaN (e.g. 0/0).

**Adding two floating-point numbers:**
1. Shift the mantissa of the number with the **smaller exponent** to the right until the exponents match.
2. Add the mantissas.
3. Normalize the result and check for overflow/underflow.

Example: 9.5 + 2.75 → 1.0011 × 2³ + 1.011 × 2¹ → shift the second by 2: 0.01011 × 2³ → sum 1.10001 × 2³ = 1100.01₂ = **12.25** (= 41440000 hex).
**Multiply:** add exponents and subtract 127, multiply mantissas, sign = XOR. **Divide:** subtract exponents and add 127.

**Mistakes:** storing the leading 1; forgetting the bias 127; shifting the larger number instead of the smaller.

---

## 11. Memory chips and virtual memory

### Building a memory from chips

**Method:** chips needed = (words needed ÷ words per chip) × (bits needed ÷ bits per chip). Address lines = log₂(words needed); each chip takes log₂(words per chip); the extra high bits go to a **decoder** that selects one row of chips.

**Worked answer: 4M × 16 from 1M × 4 chips.**
Chips = (4M / 1M) × (16 / 4) = 4 × 4 = **16 chips**, arranged as 4 rows × 4 columns.
Address lines: 4M = 2²² → **22**. Each chip uses 20 (1M = 2²⁰). The top **2** lines go to a **2-to-4 decoder** that enables one row. The 4 chips in a row each give 4 of the 16 data bits.

**RAM/ROM short points:** SRAM = latch (6 transistors), fast, no refresh, costly → cache. DRAM = capacitor + 1 transistor, needs **refresh**, cheap, dense → main memory. SDRAM = clocked, burst transfers; DDR = transfers on both clock edges. ROM types: ROM (factory), PROM (write once), EPROM (erase with UV light), EEPROM (erase electrically), Flash (erase in blocks).

### Virtual memory

**What it is.** Programs use **virtual addresses**; the **MMU** (memory management unit) translates them to **physical addresses**. Pages that are not in main memory stay on disk. This lets programs be larger than main memory.
- Memory is divided into fixed-size **pages**; a virtual address = **virtual page number (VPN) | offset**.
- The **page table** (in main memory, start held in the page table base register) gives the **frame** for each VPN, plus control bits: **valid** (page is in memory), **dirty/modified**, access rights.
- **TLB** = a small fast cache of recent page-table entries inside the MMU, so most translations need no extra memory access.
- **Page fault** = the page is not in memory → MMU raises an exception → OS brings the page from disk (replacing a page, writing it back if dirty) → the program continues.

**Worked answer:** 32-bit virtual address, 4 KB pages. Offset = log₂ 4096 = **12 bits**; VPN = 20 bits → 2²⁰ = **1M page-table entries**.
VA 00032ABC → VPN = 00032 (hex), offset = ABC. If the page table maps VPN 32 to frame 7, PA = 7 | ABC = **7ABC** (hex).

**Cache vs virtual memory (2-mark question):** cache fixes the **speed** gap (processor vs main memory), done in hardware; virtual memory fixes the **size** gap (main memory vs disk), done by hardware + OS.

---

## 12. Performance, pipelining, Amdahl's law

### Performance equation
`T = N × S / R` (Hamacher). T = time, N = instructions executed, S = average clock cycles per instruction, R = clock rate.
(Same as `CPU time = IC × CPI / f`.)

**Worked answer:** 100 million instructions: 20 % take 5 cycles, 50 % take 4, 30 % take 3. Clock 2.6 GHz.
S = 0.2×5 + 0.5×4 + 0.3×3 = **3.9**. T = 100×10⁶ × 3.9 / 2.6×10⁹ = **0.15 s**.

### Pipelining

**What it is.** Like a laundry: while one load dries, the next one washes. The instruction is split into **stages**: IF (fetch), ID (decode, read registers), EX (ALU), MEM (data memory), WB (write register). A new instruction starts every clock, so **throughput** goes up; one instruction still takes the same time (**latency** does not improve).

**Method (numericals):**
- Pipeline clock = the **slowest stage** (+ latch delay if given).
- Time for n instructions on k stages = **(k + n − 1) × clock**.
- Non-pipelined time = n × (sum of all stage times).
- Speed-up = non-pipelined ÷ pipelined. The ideal speed-up = k.

**Worked answer:** stages 200, 150, 250, 200, 100 ps; 100 instructions.
Non-pipelined: 100 × 900 = **90 000 ps**. Pipelined clock = 250 ps → (5 + 99) × 250 = **26 000 ps**. Speed-up = 90 000 / 26 000 = **3.46** (less than 5 because the stages are unequal and the pipeline must fill).

**Hazards** (things that stop the next instruction from starting on time):
- **Structural:** two instructions need the same hardware in the same cycle (one memory for fetch and data). Fix: separate instruction and data memories.
- **Data:** an instruction needs a result not written yet: `add $s0,$t0,$t1` then `sub $t2,$s0,$t3`. Fix: **forwarding** (bypass the result straight to the ALU), stalls, or reordering. A load followed by immediate use (`lw` then use) still needs **1 stall** with forwarding.
- **Control:** after a branch we do not know which instruction is next. Fix: stall, predict not taken, branch prediction, delayed branch.

### Amdahl's law
`Speed-up = 1 / ((1 − F) + F / S)`. F = fraction that is sped up, S = how much faster it becomes.
**Worked answer:** 60 % of a program is made 5 times faster → 1 / (0.4 + 0.12) = **1.92**. Even if S were infinite, the most is 1 / 0.4 = 2.5. Lesson: the part you cannot speed up limits you.

---

## 13. Basic structure, registers, condition codes

Short questions (2–4 marks). Learn these lines.
- **Five functional units:** input, output, memory, ALU, control (ALU + control = processor).
- **Von Neumann (stored program):** program and data sit in the same memory; instructions are fetched and executed one after another.
- **Registers:** PC (address of next instruction), IR (current instruction), MAR (address to memory), MDR (data to/from memory), general-purpose R0…Rn−1.
- **Bus:** a set of shared wires: **address**, **data**, **control** lines.
- **Memory:** k address bits → 2ᵏ locations. Byte-addressable 32-bit words sit at addresses 0, 4, 8, … (aligned).
- **Big-endian:** most significant byte at the lowest address. **Little-endian:** least significant byte at the lowest address.
- **Register transfer notation:** `R3 ← [R1] + [R2]`, `R1 ← [LOC]`.
- **Condition codes:** see past paper Q1 (N, Z, V, C).
- **Memory-mapped I/O:** device registers have memory addresses, so normal Move instructions work. **Isolated I/O:** separate address space and special IN/OUT instructions.
- **Stack:** last-in-first-out; push = `Move NEWITEM, -(SP)`, pop = `Move (SP)+, ITEM`.
- **Reverse Polish:** `(A + B) * C` → `A B + C *`. Evaluate with a stack.

---

## 14. MIPS and the single-cycle processor

This is the processor you built in the lab and the project, so it can also come in the theory paper.

**Instruction formats (32 bits):**
```
R: | op 6 | rs 5 | rt 5 | rd 5 | shamt 5 | funct 6 |   add, sub, and, or, slt, sll, jr
I: | op 6 | rs 5 | rt 5 |      immediate 16        |   addi, lw, sw, beq, bne, andi, ori
J: | op 6 |            address 26                 |   j, jal
```
Registers: $zero 0, $t0–$t7 = 8–15, $s0–$s7 = 16–23, $sp 29, $ra 31.
Opcodes: R-type 0, addi 8, lw 35, sw 43, beq 4, bne 5, j 2, jal 3. Funct: add 32, sub 34, and 36, or 37, slt 42.

**Method to encode:** write each field in binary with the right width, join them, cut into groups of 4, write hex. Careful: in assembly R-type is `rd, rs, rt`, but in the machine word the order is `rs, rt, rd`.

**Worked answer: `sub $s2, $t3, $t4`** → rs = $t3 = 11, rt = $t4 = 12, rd = $s2 = 18.
`000000 01011 01100 10010 00000 100010` = **016C9022**.
**`sw $s1, 12($t0)`** → op 43, rs = $t0 = 8, rt = $s1 = 17, imm 12 → `101011 01000 10001 0000000000001100` = **AD11000C**.
**Decode 8D2A0010** → `100011 01001 01010 0000000000010000` → op 35 = lw, rs 9 = $t1, rt 10 = $t2, imm 16 → **`lw $t2, 16($t1)`**.
**Branch offset** = (target − (PC + 4)) / 4. beq at 0x10 jumping to 0x20 → (0x20 − 0x14)/4 = **3**.
**Jump field** = target address ÷ 4 (26 bits). `j 0x00400018` → field 0x0100006 → word **08100006**.

**Control signals (memorise this table):**

| Instr | RegDst | ALUSrc | MemtoReg | RegWrite | MemRead | MemWrite | Branch | ALUOp | Jump |
|---|---|---|---|---|---|---|---|---|---|
| R-type | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 10 | 0 |
| addi | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 00 | 0 |
| lw | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 00 | 0 |
| sw | X | 1 | X | 0 | 0 | 1 | 0 | 00 | 0 |
| beq | X | 0 | X | 0 | 0 | 0 | 1 | 01 | 0 |
| j | X | X | X | 0 | 0 | 0 | 0 | XX | 1 |

**Clock period of single-cycle** = the slowest instruction (lw): I-memory 200 + register read 100 + ALU 200 + D-memory 200 + register write 100 = **800 ps**. R-type needs only 600 ps and beq 500 ps, but every instruction waits 800 ps. That waste is why pipelining is used.

---

## 15. Practice by difficulty: Easy, Medium, Hard (tricky)

Teachers build a paper with three kinds of questions so the marks separate students: **Easy** (definitions, one-step work: everyone who studied gets these), **Medium** (the standard method from the lecture, several steps: average students get these), **Hard / tricky** (the same topic with a twist, where a careless student falls into a trap: only toppers get these). To get full marks you need all three, so every topic below has one of each. For every Hard question, read **Trap** and **How a topper spots it**: that habit is what turns a B into an A.

Try each question first (Easy 2 min, Medium 5–8 min, Hard 10 min), then check. Every number here is checked in [`verify/exam_guide_checks.py`](verify/exam_guide_checks.py).

### 15.1 Control sequences and the control unit

**Easy.** What are registers Y and Z for in the single-bus processor, and what does WMFC mean?
*Answer:* The ALU needs two inputs at once but the bus carries only one value per step, so **Y holds the first operand**. The ALU output cannot go onto the bus in the same step its inputs use it, so **Z holds the result** until the next step. **WMFC** = Wait for Memory Function Completed: the control unit pauses until memory says the read or write is finished.

**Medium.** Write the control sequence for `Add #NUM, R1` (R1 ← R1 + NUM) and the expressions for Zin and End if the processor has only this instruction (ADDI) and Branch.
*Answer:* 1 `PCout, MARin, Read, Select4, Add, Zin` · 2 `Zout, PCin, Yin, WMFC` · 3 `MDRout, IRin` · 4 `R1out, Yin` · 5 `Immediate-field-of-IRout, SelectY, Add, Zin` · 6 `Zout, R1in, End`.
`Zin = T1 + T5·ADDI + T4·BR`; `End = T6·ADDI + T5·BR`.

**Hard (tricky).** Write the control sequence to **swap** R1 and R2 (instruction `Swap R1, R2`). Then write the expression for **MDRout** if the processor has `Add (R3),R1` and Branch.
*Answer:* 1–3 fetch · 4 `R1out, TEMPin` · 5 `R2out, R1in` · 6 `TEMPout, R2in, End`.
`MDRout = T3 + T6·ADD` (T3 is the fetch step that loads IR; T6 of Add (R3),R1 brings the operand to the ALU).
**Trap:** writing `R1out, R2in` and `R2out, R1in` in one step, or in two steps without a temporary register. After the first transfer, R2's old value is lost.
**How a topper spots it:** "only one `out` per step, and a register keeps only its newest value". Any "swap" or "exchange" needs **TEMP**. For any signal's expression, scan **every** step of **every** sequence, including the 3 fetch steps.

### 15.2 Addressing modes

**Easy.** Name the mode: `#5`, `(R3)`, `LOC`, `8(R2)`.
*Answer:* immediate, register indirect, absolute (direct), index.

**Medium.** R0 = 500, R1 = 40, [500] = 900, [540] = 25, [900] = 7. Give the mode and R2: (a) `Move #500, R2` (b) `Move 500, R2` (c) `Move (R0), R2` (d) `Move (500), R2` (e) `Move 40(R0), R2` (f) `Move (R0,R1), R2`.
*Answer:* (a) immediate, 500 (b) absolute, 900 (c) register indirect, 900 (d) memory indirect: EA = [500] = 900 → R2 = [900] = **7** (e) index, EA 540 → 25 (f) base with index, EA 540 → 25.

**Hard (tricky).** R1 = 1000, [996] = 5, [1000] = 8, [1004] = 9, 4-byte words. These run **one after another**: `Move -(R1), R0`; `Move (R1)+, R2`; `Move (R1)+, R3`. Give R0, R2, R3 and the final R1.
*Answer:* first: R1 = 996, R0 = [996] = **5**. Second: R2 = [996] = **5**, then R1 = 1000. Third: R3 = [1000] = **8**, then R1 = **1004**.
**Trap:** (1) treating each instruction as if R1 were still 1000; (2) for `-(R1)`, reading [1000] first and then subtracting.
**How a topper spots it:** the question says "one after another", so the register changes carry over. Write a small table with R1's value **before and after** every line. Autodecrement changes **before** use, autoincrement **after** (this pair is exactly how push and pop work).

### 15.3 Interrupts, DMA and buses

**Easy.** Define interrupt latency and list the steps when an interrupt is accepted.
*Answer:* latency = time between the request and the start of the ISR. Steps: request → finish current instruction, save PC and PS → disable interrupts → run ISR (device removes its request) → restore PS and PC and continue.

**Medium.** Difference between an ISR call and a subroutine call, and the use of the stack in both (7 marks, past paper Q3). *Answer:* section 2, Q3.

**Hard (tricky).** Devices with IDs 5 (0101), 9 (1001) and 3 (0011) request the bus at the same time with distributed arbitration. Which device wins? Show the lines.
*Answer:* at first the lines show 0101 OR 1001 OR 0011 = **1111**. Devices 5 and 3 see bit 3 = 1 while their own bit 3 = 0, so each stops driving bit 3 **and all lower bits**. Only device 9 still drives: lines = **1001**. **Device 9 wins** (the highest ID).
**Trap:** answering "1111" or "device 15" (no such device exists; 1111 is only the OR before devices back off), or letting a device drop only the one bit where it differs.
**How a topper spots it:** the rule is "the highest ID wins", so the answer must be one of the requesting IDs. Show the two snapshots of the lines (before and after the losers back off).
*Second trap often asked:* in a **daisy chain** the device **electrically closest to the processor** has the highest priority, whatever its device number.

### 15.4 Cache

**Easy.** Explain temporal and spatial locality with one example each.
*Answer:* temporal: the same item is used again soon (a loop counter); spatial: nearby items are used soon (the next element of an array), so whole blocks are brought into the cache.

**Medium.** Cache 16K words, block 4 words, main memory 4M words (word-addressed). Fields for direct mapped and 2-way set associative?
*Answer:* address 22 bits, word 2 bits, lines = 16K/4 = 4096 = 2¹². Direct: `Tag 8 | Block 12 | Word 2`. 2-way: 2048 sets = 2¹¹ → `Tag 9 | Set 11 | Word 2`.

**Hard (tricky).** A **byte-addressed** 32-bit machine has a **64 KB**, **4-way** set-associative cache with **32-byte** blocks. Give the fields, and split address 1234ABCD (hex).
*Answer:* offset = log₂ 32 = **5**; lines = 65536 / 32 = 2048; sets = 2048 / 4 = 512 → index **9**; tag = 32 − 9 − 5 = **18**.
1234ABCD → offset = 0D (13), set = 350, tag = 48D2 (hex).
**Trap:** (1) mixing words and bytes (the block size here is in bytes, so the offset is a byte offset); (2) using the number of **lines** (11 bits) instead of **sets** (9 bits) for a set-associative cache.
**How a topper spots it:** first write the units of every number ("64 KB = 2¹⁶ bytes, 32 B = 2⁵ bytes"); then check that tag + index + offset = address bits.

*Second hard version (average time):* hit rate 0.9, cache 1 cycle, main memory 20 cycles, and on a miss the cache is checked first and then memory. t_avg? M is the **whole miss time** = 1 + 20 = 21, so t_avg = 0.9 × 1 + 0.1 × 21 = **3.0 cycles**. The trap is using M = 20. Read whether the miss time includes the cache check.

### 15.5 Numbers, overflow and adders

**Easy.** Write +25 and −25 in 8-bit 2's complement.
*Answer:* +25 = 00011001; −25 = 11100111 (flip → 11100110, add 1).

**Medium.** Represent −20 in 8-bit sign-magnitude, 1's and 2's complement. Then add −20 and −120 in 8-bit 2's complement. Overflow?
*Answer:* SM 10010100, 1's 11101011, 2's 11101100. −120 = 10001000. Sum = (1)01110100 = +116. Both inputs negative, result positive → **overflow** (true −140 < −128).

**Hard (tricky).** In 4-bit 2's complement, (a) is −8 + (−8) an overflow? (b) Compute 7 − (−8) on an adder/subtractor. Overflow?
*Answer:* (a) 1000 + 1000 = (1)0000 → result 0, true answer −16 → **overflow** (carry into MSB 0, carry out 1, V = 1).
(b) The subtractor computes 7 + NOT(1000) + 1 = 0111 + 0111 + 1 = **1111** (= −1). Carry into the MSB = 1, carry out = 0 → **V = 1, overflow** (true answer 15 > 7).
**Trap:** in (b) a student takes "2's complement of −8" = 1000 again (in 4 bits −8 has no positive partner), adds 0111 + 1000 = 1111, sees "different signs, so no overflow", and is wrong.
**How a topper spots it:** the most negative number −2ⁿ⁻¹ cannot be negated in n bits. Use the hardware rule **V = carry into MSB XOR carry out of MSB**, and check with ordinary numbers (7 − (−8) = 15, which does not fit in −8…+7).

*Second hard version (CLA):* gate delays for a **32-bit** adder made of eight 4-bit CLA blocks in ripple? c4 at 3, then +2 per block → c32 at 2 × 8 + 1 = **17**, s31 at **18**. The trap is answering 9 and 10 (that is the 16-bit case).

### 15.6 Booth multiplication and division

**Easy.** Booth-recode the multiplier 011110 (+30).
*Answer:* pairs from the right with an imaginary 0: (0,0) 0, (1,0) −1, (1,1) 0, (1,1) 0, (1,1) 0, (0,1) +1 → **+1 0 0 0 −1 0** = 32 − 2 = 30 ✓. Only 2 operations instead of 4.

**Medium.** Multiply +6 × −3 with Booth's algorithm (4-bit operands).
*Answer:* M = 0110, Q = −3 = 1101. Pairs: bit0 (1,0) −1; bit1 (0,1) +1; bit2 (1,0) −1; bit3 (1,1) 0 → **0 −1 +1 −1** (−4 + 2 − 1 = −3 ✓). Partial products: −6, +12, −24 → **−18** = 11101110.

**Hard (tricky).** (a) Recode 010101 (+21) with Booth. Does Booth always save additions? (b) Divide 8 by 3 with **non-restoring** division (4 bits).
*Answer:* (a) pairs: (1,0) −1, (0,1) +1, (1,0) −1, (0,1) +1, (1,0) −1, (0,1) +1 → **+1 −1 +1 −1 +1 −1** (32 − 16 + 8 − 4 + 2 − 1 = 21 ✓). **6 operations, more than the 3 ones in the plain multiplier.** Booth is worst for alternating bits and best for long runs of 1s.
(b) Q = 1000, M = 00011, A = 00000.

| Cycle | A before | Operation | A after | q0 |
|---|---|---|---|---|
| 1 | 00000 (+) | shift → 00001, − M | 11110 | 0 |
| 2 | 11110 (−) | shift → 11100, + M | 11111 | 0 |
| 3 | 11111 (−) | shift → 11110, + M | 00001 | 1 |
| 4 | 00001 (+) | shift → 00010, − M | 11111 | 0 |

A is negative at the end → **add M once more**: 11111 + 00011 = 00010. Quotient 0010 = **2**, remainder **2** ✓.
**Trap:** (a) saying "Booth always reduces additions"; (b) forgetting the final correction step, which gives remainder −1.
**How a topper spots it:** check every answer in decimal (8 = 3 × 2 + 2; a remainder is never negative). For Booth, count non-zero digits before claiming a saving.

### 15.7 Floating point (IEEE 754)

**Easy.** What are S, E′ and M in single precision, and what is the bias?
*Answer:* S = sign bit, E′ = 8-bit exponent stored as e + 127 (bias 127), M = 23-bit fraction after the hidden leading 1.

**Medium.** Encode −0.75 and 5.5.
*Answer:* −0.75 = −1.1 × 2⁻¹ → `1 01111110 1000…` = **BF400000**. 5.5 = 101.1₂ = 1.011 × 2² → `0 10000001 0110…` = **40B00000**.

**Hard (tricky).** Decode C1A00000. Also, what do 7F800000 and 00800000 represent?
*Answer:* C1A00000 = `1 10000011 0100000…` → e = 131 − 127 = 4 → value = −**1**.01₂ × 2⁴ = −10100₂ = **−20**. 7F800000 = E′ 255, M 0 → **+∞**. 00800000 = E′ 1, M 0 → **2⁻¹²⁶**, the smallest normal number.
**Trap:** decoding the mantissa as 0.01 (forgetting the hidden 1) and getting −4; or treating E′ = 255 as a normal exponent.
**How a topper spots it:** always write "1." in front of M before shifting, and check E′ for the special values 0 and 255 first.

### 15.8 Memory chips and virtual memory

**Easy.** Compare SRAM and DRAM (3 points).
*Answer:* SRAM uses a latch (6 transistors), is fast, needs no refresh, costly → cache. DRAM uses a capacitor + 1 transistor, needs refresh, cheap and dense → main memory.

**Medium.** Design a 512K × 8 memory from 128K × 4 chips.
*Answer:* (512K/128K) × (8/4) = 4 × 2 = **8 chips** (4 rows of 2). 19 address lines; 17 go to every chip; 2 go to a 2-to-4 decoder that selects a row.

**Hard (tricky).** 32-bit virtual addresses, **8 KB** pages, 4-byte page-table entries. (a) How big is the page table? (b) Translate VA 00006123 (hex) if VPN 3 maps to frame 1A (hex).
*Answer:* (a) offset = 13 bits; VPN = 19 bits → 2¹⁹ entries × 4 B = **2 MB**.
(b) 00006123 = 0110 0001 0010 0011 → the low 13 bits are the offset: `0 0001 0010 0011` = 0123; the rest `011` = VPN **3**. PA = frame 1A followed by the 13-bit offset = 1A × 2000 + 123 = **34123** (hex).
**Trap:** splitting by hex digits (offset = "123" and VPN = "6"). 13 bits is not a whole number of hex digits.
**How a topper spots it:** if the offset is not a multiple of 4 bits, **write the address in binary** and cut it there. Check: 3 × 8192 + 291 = 24 867 = 6123 hex ✓.

### 15.9 Performance, pipelining, Amdahl

**Easy.** Difference between latency and throughput in a pipeline.
*Answer:* latency = time for one instruction (pipelining does not reduce it); throughput = instructions finished per unit time (pipelining increases it).

**Medium.** 4-stage pipeline: 40, 60, 50, 30 ns, latch 10 ns. Clock? Time for 20 instructions? Speed-up over non-pipelined?
*Answer:* clock = 60 + 10 = **70 ns**. Pipelined: (4 + 19) × 70 = **1610 ns**. Non-pipelined: 20 × 180 = 3600 ns. Speed-up = **2.24**.

**Hard (tricky).** (a) Machine A: 2 GHz, CPI 2. Machine B: 2.5 GHz, CPI 3, but its compiler needs 20 % fewer instructions. Which is faster? (b) 60 % of a program can be sped up. How much must that part be sped up for an overall speed-up of 2? Of 3?
*Answer:* (a) T = N × CPI / f. A: N × 2 / 2 = **1.0 N** ns. B: 0.8N × 3 / 2.5 = **0.96 N** ns → **B is faster** (by 1.04 times).
(b) 2 = 1 / (0.4 + 0.6/S) → 0.4 + 0.6/S = 0.5 → **S = 6**. For 3: the best possible is 1/0.4 = **2.5**, so a speed-up of 3 is **impossible**.
**Trap:** (a) judging by the clock rate or the CPI alone; (b) solving blindly and getting a negative S.
**How a topper spots it:** always compare **total time** with all three factors (N, CPI, clock). In Amdahl questions, first compute the limit 1/(1 − F).

### 15.10 MIPS encoding and the single-cycle processor

**Easy.** Name the three MIPS formats and their fields.
*Answer:* R: op rs rt rd shamt funct; I: op rs rt immediate; J: op address.

**Medium.** Encode `slt $t0, $s1, $s2`.
*Answer:* rs = $s1 = 17, rt = $s2 = 18, rd = $t0 = 8, funct 42 → `000000 10001 10010 01000 00000 101010` = **0232402A**.

**Hard (tricky).** (a) A loop starts at 0x0C; `bne $t1, $t2, loop` sits at 0x18. Encode it. (b) What value does `addi $t0, $zero, 0x8000` put in $t0, and how is that different from `ori $t0, $zero, 0x8000`?
*Answer:* (a) offset = (0x0C − (0x18 + 4)) / 4 = **−4** → 16-bit 2's complement FFFC. `000101 01001 01010 1111111111111100` = **152AFFFC**.
(b) addi **sign-extends**: bit 15 of 8000 is 1, so $t0 = **FFFF8000** (a negative number). ori **zero-extends**: $t0 = **00008000**.
**Trap:** (a) measuring from the branch's own address (0x18) instead of PC + 4, or writing −4 as a positive 4; (b) thinking every immediate is just copied.
**How a topper spots it:** branches are always relative to **PC + 4**, backward branches have negative offsets, and arithmetic immediates are sign-extended while logical ones (andi, ori, xori) are zero-extended.

---

## 16. Lab evaluation

The lab instructor first set it for 22 Dec; you heard it will **probably be next Monday (28 Dec)**. It covers Labs 9–13 (memory, register file, ALU, datapath, control unit and processor) plus your project. All lab code is in [lab-final-prep.md](lab-final-prep.md) and [`lab/`](lab/); every test bench there passes, and the project passes all 7 test benches (88 checks) and the golden-model comparison (run again on 22 Dec).

### 16.1 What earns full marks

No rubric was shared, so this is the usual way lab evaluations are marked (my estimate). Aim to tick every line.

| Part | What the examiner looks for | How you make sure |
|---|---|---|
| Working design | it compiles; no `x` or `z` in the outputs | run once before calling the examiner; fix every warning except "Not enough words" |
| Test bench | several test cases, expected values printed next to results | use `$display("got %h expected %h", ...)`; test normal, edge and negative values |
| Waveform | you can point at the clock edge where a value changes | tick "Open EPWave after run"; set radix to hex or signed decimal; zoom to 3–4 cycles |
| Explanation | you explain each block and signal in your own words | sections 16.3 and 17 |
| Live change | you can change or add something they ask for | the 5-step method in 16.4 |
| Project | demo runs, report complete, you know every file | fill the `<Name – Reg. No.>` placeholders in the README and report |
| Time | finished in the given time | practise each Medium task below once, timed |

### 16.2 Running your project on EDA Playground (do this once before Monday)

1. edaplayground.com → log in.
2. Left side: **Testbench + Design = SystemVerilog/Verilog**, **Tools & Simulators = Icarus Verilog 12.0**, tick **Open EPWave after run**.
3. Paste `project/eda-playground/demo/design.sv` into **design.sv** (right pane).
4. Paste `project/eda-playground/demo/testbench.sv` into **testbench.sv** (left pane).
5. Click **+**, name the new file `program.mem`, paste `project/eda-playground/demo/program.mem`.
6. **Run**. The log shows one line per clock and ends with `ALL 26 CHECKS PASSED`. The warning "Not enough words" is normal (the program is shorter than the 256-word memory).
7. In EPWave, add `clk`, `PC`, `Instr`, `ALUResult`, `WriteData`, and from inside the design `RegWrite`, `MemWrite`, `Zero`. These are the signals they will ask about.

### 16.3 Lab by lab: what it is, and Easy / Medium / Hard questions

#### Lab 9: Memory (ROM and RAM)

**What it is.** A memory is an array of registers: `reg [7:0] mem [0:15];` = 16 cells of 8 bits. The address picks a cell. **Write** happens only at the clock edge **when write-enable (WE) = 1**; **read** is just `assign dout = mem[addr];` (no clock, no enable). A ROM is loaded once, with a `case` or with `$readmemh("file.mem", mem)`.

**Easy.** Why is memory declared as `reg`? What does a write need that a read does not?
*Answer:* `reg` because it must **store** a value between clock edges. A write needs **WE = 1 and the rising clock edge**; a read needs neither (it is combinational).

**Medium.** Write a 16 × 8 RAM with synchronous write and asynchronous read, and a test bench that shows the write happens only at the clock edge.
*Answer:*
```verilog
module RAM16x8 (output [7:0] dout, input [7:0] din, input [3:0] addr, input we, clk);
  reg [7:0] mem [0:15];
  always @(posedge clk) if (we) mem[addr] <= din;
  assign dout = mem[addr];
endmodule

module tb;
  reg clk = 0; always #5 clk = ~clk;          // rising edges at 5, 15, 25, ...
  reg [7:0] din; reg [3:0] addr; reg we;  wire [7:0] dout;
  RAM16x8 uut (.dout(dout), .din(din), .addr(addr), .we(we), .clk(clk));
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    we = 1; addr = 3; din = 8'hA5;   #2  $display("t=%0t before edge: %h (old/x)", $time, dout);
    #5                               $display("t=%0t after edge : %h (A5)", $time, dout);
    we = 0; din = 8'h11;             #10 $display("t=%0t WE=0       : %h (still A5)", $time, dout);
    $finish;
  end
endmodule
```

**Hard (tricky).** (a) In a 16 × 8 RAM you write the value 300. What is stored? (b) Your ROM shows `xxxxxxxx` for every address. Give two causes.
*Answer:* (a) 8 bits hold 0–255 (the lab instructor stressed this). 300 = 1 0010 1100; the top bit is cut off, so **0010 1100 = 44** is stored. (b) The `.mem` file was not added to EDA Playground or its name differs from the one in `$readmemh`; or the address points past the lines in the file (those cells are never loaded).
**Trap:** saying "it stores 300" or "it gives an error". Verilog silently keeps the low 8 bits.
**How a topper spots it:** always ask "how many bits does the destination have?" before trusting a value.

#### Lab 10: Register file

**What it is.** 32 registers of 32 bits with **2 read ports** (so an instruction can read rs and rt together) and **1 write port**. Write on the rising edge when RegWrite = 1; reads are combinational; register $0 always reads 0.

**Easy.** Why 2 read ports and 1 write port?
*Answer:* R-type instructions read two registers (rs, rt) and write one (rd) in the same cycle.

**Medium.** Write the 32 × 32 register file. *Answer:* section 16.5, module 2.

**Hard (tricky).** (a) In one clock cycle, an instruction writes 25 into $t0, and in the same cycle the register file is asked to read $t0. Which value comes out: old or 25? When does 25 appear? (b) What does `add $zero, $t1, $t2` do?
*Answer:* (a) the **old value**. The write happens at the **end** of the cycle (rising edge); 25 appears on the read port only **after** that edge, so the **next** instruction sees it. (b) Nothing visible: writes to $0 are ignored (`we && wa != 0`), so $0 stays 0.
**Trap:** thinking the register changes the moment WriteData changes.
**How a topper spots it:** "state elements change only at the clock edge". Point to the edge in the waveform when you explain it.

#### Lab 11: ALU, ALU control, sign extension

**What it is.** The ALU does `and 0000, or 0001, add 0010, sub 0110, slt 0111` and gives **Zero = 1 when the result is 0**. The ALU control unit chooses that 4-bit code from **ALUOp** (from the main control) and **funct** (from the instruction). Sign extension copies bit 15 into bits 31–16.

**Easy.** Fill: ALUOp 00 → ?, 01 → ?, 10 with funct 100010 → ?
*Answer:* 00 → add (0010, for lw/sw/addi); 01 → sub (0110, for beq); 10 + funct 100010 (sub) → 0110.

**Medium.** What do the ALU, Zero and the sign extender give for `addi $t0, $zero, -8` and for `beq $t1, $t2, ...` when $t1 = $t2 = 7?
*Answer:* addi: immediate FFF8 → sign-extended **FFFFFFF8**, ALU adds 0 + (−8) = **FFFFFFF8**, Zero = 0. beq: ALU subtracts 7 − 7 = 0 → **Zero = 1** → branch taken.

**Hard (tricky).** Your ALU's `slt` says −1 < 1 is **false**. Why, and how do you fix it?
*Answer:* Without `$signed`, Verilog compares unsigned: −1 = FFFFFFFF is the **largest** unsigned number, so −1 < 1 is false. Fix: `Result = ($signed(A) < $signed(B)) ? 1 : 0;`.
**Trap:** blaming the test bench or the 2's complement value.
**How a topper spots it:** whenever a comparison involves negative numbers, check whether it is signed.

#### Lab 12: Single-cycle datapath

**What it is.** All blocks connected: PC → instruction memory → register file → ALU → data memory → back to the register file, plus next-PC logic: PC + 4, or for a taken beq **PC + 4 + (offset × 4)**. Muxes: RegDst, ALUSrc, MemtoReg, PCSrc.

**Easy.** Which blocks does `lw` use, in order?
*Answer:* instruction memory → register file (read base) → sign extend → ALU (address) → data memory → MemtoReg mux → register file (write).

**Medium.** beq at address 0x24 with offset FFFC (−4), and the registers are equal. Next PC?
*Answer:* 0x24 + 4 + (−4 × 4) = 0x28 − 0x10 = **0x18**.

**Hard (tricky).** Why must the data memory **read** be asynchronous (no clock) in a single-cycle processor, while the write is on the clock edge?
*Answer:* `lw` must read memory **and** write the register in the same cycle. If the read waited for a clock edge, the data would arrive one cycle late, after the register write. The write must be on the edge so `sw` changes memory exactly once per instruction.
**Trap:** answering "because reading is faster".
**How a topper spots it:** in single-cycle, everything between two clock edges must be combinational; only state elements (PC, register file, data memory writes) use the clock.

#### Lab 13: Control unit and complete processor

**What it is.** The control unit is one `case (opcode)` that sets RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, ALUOp and Jump (table in section 14). Defaults first, so an unknown opcode does nothing.

**Easy.** Control signals for `addi`?
*Answer:* RegDst 0, ALUSrc 1, MemtoReg 0, RegWrite 1, MemRead 0, MemWrite 0, Branch 0, ALUOp 00, Jump 0.

**Medium.** For `sw $t1, 8($t0)` with $t0 = 100 and $t1 = 7: give every control signal and what each mux passes.
*Answer:* ALUSrc 1 → ALU B = 8; ALU adds 100 + 8 = **108**; MemWrite 1 → Mem[108] = **7** (the data comes from read port 2 = $t1); RegWrite 0; MemRead 0; Branch 0; Jump 0; ALUOp 00; RegDst and MemtoReg = X (nothing is written to a register). Next PC = PC + 4.

**Hard (tricky).** (a) RegWrite is stuck at 1. Which instructions break and how? (b) Add `xor` and `xori` to your project (asked live). See 16.4 for (b).
*Answer (a):* R-type, addi and lw still work (they write anyway). **sw** now also writes a register: the destination mux picks rt, so `sw $t1, 8($t0)` overwrites **$t1 with the address 108**. **beq** writes rs − rt into rt. **j** writes a meaningless ALU value into the register in its rt field. Branch-taken decisions still work but data is destroyed.
**Trap:** saying "nothing changes, the extra writes don't matter", or only mentioning sw.
**How a topper spots it:** go through the control table row by row and ask "which rows have RegWrite = 0 today?" (sw, beq, j): exactly those break.

### 16.4 Live change: method and a fully worked example

**Method (5 steps, works for any new instruction):**
1. Find the **opcode** (and **funct** for R-type) on the MIPS sheet.
2. **Control unit:** add a `case` line with the right signals (R-type needs nothing new here).
3. **ALU control:** map the new funct or the new ALUOp code to an ALU operation.
4. **ALU / datapath:** add the operation (or a new mux input) if it does not exist yet.
5. **Test:** hand-assemble a 4–5 line program, put it in `program.mem`, check the expected register values in the log and the waveform.

**Worked example: add `xor` (R-type, funct 100110 = 38) and `xori` (I-type, opcode 001110 = 14).** Only four lines change in your project (tested with [`verify/test_xor_extension.sh`](verify/test_xor_extension.sh): all 3 checks pass):

```verilog
// control_unit.v: new case line (zero-extend, like andi/ori; new ALUOp code 111)
6'b001110: begin ALUSrc = 1; RegWrite = 1; ZeroExt = 1; ALUOp = 3'b111; end   // xori
// alu_control.v: inside the R-type funct case, and as a new ALUOp code
6'b100110: ALUControl = 4'b1101;    // xor
3'b111:    ALUControl = 4'b1101;    // xori
// alu.v: new operation
4'b1101: Result = A ^ B;
```

Test program (`program.mem`):
```
20080F0F   addi $t0, $zero, 0x0F0F    $t0 = 00000F0F
200900FF   addi $t1, $zero, 0x00FF    $t1 = 000000FF
01095026   xor  $t2, $t0, $t1         $t2 = 00000FF0
390BFFFF   xori $t3, $t0, 0xFFFF      $t3 = 0000F0F0
1000FFFF   beq  $zero, $zero, -1      halt at PC = 0x10
```
**The trap in this task:** if xori used sign extension, FFFF would become FFFFFFFF and $t3 would be FFFFF0F0. Logical immediates must be **zero-extended**. That one detail is what the examiner checks.

Other likely live changes (all already in your project, so you can show them): `bne` (PCSrc = (Branch AND Zero) OR (BranchNE AND NOT Zero)), `andi`/`ori` (zero extension), `sll`/`srl` (shamt into the ALU), `jal`/`jr` (PC + 4 into $ra; next PC from a register).

### 16.5 Four modules to type from memory

```verilog
// 1. 2-to-1 mux and 2-to-4 decoder (the decoder makes all minterms: exactly one output is 1)
module Mux2 #(parameter W = 32) (output [W-1:0] Y, input [W-1:0] D0, D1, input S);
  assign Y = S ? D1 : D0;
endmodule
module Dec2to4 (output reg [3:0] Y, input [1:0] A, input En);
  always @(*) begin Y = 4'b0000; if (En) Y[A] = 1'b1; end
endmodule

// 2. Register file: 2 read ports, 1 write port, $0 always 0
module RegisterFile (output [31:0] rd1, rd2, input [4:0] ra1, ra2, wa,
                     input [31:0] wd, input we, clk);
  reg [31:0] regs [0:31];
  always @(posedge clk) if (we && wa != 0) regs[wa] <= wd;
  assign rd1 = (ra1 == 0) ? 32'd0 : regs[ra1];
  assign rd2 = (ra2 == 0) ? 32'd0 : regs[ra2];
endmodule

// 3. ALU with Zero flag (codes from the lab manual)
module ALU (output reg [31:0] Y, output Zero, input [31:0] A, B, input [3:0] ctl);
  always @(*) case (ctl)
    4'b0000: Y = A & B;   4'b0001: Y = A | B;
    4'b0010: Y = A + B;   4'b0110: Y = A - B;
    4'b0111: Y = ($signed(A) < $signed(B)) ? 32'd1 : 32'd0;
    default: Y = 32'd0;
  endcase
  assign Zero = (Y == 32'd0);
endmodule

// 4. Main control unit (Lab 13): defaults first, then one line per opcode
module ControlUnit (output reg RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump,
                    output reg [1:0] ALUOp, input [5:0] op);
  always @(*) begin
    {RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump} = 8'b0; ALUOp = 2'b00;
    case (op)
      6'b000000: begin RegDst = 1; RegWrite = 1; ALUOp = 2'b10; end              // R-type
      6'b001000: begin ALUSrc = 1; RegWrite = 1; end                             // addi
      6'b100011: begin ALUSrc = 1; MemtoReg = 1; RegWrite = 1; MemRead = 1; end  // lw
      6'b101011: begin ALUSrc = 1; MemWrite = 1; end                             // sw
      6'b000100: begin Branch = 1; ALUOp = 2'b01; end                            // beq
      6'b000010: Jump = 1;                                                       // j
      default: ;
    endcase
  end
endmodule
```

### 16.6 Lab mistakes that lose marks
- `program.mem` not added or named differently → every instruction shows `x`.
- Missing `$dumpfile`/`$dumpvars` → no waveform.
- Missing `default` (or default assignments) in a combinational `always` → a latch and wrong values.
- Using `=` instead of `<=` in a clocked `always` block.
- Changing test-bench inputs exactly on the rising edge (change them at `negedge`).
- Writing to register $0; forgetting `$signed` in slt.
- Branch offset counted from PC instead of PC + 4.
- Sign-extending andi / ori / xori.
- Connecting ports by position in the wrong order (connect by name: `.rd1(a)`).

---

## 17. Project viva

Your project: a 32-bit **single-cycle MIPS processor** in Verilog with **20 instructions** (`add sub and or nor slt sll srl jr addi andi ori slti lui lw sw beq bne j jal`), tested with 7 test benches (88 checks) and a Python golden model. Practise saying each answer out loud in one or two sentences.

### 17.1 Your 2-minute presentation (say this when they say "explain your project")

1. "We built a 32-bit single-cycle MIPS processor in Verilog from the blocks of Labs 9 to 13 and extended it from 10 to 20 instructions, including `bne`, logic immediates, shifts, `lui`, and function calls with `jal` and `jr`."
2. "Every instruction finishes in one clock cycle. The datapath has the PC, instruction memory, a 32 × 32 register file, sign/zero extension, the ALU, data memory and muxes. The control unit decodes the opcode and sets the mux selects and write enables; a second ALU control unit decodes funct."
3. "We tested it in three layers: unit tests for the ALU, control and memories; four full programs whose final registers and memory are checked; and a Python model of the same programs whose final state must match exactly. All 88 checks pass."
4. Run the demo, point to one `lw`, one `beq` and the `jal` in the log, then open the waveform at the `jal` cycle and show $ra being written.
5. "Its limitation is that the clock must fit `lw`, the slowest instruction; pipelining would fix that."

### 17.2 Easy viva questions
1. *What is a single-cycle processor?* Every instruction finishes in one clock cycle: fetch, decode and register read, execute, memory, write back. CPI = 1.
2. *Datapath vs control unit?* The datapath moves and computes data (PC, memories, register file, ALU, muxes). The control unit reads the opcode and sets the mux selects and write enables.
3. *Why does PC go up by 4?* Memory is byte-addressed and each instruction is 4 bytes.
4. *Why separate instruction and data memory?* An instruction must be fetched and data read/written in the same cycle; one memory cannot do both.
5. *Why are memories `reg` arrays?* They store values between clock edges.
6. *What is a test bench?* A module with no ports that drives the inputs, instantiates the design and checks the outputs.
7. *How does the program stop?* `beq $zero, $zero, -1` branches to itself forever.

### 17.3 Medium viva questions
8. *RegDst?* Picks the destination register: rt (I-type), rd (R-type) or $ra = 31 (jal). 2 bits in your project.
9. *ALUSrc?* Picks the ALU's second input: register rt or the extended immediate.
10. *MemtoReg?* Picks what is written back: ALU result, memory data (lw) or PC + 4 (jal). 2 bits.
11. *Why two-level ALU control?* All R-type instructions share opcode 0, so the main control only says "look at funct" (ALUOp 010) and a small ALU control unit decodes funct. Simpler logic.
12. *Why is ALUOp 3 bits here but 2 bits in Lab 13?* andi, ori, slti and lui need their own ALU operations. The first three codes (000 add, 001 sub, 010 funct) are Lab 13's 00, 01, 10.
13. *How do beq and bne work?* The ALU subtracts rs − rt; Zero = 1 means equal. PCSrc = (Branch AND Zero) OR (BranchNE AND NOT Zero). Target = PC + 4 + (offset × 4).
14. *How is the jump address made?* {top 4 bits of PC + 4, 26-bit field, 00}.
15. *jal and jr?* jal saves PC + 4 in $ra and jumps; jr sets PC = the register's value (used to return). The control unit turns RegWrite off for jr.
16. *Sign vs zero extension?* addi, slti, lw, sw, beq, bne sign-extend (the number can be negative); andi and ori zero-extend (they are bit masks).
17. *lui?* rt = immediate << 16; with ori you can build any 32-bit constant.
18. *Why is the memory index `addr[9:2]`?* The low 2 bits pick a byte inside a word; 256 words need 8 bits.
19. *Blocking vs non-blocking?* `=` updates at once in order; `<=` updates together at the end of the time step. Use `<=` in clocked blocks.
20. *What does the demo program do?* Stores {7, −2, 15, 3, 10, 1}, calls `sum` (34) and bubble `sort` with jal/jr, tests logic, shift and lui; finishes in 255 cycles.

**Trace (very likely): "Walk me through `lw $t2, 4($t1)`."**
PC sends the address to instruction memory → the instruction comes out → control sees opcode 35: RegDst 0, ALUSrc 1, MemtoReg 1, RegWrite 1, MemRead 1 → the register file reads $t1 → sign extension makes 4 → the ALU adds $t1 + 4 → data memory reads that address → the MemtoReg mux passes the data → at the clock edge it is written into $t2, and PC becomes PC + 4.

### 17.4 Hard viva questions (the ones that separate toppers)

| Question | Answer | The trap |
|---|---|---|
| Does your single-cycle CPU have data hazards? | No. Each instruction writes its result at the clock edge before the next one starts, so the next instruction always reads the new value. Hazards appear only with pipelining. | Saying "yes, we need forwarding" |
| What is the critical path, and what is the clock period? | The `lw` path: instruction memory → register read → ALU → data memory → write-back mux → register setup. With the lecture's numbers 200 + 100 + 200 + 200 + 100 = 800 ps. | Naming the ALU alone, or R-type |
| Why does jal save PC + 4, not PC? | `jr $ra` must return to the instruction **after** the call; returning to PC would run jal again forever. | Saying "PC" |
| What is in instruction memory after the program? | Zeros. 0x00000000 = `sll $0, $0, 0`, which does nothing (a NOP), and $0 cannot change. | Saying "random values" or "x" (our memory is cleared before `$readmemh`) |
| Can it run `mult`? | No. It would need a multiplier (or many cycles) and the HI/LO registers; the single-cycle clock would become much longer. | Claiming it can, or not knowing |
| What happens if the opcode is unknown? | Defaults make every enable 0: no register or memory write, no jump; PC just moves to PC + 4. | Saying "the CPU crashes" |
| What if the program writes $zero? | It is ignored (`RegWrite && WriteReg != 0`); $0 always reads 0. | Saying "$0 becomes the value" |
| Why can't you use one memory for instructions and data? | In one cycle `lw` needs an instruction fetch and a data read; one single-port memory can do only one (a structural hazard). | "To save space" |
| How did you know the results were correct, not just "it runs"? | Self-checking test benches compare every register and memory word with expected values, and a separate Python model must give the identical final state. | Saying "we looked at the waveform" |
| What would pipelining change? | 5 stages with registers between them, clock ≈ the slowest stage, about 5× throughput, but data/control hazards need forwarding, stalls and branch handling. | Saying "each instruction gets faster" (latency does not drop) |

---

## 18. Study plan for 2 hours

**Theory (2 hours).** For each block: read the section, then do the Easy and Medium questions of that topic in section 15 without looking, then read the Hard one and its trap.

| Time | Do | Sections |
|---|---|---|
| 0:00–0:25 | Past paper Q1–Q4: read the answers, then write Q4 (diagram + 4 sequences) from memory; 15.1 | 2, 3, 15.1 |
| 0:25–0:35 | Hardwired equations (Zin, End) and the hardwired/micro comparison | 4 |
| 0:35–0:55 | Cache fields, one hit/miss trace, t_avg; 15.4 (do the byte-address Hard one) | 7, 15.4 |
| 0:55–1:15 | 2's complement, overflow, Booth, restoring division; 15.5 and 15.6 | 8, 9 |
| 1:15–1:30 | IEEE 754 and memory chips / VM; 15.7 and 15.8 | 10, 11 |
| 1:30–1:50 | Addressing modes, interrupt steps, arbitration, pipeline + Amdahl; 15.2, 15.3, 15.9 | 5, 6, 12 |
| 1:50–2:00 | Read the last-night list | 19 |

If you have more time after this: MIPS encoding (14, 15.10), then the 30 extra solved questions in [theory-final-prep.md §12](theory-final-prep.md#12-practice-paper-with-answers).

**Lab and viva (about 1.5 hours, before Monday)**

| Time | Do | Sections |
|---|---|---|
| 0:00–0:15 | Run the project on EDA Playground; open the waveform and find the `jal` cycle | 16.2 |
| 0:15–0:45 | Type the four modules from memory and run the RAM test bench | 16.5, 16.3 Lab 9 |
| 0:45–1:05 | Do every Easy and Medium question of Labs 9–13, then read each Hard one | 16.3 |
| 1:05–1:20 | Do the xor/xori live change yourself once (5-step method) | 16.4 |
| 1:20–1:30 | Say the 2-minute presentation and the lw trace out loud; read the hard viva table | 17 |

---

## 19. Last-night list

**Control sequences**
- Fetch: `1 PCout, MARin, Read, Select4, Add, Zin` · `2 Zout, PCin, Yin, WMFC` · `3 MDRout, IRin`.
- Add (R3),R1: `4 R3out, MARin, Read` · `5 R1out, Yin, WMFC` · `6 MDRout, SelectY, Add, Zin` · `7 Zout, R1in, End`.
- Branch: `4 Offset-field-of-IRout, Add, Zin` · `5 Zout, PCin, End`.
- One `out` per step. `WMFC` before `MDRout`. `End` in the last step.
- `Zin = T1 + T6·ADD + T4·BR`; `End = T7·ADD + T5·BR + (T5·N + T4·N')·BRN`.
- Hardwired = fast, fixed (RISC). Microprogrammed = control words in a control store, flexible (CISC).

**Addressing modes:** `#V` immediate · `LOC` absolute · `(Ri)` indirect · `X(Ri)` index · `(Ri,Rj)` base+index · `X(PC)` relative · `(Ri)+` use then add 4 · `-(Ri)` subtract 4 then use. Write assumptions.

**ISR vs subroutine:** hardware vs Call; any time vs planned; saves PC + PS + all used registers vs PC; Return-from-interrupt vs Return; stack keeps nested return addresses in order.

**Interrupt steps:** request → finish instruction, save PC & PS → disable interrupts → ISR (device drops request) → restore, continue. DMA: start address + count + direction; cycle stealing vs burst. Distributed arbitration: highest ID wins.

**Cache:** word = log₂(block) · lines = cache / block · direct: block = log₂(lines) · k-way: set = log₂(lines / k) · tag = rest. `t_avg = hC + (1 − h)M`. Write-through vs write-back (dirty bit). LRU.

**Numbers:** 2's complement = flip + 1. Overflow when same signs give the other sign; `V = c_in(MSB) XOR c_out(MSB)`. Ripple c_n at 2n; CLA carries 3, sums 4; 16-bit 2-level c16 5, s15 8.

**Booth:** pair (bit, right bit): 00→0, 01→+1, 10→−1, 11→0; imaginary 0 on the right; sign-extend partial products.
**Restoring division:** shift AQ left → A − M → negative? q0 = 0 and add M back : q0 = 1. Q = quotient, A = remainder.

**IEEE 754:** S | E′ = e + 127 (8 bits) | M (23 bits, no leading 1). FP add: shift the **smaller** one right, add, normalize. Multiply: E1 + E2 − 127.

**Memory:** chips = (words ratio) × (bits ratio); extra address bits → decoder. VM: offset = log₂(page); PT entries = 2^(VA bits − offset); TLB = cache of page-table entries; page fault → OS loads the page.

**Performance:** `T = N × S / R`. Pipeline: clock = slowest stage; time = (k + n − 1) × clock; hazards: structural, data (forwarding; load-use 1 stall), control. Amdahl: 1 / ((1 − F) + F/S).

**MIPS:** R `op rs rt rd shamt funct` · I `op rs rt imm` · J `op addr`. lw 35, sw 43, beq 4, bne 5, addi 8, j 2, jal 3; add 32, sub 34, and 36, or 37, slt 42. Branch offset = (target − PC − 4)/4. Single-cycle clock = lw path = 800 ps.

**In the exam room (how full marks are given):**
- Read all questions first; start with the one you know best.
- Answer shape for theory: definition in one line → diagram or table → small example. Draw diagrams with labels.
- For numericals: write the formula, then the numbers, then the answer with units, and box it. Method marks come even if the last step slips.
- Hard questions hide a trap: check units (bytes or words), signs (negative offsets, the most negative number), and whether values carry over between lines.
- Check every numerical answer another way (decimal check, tag + index + offset = address bits).
- Never leave a question blank: an assumption and a method still earn marks.

**In the lab:** run before you call the examiner; show expected vs got in the log; point at the clock edge in the waveform; for any change, use the 5 steps and test it.
