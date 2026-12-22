# Theory of Automata (CSC312) — final exam prep

> **New here or short on time? Start with [EXAM-GUIDE.md](EXAM-GUIDE.md):** topics ranked by marks in past papers, a fixed method and a full answer-sheet answer for each, definitions, a study plan, a last-night list and checked practice questions.

Teacher: Waheed Ahmad Khan · Book: Cohen, *Introduction to Computer Theory* (2nd ed.) · Final date: not announced yet (21 Dec 2026).

## What the final looks like (from the Spring 2026 terminal by the same teacher)
3 hours, 50 marks, three questions:
1. **Q1 (≈45%) FAs and REs:** star (or union/concatenation) of a given FA and its language · TG → RE · two DFAs from descriptions/REs · Mealy machine from a circuit.
2. **Q2 (≈27%) CFGs:** convert a grammar to CNF · write CFGs and combine them with union and star.
3. **Q3 (≈28%) Theory + PDA:** define PDA, CNF, Turing machine, pumping lemma, Mealy machine with examples · build a PDA for a counting language (aⁱbʲcᵏdˡ with i = j or j = k or i = l).

The midterm (Q1 S\* + recursive definition, Q2 REs, NFA → DFA, TG → RE, DFAs) material comes back inside Q1.

## Files (read in this order)
| File | What's in it |
|---|---|
| [method-sheet.md](method-sheet.md) | One-page summary of every method. Read it last thing before the exam. |
| [01-languages-recursive-defs-regex.md](01-languages-recursive-defs-regex.md) | Λ, S\*, recursive definitions, writing REs, RE identities |
| [02-finite-automata.md](02-finite-automata.md) | DFA definition, design method, 10+ worked DFAs, complement, product, minimizing |
| [03-tg-gtg-kleene.md](03-tg-gtg-kleene.md) | TG, GTG, Kleene's theorem, TG → RE, union/concatenation/star of FAs |
| [04-nfa-to-dfa.md](04-nfa-to-dfa.md) | NFA, Λ-closure, subset construction with worked tables |
| [05-moore-mealy.md](05-moore-mealy.md) | Moore/Mealy, conversions both ways, circuit → Mealy |
| [06-cfg-trees-ambiguity-cnf.md](06-cfg-trees-ambiguity-cnf.md) | CFGs, DFA → CFG, closure, trees, ambiguity, CNF step by step |
| [07-pda-tm-pumping-lemma.md](07-pda-tm-pumping-lemma.md) | PDAs (incl. the final's 3-branch PDA), Turing machines, pumping lemma |
| [08-past-papers-solved.md](08-past-papers-solved.md) | Spring 2026 terminal and midterm, every question solved |
| [09-practice-problems.md](09-practice-problems.md) | 25+ practice problems of every type with full solutions |
| [10-teacher-slides-lectures-1-17.md](10-teacher-slides-lectures-1-17.md) | the teacher's own slides for lectures 1–17 (read 22 Dec): her examples, Lecture 8 RE list and Assignment 4 NFA/DFA solved, two slide slips corrected |
| [verify/](verify/) | Python checkers: `cd verify && python3 checks.py` (these notes) and `python3 exam_guide_checks.py` (the exam guide) |

## Study plan (about 2 days of work; spread it out until the date sheet comes)
1. **Day 1 morning:** files 01–02. Redo every DFA in 02 §2.3 on paper without looking.
2. **Day 1 afternoon:** files 03–04. Do the two TG → RE and the NFA table from memory.
3. **Day 1 evening:** file 05. Do both circuit questions (Final Q1 iv and Lecture 24) from the equations.
4. **Day 2 morning:** file 06. Do the CNF conversion twice (Final Q2 i and P13).
5. **Day 2 afternoon:** file 07. Draw the final's PDA, learn the 5 definitions.
6. **Day 2 evening:** sit file 08 as a timed paper (3 hours), then mark yourself. Finish with 09 and the method sheet.

Spend extra time on the topics that are worth the most and repeat: DFAs (every paper), TG → RE (every paper), CNF and the PDA question.

## How the answers were checked
Every RE, DFA, NFA table, Kleene construction, Moore/Mealy table, CFG, CNF conversion, PDA and Turing machine in these notes is tested in `verify/checks.py` against a plain definition of the language on **all** strings up to length 7–13 (98 checks, all pass). You can add your own: write the machine in the same style and call `check(...)`.

## Sources used
The course's lecture slides (lectures 1–32), the three assignment sheets (Cohen ch. 2, 4 and 5 problem sets, plus ch. 8 Assignment #5), the class lecture notes, and the Spring 2026 midterm and terminal papers from the shared class folder. The older .ppt slide files (lectures 1–17) were converted and read in full on 22 Dec; what they add, her exercise lists solved (Lecture 8 REs, Lecture 12 Assignment 4) and two slips on her slides are in [10-teacher-slides-lectures-1-17.md](10-teacher-slides-lectures-1-17.md). Lectures 6, 7, 9 and 11 were not in the shared folder.
