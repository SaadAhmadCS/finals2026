# Computer Architecture – Theory Final Prep

Course: Introduction to Computer Architecture (EEE 341), theory by Fasih ur Rehman. The final date has not been announced yet.

This follows the **28 lectures** in the classmate's Drive (`Computer Architecture01–28.pptx`), plus `pipelining.pdf` and `parallel1.pdf`. The lectures are based on **Hamacher, Vranesic, Zaky – Computer Organization** (the 6th edition PDF is in the same Drive folder), so the questions will follow that book's style: control sequences, numericals on arithmetic, cache mapping, memory chips, interrupts, DMA and buses. The single‑cycle MIPS processor from the lab can also appear, so section 11 covers it briefly. The full lab version is in [lab-final-prep.md](lab-final-prep.md).

Every numerical answer below was checked (by hand and, for arithmetic, division traces, IEEE 754 and cache fields, with a short Python check).

## Contents

1. [Syllabus map (lecture → topic)](#1-syllabus-map)
2. [Basic structure, buses, performance (L1–L2)](#2-basic-structure-buses-performance)
3. [Memory addressing, registers, addressing modes, stacks (L3–L4)](#3-memory-addressing-registers-addressing-modes-stacks)
4. [I/O: programmed, interrupts, exceptions, DMA, buses, interfaces (L4–L8)](#4-io-programmed-interrupts-exceptions-dma-buses-interfaces)
5. [Processing unit and control sequences (L9–L10)](#5-processing-unit-and-control-sequences)
6. [Control unit: hardwired and microprogrammed (L11–L13)](#6-control-unit-hardwired-and-microprogrammed)
7. [Integer arithmetic: numbers, adders, CLA (L14–L16)](#7-integer-arithmetic-numbers-adders-cla)
8. [Multiplication and division (L16–L20)](#8-multiplication-and-division)
9. [Floating point, IEEE 754 (L20–L22)](#9-floating-point-ieee-754)
10. [Memory: RAM/ROM, organization, cache, virtual memory (L23–L28)](#10-memory)
11. [Pipelining, parallelism, single-cycle MIPS](#11-pipelining-parallelism-single-cycle-mips)
12. [Practice paper with answers](#12-practice-paper-with-answers)
13. [Formula sheet (last‑minute)](#13-formula-sheet)

---

## 1. Syllabus map

| Lectures | Topic | What gets asked |
|---|---|---|
| 1–2 | Functional units, von Neumann, buses, performance equation T = N·S/R, cache idea | definitions, T = N×S/R numericals |
| 3–4 | Registers (PC, IR, MAR, MDR), memory words, alignment, register transfer notation, condition codes, **addressing modes**, stacks, RPN, programmed I/O, memory‑mapped I/O | EA calculation, push/pop, RPN evaluation |
| 5–6 | **Interrupts**: ISR, latency, enable/disable, multiple devices, polling, vectored, priority, daisy chain, nesting | steps of an interrupt, compare schemes |
| 7–8 | Exceptions, **DMA** (cycle stealing, burst), **bus arbitration** (centralized, distributed), synchronous/asynchronous bus, interface circuits, serial/parallel ports, PCI, SCSI, USB | arbitration example, handshake timing, compare buses |
| 9–10 | Single‑bus datapath, **control sequences** (Add (R3),R1; branch), multiple‑bus organization | write a control sequence |
| 11–13 | **Hardwired control** (step counter, Zin and End equations), **microprogrammed control** (control word, μPC, control store) | derive an equation, compare the two |
| 14–16 | Sign‑magnitude, 1's and 2's complement, overflow, ripple adder delays, **carry lookahead** | convert, add, detect V, gate delays |
| 16–19 | Array and sequential multiplier, signed multiplication, **Booth**, **bit‑pair recoding**, carry‑save | multiply step by step |
| 20 | **Restoring and non‑restoring division** | division trace |
| 21–22 | **IEEE 754**, special values, FP add/mul/div rules | encode/decode, FP add |
| 23–24 | SRAM, DRAM, SDRAM, DDR, memory controller, ROM/PROM/EPROM/EEPROM/Flash, memory chip organization | build memory from chips |
| 25–26 | Hierarchy, locality, **cache** write‑through/back, **mapping functions**, LRU, valid/dirty, coherence | address fields, hit/miss trace |
| 27–28 | Hit rate, miss penalty, t_avg, **virtual memory**, page table, TLB, page fault, supervisor/user | t_avg, address translation |
| extra | Pipelining (stages, speedup, hazards), Amdahl's law, vector processors | speedup numericals, identify hazards |

---

## 2. Basic structure, buses, performance

**Five functional units**: input, memory, ALU, control, output (ALU + control = processor/CPU).
**Von Neumann**: program and data in the same memory; every location has an address; instructions fetched and executed one by one.

**Four basic operations** (every instruction is built from these): register→register/ALU transfer; ALU operation into a register; memory→register (load/fetch); register→memory (store).

**Keyboard/display interface**: DATAIN + status flag SIN (1 when a key is ready, cleared when the CPU reads DATAIN); DATAOUT + SOUT (1 when the display is ready).

**Bus**: shared lines: **address**, **data**, **control**. Bus speed is limited by the slowest device → **buffers** decouple fast and slow devices.

**System vs application software**: OS, compilers, linkers vs user programs.

**Performance equation (Hamacher)**

  **T = (N × S) / R**

T = program run time, N = number of machine instructions *executed* (loops counted every time), S = average basic steps (clock cycles) per instruction, R = clock rate.

Ways to cut T: fewer instructions (better ISA/compiler), fewer cycles per instruction (pipelining, S → 1), higher R (technology). Parallelism: pipelining, multicore, multiprocessors.

**Worked example.** A program executes 500 million instructions, average 4 cycles each, clock 2 GHz.
T = 500×10⁶ × 4 / 2×10⁹ = **1 s**. If pipelining makes S = 1.25, T = 0.3125 s (speed‑up 3.2).

**P&H version (same idea)**: CPU time = IC × CPI × T_clock = IC × CPI / f. MIPS = f / (CPI × 10⁶).
Example: f = 2 GHz, CPI = 2 → MIPS = 1000.

---

## 3. Memory addressing, registers, addressing modes, stacks

**Registers**: PC (address of next instruction), IR (current instruction), MAR (address to memory), MDR (data to/from memory), R0…Rn‑1 general purpose.

**Addresses**: k address bits → 2ᵏ locations. 24 bits → 16M; 32 bits → 4G. 1K = 2¹⁰, 1M = 2²⁰, 1G = 2³⁰, 1T = 2⁴⁰.
Byte addressable, 32‑bit words → word addresses 0, 4, 8, … (**aligned**). 64‑bit words → 0, 8, 16, …

**Big‑endian**: most significant byte at the lowest address. **Little‑endian**: least significant byte at the lowest address. (0x12345678 at address 0: big‑endian bytes 12 34 56 78; little‑endian 78 56 34 12.)

**Register transfer notation**: `R1 ← [LOC]`, `R3 ← [R1] + [R2]`. Load = read (memory unchanged); store = write (memory overwritten).

**Condition codes (status flags)**: N negative, Z zero, V overflow, C carry.

**Why registers?** Faster, shorter instructions (64 registers need only 6 bits), fewer memory accesses.

### Addressing modes (EA = effective address)

| Mode | Syntax | EA / operand | Example |
|---|---|---|---|
| Implied | — | operand implied by opcode | `ADD M[AR]` in a one‑address machine (accumulator implied) |
| Immediate | `#Value` | operand = Value | `Move #6, R1` → R1 ← 6 |
| Register | `Ri` | operand = [Ri] | `Add R1, R2` |
| Absolute / direct | `LOC` | EA = LOC | `Move LOC, R1` |
| Indirect (register) | `(Ri)` | EA = [Ri] | `Move (R2), R1` |
| Indirect (memory) | `(LOC)` | EA = [LOC] | pointer stored in memory |
| Index | `X(Ri)` | EA = X + [Ri] | arrays, records |
| Base with index | `(Ri,Rj)` | EA = [Ri] + [Rj] | 2‑D arrays |
| Base with index and offset | `X(Ri,Rj)` | EA = X + [Ri] + [Rj] | |
| Relative | `X(PC)` | EA = X + [PC] | branches (offset is signed) |
| Autoincrement | `(Ri)+` | EA = [Ri], then Ri ← Ri + size | pop, walking an array |
| Autodecrement | `-(Ri)` | Ri ← Ri − size, then EA = [Ri] | push |

**Worked example.** R1 = 1000, R2 = 20, memory: [1000] = 1500, [1020] = 2000, [1500] = 3000, [1050] = 77.
- `Move #1000, R0` → R0 = 1000 (immediate)
- `Move 1000, R0` → R0 = 1500 (absolute)
- `Move (R1), R0` → EA 1000 → R0 = 1500 (register indirect)
- `Move (1000), R0` → EA = [1000] = 1500 → R0 = 3000 (memory indirect)
- `Move 50(R1), R0` → EA 1050 → R0 = 77 (index)
- `Move (R1,R2), R0` → EA 1020 → R0 = 2000 (base with index)
- `Move (R1)+, R0` → R0 = 1500, then R1 = 1004 (32‑bit words)

**Why is the branch offset relative to the *updated* PC?** Because PC has already been incremented during fetch when the offset is added (lecture 10, step 4).

### Stack
LIFO; grows toward lower addresses; SP points to the top element.
- Push: `Subtract #4, SP` then `Move NEWITEM, (SP)` → or **`Move NEWITEM, -(SP)`**
- Pop: `Move (SP), ITEM` then `Add #4, SP` → or **`Move (SP)+, ITEM`**
- Register stack (lecture): PUSH: SP ← SP − 1, M[SP] ← DR, if SP = 0 then FULL ← 1, EMPTY ← 0. POP: DR ← M[SP], SP ← SP + 1, if SP = 11 (bottom+1) then EMPTY ← 1, FULL ← 0.
- Overflow/underflow check: compare SP with the stack limits before push/pop.
- Uses: subroutine calls (return address), parameter passing, interrupt service routines, evaluating expressions.

**Reverse Polish (postfix)**: `A + B` → `A B +`. `A*B + C*D` → `A B * C D * +`.
(A + B) × [C × (D + E) + F] → `A B + D E + C * F + *`.
Evaluate `3 4 * 5 6 * +` with a stack: push 3, push 4, MUL → 12, push 5, push 6, MUL → 30, ADD → **42**.

---

## 4. I/O: programmed, interrupts, exceptions, DMA, buses, interfaces

### Programmed I/O (polling)
```
READWAIT  Branch to READWAIT if SIN = 0
          Input from DATAIN to R1
WRITEWAIT Branch to WRITEWAIT if SOUT = 0
          Output from R1 to DATAOUT
```
CPU wastes time looping on the status flag.

**Memory‑mapped I/O**: device registers share the memory address space; any memory instruction works (`MoveByte DATAIN, R1`); simpler software. **Isolated (separate) I/O**: own address space, special IN/OUT instructions, fewer address lines for devices.

### Interrupts
Device sends an **interrupt request (IRQ)**; CPU finishes the current instruction, saves PC (and PS), jumps to the **interrupt‑service routine (ISR)**, then returns.

**Typical scenario (5 steps)**
1. Device raises interrupt request.
2. CPU interrupts the program, saves PC and PS (status) registers.
3. Interrupts disabled (IE bit in PS cleared).
4. ISR runs; device is told its request is recognised and drops IRQ.
5. PC and PS restored (IE = 1), interrupted program resumes.

**ISR vs subroutine**: subroutine is called by the program and does its work; ISR may be unrelated to the program and belong to another user, so PC, PS and any registers it uses must be saved.
**Interrupt latency**: delay between request and start of the ISR (time to save state). Save minimum (PC, PS) to keep it small.

**Avoiding an infinite loop of the same request**: (a) ignore interrupts until the first ISR instruction (which disables them); (b) CPU disables interrupts automatically when entering the ISR; (c) edge‑triggered request line (one interrupt per activation).

**Multiple devices**
- **Polling**: ISR checks each device's IRQ bit in order. Simple, slow. Priority = polling order.
- **Vectored interrupts**: device sends a code (4–8 bits) that selects the ISR's start address from a table. Fast.
- **Priority**: CPU has a priority level (in PS); an ISR raises it to the device's level; only higher‑priority devices can interrupt (**nesting**). Changing the priority is a **privileged** instruction (supervisor mode only); trying it in user mode causes a **privilege exception**.
- **Daisy chain**: INTA passed from device to device; the nearest requesting device keeps it → fewest wires, fixed priority by position, slower.
- **Priority groups**: several request/acknowledge lines, daisy chain inside each group (common in fast CPUs).
- Real‑time clock gets higher priority than the keyboard (its deadline is the next tick).

**Keyboard example (lecture 6)**: main program loads ISR address into INTVEC, loads LINE into PNTR, sets KIE (keyboard interrupt enable), sets the keyboard bit in IENABLE, sets IE in PS. ISR reads the character (removes the request), stores it at [PNTR], increments PNTR, echoes it, disables keyboard interrupts at end of line and informs main, returns.

### Exceptions
Any event that interrupts execution: I/O interrupts, **errors** (illegal opcode, divide by zero, memory error; the current instruction usually cannot complete), **debugging** (trace: exception after every instruction; breakpoint: at chosen points), **privilege exception**.

### DMA
A DMA controller moves a block between device and memory **without the CPU** for each word. CPU starts it by writing **starting address, word count, direction (R/W)** into the controller's registers; controller sets **Done** and raises **IRQ** at the end.
- **Cycle stealing**: DMA takes occasional bus cycles, interleaved with the CPU.
- **Block/burst mode**: DMA has the bus exclusively for the whole block.
- DMA devices get higher bus priority than the CPU; fast devices (disk, graphics) highest.

### Bus arbitration
**Bus master** = device allowed to start transfers.
- **Centralized**: arbiter (often the CPU). Device asserts **BR** (bus request); arbiter asserts **BG1** (bus grant), passed along a **daisy chain**; device waits for **BBSY** to show the bus free, then asserts BBSY and becomes master.
- **Distributed**: every device puts its ID on open‑collector arbitration lines (wired‑OR); each compares from the MSB; on finding a line = 1 where its own bit = 0 it stops driving that bit and all lower bits. The highest ID wins.

**Worked example.** Devices 5 (0101) and 6 (0110) request. Lines = 0101 OR 0110 = 0111. Device 5 sees bit 1 = 1 but its own bit 1 = 0 → it stops driving bits 1 and 0 → lines become 0110 = device 6 → **device 6 wins**.

### Synchronous vs asynchronous bus
- **Synchronous**: common clock; address/command at t0, slave puts data by t1, master strobes at t2. Clock must allow the slowest device and longest propagation → all devices run at the slowest speed. One round trip. Modern versions use a fast clock and a slave‑ready signal so transfers can take several cycles.
- **Asynchronous**: **Master‑ready / Slave‑ready handshake**: t0 address+command; t1 Master‑ready; t2 slave puts data, asserts Slave‑ready; t3 master strobes data, drops Master‑ready; t4 master removes address; t5 slave drops Slave‑ready. Adapts to device speed automatically; slower (two round‑trip delays).

### Interface circuits, ports, standards
Interface = data buffer, status flags, address decoder, timing/control, format conversion. **Parallel port**: 8/16+ bits at once (keyboard: encoder, debouncer, Valid line sets SIN). **Serial port**: one bit at a time; input shift register → DATAIN, DATAOUT → output shift register; **double buffering** lets the next character arrive while the CPU reads DATAIN; fewer wires, long distances; UART, RS‑232‑C.
- Processor bus ↔ **bridge** ↔ expansion bus (PCI).
- **PCI**: processor‑independent, plug‑and‑play, burst transfers, address and data multiplexed on AD lines; initiator (master) / target; signals FRAME#, AD, C/BE#, IRDY#, TRDY#, DEVSEL#, IDSEL#; configuration ROM in each device.
- **SCSI**: devices not in the CPU address space; controller uses DMA; initiator/target; target can disconnect during a seek and reselect later; phases: arbitration, selection, information transfer, reselection.
- **USB**: tree of hubs, 7‑bit device addresses assigned when plugged in (starts at 0), packets with PID (sent twice, second complemented), token/data/ACK; speeds 1.5 Mb/s, 12 Mb/s, 480 Mb/s; isochronous traffic in 1 ms frames started by SOF; 4 wires (power, ground, 2 data).

---

## 5. Processing unit and control sequences

**Single‑bus datapath** (Hamacher Fig. 7.1): PC, MAR, MDR, IR, R0…R(n‑1), **Y** (holds one ALU operand), **Z** (holds ALU result), TEMP, **MUX** (ALU's A input = Y or constant 4), ALU, instruction decoder + control logic. Every register has `Ri_in` and `Ri_out` (tri‑state) control signals. One transfer on the bus per step.

**R3 ← R1 + R2**
1. R1out, Yin
2. R2out, SelectY, Add, Zin
3. Zout, R3in

**Read: `Move (R1), R2`**
1. R1out, MARin, Read
2. MDRinE, WMFC   (wait for Memory Function Completed)
3. MDRout, R2in

**Write: `Move R2, (R1)`**
1. R1out, MARin
2. R2out, MDRin, Write
3. MDRoutE, WMFC

**Complete instruction `Add (R3), R1`** (memory)
| Step | Action |
|---|---|
| 1 | PCout, MARin, Read, Select4, Add, Zin |
| 2 | Zout, PCin, Yin, WMFC |
| 3 | MDRout, IRin |
| 4 | R3out, MARin, Read |
| 5 | R1out, Yin, WMFC |
| 6 | MDRout, SelectY, Add, Zin |
| 7 | Zout, R1in, End |

Steps 1–3 = **fetch** (same for every instruction): PC sent to memory while the ALU adds 4 to PC; new PC stored while waiting; instruction loaded into IR.

**Unconditional branch**
| Step | Action |
|---|---|
| 1–3 | fetch as above |
| 4 | Offset‑field‑of‑IRout, Add, Zin |
| 5 | Zout, PCin, End |

**Branch‑if‑negative (BRN)**: step 4 becomes `Offset‑field‑of‑IRout, Add, Zin, If N = 0 then End`.

**Practice (answer): `Add #NUM, R1`** (immediate): 1–3 fetch; 4 R1out, Yin; 5 Immediate‑field‑of‑IRout, SelectY, Add, Zin; 6 Zout, R1in, End.

**Practice (answer): `Add R1, R2` (R2 ← R1 + R2)**: 1–3 fetch; 4 R1out, Yin; 5 R2out, SelectY, Add, Zin; 6 Zout, R2in, End.

**Practice (answer): `Move R1, (R2)`**: 1–3 fetch; 4 R2out, MARin; 5 R1out, MDRin, Write; 6 MDRoutE, WMFC, End.

**Three‑bus organization**: register file with **2 read ports (buses A, B) and 1 write port (bus C)** → both operands in one step; ALU can pass an operand (R = B); a separate **incrementer** computes PC + 4.

**`Add R4, R5, R6` (R6 ← R4 + R5) on three buses**
1. PCout, R=B, MARin, Read, IncPC
2. WMFC
3. MDRoutB, R=B, IRin
4. R4outA, R5outB, SelectA, Add, R6in, End

Four steps instead of six → faster, more hardware.

---

## 6. Control unit: hardwired and microprogrammed

Control signals depend on: **step number** (counter), **instruction in IR**, **condition codes**, **external signals** (MFC, interrupts).

### Hardwired control
A **step counter** (clocked) → **step decoder** gives T1, T2, …, Tn (one line per step). An **instruction decoder** gives one line per instruction (ADD, BR, BRN, …). An **encoder** (AND‑OR logic) combines them. It is a finite‑state machine: **fast, inflexible**.
- `Zin = T1 + T6·ADD + T4·BR + …`
- `End = T7·ADD + T5·BR + (T5·N + T4·N̄)·BRN + …`
- **End** resets the step counter (next fetch). **RUN** = 1 lets the counter advance; RUN = 0 holds it (e.g. during WMFC until MFC).

**Practice (answer)**, using the sequences in section 5:
- `Yin = T2 + T5·ADD` (step 2 of fetch, step 5 of Add (R3),R1)
- `MARin = T1 + T4·ADD`
- `PCin = T2 + T5·BR + T5·N·BRN`  (BRN updates PC only when N = 1)
- `Read = T1 + T4·ADD`

### Microprogrammed control (Wilkes, 1951)
- **Control word (CW) / microinstruction**: one bit per control signal.
- **Microroutine**: sequence of CWs for one machine instruction. All of them = **microprogram**, stored in the **control store** (ROM).
- **μPC** reads CWs one by one; a **starting‑address generator** loads the μPC when a new instruction enters IR; **End** sets μPC to 0 (fetch routine).
- With condition codes and external inputs: **starting and branch address generator**; μPC incremented except for a new instruction (load start), a taken **microbranch** (load target), End (load 0).
- Encoding: one bit per signal (**horizontal**, wide, parallel) vs grouping **mutually exclusive** signals into binary‑coded fields (**vertical**, narrower, needs decoders, slower).
- **Next‑address field** in every microinstruction removes separate branch microinstructions (costs extra bits).

| | Hardwired | Microprogrammed |
|---|---|---|
| Speed | faster | slower (control store read each step) |
| Flexibility | hard to change | change the microprogram |
| Design for complex ISA | difficult | systematic |
| Used in | RISC (e.g. MIPS) | CISC (classic) |

---

## 7. Integer arithmetic: numbers, adders, CLA

**Representations of −N in n bits**
- Sign‑magnitude: MSB = sign. Two zeros.
- 1's complement: −N = (2ⁿ − 1) − N (flip all bits). Two zeros (0000 0000 and 1111 1111).
- **2's complement**: −N = 2ⁿ − N (flip all bits and add 1, or keep bits up to the first 1 from the right and flip the rest). One zero. Range −2ⁿ⁻¹ … 2ⁿ⁻¹ − 1.

Example, 8 bits, N = 6: +6 = 00000110; 1's: 11111001 (249); 2's: 11111010 (250).

**Add/subtract in 2's complement**: add normally, ignore the carry out. X − Y = X + (Ȳ + 1) (XOR gates invert Y, carry‑in = 1).

**Overflow** only when both operands have the same sign and the result's sign differs. **V = c_n ⊕ c_{n‑1}** (carry out of MSB XOR carry into MSB).
Examples (4‑bit): 0111 + 0011 = 1010 → 7 + 3 = −6? **overflow**. 1100 + 1011 = (1)0111 → −4 + −5 = +7? **overflow**. 0111 + 1101 = (1)0100 = 4 → 7 + (−3) correct, no overflow (carry out ignored).

**Full adder**: s_i = x_i ⊕ y_i ⊕ c_i; c_{i+1} = x_i·y_i + x_i·c_i + y_i·c_i.

**Ripple‑carry delays** (n bits, each FA: carry 2 gate delays, sum after the last carry +1):
- c_n after **2n** gate delays, s_{n‑1} after **2n − 1**, overflow after **2n + 2**.

**Carry lookahead**
- Generate **G_i = x_i·y_i**, propagate **P_i = x_i + y_i** (or x_i ⊕ y_i).
- c_{i+1} = G_i + P_i·c_i → expanded: c_{i+1} = G_i + P_iG_{i‑1} + P_iP_{i‑1}G_{i‑2} + … + P_iP_{i‑1}…P_0·c_0.
- c_1 = G_0 + P_0c_0; c_2 = G_1 + P_1G_0 + P_1P_0c_0; c_3 = G_2 + P_2G_1 + P_2P_1G_0 + P_2P_1P_0c_0; c_4 = G_3 + P_3G_2 + P_3P_2G_1 + P_3P_2P_1G_0 + P_3P_2P_1P_0c_0.
- G, P: 1 gate delay; all carries: **3** gate delays; all sums: **4** gate delays, independent of n (in theory).
- Practical limit: fan‑in of n + 1 → use 4‑bit blocks.
- Block (4‑bit) signals: **P_I = P_3P_2P_1P_0**, **G_I = G_3 + P_3G_2 + P_3P_2G_1 + P_3P_2P_1G_0**, c_4 = G_0^I + P_0^I c_0.
- **Four 4‑bit CLAs in ripple**: c4 at 3, c8 at 5, c12 at 7, **c16 at 9**, **s15 at 10** gate delays.
- **16‑bit with second‑level lookahead (blocked CLA)**: P_I after 2, G_I after 3, **c16 and all block carries after 5**, **s15 after 8** gate delays.

---

## 8. Multiplication and division

**Unsigned**: n‑bit × n‑bit → up to 2n bits. Add shifted multiplicands for each 1 in the multiplier.

**Array multiplier**: combinational grid of full adders, fast but many gates, unsigned only.

**Sequential multiplier** (registers C, A, Q, M; A = 0 at start): repeat n times: if q0 = 1, A ← A + M (carry into C); shift C, A, Q right one bit. Product in A,Q.

**Worked: 13 × 11 (1101 × 1011), 4‑bit**
| Step | C | A | Q | Action |
|---|---|---|---|---|
| start | 0 | 0000 | 1011 | M = 1101 |
| 1 | 0 | 1101 | 1011 | q0 = 1, add |
|   | 0 | 0110 | 1101 | shift |
| 2 | 1 | 0011 | 1101 | q0 = 1, add (0110 + 1101 = 1 0011) |
|   | 0 | 1001 | 1110 | shift |
| 3 | 0 | 1001 | 1110 | q0 = 0, no add |
|   | 0 | 0100 | 1111 | shift |
| 4 | 1 | 0001 | 1111 | q0 = 1, add (0100 + 1101 = 1 0001) |
|   | 0 | 1000 | 1111 | shift |
Product = 1000 1111 = **143** ✓.

**Signed (2's complement)**: negative multiplicand → **sign‑extend** each partial product to 2n bits. Negative multiplier → negate both operands (product unchanged) and use the positive‑multiplier method.

### Booth's algorithm
Scan the multiplier right to left with an implied 0 to the right of the LSB. For each pair (q_i, q_{i‑1}):

| q_i q_{i‑1} | Recoded digit | Action |
|---|---|---|
| 0 0 | 0 | none |
| 0 1 | +1 | + M (end of a run of 1s) |
| 1 0 | −1 | − M (start of a run of 1s) |
| 1 1 | 0 | none |

Advantages: handles positive and negative multipliers the same way; fewer additions for long runs of 1s (e.g. 0011110 → 0 +1 0 0 0 −1 0, 2 operations instead of 4). Worst case: alternating 0101… (every bit non‑zero).

**Worked: +13 × −6, 5‑bit operands, 10‑bit product.**
M = 01101 (+13), −M = 10011, multiplier Q = 11010 (−6).
Pairs (q_i q_{i‑1}) from i = 0: (0,0) → 0; (1,0) → −1; (0,1) → +1; (1,0) → −1; (1,1) → 0. Recoded multiplier: **0 −1 +1 −1 0** (check: −8 + 4 − 2 = −6).
Summands (sign‑extended to 10 bits):
```
 bit1: -M  << 1  = 11111 10011 << 1 = 1111100110   (-26)
 bit2: +M  << 2  = 00000 01101 << 2 = 0000110100   (+52)
 bit3: -M  << 3  =                    1110011000   (-104)
 sum                                = 1110110010   = -78  ✓
```

### Bit‑pair recoding (halves the number of summands)
Take bits in pairs (q_{i+1}, q_i) with q_{i‑1} as the look‑back:

| q_{i+1} q_i q_{i‑1} | Multiple of M |
|---|---|
| 000 | 0 |
| 001 | +1 |
| 010 | +1 |
| 011 | +2 |
| 100 | −2 |
| 101 | −1 |
| 110 | −1 |
| 111 | 0 |

Example: −6 = 11010 → (q1 q0 q‑1) = 100 → −2 at weight 1; (q3 q2 q1) = 101 → −1 at weight 4; (q5 q4 q3) = 111 (sign‑extended) → 0 at weight 16. Value −2 − 4 = −6 ✓. Only 2 non‑zero summands (−2M, −4M).

**Carry‑save addition**: add three summands at a time with rows of full adders, saving carries as a separate vector instead of propagating; repeat until two vectors remain, then one carry‑lookahead add. **Fast multiplication = bit‑pair recoding (½ the summands) + CSA tree + final CLA.**

### Division
**Restoring** (registers A (n+1 bits) = 0, Q = dividend, M = divisor), repeat n times:
1. Shift A and Q left one bit.
2. A ← A − M.
3. If A < 0: q0 = 0 and A ← A + M (restore). Else q0 = 1.
Quotient in Q, remainder in A.

**Worked: 8 ÷ 3** (Q = 1000, M = 00011)
| Cycle | After shift A, Q | A − M | Result | A | Q |
|---|---|---|---|---|---|
| 1 | 00001 000_ | 11110 (neg) | q0 = 0, restore | 00001 | 0000 |
| 2 | 00010 000_ | 11111 (neg) | q0 = 0, restore | 00010 | 0000 |
| 3 | 00100 000_ | 00001 (pos) | q0 = 1 | 00001 | 0001 |
| 4 | 00010 001_ | 11111 (neg) | q0 = 0, restore | 00010 | 0010 |
Quotient **0010 = 2**, remainder **00010 = 2** ✓.

**Non‑restoring** (no restore step):
Step 1, n times: if A ≥ 0: shift A,Q left and **A ← A − M**; else shift left and **A ← A + M**. Then q0 = 1 if A ≥ 0, else 0.
Step 2: if A < 0 at the end, A ← A + M (fix remainder).

**Worked: 8 ÷ 3**
| Cycle | A before | Operation | A after | q0 |
|---|---|---|---|---|
| 1 | 00000 (+) | shift → 00001, − M | 11110 | 0 |
| 2 | 11110 (−) | shift → 11100, + M | 11111 | 0 |
| 3 | 11111 (−) | shift → 11110, + M | 00001 | 1 |
| 4 | 00001 (+) | shift → 00010, − M | 11111 | 0 |
A < 0 → A + M = 00010. Quotient 0010 = 2, remainder 2 ✓.

---

## 9. Floating point, IEEE 754

**Single precision (32 bits)**: S (1) | E′ (8, excess‑127) | M (23). Value = (−1)^S × **1.M** × 2^(E′ − 127). The leading 1 is **hidden** (not stored) because numbers are **normalized**.
**Double (64 bits)**: S (1) | E′ (11, excess‑1023) | M (52).

**Special values**
| E′ | M | Meaning |
|---|---|---|
| 0 | 0 | ±0 |
| 0 | ≠ 0 | denormal (gradual underflow, 0.M × 2^−126) |
| 255 | 0 | ±∞ |
| 255 | ≠ 0 | NaN (0/0, √−1) |
Normal numbers use E′ = 1 … 254 (actual exponent −126 … +127).
**Overflow**: exponent too large; **underflow**: too small.

**Encode −12.375**
12.375 = 1100.011₂ = 1.100011 × 2³ → S = 1, E′ = 3 + 127 = 130 = 10000010, M = 100011000…0
→ 1 10000010 10001100000000000000000 = **0xC1460000**.

**Encode 0.75**: 0.11₂ = 1.1 × 2⁻¹ → S 0, E′ 126 = 01111110, M 1000… → **0x3F400000**.

**Decode 0x41200000**: 0 10000010 01000… → E = 130 − 127 = 3, 1.01₂ × 2³ = 1010₂ = **10.0**.

**FP add/subtract**
1. Shift the mantissa of the number with the **smaller exponent right** by the exponent difference.
2. Result exponent = larger exponent.
3. Add/subtract mantissas, set the sign.
4. **Normalize** (and check overflow/underflow).
Decimal example from the slides: 3.1415×10⁸ + 1.19×10⁶ = 3.1415×10⁸ + 0.0119×10⁸ = 3.1534×10⁸.
Binary example: 5.0 + 0.75 → 1.01×2² + 1.1×2⁻¹ → shift by 3: 0.0011×2² → 1.0111×2² = 101.11₂ = **5.75**.

**FP multiply**: add exponents and **subtract 127**; multiply mantissas; sign = XOR; normalize.
**FP divide**: subtract exponents and **add 127**; divide mantissas; sign = XOR; normalize.
Hardware for add: exponent subtractor → SHIFTER (align) → mantissa adder/subtractor → leading‑zero detector → normalize and adjust exponent.

---

## 10. Memory

**Size and speed**: k address bits → 2ᵏ addressable locations. **Access time**: start to finish of one access. **Cycle time**: minimum time between two successive accesses (≥ access time).

**Organization**: 2‑D array of cells, each row = word, **word line** from the address decoder, **sense/write circuits** on the bit lines. A 1K × 1 chip organized as 32 × 32: 5 bits pick the row, 5 bits pick the column through a 32:1 mux.

**SRAM**: cross‑coupled inverters (latch), 6 transistors, keeps data while powered, fast (ns), costly, low density → caches.
**DRAM**: one transistor + capacitor, charge leaks → **refresh** periodically; dense, cheap, slower → main memory. Address multiplexed (RAS, then CAS) to save pins.
- **Fast page mode**: one row, many column addresses → burst from the same row.
- **SDRAM**: clocked; row loaded into latches; burst using an internal column counter.
- **DDR SDRAM**: transfers on **both** clock edges; two banks.
- **Latency** = time for first word; **bandwidth** = bits or bytes per second.
- Modules: SIMM, DIMM. **Memory controller** multiplexes DRAM addresses and handles refresh (SRAM usually needs none).

**ROM family**: ROM (factory), PROM (programmed once by user), EPROM (erase with UV, removed from circuit), EEPROM (erase/write electrically, byte by byte), Flash (EEPROM‑like, write/erase in blocks, read one cell, high density, low power; flash cards and drives).

**Building memory from chips (very common numerical).**
*Make a 2M × 32 memory from 512K × 8 chips.*
- Chips = (2M / 512K) × (32 / 8) = 4 × 4 = **16 chips** (4 rows of 4).
- Address bits: 2M = 2²¹ → **21 lines**; each chip takes **19** (512K = 2¹⁹).
- Remaining **2** high bits → **2‑to‑4 decoder** → chip‑select of each row.
- Each row of 4 chips supplies 8 bits each of the 32‑bit word.

### Memory hierarchy and cache
Registers → L1 (on chip) → L2 → main memory → disk: faster and costlier per bit upward, larger downward.
**Locality of reference**: **temporal** (recently used again soon) → keep it in cache; **spatial** (neighbours used soon) → bring a whole **block (cache line)**.

**Write policies**
- **Write‑through**: update cache and main memory together. Simple, more memory traffic. On a write miss, just write memory.
- **Write‑back**: update cache only, mark **dirty**; write the block to memory when it is replaced. Less traffic, more complex. On a write miss, bring the block in, then update it.
- **Valid bit**: 0 at start; 1 when the block is loaded; cleared if DMA changes that memory block.
- **Cache coherence**: cache and memory copies differ (e.g. DMA from disk updates memory while the cache holds a dirty block) → force a write‑back first, or invalidate.

### Mapping functions (Hamacher's standard example)
Main memory 64K words (16‑bit address), cache 2K words = **128 blocks of 16 words**, memory = 4096 blocks.

| Mapping | Address fields | Rule |
|---|---|---|
| **Direct** | Tag 5 \| Block 7 \| Word 4 | memory block j → cache block j mod 128 |
| **Associative** | Tag 12 \| Word 4 | any block anywhere; all 128 tags compared in parallel |
| **2‑way set associative** (64 sets) | Tag 6 \| Set 6 \| Word 4 | block j → set j mod 64, either of 2 lines |

Blocks 0, 64, 128, …, 4032 map to set 0 in the 2‑way cache.
**Worked: address 0xABCD = 1010 1011 1100 1101**
- Direct: tag 10101 (**21**), block 0111100 (**60**), word 1101 (**13**).
- Associative: tag 1010 1011 1100 (**0xABC = 2748**), word 13.
- 2‑way: tag 101010 (**42**), set 111100 (**60**), word 13.

**General formulas (byte‑addressed)**: offset bits = log₂(block size in bytes); number of lines = cache size / block size; sets = lines / ways; index bits = log₂(sets); tag = address bits − index − offset.
*Example*: 32‑bit address, 32 KB cache, 64‑byte blocks, 4‑way → 512 lines, 128 sets → offset **6**, index **7**, tag **19**.

**Replacement**: direct mapped needs none. Associative/set‑associative: **LRU** (e.g. 2‑bit counter per block in a 4‑block set: accessed block ← 0, others with lower count +1, replace count 3), **random** (simple, fast), FIFO.

**Direct‑mapped hit/miss trace (practice)**: cache of 4 blocks, block size 1 word, references to blocks 0, 4, 0, 8, 1, 4: block = j mod 4 → 0 miss, 4 miss (replaces 0), 0 miss (replaces 4), 8 miss, 1 miss, 4 miss → **0 hits** (conflict misses). A 2‑way set‑associative LRU cache with 2 sets: 0 miss, 4 miss (set 0 now {0,4}), 0 **hit**, 8 miss (replaces 4, LRU), 1 miss (set 1), 4 miss (replaces 0) → 1 hit.

### Performance
- **Hit rate h**, miss rate 1 − h, **miss penalty M** (extra time to bring the block).
- **t_avg = h·C + (1 − h)·M** (C = cache access time).
- Example: h = 0.95, C = 1 cycle, M = 17 cycles → t_avg = 0.95 + 0.05 × 17 = **1.8 cycles**.
- Two levels: t_avg = h₁C₁ + (1 − h₁)h₂C₂ + (1 − h₁)(1 − h₂)M.
- Improve h with larger blocks (up to a point: too large wastes space and raises miss penalty). Cut miss penalty with **load‑through** (send the requested word to the CPU as soon as it arrives) and **write buffers**.

### Virtual memory
- Programs use **virtual (logical) addresses**; **MMU** translates them to physical addresses. Pages not in memory stay on disk and are brought in by DMA under OS control; the program does not know.
- Cache bridges the **speed** gap (hardware); VM bridges the **size** gap between main memory and disk (hardware + OS software).
- **Page**: fixed block, 2–16 KB (too small → many disk transfers; too large → loads unused data). Page in memory sits in a **page frame**.
- Virtual address = **virtual page number | offset**. **Page table** (in main memory, start address in the **page table base register, PTBR**): PTBR + VPN → page table entry → frame number; physical address = frame | offset.
- **PTE control bits**: valid (page in memory), modified/dirty, read/write permissions.
- **TLB**: small associative/set‑associative cache of recent PTEs inside the MMU. TLB hit → translation without a memory access; miss → read the page table.
- **Page fault**: page not in memory → MMU raises an exception → OS suspends the task, loads the page from disk (maybe replacing one by **LRU**, dirty pages written back; write‑through would be far too slow) → task resumes.
- **Supervisor vs user state**: OS in supervisor state (privileged instructions allowed); user programs in user state; system space vs user space protects programs from each other.

**Worked: translation.** 32‑bit virtual address, 4 KB pages → offset **12 bits**, VPN **20 bits** → 2²⁰ = 1M page table entries; with 4‑byte entries the page table is **4 MB**. VA 0x00403ABC → VPN 0x00403, offset 0xABC. If the PTE for page 0x00403 holds frame 0x01F, physical address = **0x01FABC**.

---

## 11. Pipelining, parallelism, single-cycle MIPS

**Laundry analogy**: wash 30, dry 40, fold 20 min, 4 loads. Sequential: 4 × 90 = **6 h**. Pipelined: 30 + 4 × 40 + 20 = **3.5 h**.
- Pipelining improves **throughput**, not the **latency** of one task.
- Rate limited by the **slowest stage**; unbalanced stages reduce speed‑up.
- Ideal speed‑up = **number of stages**; fill and drain time reduce it.

**Five stages**: IF (fetch), ID (decode + register read), EX (ALU / address), MEM (data memory), WB (write register).

**Pipeline numerical.** k stages, n instructions, stage time t: pipelined time = **(k + n − 1)·t**; non‑pipelined = n × (sum of stage times).
Stages 200, 100, 200, 200, 100 ps → non‑pipelined 800 ps per instruction; pipelined clock = **200 ps** (slowest stage).
- 3 instructions: 2400 ps vs (5 + 2) × 200 = 1400 ps → speed‑up 1.7.
- 1000 instructions: 800 000 vs (5 + 999) × 200 = 200 800 ps → speed‑up ≈ **3.98 ≈ 800/200 = 4**.
(The slides use 8 ns vs 2 ns per instruction: 24/14 = 1.7 for 3 instructions, 8024/2014 ≈ 4 for 1003.)

**Hazards**
- **Structural**: two instructions need the same hardware (one memory for IF and MEM) → separate instruction/data memories (caches).
- **Data**: an instruction needs a result not yet written: `add $s0,$t0,$t1` then `sub $t2,$s0,$t3`. Fixes: stall (bubbles), **forwarding/bypassing**, compiler reordering. A **load‑use** hazard (`lw` then immediate use) still needs **1 stall** with forwarding.
- **Control**: next instruction depends on a branch outcome (`beq`). Fixes: stall, predict not‑taken, branch prediction, delayed branch, compute the branch earlier (ID stage).
Without forwarding (register file written in the first half and read in the second half of a cycle), a dependent instruction right after the producer needs **2 stall cycles**.

**Performance comparisons**: "X is n times faster than Y" ⇔ n = Performance_X / Performance_Y = Time_Y / Time_X.
**MIPS / MFLOPS**: million instructions / floating‑point operations per second; misleading across instruction mixes.

**Amdahl's law**: Speed‑up_overall = **1 / ((1 − F) + F/S)**.
Example (slides): vector part F = 3/4 sped up S = 100 → 1/(0.25 + 0.0075) = 400/103 ≈ **3.88**. Even S = ∞ gives only 4. Lesson: speed up the common case; the part you cannot speed up limits you.
**Vector processors**: vector registers, pipelined vector functional units, vector load/store unit; one instruction does many operations (less instruction bandwidth); long pipelines without branches or hazards inside a vector op; the compiler must know which data are vectors. **Parallel processors**: many CPUs cooperating on one task; multicore, hyper‑threading.

**Single‑cycle MIPS (from the lab, may appear in theory)**
- CPI = 1; clock = slowest instruction. lw: I‑mem 200 + reg 100 + ALU 200 + D‑mem 200 + reg write 100 = **800 ps**.
- Control table, ALU control table, datapath and encodings: see [lab-final-prep.md](lab-final-prep.md) sections 7–10.
- MIPS formats: R (op rs rt rd shamt funct), I (op rs rt imm16), J (op addr26). Branch target = PC + 4 + (imm × 4). Jump target = {PC+4[31:28], addr, 00}.

---

## 12. Practice paper with answers

**Q1.** A program has 200 million instructions executed; 30 % take 5 cycles, 70 % take 2 cycles; clock 1.5 GHz. Find S and T.
S = 0.3 × 5 + 0.7 × 2 = 2.9. T = 200×10⁶ × 2.9 / 1.5×10⁹ = **0.387 s**.

**Q2.** Give the EA and the value loaded for `Move 8(R1), R2` if R1 = 2000 and [2008] = 55. Which mode is it, and where is it used?
Index mode, EA = 2008, R2 = 55. Used for arrays/records (base address in a register, element at a constant offset).

**Q3.** Write push and pop with autodecrement/autoincrement, and how to check for overflow and underflow.
Push `Move NEWITEM, -(SP)`; pop `Move (SP)+, ITEM`. Before push: compare SP with the stack's top limit (if SP ≤ limit → full). Before pop: if SP > bottom → empty.

**Q4.** Convert `(A + B) * (C − D) / E` to RPN and evaluate for A=2, B=4, C=7, D=3, E=6.
`A B + C D − * E /` → 6, 4 → 24 → 24/6 = **4**.

**Q5.** Compare polling, vectored interrupts and daisy chaining.
Polling: ISR checks each device's status bit; simple, slow; priority by order. Vectored: device sends a code that points to its ISR; fast. Daisy chain: INTA passes through devices; first requester in the chain wins; few wires, fixed priority by position.

**Q6.** Why must interrupts be disabled at the start of an ISR, and how can it be done?
Otherwise the still‑active request interrupts the ISR again forever. Ways: first ISR instruction disables interrupts; CPU clears IE automatically when it accepts the interrupt; edge‑triggered request line.

**Q7.** Explain cycle stealing and burst mode in DMA. Why do DMA devices get higher priority than the CPU?
Cycle stealing: DMA takes single bus cycles between CPU accesses. Burst: DMA keeps the bus for a whole block. DMA devices are high‑speed and lose data if not served in time; the CPU can wait.

**Q8.** Devices with IDs 9 (1001) and 12 (1100) request the bus with distributed arbitration. Who wins? Show the lines.
Lines = 1101. Device 9 sees bit 2 = 1 while its bit 2 = 0 → drops bits 2…0 → lines 1100 → **device 12 wins**.

**Q9.** Draw the timing of an asynchronous input transfer and list its advantage and disadvantage.
t0 address/command; t1 Master‑ready; t2 Slave‑ready + data; t3 master strobes data, drops Master‑ready; t4 address removed; t5 Slave‑ready dropped. Adapts to any device speed; needs two round trips (slower than synchronous).

**Q10.** Write the control sequence for `Sub (R2), R5` (R5 ← R5 − [R2]) on the single‑bus datapath.
1 PCout, MARin, Read, Select4, Add, Zin; 2 Zout, PCin, Yin, WMFC; 3 MDRout, IRin; 4 R2out, MARin, Read; 5 R5out, Yin, WMFC; 6 MDRout, SelectY, Sub, Zin; 7 Zout, R5in, End.

**Q11.** From your answer to Q10 and the Add and Branch sequences, write the logic for Zin and End.
Zin = T1 + T6·ADD + T6·SUB + T4·BR. End = T7·ADD + T7·SUB + T5·BR + (T5·N + T4·N̄)·BRN.

**Q12.** Compare hardwired and microprogrammed control (4 points). What is a control word?
See table in section 6. Control word = microinstruction in which each bit (or field) drives control signals for one step.

**Q13.** Represent −45 in 8‑bit sign‑magnitude, 1's and 2's complement.
45 = 00101101 → SM 10101101; 1's 11010010; 2's **11010011**.

**Q14.** Add 01101001 (105) and 01010100 (84) in 8‑bit 2's complement. Is there overflow?
Sum 10111101 → as signed = −67; both positive, result negative → **overflow** (189 > 127). c₈ = 0, c₇ = 1 → V = 1.

**Q15.** How many gate delays for a 16‑bit adder: (a) ripple, (b) four 4‑bit CLA blocks rippling, (c) 2‑level CLA?
(a) c16 at 32, s15 at 31. (b) c16 at 9, s15 at 10. (c) c16 at 5, s15 at 8.

**Q16.** Multiply −13 × +11 using Booth's algorithm (5‑bit operands).
M = −13 = 10011, −M = 01101; Q = 01011 → pairs: (1,0) −1; (1,1) 0; (0,1) +1; (1,0) −1; (0,1) +1 → **+1 −1 +1 0 −1** (16 − 8 + 4 − 1 = 11 ✓).
Summands (each shifted to its bit position): bit 0: −M×1 = +13; bit 2: +M×4 = −52; bit 3: −M×8 = +104; bit 4: +M×16 = −208 → 13 − 52 + 104 − 208 = **−143** = 1101110001 (10 bits).

**Q17.** Recode the multiplier 0110110 (+54) with Booth and with bit‑pair recoding; how many summands each?
Booth (look‑back 0): pairs from bit 0: (0,0)0, (1,0)−1, (1,1)0, (0,1)+1, (1,0)−1, (1,1)0, (0,1)+1 → **+1 0 −1 +1 0 −1 0** = 64 − 16 + 8 − 2 = 54 ✓, 4 summands.
Bit‑pair (sign‑extend to 8 bits 00110110): (q1 q0 q‑1) = 100 → −2; (q3 q2 q1) = 011 → +2; (q5 q4 q3) = 110 → −1; (q7 q6 q5) = 001 → +1 → −2·1 + 2·4 − 1·16 + 1·64 = 54 ✓, 4 summands at most n/2.

**Q18.** Divide 13 by 4 with restoring division (4‑bit).
Q = 1101, M = 00100. Cycle 1: A=00001 → −M neg → q0 0, restore. Cycle 2: A=00011 → neg → 0, restore. Cycle 3: A=00110 → 00010 pos → 1. Cycle 4: A=00101 → 00001 pos → 1. Quotient **0011 = 3**, remainder **00001 = 1** ✓.

**Q19.** Encode −0.15625 and 37.5 in IEEE single precision.
−0.15625 = −0.00101₂ = −1.01 × 2⁻³ → 1 01111100 0100…0 = **0xBE200000**.
37.5 = 100101.1₂ = 1.001011 × 2⁵ → 0 10000100 00101100…0 = **0x42160000**.

**Q20.** What do E′ = 255, M ≠ 0 and E′ = 0, M ≠ 0 represent? Why are denormals useful?
NaN; denormal (0.M × 2⁻¹²⁶). Denormals allow gradual underflow (numbers smaller than the smallest normal instead of jumping to 0).

**Q21.** Design a 1M × 16 memory using 256K × 4 chips.
(1M/256K) × (16/4) = 4 × 4 = **16 chips**; 20 address lines, 18 to each chip, 2 to a 2:4 decoder for row select.

**Q22.** A direct‑mapped cache has 256 blocks of 8 words; main memory is 1M words (word addressed). Give the address fields. Where does address 0x3A5C7 go?
20‑bit address: word 3, block 8, tag 9. 0x3A5C7 = 0011 1010 0101 1100 0111 → word = 111 (7), block = 10111000 (0xB8 = 184), tag = 001110100 (0x074 = 116).

**Q23.** Same cache organized 4‑way set associative: fields?
256 / 4 = 64 sets → word 3, set 6, tag 11.

**Q24.** h = 0.9, C = 2 ns, M = 40 ns: t_avg? What hit rate gives 4 ns?
t_avg = 0.9 × 2 + 0.1 × 40 = **5.8 ns**. 4 = 2h + 40(1 − h) → 38h = 36 → h = **0.947**.

**Q25.** 32‑bit virtual address, 8 KB pages, 4‑byte PTEs. Offset bits, number of pages, page table size? Translate VA 0x0000A1F0 if VPN 5 → frame 0x2A.
Offset 13 bits; VPN 19 bits → 512K pages; table 2 MB. VA 0x0000A1F0: VPN = 0xA1F0 >> 13 = **5**, offset = 0x01F0. PA = 0x2A × 8192 + 0x1F0 = 0x54000 + 0x1F0 = **0x541F0**.

**Q26.** What is a TLB and why is it needed? What happens on a page fault?
A small cache of page table entries inside the MMU, so most translations need no extra memory access. Page fault: MMU raises an exception, OS suspends the program, loads the page from disk (replacing an LRU page, writing it back if dirty), updates the page table, resumes the program.

**Q27.** A 4‑stage pipeline has stage delays 60, 50, 90, 80 ns and a 10 ns latch delay. Find the clock, the time for 100 instructions, and the speed‑up over a non‑pipelined unit.
Clock = 90 + 10 = **100 ns**. Pipelined: (4 + 99) × 100 = **10 300 ns**. Non‑pipelined: 100 × 280 = 28 000 ns. Speed‑up = **2.72**.

**Q28.** Identify the hazards: `lw $t0,0($s1)` / `add $t2,$t0,$t1` / `beq $t2,$zero,L`.
lw → add: load‑use data hazard on $t0 (1 stall even with forwarding). add → beq: data hazard on $t2 (forwarding). beq: control hazard (next instruction unknown until the branch resolves).

**Q29.** 40 % of a program can be sped up 8 times. Overall speed‑up?
1 / (0.6 + 0.4/8) = 1 / 0.65 = **1.54**.

**Q30.** For the single‑cycle MIPS, give the control signals for `sw` and explain why MemtoReg and RegDst are X.
ALUSrc 1, ALUOp 00, MemWrite 1, RegWrite 0, MemRead 0, Branch 0. Nothing is written to a register, so the write‑back mux (MemtoReg) and destination mux (RegDst) do not matter.

---

## 13. Formula sheet

```
T = N·S / R                     CPU time = IC × CPI / f        MIPS = f / (CPI·10^6)
2^k locations for k address bits;  1K=2^10, 1M=2^20, 1G=2^30
EA: index X+[Ri]; base+index [Ri]+[Rj]; relative X+[PC]
1's: -N = (2^n - 1) - N            2's: -N = 2^n - N
V = c_n XOR c_(n-1)                ripple: c_n 2n, s_(n-1) 2n-1, V 2n+2 gate delays
G = xy, P = x+y, c_(i+1) = G_i + P_i c_i     CLA 4-bit: carries 3, sums 4 delays
16-bit: 4 CLA rippled c16 9 / s15 10; 2-level c16 5 / s15 8
Booth: 00 0, 01 +1, 10 -1, 11 0 (q_i q_(i-1))
Bit-pair: 000 0, 001 +1, 010 +1, 011 +2, 100 -2, 101 -1, 110 -1, 111 0
Restoring: shift AQ, A-M, if A<0 {q0=0; A+=M} else q0=1
Non-restoring: if A>=0 shift, A-=M else shift, A+=M; q0 = (A>=0); end: if A<0 A+=M
IEEE single: (-1)^S × 1.M × 2^(E'-127), E' 8 bits, M 23 bits; double bias 1023
FP mul: E = E1 + E2 - 127; FP div: E = E1 - E2 + 127
chips = (words needed / words per chip) × (bits needed / bits per chip)
cache: offset = log2(block), index = log2(lines / ways), tag = rest
t_avg = hC + (1-h)M ;  two-level: h1C1 + (1-h1)h2C2 + (1-h1)(1-h2)M
VM: offset = log2(page size), PT entries = 2^(VA bits - offset)
Pipeline: time = (k + n - 1)·t_stage, t_stage = slowest stage (+ latch)
Amdahl: 1 / ((1-F) + F/S)
Single-cycle MIPS clock = lw path = Imem + Reg + ALU + Dmem + RegWrite
```
