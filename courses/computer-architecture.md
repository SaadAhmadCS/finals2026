# Introduction to Computer Architecture (EEE341)

- **Teacher:** Fasih-ur-Rehman (theory). Lab instructor: Kamran Hashmi.
- **Scheme:** theory + lab, 3 credits. Attendance 92%.
- **Lab final evaluation:** set for Tuesday 22 Dec 2026 (lab instructor, CA (Lab) BCS 6A, 11 Dec); it did not happen that day and is probably on Monday 28 Dec (not yet confirmed).
- **Exam guide (start here):** [computer-architecture/EXAM-GUIDE.md](../computer-architecture/EXAM-GUIDE.md): theory, lab and project viva, with Easy/Medium/Hard practice.
- **CA project:** a single-cycle MIPS datapath written in Verilog (the diagram is in the Lab 13 manual). Classmates shared an EDA Playground version with design.sv, testbench.sv and program.mem. Complete project (20 instructions, tests, EDA Playground files, report): [computer-architecture/project](../computer-architecture/project/README.md).
- **Theory final:** not announced yet. Only past paper found: Spring 2026 midterm by the same teacher (50 marks, 90 min; page 1 solved in the exam guide).

## Topics taught

Lab sequence (Verilog on EDA Playground): Lab 9 Memory Systems (RAM/ROM, write enable, posedge), Lab 10 More about Memory, Lab 11 ALU and Execution Unit, Lab 12 Single-Cycle Datapath, Lab 13 Control Unit and Processor, plus the MIPS instruction sheet (mipinst.pdf).

Theory (from the course slides and the textbook chapters in the Drive): computer abstractions and performance, MIPS instruction set, computer arithmetic, the processor (single-cycle datapath and control, pipelining), memory hierarchy (caches), storage and I/O, parallel processing and multicores.

Useful lab answers from the lab instructor (20 Dec): a decoder generates all minterms for its inputs; a multiplexer picks the ALU's second input (Rt for `add`, the sign-extended Instr[15:0] constant for `addi`); memories need `reg` because they store values; writing needs write-enable (WE) and the clock, reading needs neither; an 8-bit unsigned cell holds 0–255.

## Materials

| Material | Where |
|---|---|
| Lecture slides (10 files, 2 Oct and 29 Oct) | Portal → Learning Resources |
| Lab09 - Memory Systems, Lab10 - More about Memory, Lab11 ALU and Execution Unit, Lab12 Single Cycle Datapath, Lab13 Control Unit and Processor, mipinst.pdf | WhatsApp → CA (Lab) BCS 6A |
| Computer Architecture01–28.pptx, pipelining.pdf, parallel1.pdf | Classmate Drive → Introduction to Computer Architect → Lectures |
| Patterson & Hennessy chapters 1–7 (.ppt) | Classmate Drive → Lectures by Senior (copies also sit in the Theory of Automata folder) |
| Computer Architecture - Raw Lecture/Class Notes (Week 1 to 8).pdf (38 MB) | Classmate Drive → Introduction to Computer Architect |
| Hamacher et al., Computer Organization and Embedded Systems 6e (PDF) | Classmate Drive → Introduction to Computer Architect |
| Lab folders lab-1…Lab-17, Lab Assignments 1–4 and 6, Project | Classmate Drive → Introduction to Computer Architect → Lab |

## Class WhatsApp log (CA (Lab) BCS 6A and CA ( THEORY), 4–21 Dec 2026)

- 11 Dec (lab instructor): "We will have Final Lab evaluation on 22 Dec."
- 11 Dec: Lab11 ALU and Execution Unit, Lab12 Single Cycle Datapath, Lab13 Control Unit and Processor, mipinst.pdf shared. 4 Dec: Lab09 Memory Systems, Lab10 More about Memory ("You need to come to lab and do this").
- 19–20 Dec: Q&A with the lab instructor on WE, posedge, `reg` in ROM, the 8-bit range, decoders and the ALU-input multiplexer (summarized above).
- 20 Dec: classmates confirmed the CA project is the single-cycle processor from the Lab 13 manual, written in Verilog (no hardware).
- CA theory group: only a 16 Dec note about seminar attendance synced.
