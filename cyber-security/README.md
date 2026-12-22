# Introduction to Cyber Security (CYC205): final and lab prep

> **Start here: [EXAM-GUIDE.md](EXAM-GUIDE.md)**, a from-zero guide built around the final: topics ranked by past marks, how each is asked, worked answers, a study plan, a last-night page, and a lab final section (worked lab answers and viva questions).

Teacher: Dr. Sulma Rashid. Theory + lab. Final = **50% of the theory grade, no makeup**. Attendance: theory and lab averaged against 80% (see `../courses/cyber-security.md`).

## Study order (about 2 days)
1. **`01-past-final-solved.md`**: the Spring 2026 final of this course, every question answered. Learn the paper pattern first.
2. **Notes** (read once, carefully):
   - `notes/lectures-01-06.md`: intro, data security, history, CIA + authenticity/accountability, motives, evolution and classification of cyber crime, plus the syllabus and CDF.
   - `notes/lectures-07-15.md`: 11 types of cyber crime, malware history and types, OSI/zero-days/network basics, network attacks, port scanning, TCP vs UDP, MitM and SQL injection, privilege escalation and insider threats.
   - `notes/lectures-16-22.md`: application/endpoint security and IAM, mobile and data security, infrastructure layers 1 to 4, cloud, defense in depth, authentication and biometrics, passwords and password managers, plus older slides on firewalls/IDS/honeypots and web security.
   - `notes/lectures-23-26-law-standards.md`: **the teacher's own slides** for lectures 23 to 26, Cyber Law & Ethics in Pakistan (PECA penalties table) and Standards, Certifications & Laws (CC/EAL, FISMA/RMF, COBIT, ISO 27001, HIPAA). Use this first for those topics.
   - `notes/post-mid-topics.md`: cryptography, management model, risk management, cyber investigators, ICS, cyber law (UN Charter, Budapest Convention, PECA 2016), automation (SNMP, SCAP, IDMEF).
3. **`03-numericals.md`**: quantitative risk, RSA, Diffie–Hellman, Caesar/transposition, hashing, keyspace, FAR/FRR/CER. All answers checked by running them.
4. **`02-practice-papers.md`**: two mock finals in the same pattern with answers, plus a 50-question topic bank.
5. **`04-viva-mcqs.md`**: the teacher's NSCT 100-MCQ bank (project viva: 10 MCQs, 10 marks) with answers, 30 extra MCQs, fast facts.
6. **`05-lab-final-prep.md`**: labs 1 to 13 with tools and exact commands, the lab mid fully solved, 14 practice lab tasks with solutions. Scripts in `lab/`.
7. **`quizzes-solved.md`**: Quiz 1 and Quiz 2 (both groups) with answers.
   **`07-theory-assignments-solved.md`**: theory assignments 1 to 3 (scenario questions in the final's style) with model answers.
8. **`06-summary-sheet.md`**: one page for the night before.

## What the final focuses on (from the past paper and CLOs)
- Scenario questions: "give one vulnerability, one threat and one control".
- Authentication factors, 2FA vs MFA, biometrics (physiological vs behavioural, privacy risk).
- Firewalls (packet filter, stateful, proxy, NGFW, WAF), DMZ, IDS/IPS, antivirus types.
- Cryptography goals (confidentiality, integrity, non-repudiation).
- Risk numerical (risk = probability × value; avoid / limit / transfer / accept).
- Management model, cyber investigators (volatile evidence, chain of custody), ICS/SCADA, cyber law (Art 51, Budapest Convention, PECA), SCAP, IDMEF.

## Sources and gaps
- Read: classmate Drive course folder (lectures up to Lecture 22, syllabus V3.1, CDF V4.0, Quiz 1 and 2, NSCT MCQ bank, the Spring 2026 final paper, lab manuals 1 to 13, lab assignments 1 to 3, lab mid), plus the course index's WhatsApp notes.
- **Added 22 Dec from the class WhatsApp group:** lectures 23 to 26, "Cyber Law & Ethics Pakistan" and "Standards, Certifications & Laws" (read in full, in `notes/lectures-23-26-law-standards.md`), Lab Assignment 4 (solved in `05-lab-final-prep.md`). The group also has the teacher's research paper (a 15-page journal article, not a lecture) and the Lab Assignment 4 starter ZIP, which could not be opened here.
- Theory assignments 1 to 3 (Drive) are solved in `07-theory-assignments-solved.md`. The semester project brief was not extracted.
- Lab 4's printed RSA example (d = 29, c = 82) is wrong; the correct values are d = 77, c = 108.
