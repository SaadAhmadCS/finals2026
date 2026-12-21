# CYC-205 Introduction to Cyber Security — Quizzes, NSCT MCQ Bank, Assignments, Project

Course: CYC-205 Introduction to Cybersecurity, BCS-6A, Fall 2026, COMSATS University Islamabad (Wah Campus). Instructor: Dr. Sulma Rashid.

Contents:
1. Quiz 1 (20 Sep 2026, CLO-1) — Groups A and B
2. Quiz 2 (12 Oct 2026, CLO-2) — Group A and Group B papers
3. NSCT Cybersecurity 100-MCQ bank (project-viva MCQs come from here) — all 100 with answer key
4. Assignment 1, 2, 3 — every question with marks
5. Semester project — requirements and format

Answer labelling: the quiz papers carry no answer key (only "Expected Concepts" lines on the final scenarios, which are quoted). Every quiz answer below is therefore labelled **(my answer)**. The NSCT answers come from the PDF's own answer key unless marked otherwise.

---

## 1. Quiz No-1 (Fall 2026)

Header: Date 20th SEP 2026 · Time 30 min · Marks: 18+15 · All parts CLO-1. The paper has two groups (A and B); each group gets 6 short questions, 3 analytical questions, and 1 scenario (3 sub-questions).

### 1.1 Group A — Short Questions

1. **Define Cyber Security.**
   (my answer) Cyber security is the practice of protecting computer systems, networks, programs and data from unauthorized access, attack, damage or disruption, so that their confidentiality, integrity and availability are kept.
2. **Explain Confidentiality with one example.**
   (my answer) Confidentiality means only authorized people can read or see the information. Example: only the account holder (after login with password/OTP) can see their bank balance; encryption of exam results database so outsiders cannot read it.
3. **What is Phishing?**
   (my answer) A social-engineering attack where the attacker sends a fake message (email/SMS/website) that looks like it came from a trusted source, to trick the victim into giving credentials, card numbers or clicking a malicious link/attachment.
4. **List two examples of organizational data.**
   (my answer) Employee records/payroll; customer databases; financial statements; trade secrets/source code; business plans.
5. **What is a security breach?**
   (my answer) An incident where someone gains unauthorized access to systems or data, so data is stolen, leaked or altered, or confidentiality/integrity/availability is compromised.
6. **State one difference between Hacktivism and Espionage.**
   (my answer) Hacktivism is attacking to promote a political/social cause, usually publicly (defacement, DDoS, leaks for publicity); cyber espionage is covert spying to steal secret political, military or commercial information, usually by states or competitors, and tries to stay hidden.

### 1.2 Group B — Short Questions

1. **Define Integrity.**
   (my answer) Integrity means data stays accurate, complete and unaltered except by authorized parties in authorized ways (protected by hashes, checksums, digital signatures, access control, version control).
2. **Give one example of Sensitive Personal Data.**
   (my answer) Health/medical records; biometric data (fingerprints, face); financial data; religious beliefs; sexual orientation.
3. **What is Ransomware?**
   (my answer) Malware that encrypts the victim's files or locks the system and demands a ransom (usually cryptocurrency) for the decryption key; modern variants also steal data and threaten to leak it (double extortion).
4. **List two safe computing practices.**
   (my answer) Use strong unique passwords + MFA; keep OS/software updated; don't click unknown links/attachments; install antivirus; take regular backups; use only official app stores.
5. **What is Authenticity?**
   (my answer) Authenticity is the property that a user, message or data is genuine — it really comes from who it claims to come from (verified by passwords, biometrics, digital certificates, digital signatures).
6. **Why do attackers prefer anonymity?**
   (my answer) To avoid detection, attribution, arrest and legal punishment; anonymity (VPNs, Tor, proxies, fake identities, crypto payments) lowers the risk and raises the reward-to-risk ratio of the crime.

### 1.3 Group A — Analytical / Scenario Questions (CLO-1)

1. **A student receives an urgent email asking to "verify account details."**
   - **Identify the attack type** — (my answer) Phishing (social engineering).
   - **Explain two warning signs** — (my answer) Urgency/threat ("verify now or account blocked"); request for credentials/personal details by email; sender address or link URL that doesn't match the real domain; generic greeting; spelling/grammar mistakes; unexpected attachment.
2. **A company website becomes unavailable due to excessive traffic.**
   - **Which CIA principle is affected?** — (my answer) Availability.
   - **Explain why** — (my answer) A DoS/DDoS flood uses up bandwidth/server resources, so legitimate users can't reach the service when they need it; data isn't read or changed, it's just not reachable.
3. **Compare Personal Data vs Organizational Data (any two differences).**
   (my answer) (i) Owner/subject: personal data identifies an individual (name, CNIC, phone); organizational data is owned/created by an organization (employee records, customer DB, financial statements). (ii) Impact of leak: personal data leak harms the individual (identity theft, privacy); organizational data leak harms the business (financial loss, legal fines, reputation, competitive loss). (iii) Protection: personal data is governed by privacy/data-protection law; organizational data by company policy, contracts, trade-secret law.

### 1.4 Group B — Analytical / Scenario Questions (CLO-1)

1. **University records are modified by an unauthorized user.**
   - **Which security principle is violated?** — (my answer) Integrity (and also accountability/authorization).
   - **Explain impact** — (my answer) Grades/attendance/fee records become wrong and untrustworthy; students may get wrong results/degrees; university loses credibility and may face legal action; all records must be audited and restored from backups.
2. **Explain why "Pakistan123" is a weak password.**
   (my answer) It is a common dictionary word + a simple sequential number pattern; it's short, has no special characters, is easy to guess from context (country name), and appears in password lists — so it falls quickly to dictionary/brute-force attacks.
3. **Describe two consequences of a data breach for organizations.**
   (my answer) Financial loss (fines, lawsuits, incident-response costs, lost revenue); reputational damage/loss of customer trust; legal/regulatory penalties; operational downtime.

### 1.5 Scenario Questions (each group)

**Group A — Scenario 1 – Financial Motivation.** A user receives an email appearing to be from a bank requesting urgent login verification. After entering credentials, money is withdrawn from their account.
1. Identify the type of cyber attack. 2. What is the most likely attacker motivation? 3. Which security principle is primarily compromised?

> Expected Concepts (printed on the paper): **Phishing, Financial Gain, Confidentiality**

**Group B — Scenario 2 – Ransomware Incident.** A company's files become inaccessible, and attackers demand payment to restore access.
1. Name the attack type. 2. What is the primary motivation behind this attack? 3. Which CIA Triad component is affected first?

> Expected Concepts (printed on the paper): **Ransomware, Financial Gain, Availability**

---

## 2. Quiz No-2 (Fall 2026)

Header: Date 12th Oct 2026 · Time 30 min · Marks 20 · CLO-2. Section A: 5 short questions x 2 marks = 10. Section B: 2 long/scenario questions x 5 marks = 10 (the paper numbers the instruction line as "1." so the questions appear as 2 and 3).

### 2.1 Quiz 2 — Group A paper

**Section A: Short Answer Questions (10 Marks) — each 2 marks**

1. **Explain the distinction between a computer virus and a Trojan Horse regarding their replication behavior.**
   (my answer) A virus self-replicates: it attaches itself to host files/programs and copies itself to other files when the infected program is run. A Trojan does **not** replicate; it disguises itself as useful/legitimate software and relies on the user to install it, then performs hidden malicious actions (backdoor, data theft).
2. **Define the concept of the Reward-to-Risk ratio and explain why cyber fraud is highly attractive to criminals under this model.**
   (my answer) Reward-to-risk ratio = expected gain of a crime compared with the chance and cost of being caught/punished. Cyber fraud has very high reward (can hit thousands of victims, large money, low cost tools) and very low risk (anonymity, remote operation across borders, weak attribution, jurisdiction problems, low prosecution rates), so the ratio is very attractive.
3. **What is a logic bomb? Give one example of an event or condition that can trigger its payload.**
   (my answer) Malicious code hidden inside a legitimate program that stays dormant until a specific condition is met, then executes its payload (delete files, corrupt data). Triggers: a specific date/time (e.g. a date like Friday 13th or an anniversary date), an employee's name being removed from payroll, a file being deleted, a count of program runs.
4. **Briefly contrast Hacktivism and Cyber Espionage in terms of their primary motivations and typical targets.**
   (my answer) Hacktivism: motivation = political/social/ideological protest and publicity; targets = government sites, corporations, organizations they oppose (defacement, DDoS, doxxing/leaks; e.g. Anonymous). Espionage: motivation = stealing secret information for national/strategic/economic advantage; targets = governments, military, defense contractors, research & tech companies; covert and long-term (APTs).
5. **Identify two specific tactics used in Cyber Stalking that differentiate it from general online bullying.**
   (my answer) Cyber stalking is persistent, targeted surveillance and pursuit of one person that causes fear for safety, e.g.: tracking the victim's location (GPS/spyware/stalkerware, check-ins); monitoring their accounts/communications; repeated unwanted contact through many channels and fake accounts; threats of physical harm; showing up / collecting personal info (address, routine). Bullying is mainly humiliation/insults, often among peers, without the surveillance/threat-to-safety element.

**Section B: Long Answer / Scenario Questions (10 Marks) — each 5 marks**

2. **Scenario Application:** A commercial bank provides online banking services to millions of clients. Analyze how all five core principles of cybersecurity—Confidentiality, Integrity, Availability, Authenticity, and Accountability—apply specifically to securing this online banking ecosystem.
   (my answer)
   - Confidentiality: account balances, transactions, card numbers visible only to the customer/authorized staff — TLS/HTTPS, encryption at rest, access control, data masking.
   - Integrity: a transfer must move exactly the authorized amount to the authorized account; prevent MITM modification — hashing/MACs, digital signatures, database constraints, transaction logs.
   - Availability: 24/7 online banking/ATMs — redundant servers, load balancing, DDoS protection, backups, disaster recovery.
   - Authenticity: verify both customer and bank are genuine — MFA (password + OTP/biometric), digital certificates for the bank's website, anti-phishing.
   - Accountability: every login/transaction traceable to a user — audit logs, transaction IDs, non-repudiation, monitoring (SIEM), supports dispute resolution and legal compliance.
3. **Malware Evolution:** Trace the historical development of malware from its initial non-malicious roots in the 1970s up to the highly sophisticated state-sponsored geopolitical weapons of the modern era. Incorporate at least three specific historical malware strains mentioned in your course materials to support your explanation.
   (my answer — the course slides were not part of this extraction; standard timeline) 1971 **Creeper** (experimental self-moving program on ARPANET: "I'm the creeper, catch me if you can") and **Reaper** (first "antivirus" to delete it) → 1982 **Elk Cloner** (Apple II boot-sector virus) → 1986 **Brain** (first PC virus, Pakistan, boot sector) → 1988 **Morris Worm** (first major internet worm; ~6,000 machines; first CFAA conviction) → 1990s macro viruses: 1999 **Melissa** → 2000 **ILOVEYOU** (email worm, billions in damage) → 2001 **Code Red**, 2003 **SQL Slammer**, 2004 **Mydoom** (fast-spreading worms) → 2000s financially motivated malware: **Zeus** banking Trojan, botnets → 2010 **Stuxnet** (state-sponsored cyber-weapon that physically damaged Iranian nuclear centrifuges via PLCs) → 2013 **CryptoLocker** → 2017 **WannaCry** (ransomware worm using EternalBlue) and **NotPetya** (destructive wiper disguised as ransomware, geopolitical) → today APTs, ransomware-as-a-service, AI-assisted attacks. Trend: curiosity/experiment → vandalism/fame → financial crime → state-sponsored geopolitical weapons.

### 2.2 Quiz 2 — Group B paper

**Section A: Short Answer Questions (10 Marks) — each 2 marks**

1. **Define Confidentiality and name two common controls used to enforce it in a system network.**
   (my answer) Confidentiality = preventing unauthorized disclosure of information. Controls: encryption (TLS/VPN in transit, AES at rest); access control (authentication + authorization, ACLs, RBAC); MFA; data classification/masking.
2. **Explain the difference between Mass Mailing and List Linking as electronic email bombing tactics.**
   (my answer) Mass mailing: the attacker sends a huge number of (often duplicate) emails directly to the victim's address to flood the inbox/server. List linking: the attacker subscribes the victim's email address to many mailing lists/newsletters, so the victim gets flooded by legitimate list mail — harder to trace and stop because the mail comes from many real sources.
3. **What is a Rootkit, and why does it present a severe challenge to traditional security software?**
   (my answer) A rootkit is malware that gives the attacker privileged (root/admin) access and hides its own presence (and other malware) by modifying the OS/kernel/boot process. It is hard for antivirus because it intercepts system calls and lies to the OS and scanners (hides files, processes, registry keys); kernel/boot-level rootkits load before the AV; removal often needs offline scanning or OS reinstall.
4. **Briefly summarize why finding an absolute balance among all the elements of the CIA Triad can be incredibly difficult for organizations.**
   (my answer) The three goals pull against each other: more confidentiality controls (encryption, MFA, strict access) slow down or block access and reduce availability/usability; high availability (many copies, open access) increases exposure; integrity checks add overhead. Budget, performance and user convenience also limit controls. E.g. unplugging a server gives perfect confidentiality and integrity but zero availability. Organizations must prioritize by risk (a hospital prioritizes availability; a bank, integrity/confidentiality).
5. **Contrast the terms Soft lifting and End-User Piracy within corporate or individual software use.**
   (my answer) Softlifting: buying one licensed copy and installing/sharing it on several computers (e.g. lending to friends) — a form of end-user piracy by individuals. End-user piracy (broader): an individual or company uses software copies without proper licenses — e.g. a company installs one license on 50 PCs, uses pirated keys, upgrades without license, or uses academic copies commercially.

**Section B: Long Answer / Scenario Questions (10 Marks) — each 5 marks**

2. **Scenario Application:** A large regional hospital relies on a centralized Hospital Information System to manage real-time patient records, prescriptions, and emergency room allocations. Outline a concrete real-world risk or attack scenario for this hospital that would compromise: a. Confidentiality b. Integrity c. Availability
   (my answer)
   - a. Confidentiality: a phishing email steals a nurse's credentials (or a misconfigured cloud bucket/insider) and patient medical histories, diagnoses (HIV, mental health) are leaked or sold → privacy violation, blackmail, legal fines.
   - b. Integrity: an attacker or malicious insider alters prescriptions/dosages, allergy notes or blood groups in the HIS → wrong treatment, patient harm or death.
   - c. Availability: ransomware (e.g. WannaCry hit the UK NHS) encrypts the HIS or a DDoS takes it down → doctors can't see records, ER allocations stop, ambulances diverted, surgeries cancelled.
3. **Societal and Psychological Threats:** Cyberbullying and Cyber Stalking have emerged as destructive threats inside social media and communication platforms. Analyze the direct psychological, social, and academic effects these activities impose on victims, drawing from the classifications covered in your course materials.
   (my answer) Psychological: anxiety, depression, fear, low self-esteem, stress, sleep problems, self-harm/suicidal thoughts, PTSD (stalking victims constantly feel watched). Social: isolation and withdrawal from friends/family, loss of trust, damaged reputation from rumors/leaked images, leaving social media, family conflict. Academic: poor concentration, falling grades, absenteeism, dropping out. Forms to mention: harassment, flaming, denigration, impersonation, outing/trickery, exclusion, cyberstalking (repeated threatening contact, tracking).

---

## 3. NSCT Cybersecurity 100-MCQ Bank (with answer key)

Source file: "NSCT_Cybersecurity_100_MCQs_Answers_Options_Visible-Final.pdf" — "NSCT Preparation Cyber Security (5%)", prepared by the course instructor; every slide is labelled "CYC205 Introduction to Cyber Security • Question N / 100". The teacher said the project-viva MCQs come from this bank. Numbering below uses the global 1–100 number from the slide footers (each section restarts its own Q1 in the PDF). All answers are from the PDF's answer key; one key error (Q64) is corrected and flagged.

### Intro slides in the PDF (Master Table of Contents)

The CIA Triad:
- Confidentiality: Preventing unauthorized disclosure.
- Integrity: Preventing unauthorized modification.
- Availability: Ensuring authorized access when needed.

Security Principles:
- Principle of Least Privilege (PoLP): Minimum access necessary.
- Defense in Depth: Layered security controls.
- Attack Surface: The sum of all possible entry points an attacker can use.
- Threat, Vulnerability, Risk: Threat (Attacker) exploits a Vulnerability (Weakness) to create a Risk (Potential for Loss).
- AAA: Authentication (Who are you?), Authorization (What can you do?), Auditing (What did you do?).

Common Traps & Confusions:
- Security vs. Compliance: Being "compliant" with a standard (like PCI-DSS) does not mean you are "secure." Compliance is a baseline, not a guarantee.
- CIA Triad is a balance: You can have perfect confidentiality and integrity by unplugging the server, but you will have zero availability.

Extra slide after Q34 — CER (Crossover Error Rate): CER is the error rate at which two biometric error rates become equal: FAR (False Acceptance Rate) and FRR (False Rejection Rate).

Sections: Introduction & Security Principles (Q1–14), Cryptography Basics (Q15–27), Authentication & Access Control (Q28–39), Malware & Attack Techniques (Q40–49), Web Application Security (Q50–59), Network Security (Q60–67), Operating System Security (Q68–74), Secure Software Development (Q75–80), Wireless & Mobile Security (Q81–85), Security Monitoring & Auditing (Q86–90), Incident Response & Management (Q91–95), Cyber Laws & Ethics (Q96–100).

