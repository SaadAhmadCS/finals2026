# Cyber Security (CYC205): exam-first guide, from zero

**Who this is for:** you, if you feel you know nothing about this course and want the most marks in the final for the hours you have.

**How to use it:** read Part 1 (10 minutes). Then do the topics in Part 2 **in the order given**, because they are sorted by how many marks they carried. Each topic tells you what it is, how the exam asks it, how to answer, one model answer, and the mistakes that lose marks. Part 3 has short definitions. Part 4 is the study plan. Part 5 is the one page for the last night. Part 6 is the **lab final** (and the project viva). Part 7 gives **easy, medium and hard (tricky)** questions for every topic, with the traps explained, because the paper is set to separate average students from toppers. More practice questions with answers are at the very end.

**The other files in this folder are your reference.** This guide does not replace them; it tells you which parts matter most.
- [`01-past-final-solved.md`](01-past-final-solved.md): the only past final we have, fully solved.
- [`notes/lectures-23-26-law-standards.md`](notes/lectures-23-26-law-standards.md): the teacher's own slides for lectures 23 to 26, cyber law and standards.
- [`notes/lectures-01-06.md`](notes/lectures-01-06.md), [`notes/lectures-07-15.md`](notes/lectures-07-15.md), [`notes/lectures-16-22.md`](notes/lectures-16-22.md): full lecture notes.
- [`03-numericals.md`](03-numericals.md): every numerical, worked.
- [`02-practice-papers.md`](02-practice-papers.md): two mock finals with answers.
- [`quizzes-solved.md`](quizzes-solved.md): this teacher's Quiz 1 and Quiz 2.
- [`06-summary-sheet.md`](06-summary-sheet.md): the dense one-page summary.

Every number in this guide was checked by running [`lab/exam_guide_checks.py`](lab/exam_guide_checks.py).

---

## Contents
- [Part 1. The paper and where the marks are](#part-1-the-paper-and-where-the-marks-are)
- [Part 2. Topics, most marks first](#part-2-topics-most-marks-first)
  - [T1. Authentication, biometrics, 2FA/MFA, passwords](#t1-authentication-biometrics-2famfa-passwords)
  - [T2. Vulnerability, threat, control scenarios (and CIA)](#t2-vulnerability-threat-control-scenarios-and-cia)
  - [T3. Firewalls, DMZ, IDS/IPS, antivirus](#t3-firewalls-dmz-idsips-antivirus)
  - [T4. Risk management and the risk numerical](#t4-risk-management-and-the-risk-numerical)
  - [T5. Cryptography](#t5-cryptography)
  - [T6. Defense in depth and the six levels of security](#t6-defense-in-depth-and-the-six-levels-of-security)
  - [T7. Cyber investigators and digital evidence](#t7-cyber-investigators-and-digital-evidence)
  - [T8. Cyber law: UN Charter, Budapest Convention, PECA 2016](#t8-cyber-law-un-charter-budapest-convention-peca-2016)
  - [T9. Digital security mistakes and management models](#t9-digital-security-mistakes-and-management-models)
  - [T10. Industrial control systems (ICS / SCADA)](#t10-industrial-control-systems-ics--scada)
  - [T11. Pre-mid topics: cyber crimes, malware, network attacks](#t11-pre-mid-topics-cyber-crimes-malware-network-attacks)
  - [T12. Standards, certifications and automation](#t12-standards-certifications-and-automation)
- [Part 3. Definitions and short questions](#part-3-definitions-and-short-questions)
- [Part 4. Study plan](#part-4-study-plan)
- [Part 5. Last-night revision page](#part-5-last-night-revision-page)
- [Part 6. Lab final: how to get full marks](#part-6-lab-final-how-to-get-full-marks)
- [Part 7. Easy, medium and hard (tricky) questions by topic](#part-7-easy-medium-and-hard-tricky-questions-by-topic)
- [Practice questions with answers](#practice-questions-with-answers)

---

# Part 1. The paper and where the marks are

## 1.1 What the paper looks like

We have **one past final**: Spring 2026, another section of this course, 180 minutes, 100 marks (scaled to 50% of your theory grade). We also have **this teacher's Quiz 1 and Quiz 2**, which use the same style (short definitions plus "here is a situation, name the attack / principle / control").

| Q | What you do | Marks | Marks per item |
|---|---|---|---|
| 1 | 10 MCQs | 10 | 1 |
| 2 | 5 short situations. For each: **one vulnerability, one threat, one control** | 15 | 3 |
| 3 | 4 short explain questions (with example or diagram) | 20 | 5 |
| 4 | 1 long case study (attack on a water plant), 5 small questions | 10 | 2 |
| 5 | 10 one-word answers | 15 | 1.5 |
| 6 | Risk numerical | 10 | 10 |
| 7 | Long answers: **attempt any 2 of 4** | 20 | 10 |

**What this means for you:**
- **25 marks** (Q1 + Q5) are pure memory: terms and definitions. Cheap marks. Part 3 and Part 5 cover them.
- **15 marks** (Q2) use one simple trick, which you can learn in 30 minutes (T2).
- **10 marks** (Q6) are one numerical with one formula (T4). Never leave it.
- **Q7 lets you choose.** If you prepare T1 and T3 well, you can pick 2 of the 4 easily.

## 1.2 Topics ranked by marks

The marks column counts the Spring 2026 final. "Fixed" marks were compulsory. "Choice" marks were in Q7, where you pick 2 of 4.

| Rank | Topic | Fixed marks | Choice marks (Q7) | Also in this teacher's quizzes / slides | Level |
|---|---|---|---|---|---|
| 1 | **T1** Authentication, biometrics, 2FA/MFA, passwords | 13 | 20 | Quiz 1 ("Pakistan123" weak password); L21, L22 | **Must-know** |
| 2 | **T2** Vulnerability / threat / control scenarios, CIA | 17 | 0 | Every quiz has a scenario; Quiz 2 "apply all five principles to a bank / hospital" | **Must-know** |
| 3 | **T3** Firewalls, DMZ, IDS/IPS, antivirus | 6.5 | 20 | L18, L20 | **Must-know** |
| 4 | **T4** Risk management + risk numerical | 11.5 | 0 | L25 (teacher's slides, 40 slides) | **Must-know** |
| 5 | **T5** Cryptography goals and types | 10.5 | 0 | L23 (teacher's slides) | **Must-know** |
| 6 | **T6** Defense in depth / six levels | 3.5 | 0 | L25 Part 1 | Should-know |
| 7 | **T7** Cyber investigators, evidence | 2 | 0 | L26 (31 slides) | Should-know |
| 8 | **T8** Cyber law (Art 51, Budapest, PECA) | 3.5 | 0 | "Cyber Law & Ethics in Pakistan" slides | Should-know |
| 9 | **T9** Security mistakes, management models | 2 | 0 | L24 | Should-know |
| 10 | **T10** ICS / SCADA | 1.5 (+ case-study setting) | 0 | Syllabus units 5 to 6 | Should-know |
| 11 | **T11** Pre-mid: cyber crimes, malware, attacks | about 6 (MCQs) | 0 | Quiz 1, Quiz 2 | Should-know |
| 12 | **T12** Standards/certifications, SCAP, IDMEF, SNMP | 3 | 0 | "Standards, Certifications & Laws" slides (new, 30 slides) | If time |

**How sure is this ranking?**
- **Fairly sure about the order of the top 5.** They carried most marks in the past final, and the teacher spent whole lectures on each of them this semester. CLO-3 ("mitigating strategies") and CLO-4 ("management, legal issues, automation") are assessed in the final, which matches T2 to T9.
- **Not sure about exact marks.** We have only one past final, and it was set for another section. Your teacher may move marks around. Treat the marks column as "likely weight", not a promise.
- **T12 (standards)** was taught after the past paper was set, so it has no past marks. It could appear as MCQs or one-word answers. Learn the one-line facts only.
- **The final is usually comprehensive** at COMSATS, so pre-mid topics (T11) can come as MCQs and one-word answers.

## 1.3 How marks are given (what the checker looks for)

- **Use the exact keyword.** "Non-repudiation", "defense in depth", "chain of custody". The checker scans for these words.
- **One point = one line.** Write points, not paragraphs. A 5-mark question wants about 4 to 5 clear points plus one example.
- **Always give an example.** Most questions say "with example". Even when they don't, one example often earns the last mark.
- **Draw when you can.** A small box diagram (for DMZ, defense in depth, firewall) is quick and earns marks.
- **In numericals, show each step.** Formula, then values, then answer with units ($ per year), then the decision in words.
- **Never leave a question blank.** Write the definition at least. It often earns 1 or 2 marks.

---

# Part 2. Topics, most marks first

## T1. Authentication, biometrics, 2FA/MFA, passwords

### What it is, in plain words
**Authentication** means proving you are who you say you are. Think of a school gate: the guard checks your ID card before letting you in. A computer does the same with your password or fingerprint.

There are **four kinds of proof**, called **authentication factors**:
1. **Something you know**: a password, a PIN.
2. **Something you have**: your phone (it receives a code), an ATM card, a USB security key.
3. **Something you are**: your body. Fingerprint, face, iris. (Static biometrics.)
4. **Something you do**: your behaviour. How you type, your voice, your signature, how you walk. (Dynamic biometrics.)

**Single-factor (SFA)** = one factor (just a password).
**2FA** = exactly **two different** factors. ATM: card (have) + PIN (know).
**MFA** = **two or more** different factors. So every 2FA is MFA, but MFA can also be 3 factors.
**Trap:** two passwords is **not** 2FA. Both are "know". The factors must be of **different kinds**.

**Biometrics** = using your body or behaviour to prove who you are.
- **Physiological** (what your body **is**, stays stable): fingerprint, face, iris, retina, hand geometry, DNA.
- **Behavioural** (how you **act**, can change with mood or illness): voice, typing rhythm (keystroke dynamics), gait (walk), signature.
- How it works: **enrollment** (the system scans you once and stores a **template**) → later, it scans you again and **matches** against the template.
- Errors: **FAR** (False Acceptance Rate) = a stranger is let in (security failure). **FRR** (False Rejection Rate) = the real person is refused (annoyance). **CER/EER** (Crossover / Equal Error Rate) = the point where FAR = FRR. **Lower CER = better system.**
- **Biggest privacy risk:** you **cannot change your fingerprint** if it is stolen. A password can be reset; a body part cannot.

**Passwords**
- Attacks: **brute force** (try every combination), **dictionary** (try common words), **credential stuffing** (use passwords leaked from another site), **rainbow table** (pre-computed hashes), **phishing**, **keylogging**, **shoulder surfing** (watching you type).
- Defences: long passwords (12 to 16+ characters), MFA, account lockout after failed tries, CAPTCHA, **hash + salt** when storing, awareness.
- **Salt** = a random value added to each password before hashing, so the same password gives different hashes. It defeats **rainbow tables**.
- **Password manager** = an app that stores all your passwords behind one master password. Good: unique strong passwords everywhere. Risk: single point of failure if the master password leaks.
- **Password fatigue** = the stress of creating and remembering many complex passwords. It makes people reuse passwords.

### How the exam asks it (real past-paper questions)
- Q3 (5 marks): "List the **four user characteristics** that can be used for authentication, with an example of each."
- Q3 (5 marks): "Argue **for or against** using biometrics at an unsupervised after-hours entrance door of the main building."
- Q5 (1.5 each): "Fingerprints, iris and face recognition, not behavioural, are called ___" → **physiological**. "Stress from creating and remembering many complex passwords" → **password fatigue**.
- Q7 (10): "Differentiate **physiological and behavioural** biometrics. What is the biggest privacy risk of biometrics compared with passwords?"
- Q7 (10): "Differentiate **2FA and MFA** with real examples. Why is **SMS-based 2FA weaker** than a hardware token?"
- Quiz 1 (this teacher): "Explain why **'Pakistan123'** is a weak password."

### Step-by-step method
1. **Define** the term in one line.
2. **List** the types (the four factors, or the two biometric types) with one example each.
3. **Compare** in a small table if the question says "differentiate".
4. **Give the risk or weakness** (stolen biometric can't be changed; SMS can be SIM-swapped).
5. **End with a recommendation** (use MFA; biometrics + card; hardware key).

### Worked answer (how it should look on the answer sheet)
**Q. Differentiate 2FA and MFA with real examples. Why is SMS-based 2FA weaker than a hardware token? (10 marks)**

> **Authentication factors:** something you know (password), something you have (phone, token), something you are (fingerprint), something you do (voice, typing).
>
> | | 2FA | MFA |
> |---|---|---|
> | Meaning | Exactly **two** factors of **different** types | **Two or more** factors of different types |
> | Relation | A special case of MFA | Wider term; includes 2FA |
> | Example | ATM: card (have) + PIN (know). Gmail: password + SMS code | Office VPN: password + authenticator app push + fingerprint |
>
> **Note:** two passwords are not 2FA, because both are "something you know".
>
> **Why SMS 2FA is weaker than a hardware token:**
> 1. **SIM swapping:** the attacker convinces the mobile company to move your number to their SIM, so they receive your codes.
> 2. **Interception:** SMS can be intercepted through weaknesses in the phone network (SS7) or by malware on the phone that reads messages.
> 3. **Real-time phishing:** a fake website asks for your password and the SMS code, then uses them immediately.
> 4. **Hardware token (FIDO2/U2F key, e.g. YubiKey):** the secret key never leaves the device, and it signs a challenge tied to the real website's address, so a fake site gets nothing useful. It cannot be SIM-swapped or intercepted.
>
> **Conclusion:** MFA is stronger than 2FA, and a hardware token is the strongest second factor; SMS is better than nothing but is the weakest form of 2FA.

### Worked answer 2 (the "for or against" question)
**Q. For or against biometrics on an unsupervised after-hours door? (5 marks)**
> **For:** cannot be forgotten, lost or shared like a card or PIN; records exactly who entered (accountability); fast and convenient.
> **Against:** (1) **unsupervised**, so nobody stops **spoofing** (fake fingerprint, photo of a face) unless the reader has **liveness detection**; (2) **FAR/FRR errors**: a real employee may be locked out at night (FRR) or a stranger let in (FAR); (3) **privacy**: all staff templates are stored, and a stolen biometric **cannot be changed**; (4) dirt, cuts and weather affect sensors; (5) cost.
> **My recommendation:** do not use biometrics **alone**. Use **MFA**: access card + fingerprint (with liveness detection), plus CCTV and entry logs.

Both sides get marks. What matters is giving reasons and a clear conclusion.

### Mistakes that lose marks
- Writing "two passwords = 2FA". Wrong.
- Mixing up FAR and FRR. **A**ccept = **A**ttacker gets in. **R**eject = **R**eal user kept out.
- Saying "higher CER is better". **Lower** CER is better.
- Listing only three factors when asked for four. Add "something you do".
- Saying a salt stops brute force. It stops **rainbow tables**; slow hashes (bcrypt) slow down brute force.

---

## T2. Vulnerability, threat, control scenarios (and CIA)

### What it is, in plain words
Think of your house:
- **Asset** = what you protect (your house, your laptop, patient records).
- **Vulnerability** = a **weakness** (the back door has a broken lock).
- **Threat** = something that **can use the weakness to harm** (a thief).
- **Attack** = the **act** itself (the thief actually breaks in).
- **Risk** = how likely and how bad the harm is (risk = likelihood × impact).
- **Control** = the **fix or safeguard** (repair the lock, add CCTV).

**CIA triad** = the three things security protects:
- **Confidentiality**: only the right people can **see** the data. (Your exam marks are visible only to you.) Tools: encryption, access control, MFA.
- **Integrity**: data is **not changed** wrongly. (Nobody can edit your marks.) Tools: hashing, digital signatures, access control, logs.
- **Availability**: data and systems **work when needed**. (The portal opens on result day.) Tools: backups, redundancy, DDoS protection.
- This teacher adds two more (five principles): **Authenticity** (it is genuine, really from who it claims; certificates, MFA) and **Accountability** (every action is traced to a person; logs, audit trails).

**Controls come in three kinds** (L25): **administrative** (policies, training), **technical** (firewall, encryption), **physical** (locks, CCTV).

### How the exam asks it
- Q2 (15 marks, 3 each): five short news-style situations. "For each, identify **one vulnerability, one threat and one control**." Past examples: USB stick with 700 patients' records left in a car; a Dropbox update that switched off authentication; Sony PlayStation network hacked; a cloud storage bucket left publicly writable; an insider copying customer data to USB.
- Q1 MCQ: "Which is **not a threat**?" → **default password** (it is a vulnerability). "Act that violates security" → **attack**.
- Quiz 1 (this teacher): "A company website is down due to excessive traffic. Which CIA principle is affected? Why?" → **Availability**. "University records modified by an unauthorized user" → **Integrity**.
- Quiz 2 (this teacher, 5 marks): "Analyze how all **five principles** (CIA + authenticity + accountability) apply to an online bank." "Give a real attack on a hospital for each of C, I and A."

### Step-by-step method (for each situation)
1. Read the story and ask: **what went wrong inside the organisation?** That is the **vulnerability** (unencrypted, unpatched, misconfigured, no MFA, no logging, default password, no training).
2. Ask: **who or what could use that weakness, and what harm?** That is the **threat**. Name the attacker **and** the CIA property hit ("thief reads patient data: confidentiality breach").
3. Ask: **what single fix closes the weakness?** That is the **control**. Name a real tool (encryption, patching, MFA, DLP, least privilege, backups).
4. Write it in **three labelled lines**. One good line each is enough.

**Quick match list** (memorise these pairs):

| If the story mentions... | Vulnerability | Control |
|---|---|---|
| Lost USB / laptop | Data not encrypted | Encrypt devices (BitLocker), policy |
| Old software, "known flaw" | Unpatched system | Patch management |
| Default / shared / weak password | Weak authentication | Strong passwords + MFA |
| Public link, open bucket | Misconfiguration, no least privilege | Fix permissions, audits |
| Insider copied data | No DLP, no logging, too much access | DLP, SIEM alerts, least privilege |
| Fake email clicked | No awareness training | Training, email filtering, MFA |
| User input goes into SQL | No input validation | Parameterised queries, WAF |
| Website down from traffic | No DDoS protection | DDoS protection, load balancing |
| No backups, files encrypted | No backup strategy | Offline backups |

### Worked answer (answer-sheet style)
**Situation:** "A hospital laptop with unencrypted patient records was stolen from a doctor's car." (3 marks)
> **Vulnerability:** patient data stored **unencrypted** on a portable laptop, left unattended.
> **Threat:** a thief reads or sells the patient records → **confidentiality** breach (privacy, legal fines).
> **Control:** **full-disk encryption** (e.g. BitLocker) on all laptops, plus a policy and training on never leaving devices in cars.

**Quiz-style 5-principle answer (online bank), 5 marks:**
> - **Confidentiality:** balances and card numbers visible only to the customer → HTTPS/TLS, encryption, access control.
> - **Integrity:** a transfer moves exactly the authorised amount → hashing, digital signatures, transaction logs.
> - **Availability:** online banking works 24/7 → redundant servers, backups, DDoS protection.
> - **Authenticity:** both customer and bank are genuine → MFA (password + OTP), bank's digital certificate.
> - **Accountability:** every transaction traced to a user → audit logs, transaction IDs.

### Mistakes that lose marks
- Writing the **threat** as the vulnerability ("hacker" is a threat; "unpatched server" is a vulnerability).
- Calling a default password a "threat". It is a **vulnerability**.
- A control that does not fix **that** weakness ("install antivirus" for a lost USB stick gets nothing; "encrypt the USB" does).
- Forgetting to name which **CIA** property is harmed in the threat line.
- Writing paragraphs. Three short labelled lines are faster and clearer.

---

## T3. Firewalls, DMZ, IDS/IPS, antivirus

### What it is, in plain words
- **Firewall** = a **security guard at the gate** of your network. It checks traffic going in and out against rules and allows or blocks it.
- **DMZ (Demilitarized Zone)** = a **reception area** of a building. Visitors (internet users) can reach the reception (public web server, email server) but not the offices inside (internal LAN). It sits **between two firewalls**.
- **IDS (Intrusion Detection System)** = a **burglar alarm**. It watches and **alerts**, but does not stop. **IPS (Intrusion Prevention System)** = alarm + **automatic lock**. It sits in the path and **blocks**.
- **Antivirus** = a **doctor** for your computer that finds and removes malware.

**Firewall types (learn at least four):**

| Type | Works at | How it decides | Simple picture |
|---|---|---|---|
| **Packet-filtering** | Layer 3/4 (network) | Looks only at each packet's header: IP, port, protocol. No memory. | Guard reads only the address on each envelope |
| **Stateful inspection** | Layer 3/4 | Keeps a **state table** of open connections; allows only packets that belong to a real session | Guard remembers who went out and lets only their replies back in |
| **Application-level gateway (proxy)** | Layer 7 (application) | The user talks to the proxy; the proxy talks to the server and **inspects content** for each app (HTTP, FTP) | A receptionist who opens and reads each letter |
| **Circuit-level gateway** | Layer 5 (session) | Sets up two TCP connections and relays data; checks the handshake, **not content** | Checks the caller is real, then connects the call |
| **NGFW (next-generation)** | Layers 3 to 7 | Deep packet inspection + app awareness + built-in IPS | All of the above in one box |
| **WAF** | Layer 7, web only | Blocks web attacks like SQL injection and XSS | Guard only for the website |

Firewall actions: **permit** (allow), **deny** (block and tell the sender), **drop** (block silently).

**IDS/IPS detection methods:**
- **Signature-based (misuse):** compares traffic to known attack patterns. Accurate, but misses new attacks.
- **Anomaly-based:** learns what "normal" looks like and alerts on unusual behaviour. Catches new attacks; more false alarms.
- **HIDS** = on one host (computer). **NIDS** = watches the whole network.
- **Honeypot** = a fake decoy system to attract and study attackers.

**Antivirus types:**
- **Signature-based:** matches files against a database of **known** malware. Fast, few false alarms, **cannot detect zero-day** (brand-new) malware.
- **Heuristic / behaviour-based:** watches **what a program does** (encrypting many files, changing system files). **Can detect zero-day** malware; more false alarms.
- **EDR** (Endpoint Detection and Response) = advanced behaviour monitoring on every endpoint, with tools to isolate a host.

### How the exam asks it
- Q3 (5 marks): "Name **two types of firewall other than packet-filtering** and explain how each differs from a packet filter."
- Q5 (1.5): "Buffer zone between the LAN and internet that hosts web and email servers" → **DMZ**.
- Q7 (10): "Explain a **DMZ** and name two services placed in it."
- Q7 (10): "Differentiate **signature-based and behaviour-based** antivirus. Which can detect **zero-day** malware?"

### Step-by-step method
1. Define the device in one line.
2. If asked to compare, make a **table** (type, layer, how it decides, strength, weakness).
3. For DMZ, **draw** the diagram (below). It is worth marks by itself.
4. Name examples (web server, mail server; Snort for IDS; Windows Defender for AV).
5. Answer the exact final question ("which detects zero-day?") in a separate clear line.

### Worked answer
**Q. Explain a DMZ and name two services placed in it. (10 marks)**
> **Definition:** A DMZ (Demilitarized Zone, also called a perimeter network) is a **separate network segment between the internet and the internal LAN**, usually placed **between two firewalls**. Public-facing servers are kept there.
>
> **Diagram:**
> ```
> Internet ──> [Firewall 1] ──> DMZ: web server, mail server, public DNS ──> [Firewall 2] ──> Internal LAN (HR database, staff PCs)
> ```
>
> **Why it is used:**
> 1. Internet users must reach the public servers, but **must not reach the internal network**.
> 2. If a DMZ server is hacked, the attacker **still faces Firewall 2** before reaching internal data (layered defense).
> 3. Firewall 1 allows only needed ports into the DMZ (e.g. 80/443 to the web server, 25 to mail).
> 4. Firewall 2 allows almost nothing from the DMZ into the LAN.
>
> **Services placed in the DMZ:** (1) **web server**, (2) **email (SMTP) server**. Others: public DNS server, FTP server, VPN gateway, reverse proxy.
> **Not in the DMZ:** the HR or student database; it stays inside the LAN.

### Mistakes that lose marks
- Saying an IDS "blocks attacks". IDS **detects and alerts**; IPS blocks.
- Saying signature-based AV catches zero-day. It cannot.
- Putting the database in the DMZ.
- Calling a packet filter "stateful". A packet filter has **no memory** of connections.

---

## T4. Risk management and the risk numerical

### What it is, in plain words
**Risk** is the chance of losing something, and how much you would lose. You already do this: you lock your bike because theft is likely and a bike is expensive; you don't buy insurance for a 50-rupee pen.

**The teacher's slide (L25):** **Risk = Threat × Vulnerability × Impact.** If any one is zero, there is no risk (no thief, or no weak lock, or nothing valuable).

**Risk management process (L25), 4 steps:**
1. **Risk identification**: list assets, threats, vulnerabilities.
2. **Risk assessment**: how likely, how bad? **Qualitative** (High/Medium/Low) or **quantitative** (in money).
3. **Risk treatment** (mitigation): pick a strategy.
4. **Risk monitoring**: keep watching (SIEM logs, vulnerability scans), because risk changes.

**Four treatment strategies (memorise: A-R-T-A):**
- **Avoid**: stop the risky activity (take the system off the internet; don't launch the risky app).
- **Reduce** (also called **limit** or **mitigate**): add a control (firewall, backups, MFA).
- **Transfer**: give the risk to someone else (**cyber insurance**, outsourcing).
- **Accept**: do nothing, because the control costs more than the loss.

**Risk types (L25):** operational (failed processes, downtime, human error), financial (money loss, fines, ransom), cyber (attacks, malware), reputational (loss of trust after a breach).

**Risk matrix (qualitative):** likelihood (1 to 5) × impact (1 to 5). High × high = **critical**; fix first.

### The numerical: formulas
- **Course formula (used in the past final):** **Risk (expected yearly loss) = Probability per year × Asset value**
- **Long form** (in case the question uses these words):
  - **SLE** (Single Loss Expectancy) = **AV × EF** (asset value × exposure factor, the % lost in one incident)
  - **ALE** (Annual Loss Expectancy) = **SLE × ARO** (annual rate of occurrence, how many times a year)
- **Decision rule:** if **cost of control < expected loss** → **reduce/limit** (buy the control). If **cost of control > expected loss** → **accept** (or **transfer** if insurance is cheaper).

### How the exam asks it (past final, Q6, 10 marks)
"A hospital's patient database is worth **$10,000,000**. The probability of a successful ransomware attack is **5% per year**. A backup-and-recovery control costs **$300,000 per year**. (a) Calculate the risk. (b) Should the hospital accept the risk or limit it? (c) Name another strategy."

### Step-by-step method
1. Write the **formula** in words.
2. Convert the percent to a decimal (5% = 0.05).
3. **Substitute** and calculate. Write the unit: "$ per year".
4. **Compare** with the cost of the control, using "<" or ">".
5. **State the decision** with the strategy name (reduce/limit, accept, transfer, avoid) and one reason.
6. Name one **other strategy** with an example.

### Worked answer A (the past final)
> **(a)** Risk = Probability × Asset value
> = 0.05 × $10,000,000
> = **$500,000 per year** (expected annual loss)
>
> **(b)** Cost of control = $300,000 per year.
> $300,000 **<** $500,000, so the control costs less than the expected loss.
> **Decision: limit (reduce) the risk** by implementing backup and recovery. Expected saving ≈ $500,000 − $300,000 = **$200,000 per year**. Accepting is wrong because the hospital would expect to lose more than the control costs, and patient care would be at risk.
>
> **(c) Another strategy: transfer** the risk by buying **cyber insurance**. (Or **avoid**: take the database off the internet. Avoid is not realistic for a hospital that needs the data.)

### Worked answer B (new numbers, same method)
"A university's student records server is worth **$2,500,000**. The probability of a serious breach is **8% per year**. An intrusion prevention system costs **$250,000 per year**."
> Risk = 0.08 × $2,500,000 = **$200,000 per year**.
> Control $250,000 **>** $200,000 → the control costs **more** than the expected loss.
> **Decision: do not buy this control.** **Accept** the risk, or **transfer** it with insurance if a policy costs less than $200,000, or look for a cheaper control.

### Worked answer C (SLE / ALE form)
"A web server is worth **$400,000**. One successful attack destroys **25%** of its value. Attacks succeed about **2 times a year**. A WAF costing **$60,000/year** would cut attacks to **0.5 per year**."
> SLE = AV × EF = 400,000 × 0.25 = **$100,000**
> ALE (before) = SLE × ARO = 100,000 × 2 = **$200,000 per year**
> ALE (after) = 100,000 × 0.5 = **$50,000 per year**
> Benefit of control = 200,000 − 50,000 − 60,000 = **$90,000 per year** → positive, so **buy the WAF (reduce)**.

### Mistakes that lose marks
- Writing 5 instead of 0.05.
- No unit, or "$500,000" without "per year".
- Giving the number but **no decision**. The decision is half the marks.
- Mixing up strategies: insurance is **transfer**, not reduce.
- Saying "accept" when the control is cheaper than the loss.

---
## T5. Cryptography

### What it is, in plain words
**Cryptography** = writing a message in secret code so only the right person can read it. Like two friends who swap letters with an agreed shift (A→D, B→E): anyone else sees nonsense.

Words you must know (L23):
- **Plaintext** = the readable message. **Ciphertext** = the scrambled message.
- **Encryption** = plaintext → ciphertext. **Decryption** = ciphertext → plaintext. **Key** = the secret that controls it.

**Goals of cryptography (L23): four.**
1. **Confidentiality**: only the right person can read it (encryption).
2. **Integrity**: you can tell if it was changed (hash).
3. **Authentication**: you know who sent it (certificates, signatures).
4. **Non-repudiation**: the sender **cannot deny** sending it later (digital signature). Like signing a cheque: you can't say "that wasn't me".

**Three types (L23):**

| Type | Keys | Speed | Examples | Weakness |
|---|---|---|---|---|
| **Symmetric** | **One shared key** for both locking and unlocking | Fast, good for big data | AES, DES, Blowfish | **Key distribution problem**: how do you send the key safely? |
| **Asymmetric (public key)** | **Two keys**: public (shared with all) + private (kept secret) | Slow | RSA, Diffie-Hellman, ECC | Slow, heavy on computing |
| **Hash function** | No key; **one-way**, cannot be decrypted | Fast | SHA-256 (secure), MD5 (broken), SHA-1 (deprecated) | Only for integrity, not secrecy |

Picture for asymmetric: a **padlock** (public key) that anyone can snap shut, and the **only key** to open it (private key) that you keep. Anyone can lock a box for you; only you can open it.
- Encrypt with the **receiver's public key** → **confidentiality**.
- Sign with the **sender's private key**, verify with the sender's public key → **authentication + non-repudiation + integrity** (digital signature).

**History (MCQ material):** Egyptian hieroglyphics, Spartan scytale, **Caesar cipher** (shift by 3) → Middle Ages: substitution ciphers and **frequency analysis** (Arab mathematicians) → WWII: **Enigma** machine, broken by **Alan Turing** → digital era: AES, RSA, internet security.

**Protocols (L23):** **SSL/TLS** (secures web; **HTTPS = HTTP + TLS**), **IPsec** (VPNs), **SSH** (secure remote login), **PGP** (email encryption).
**Data states:** at rest (stored), in transit (moving), in use (being processed).
**Challenges:** key management, quantum computing, human error.

### How the exam asks it
- Q3 (5 marks): "Name the **three goals** of cybersecurity and say whether cryptography can achieve each."
- Q4 (2 marks): "Which cryptographic objective proves the original content and authenticity of deleted logs?" → **integrity + non-repudiation** (hash and digitally sign logs).
- Q5 (1.5): "A party cannot deny sending a message" → **non-repudiation**.
- Q1 MCQ: "Which is not a cyber crime: DoS, MitM, malware, **AES**?" → AES (an encryption algorithm). "Father of computer security" → **August Kerckhoffs** (the paper's key).
- Likely from the teacher's L23: "Compare symmetric and asymmetric encryption", "Difference between hashing and encryption", "Name four encryption protocols".

### Step-by-step method
1. Define cryptography and the key terms in one or two lines.
2. For "goals", list each goal, then the tool that gives it, then "yes/no" if asked.
3. For "compare", draw the 4-row table above.
4. Give a daily-life example (WhatsApp end-to-end encryption, HTTPS padlock in the browser, ATM PIN).

### Worked answer
**Q. Name the three goals of cybersecurity. Can cryptography achieve each? (5 marks)**
> 1. **Confidentiality: yes.** Encryption (AES for stored data, TLS/HTTPS for data in transit) makes data unreadable without the key. Example: WhatsApp end-to-end encryption.
> 2. **Integrity: yes.** A **hash** (SHA-256) or **digital signature** changes completely if one bit of data changes, so any change is detected. (It detects changes; it does not stop someone deleting data.)
> 3. **Availability: no (mostly).** Cryptography cannot keep a website running during a DDoS attack, a power cut or a disk crash. Availability needs **backups, redundancy, load balancing, DDoS protection**. Crypto can even harm availability if keys are lost (ransomware).
> **Extra:** cryptography also gives **authentication** (certificates) and **non-repudiation** (digital signatures).

### Mistakes that lose marks
- Saying hashing can be "decrypted". It is **one-way**.
- Saying asymmetric is faster. **Symmetric is faster.**
- Saying crypto gives availability.
- Mixing which key does what: **encrypt with receiver's public key; sign with sender's private key**.

**Lab-style numericals (RSA, Diffie-Hellman, Caesar):** these came in the **lab** mid, not the theory final. If you have time, learn them from [`03-numericals.md`](03-numericals.md). Quick results (checked): RSA p=17, q=13, e=5 → n=221, φ=192, **d=77**, m=10 encrypts to **c=108**. Caesar "HELLO", shift 3 → **KHOOR**.

---

## T6. Defense in depth and the six levels of security

### What it is, in plain words
**Defense in depth** = many layers of protection, so if one fails the next one stops the attacker. Like a bank: gate guard, then locked door, then CCTV, then a vault, then a lock on the safe. A thief must beat all of them.

**The teacher's six levels (L25)**, outside to inside:

| Level | Protects | Controls | Threats |
|---|---|---|---|
| 1. **Physical** | Buildings, hardware | Locks, CCTV, access cards, biometric doors | Theft, tampering |
| 2. **Network** | Data in transit | Firewalls, IDS/IPS, VPN | DDoS, sniffing, MITM |
| 3. **Host** | PCs, servers | Antivirus, **EDR/XDR**, OS hardening | Malware, privilege escalation |
| 4. **Application** | Software | Input validation, secure coding | SQL injection, XSS |
| 5. **Data** | Sensitive data | Encryption, data classification | Breach, leakage, insiders |
| 6. **User (human)** | People | Awareness training, strong passwords, MFA | Phishing, social engineering |

**Why many layers?** No single control is perfect; an attacker who beats one layer is stopped by the next; more layers = better detection and response. **The human layer is the weakest** because people can be tricked.

### How the exam asks it
- Q4 (2 marks): "Which principle, using multiple independent layers that back each other up, was missing?" → **defense in depth**.
- Q5 (1.5): "Multiple independent layers of protection" → **defense in depth**.
- Likely from L25: "List the levels of cyber security with one control each", "Why is the human layer the weakest?"

### Worked answer
**Q. Explain defense in depth with its levels. (5 marks)**
> Defense in depth means using **multiple layers of security controls**, so if one layer fails, another still protects the asset.
> Levels: (1) **Physical**: locks, CCTV. (2) **Network**: firewall, IDS/IPS, VPN. (3) **Host**: antivirus, EDR, OS hardening. (4) **Application**: input validation, secure coding. (5) **Data**: encryption, classification. (6) **User**: awareness training, MFA.
> Example: an attacker phishes a password (user layer fails) but **MFA** blocks the login; even if they get in, the **firewall** limits where they go, and the data is **encrypted**.

**Mistake:** listing strategic/tactical/operational. The teacher's "levels" are the **six layers** above.

---

## T7. Cyber investigators and digital evidence

### What it is, in plain words
A **cyber investigator** is a detective for computer crimes. Instead of fingerprints and weapons, they collect **logs, emails, chat messages, malware, browser history**.

**Investigation process (L26), six steps (memorise: I-P-C-E-A-P):**
1. **Identification**: find what evidence exists and where.
2. **Preservation**: protect it from change (isolate, don't switch off carelessly).
3. **Collection**: copy it properly (**bit-by-bit image**, live capture).
4. **Examination**: process it (recover deleted files).
5. **Analysis**: find meaning (timeline, logs, malware tracing).
6. **Presentation**: report to court/management.

**Key ideas:**
- **Volatile evidence** = disappears when power goes off: **RAM**, running processes, network connections, encryption keys. **Non-volatile** = stays: hard disk, USB.
- **Order of volatility**: collect the most fragile first: CPU registers/cache → **RAM** → network connections → processes → disk → logs → backups.
- **Live acquisition** captures RAM while the machine is on. **Dead acquisition** examines a powered-off machine.
- **Forensic image** = an exact copy of a disk. **Hashing** (SHA-256) proves the copy equals the original.
- **Chain of custody** = a written record of **who** handled the evidence, **when**, and **what** they did. Without it, the court may reject the evidence.
- **First responder**: secure the scene, photograph devices, record what is on screen, stop others touching anything.
- **Characteristics of digital evidence**: fragile, easy to copy, time-sensitive, needs careful handling.
- **Obstacles**: encryption, deleted data, huge volumes, anonymous networks (Tor, VPN), cross-border jurisdiction, **anti-forensics** (log deletion, **steganography** = hiding data inside an image), cloud multi-tenancy.

### How the exam asks it
- Q4 (2 marks): "The investigator **unplugged** the running workstation. What **volatile evidence** was lost?" → **RAM contents**: running processes, active network connections, encryption keys, logged-in sessions. Correct practice: capture RAM first (order of volatility).
- Likely from L26: "Steps of cyber investigation", "What is chain of custody and why is it important?", "Obstacles to digital evidence", "Volatile vs non-volatile evidence".

### Worked answer
**Q. Explain chain of custody and why it matters. (5 marks)**
> **Chain of custody** is a documented, unbroken record of every person who collected, handled, transferred or analysed a piece of evidence, with dates, times and purpose.
> **Why it matters:** (1) proves the evidence is **authentic** and **not tampered with** (integrity); (2) without it, the defence can claim contamination and the court may **reject** the evidence; (3) together with **hash values** taken at collection, it proves the image equals the original.
> **Example:** a seized USB is bagged, labelled, hashed (SHA-256), and every hand-over is signed in a log until the trial.

**Mistakes:** saying "switch off the computer first" (you lose RAM); forgetting hashing when talking about imaging.

---

## T8. Cyber law: UN Charter, Budapest Convention, PECA 2016

### What it is, in plain words
Laws say what is a crime online and who can punish it. Three levels:
- **Between countries (cyber war):** **UN Charter Article 2(4)** says states must not use force against each other. **Article 51** gives the **right of self-defence** against an **armed attack**. A cyber attack causing deaths or physical damage may count as an armed attack. The **Tallinn Manual** explains how war law applies to cyber. **Biggest problem: attribution** (proving who did it, because attackers hide behind Tor, VPNs and hacked computers in other countries).
- **International crime treaty:** **Budapest Convention (2001)**, Council of Europe Convention on Cybercrime, the **first international cybercrime treaty**. It helps countries cooperate and share evidence.
- **Pakistan:**
  - **ETO 2002** (Electronic Transactions Ordinance): gives legal value to electronic documents and **digital signatures**.
  - **PECA 2016** (Prevention of Electronic Crimes Act): Pakistan's **main cybercrime law**.
  - **PECA (Amendment) Act 2025**: created the **NCCIA** (National Cyber Crime Investigation Agency) and **Section 26A** (fake/false information).
  - **National Cyber Security Policy 2021**: protects critical infrastructure.

**PECA 2016 penalties (teacher's slide table):**

| Offence | Section | Maximum penalty |
|---|---|---|
| Unauthorized access to a system or data | 3 | 3 months and/or PKR 50,000 |
| Unauthorized copying/transmission of data | 4 | As the court decides |
| Interference with a system or data | 5 | 2 years and/or PKR 500,000 |
| Attacks on critical infrastructure | 6 to 8 | 7 years and/or PKR 10 million |
| Unauthorized use of identity information | 16 | 3 years and/or PKR 5 million |
| Cyberstalking and harassment | 24 | 3 years and/or PKR 1 million (more if victim is a minor) |

**Cyber ethics (teacher's slides):** ethical hacking is legal in Pakistan **only with explicit, prior, written permission**. **Rules of Engagement**: written scope (exact IPs, domains, time windows), stay inside the scope, stop and report privately if you find personal data (**responsible disclosure**), follow bug-bounty rules. Scanning a network without permission is a crime under PECA sections 3 to 5, whatever your intention.

### How the exam asks it
- Q4 (2 marks): "Which **UN Charter** exception allows a response, and what is the **biggest legal obstacle**?" → **Article 51 self-defence**; **attribution**.
- Q5 (1.5): "International treaty on cybercrime cooperation" → **Budapest Convention**.
- Likely: "Name Pakistan's main cybercrime law", "Penalty for unauthorized access under PECA", "When is ethical hacking legal?", "What is NCCIA?"

### Worked answer
**Q. When is ethical hacking legal in Pakistan? (5 marks)**
> Ethical hacking is legal **only with explicit, prior, written authorization** from the system owner. Otherwise scanning or exploiting is a crime under **PECA 2016 sections 3 to 5** (unauthorized access, copying, interference), whatever the intention.
> Rules of Engagement: (1) a signed engagement letter with **exact scope** (IP ranges, domains, time windows); (2) **never go outside the scope**; (3) **responsible disclosure**: report findings privately to the owner, do not keep or publish data; (4) bug bounties only within the program's rules.
> Safe practice: personal labs or legal platforms (TryHackMe, Hack The Box).

**Mistakes:** confusing ETO 2002 (e-signatures) with PECA 2016 (crimes); saying Article 2(4) allows self-defence (it is **Article 51**).

---

## T9. Digital security mistakes and management models

### What it is, in plain words
**Cybersecurity management** = protecting digital assets using **policies, tools and strategies**. **Humans are the weakest link.**

**Common digital security mistakes (L24), learn 6 to 8:** weak or reused passwords; **no MFA**; ignoring software updates (unpatched systems); no phishing awareness; poor access control (too many privileges); **no backups**; misconfigured systems (open ports, default settings); no security policy; **ignoring security logs**; unauthorized software (**shadow IT**).

**Management models (L24), the teacher's list:**
1. **CIA triad**
2. **Risk management model** (identify, assess, mitigate)
3. **Defense in depth** (layers)
4. **Zero Trust** ("never trust, always verify")
5. **NIST CSF** (Identify, Protect, Detect, Respond, Recover; version 2.0 adds **Govern**)
6. **ISO/IEC 27001** (international standard for an information security management system, ISMS)
7. **Access control models**: DAC (owner decides), MAC (labels, central), RBAC (by role)
8. **Incident response model**: Preparation, Detection, Containment, Recovery
9. **Security governance model**: policies, compliance, leadership involvement

**Best practices (L24):** strong authentication (complex passwords + MFA), patch management, awareness training, monitoring and logging (**SIEM**).

### How the exam asks it
- Q4 (2 marks): "Which **two components of the management model** were violated?" (Staff wrote a shared admin password on a whiteboard and never removed a contractor's access.) Answer with **policy/governance** (no password or access-removal policy) and **people/awareness** (staff behaviour). If your paper uses the L24 list, answer **access control model** (contractor not de-provisioned, shared admin account) and **security governance** (no policy enforced).
- Likely: "List five common digital security mistakes and their fix." "Explain Zero Trust." "Name the NIST CSF functions."

### Worked answer
**Q. List four common digital security mistakes and a fix for each. (4 marks)**
> 1. **Weak/reused passwords** → strong unique passwords + password manager.
> 2. **No MFA** → enable MFA on all accounts.
> 3. **Unpatched software** → patch management, automatic updates.
> 4. **No backups** → regular offline backups (3-2-1 rule: 3 copies, 2 media, 1 offsite).
> (Also: no phishing awareness → training; ignored logs → SIEM monitoring.)

---

## T10. Industrial control systems (ICS / SCADA)

### What it is, in plain words
**ICS** = computers that run **physical** machines: water plants, power grids, factories, pipelines. A hack here can poison water or cause blackouts, not just leak data.
- **SCADA** (Supervisory Control and Data Acquisition): the system that monitors and controls the whole plant from a control room.
- **PLC** (Programmable Logic Controller): small computer that directly opens a valve or runs a motor.
- **HMI** (Human-Machine Interface): the screen operators use.
- **RTU**: remote unit that collects field data.
- **Modbus / DNP3**: old ICS protocols with **no authentication**, so anyone on the network can send commands.

**Why ICS is weak:** old systems that cannot be patched easily, default passwords, connected to the office IT network (IT/OT convergence), designed for reliability not security.
**Famous attacks:** **Stuxnet (2010)**, first malware built to destroy physical equipment (Iran's uranium centrifuges); Ukraine power grid (2015); Triton (2017); Oldsmar water plant (2021); Colonial Pipeline ransomware (2021).
**Protect with:** network **segmentation** (separate ICS from IT, DMZ between them), MFA on remote access, change default passwords, monitoring, defense in depth.

### How the exam asks it
- The past final's Q4 case study was an ICS attack on a water utility (phishing → stolen password → VPN without MFA → default password on HMI → Modbus command opened the chlorine valve → logs deleted).
- Q5 (1.5): "First malware built to physically destroy infrastructure (centrifuges)" → **Stuxnet**.

**Case-study method:** read the story, underline each failure (no MFA, default password, no segmentation, logs deleted, investigator unplugged the machine), then match each small question to a topic: layers → **T6**, evidence → **T7**, management → **T9**, crypto → **T5**, law → **T8**.

---

## T11. Pre-mid topics: cyber crimes, malware, network attacks

These mainly give **MCQs, one-word answers and 2-mark short questions** (Quiz 1 and Quiz 2 were all from here). Learn the one-liners; full notes are in [`notes/lectures-07-15.md`](notes/lectures-07-15.md).

**Malware (Quiz 2 asked virus vs Trojan, rootkit, logic bomb):**
- **Virus**: attaches to a host file, spreads when the user runs it. **Replicates.**
- **Worm**: spreads **by itself** over the network, no user action.
- **Trojan**: looks like useful software, **does not replicate**.
- **Ransomware**: encrypts files, demands payment (hits **availability** first).
- **Rootkit**: hides itself and gives the attacker admin (root) access; hard for antivirus to see.
- **Logic bomb**: hidden code that waits for a **trigger** (a date, an employee being fired) then does damage.
- **Spyware / keylogger**: secretly records what you do / type. **Adware**: shows unwanted ads. **Botnet**: many infected "zombie" computers controlled by one attacker.

**Cyber crimes:** **phishing** (fake message to steal details; **spear phishing** = targeted at one person), **identity theft**, **cyber stalking** (persistent tracking that causes fear), **cyber bullying**, **DDoS** (flood a site with traffic from a botnet), **salami attack** (steal tiny amounts from many accounts), **email bombing** (mass mailing = flood inbox directly; list linking = subscribe victim to many lists), **software piracy** (softlifting = one licensed copy installed on many PCs).

**Motives:** financial gain (most common), **hacktivism** (political protest, public), **espionage** (secret spying, hidden), revenge, recognition. **Reward-to-risk ratio**: cyber fraud gives high reward with low risk (anonymity), which is why criminals like it.

**Network attacks:** **passive** (sniffing, traffic analysis; only listens) vs **active** (DoS, spoofing, MITM; changes things). **MITM** = attacker sits between two people and reads or changes messages. **SQL injection** = attacker types SQL code into a form to read or change the database; fix = **parameterised queries**. **Port scanning** = checking which "doors" (ports) are open (Nmap).

**History one-liners:** 1971 Creeper (first worm-like program) and Reaper (first antivirus); 1986 **Brain** (first PC virus, made in **Pakistan**); 1988 Morris worm; 2000 ILOVEYOU; 2010 Stuxnet; 2017 WannaCry.

---

## T12. Standards, certifications and automation

**If time only.** These are one-liners for MCQs and one-word answers. Full notes: [`notes/lectures-23-26-law-standards.md`](notes/lectures-23-26-law-standards.md).

**Policy hierarchy (teacher's slide):** **Policy** (what must be done, from senior management) → **Standard** (with what technology) → **Baseline** (minimum configuration, e.g. CIS Benchmarks) → **Guideline** (advice, **not mandatory**) → **Procedure** (step-by-step how). Only guidelines are optional.

| Name | One line |
|---|---|
| **ISO/IEC 27001** | International standard for an **ISMS**; uses the **PDCA** cycle (Plan-Do-Check-Act); 2022 Annex A has **93 controls** in 4 themes |
| **NIST CSF 2.0** | Govern, Identify, Protect, Detect, Respond, Recover |
| **COBIT** | IT **governance** framework by **ISACA**; EDM (governance) vs APO, BAI, DSS, MEA (management) |
| **FISMA** | US law for federal agencies' information security; uses the **NIST RMF** (Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor) |
| **HIPAA** | US law protecting **healthcare/patient data** |
| **Common Criteria (ISO 15408)** | Independent product security evaluation; **EAL1 to EAL7** (7 = formally verified, highest) |
| **FIPS 140-3** | US validation of **cryptographic modules**, levels 1 to 4 |
| **PCI DSS** | Standard for companies handling **card payments** |
| **GDPR** | EU data-protection law (consent, data-subject rights) |
| **Certifications** | CISSP (leadership), CISM (management), CISA (audit), CEH/OSCP (ethical hacking), Security+ (beginner) |

**Automation:**
- **SCAP** (Security Content Automation Protocol, by **NIST**): standard way to share security content (CVE, CVSS, CPE, CCE, XCCDF, OVAL).
- **IDMEF** (Intrusion Detection Message Exchange Format): **XML** format for IDS alerts.
- **SNMP** (Simple Network Management Protocol): manages network devices, UDP 161/162; v1/v2c send community strings in plain text, so use **SNMPv3**.
- **SIEM**: collects and correlates logs from many systems to detect attacks in real time.

Past final one-words: "XML format for IDS alerts" → **IDMEF**. "NIST protocol for exchanging security content" → **SCAP**.

---
# Part 3. Definitions and short questions

Write these in 2 to 3 lines in the exam. Bold words are the keywords the checker looks for.

**Basics (Quiz 1 and Quiz 2 style)**
1. **Cyber security:** the practice of protecting computers, networks, programs and data from **unauthorized access, attack, damage or disruption**, so that their **confidentiality, integrity and availability** are kept.
2. **Confidentiality:** only **authorized** people can see the information. Example: only you can see your bank balance after logging in.
3. **Integrity:** data stays **accurate and unaltered** except by authorized people. Example: nobody can secretly change exam marks; hashes detect changes.
4. **Availability:** systems and data are **accessible when needed** by authorized users. Example: the bank app works at midnight; protected by backups and DDoS protection.
5. **Authenticity:** the user, message or data is **genuine**, really from who it claims. Example: the bank's digital certificate in HTTPS.
6. **Accountability:** every action can be **traced to a person**. Example: audit logs of who changed a record.
7. **Vulnerability:** a **weakness** that can be exploited. Example: unpatched software, default password.
8. **Threat:** anything that **can exploit a vulnerability** and cause harm. Example: a hacker, malware, a flood.
9. **Risk:** the **likelihood and impact** of a threat exploiting a vulnerability. Teacher's formula: Risk = Threat × Vulnerability × Impact.
10. **Security breach:** an incident where someone gains **unauthorized access**, so data is stolen, leaked or changed.
11. **Phishing:** a fake message that looks trusted, used to **trick people into giving passwords or card details** or clicking a malicious link. Warning signs: urgency, odd sender address, link not matching the real site.
12. **Ransomware:** malware that **encrypts the victim's files** and demands payment for the key. Affects **availability** first; motive is financial.
13. **Hacktivism vs espionage:** hacktivism is **public** attacking for a **political/social cause** (defacement, DDoS); espionage is **secret spying** to steal confidential information, often by states.
14. **Reward-to-risk ratio:** gain from a crime compared with the chance of being caught. Cyber fraud has **high reward and low risk** (anonymity, cross-border), so it attracts criminals.
15. **Zero-day:** a vulnerability **unknown to the vendor**, with no patch yet; attacks using it are zero-day attacks.

**Authentication and access**
16. **Authentication vs authorization:** authentication = **who are you?** (login). Authorization = **what may you do?** (permissions). Accounting/auditing = **what did you do?** (logs). Together: **AAA**.
17. **MFA:** login using **two or more different factors** (know, have, are, do).
18. **Biometrics:** identifying a person by **physical** (fingerprint, face) or **behavioural** (voice, typing) traits.
19. **FAR / FRR / CER:** FAR = impostors wrongly **accepted**; FRR = genuine users wrongly **rejected**; CER = point where **FAR = FRR**; **lower CER = more accurate**.
20. **Salt:** random data added to a password **before hashing**, so equal passwords give different hashes; defeats **rainbow tables**.
21. **Password fatigue:** the stress of creating and remembering **many complex passwords**, which leads to reuse.
22. **Least privilege:** give each user **only the minimum access** they need for their job.
23. **Zero Trust:** "**never trust, always verify**": every request is checked, even from inside the network.
24. **RBAC / DAC / MAC:** RBAC gives permissions by **role**; DAC lets the **owner** decide; MAC uses central **security labels** (e.g. Top Secret).

**Defense and crypto**
25. **Firewall:** a device or software that **filters traffic** between networks using rules (permit, deny, drop).
26. **DMZ:** a network segment **between two firewalls** holding public servers (web, mail), separate from the internal LAN.
27. **IDS vs IPS:** IDS **detects and alerts**; IPS sits in the traffic path and **blocks**.
28. **Honeypot:** a **decoy** system that attracts attackers so they can be studied and detected.
29. **Defense in depth:** **multiple layers** of controls so one failure does not expose the asset.
30. **Encryption:** turning plaintext into **ciphertext** with a key so only key holders can read it.
31. **Hashing vs encryption:** hashing is **one-way** (cannot be reversed; integrity); encryption is **two-way** with a key (confidentiality).
32. **Digital signature:** a hash of a message **encrypted with the sender's private key**; proves integrity, authenticity and **non-repudiation**.
33. **Non-repudiation:** the sender **cannot deny** having sent a message (digital signatures).
34. **Symmetric vs asymmetric:** symmetric uses **one shared key** (AES, fast, key-distribution problem); asymmetric uses a **public/private key pair** (RSA, slower, enables signatures).
35. **HTTPS:** **HTTP + SSL/TLS**; encrypts and authenticates web traffic.

**Management, risk, investigation, law**
36. **Risk management:** process to **identify, assess, treat and monitor** risks.
37. **Risk transfer:** passing risk to a third party, e.g. **cyber insurance**.
38. **Qualitative vs quantitative risk assessment:** qualitative uses **High/Medium/Low**; quantitative uses **money values** (ALE).
39. **Chain of custody:** documented record of **who handled evidence, when and how**; keeps it admissible in court.
40. **Volatile evidence:** evidence lost when power is off: **RAM, running processes, network connections**.
41. **Order of volatility:** collect the **most fragile evidence first** (registers, RAM, network state, then disk).
42. **Steganography:** hiding a secret message **inside an ordinary file** (image, audio) so nobody suspects it exists.
43. **PECA 2016:** **Prevention of Electronic Crimes Act**, Pakistan's main cybercrime law.
44. **Budapest Convention:** the **first international treaty on cybercrime** (Council of Europe, 2001).
45. **Article 51 (UN Charter):** a state's **right of self-defence** against an **armed attack**.
46. **Attribution:** identifying **who** carried out a cyber attack; the biggest legal obstacle.
47. **SIEM:** system that **collects and correlates logs** to detect attacks in real time.
48. **Shadow IT:** staff using **unauthorized software or services** without IT's approval.
49. **SCAP:** NIST **Security Content Automation Protocol** for sharing vulnerability and configuration data.
50. **IDMEF:** **XML** format for exchanging **IDS alerts**.

---

# Part 4. Study plan

The final date was not announced when this was written. Pick the plan that fits the time you have.

## If you only have 2 hours
| Time | Do this | Marks it protects |
|---|---|---|
| 0:00 to 0:25 | **T2**: read the method and the quick match list; do 3 practice situations aloud | about 15 |
| 0:25 to 0:45 | **T4**: learn the formula and decision rule; do Worked answer A and B on paper | about 11 |
| 0:45 to 1:15 | **T1**: four factors, 2FA vs MFA, physiological vs behavioural, FAR/FRR, SMS weakness | about 13 to 23 |
| 1:15 to 1:35 | **T3**: firewall table, draw the DMZ once, IDS vs IPS, signature vs heuristic AV | about 7 to 17 |
| 1:35 to 2:00 | **Part 5** (last-night page) read twice | the one-word and MCQ marks |

## If you have 3 days or more
**Day 1 (about 6 hours): the four biggest topics**
- Morning: Part 1 (pattern), then **T2** and **T4**. Do every practice question for T2 and T4 on paper, without looking.
- Afternoon: **T1** fully. Write the 2FA vs MFA answer and the "for or against biometrics" answer from memory.
- Evening: **T3**. Draw the DMZ and the firewall table from memory. Read [`01-past-final-solved.md`](01-past-final-solved.md) Q1 to Q3.

**Day 2 (about 6 hours): the teacher's newest lectures**
- Morning: **T5** (crypto) and **T6** (six levels). These are the teacher's own L23 and L25 slides.
- Afternoon: **T7** (investigation steps, chain of custody, volatile evidence), **T8** (Art 51, Budapest, PECA table), **T9** (mistakes and models).
- Evening: **T10** and re-solve the past final's Q4 case study without looking at the answer. Then check.

**Day 3 (about 6 hours): exam practice**
- First hour: **Part 7**. Answer the easy and medium questions aloud; for each hard one, say the trap before reading the answer.
- Morning: **Part 3** definitions. Cover the answers and say them aloud. Then **T11** and **T12** one-liners.
- Afternoon: sit **Mock Final A** from [`02-practice-papers.md`](02-practice-papers.md) in 3 hours, timed, on paper.
- Evening: mark it with the answers. Re-read only the topics where you lost marks. Then the practice questions at the end of this file.

**Lab final:** it has its own plan in [Part 6](#part-6-lab-final-how-to-get-full-marks) (6.6). If the lab final comes first, do Part 6 first.

**The night before:** Part 5 only, twice. Then sleep. Do not start new topics.

**Extra days?** Add Mock Final B, [`quizzes-solved.md`](quizzes-solved.md) and the NSCT MCQs in [`04-viva-mcqs.md`](04-viva-mcqs.md) for MCQ speed.

## In the exam hall (180 minutes for 100 marks)
1. Do **Q5 one-words and Q1 MCQs first** (15 minutes). Quick marks, builds confidence.
2. Then **Q6 numerical** (10 minutes).
3. Then **Q2 scenarios** (25 minutes; 5 minutes each).
4. Then **Q3** (40 minutes), **Q7** (40 minutes, pick the two you know best), **Q4** case study (25 minutes).
5. Keep 15 minutes to check units, keywords and that nothing is blank.

---

# Part 5. Last-night revision page

**CIA + 2:** Confidentiality (encryption, access control) · Integrity (hash, signature) · Availability (backups, redundancy, anti-DDoS) · Authenticity (certificates, MFA) · Accountability (logs).
**Words:** vulnerability = **weakness** · threat = **can exploit** · attack = **the act** · control = **the fix**. Default password = **vulnerability**.
**Scenario answer:** Vulnerability (what was weak) / Threat (who + which CIA hit) / Control (the fix for that weakness).
**Auth factors:** know (password) · have (phone, card, token) · are (fingerprint) · do (voice, typing). **2FA** = exactly 2 different · **MFA** = 2 or more. Two passwords ≠ 2FA.
**Biometrics:** physiological (fingerprint, face, iris, retina) vs behavioural (voice, keystroke, gait, signature). FAR = stranger accepted · FRR = real user rejected · **CER: FAR = FRR, lower is better**. Stolen biometric **cannot be changed**.
**SMS 2FA weak:** SIM swap, interception (SS7), phishing in real time. Hardware key (FIDO2) is phishing-resistant.
**Passwords:** brute force, dictionary, credential stuffing, rainbow table, phishing, keylogger, shoulder surfing. **Salt beats rainbow tables.** Password fatigue = too many passwords.
**Firewalls:** packet filter (headers, no memory) · stateful (state table) · application proxy (L7, reads content) · circuit-level (relays TCP, no content) · NGFW (DPI + IPS) · WAF (web). Permit / deny / drop.
**DMZ:** Internet → FW1 → **web, mail, DNS** → FW2 → LAN. Database stays inside.
**IDS** alerts · **IPS** blocks · signature (known) vs anomaly (new) · HIDS vs NIDS · honeypot = decoy.
**Antivirus:** signature (known only) vs **heuristic/behaviour (catches zero-day)** · EDR.
**Risk:** Risk = Threat × Vulnerability × Impact (teacher) · **Risk = P × value** (numerical) · SLE = AV × EF · ALE = SLE × ARO · control < loss → **reduce** · control > loss → **accept/transfer**. Strategies **Avoid, Reduce, Transfer (insurance), Accept**. Process: identify → assess → treat → monitor. $10M × 5% = **$500k/yr** > $300k → reduce.
**Crypto:** goals confidentiality, integrity, authentication, **non-repudiation**. Symmetric (1 key, fast, AES, DES) · asymmetric (public/private, slow, RSA, DH, ECC) · hash (one-way, SHA-256 good, MD5 broken). Encrypt with receiver's public key; sign with sender's private key. Crypto gives **no availability**. TLS/HTTPS, IPsec (VPN), SSH, PGP. Enigma → Turing. Kerckhoffs = "father of computer security" (past key).
**Six levels:** Physical · Network · Host · Application · Data · User (weakest).
**Investigation (6):** Identification → Preservation → Collection → Examination → Analysis → Presentation. **Don't unplug first: RAM is lost.** Order of volatility: registers → RAM → network → processes → disk. Image + **hash** + **chain of custody**. Obstacles: encryption, Tor/VPN, volume, jurisdiction, anti-forensics, steganography.
**Law:** UN Art 2(4) no force · **Art 51 self-defence** · obstacle = **attribution** · Tallinn Manual · **Budapest Convention 2001**. Pakistan: ETO 2002 (e-signatures) · **PECA 2016** (s3 access 3 months/50k · s5 interference 2 yrs/500k · s6-8 critical infra 7 yrs/10M · s16 identity 3 yrs/5M · s24 stalking 3 yrs/1M) · 2025 amendment → **NCCIA**, s26A fake news. Ethical hacking only with **written permission**.
**Mistakes:** weak passwords, no MFA, no patches, no awareness, too many privileges, no backups, misconfiguration, no policy, ignored logs, shadow IT.
**Models:** CIA, risk management, defense in depth, **Zero Trust**, NIST CSF (Govern, Identify, Protect, Detect, Respond, Recover), ISO 27001, DAC/MAC/RBAC, incident response (Preparation, Detection, Containment, Recovery), governance.
**ICS:** SCADA, PLC, HMI, RTU, Modbus (no auth) · **Stuxnet 2010** (centrifuges) · fix: segmentation, MFA, no default passwords.
**Malware:** virus (needs host, replicates) · worm (self-spreads) · Trojan (disguised, no replication) · rootkit (hides, root access) · logic bomb (trigger) · ransomware (encrypts, availability).
**One-words:** DMZ · IDMEF (XML IDS alerts) · SCAP (NIST) · SNMP (use v3) · SIEM · Brain 1986 (Pakistan) · ISO 27001 (ISMS, PDCA) · COBIT (ISACA) · HIPAA (health) · EAL1 to 7 · guideline = only non-mandatory document.

---

# Part 6. Lab final: how to get full marks

**Yes, this course has a lab part.** Your lab grade comes from **lab assignments**, the **lab mid** and a **lab project / lab final** (course CDF). The teacher has not announced the lab final's format yet. The best guide is the **lab mid** (45 marks, 100 minutes), which is fully solved in [`05-lab-final-prep.md`](05-lab-final-prep.md), and **Lab Assignment 4** (the newest handout). The **project viva** is separate: **10 MCQs, 10 marks**, taken from the teacher's NSCT bank in [`04-viva-mcqs.md`](04-viva-mcqs.md).

**Important for any practical:** only scan, crack or capture on the **lab machines or your own test accounts**. Doing it on real networks without written permission is a crime under PECA 2016 (see T8).

## 6.1 The lab mid's pattern (expect the same for the lab final)

| Section | What you do | Marks |
|---|---|---|
| I | 5 short answers | 5 × 2 = 10 |
| II | 5 practical / calculation questions (commands, ciphers, RSA) | 5 × 3 = 15 |
| III | 3 analysis questions (a phishing email, suspicious URLs, a risk table) | 3 × 5 = 15 |
| IV | 1 tool-output question (Nmap scan types) | 5 |

**The teacher's rule printed on the paper: "one-word answers receive no marks; show reasoning and steps."** So in the lab paper, **always write the command, then explain each option, then say what the output means.**

## 6.2 Lab topics ranked by marks

| Rank | Lab topic | Lab mid marks | Level |
|---|---|---|---|
| 1 | **Crypto practicals** (labs 3 to 7): hashing vs encryption, MD5 collisions, Caesar, AES key search, RSA by hand, GPG/OpenSSL signing | 13 | **Must-know** |
| 2 | **Phishing and social engineering** (labs 1, 13): spot the signs in an email, read a URL's real domain | 12 | **Must-know** |
| 3 | **Password cracking** (lab 2): John the Ripper, Hashcat commands and options, masks | 8 (with auth factors) | **Must-know** |
| 4 | **CIA and risk table** for an incident | 7 | **Must-know** |
| 5 | **Port scanning and packet capture** (lab 7B, Lab Assignment 3, lab 12): Nmap `-sT` vs `-sS` vs `-sU`, Wireshark, ARP poisoning | 5 | **Must-know** (taught after the mid, so likely more in the final) |
| 6 | **Lab Assignment 4** tasks: SQL injection and XSS fixes, endpoint baseline, IAM least privilege, mobile, data classification, drive-by evidence | 0 (newer than the mid) | **Should-know**: newest material, likely in the final |
| 7 | **Access control** (labs 9, 10): DAC, MAC, RBAC, `icacls`, broken access control | 0 | Should-know |
| 8 | **Windows and browser hardening** (lab 1) | 0 | If time |

**How sure?** Fairly sure about the pattern, because the lab mid is the same teacher's paper. Less sure about weights: labs taught after the mid (scanning, Wireshark, access control, Lab Assignment 4) were not in the mid, so they will probably get **more** marks in the final than this table shows.

## 6.3 How lab answers earn full marks
1. **Write the full command** in a code line, exactly. Example: `sudo nmap -sS 192.168.56.101`.
2. **Explain every option** in one line each (`-sS` = SYN half-open scan).
3. **Say what the output means** ("port 22 open = SSH is listening").
4. **Give the security lesson** ("close unused ports; a firewall should drop unsolicited SYNs").
5. **For calculations, show every step** (n, φ, d, c in RSA; shift each letter in Caesar).
6. **For analysis questions, use a table** (indicator → why it is suspicious; or risk → CIA → likelihood/impact → control).

## 6.4 Worked lab answers (answer-sheet style)

**A. Hashcat dictionary attack (3 marks)**: "Write the command to crack a SHA-256 hash in `hash.txt` with the wordlist `words.txt`. Explain the options."
> ```
> hashcat -a 0 -m 1400 hash.txt words.txt
> ```
> - `-a 0` = attack mode 0, **dictionary (straight)**: tries every word in the wordlist.
> - `-m 1400` = hash type **SHA-256** (0 = MD5, 100 = SHA-1, 1000 = NTLM).
> - `hash.txt` = the file holding the hash; `words.txt` = the wordlist.
> - `hashcat -m 1400 hash.txt --show` shows the cracked password.
> **Lesson:** a password that is in a wordlist falls in seconds; use long unique passphrases and slow salted hashes (bcrypt, Argon2).

**B. Hashcat mask (3 marks)**: "A password is one uppercase letter, four lowercase letters and one digit. Write the mask and its keyspace."
> Mask: `?u?l?l?l?l?d`, run with `hashcat -a 3 -m 1400 hash.txt ?u?l?l?l?l?d` (`-a 3` = mask / brute-force mode).
> Keyspace = 26 × 26⁴ × 10 = **118,813,760** candidates.
> (`?u` uppercase, `?l` lowercase, `?d` digit, `?s` symbol, `?a` all.)

**C. Caesar decryption (3 marks)**: "Decrypt `Wkh vhfuhw lv vdih` with key 3. Why is Caesar insecure?"
> Shift each letter **back by 3**: W→T, k→h, h→e … → **"The secret is safe"**.
> Insecure: only **25 keys** (try all in seconds); letter **frequencies stay the same**, so frequency analysis breaks it (most common letter is usually E); the same letter always maps to the same letter.

**D. RSA by hand (3 marks)**: "p = 17, q = 13, e = 5, message m = 10."
> 1. n = p × q = 17 × 13 = **221**
> 2. φ(n) = (p − 1)(q − 1) = 16 × 12 = **192**
> 3. Check gcd(5, 192) = 1, so e = 5 is valid.
> 4. d: 5 × d ≡ 1 (mod 192) → 5 × 77 = 385 = 2 × 192 + 1 → **d = 77**
> 5. Public key (e, n) = **(5, 221)**; private key (d, n) = **(77, 221)**
> 6. c = mᵉ mod n = 10⁵ mod 221: 10² = 100; 10⁴ = 100² = 10,000 mod 221 = 55; 10⁵ = 55 × 10 = 550 mod 221 = **108**
> 7. Check: 108⁷⁷ mod 221 = 10 ✔
> (The lab 4 manual prints d = 29 and c = 82. Both are wrong; 5 × 29 = 145, which is not 1 mod 192.)

**E. AES key search with entropy (3 marks)**: "Why does the key searcher pick the lowest-entropy result?"
> Entropy measures **randomness**. A wrong key decrypts to random bytes (**high entropy, about 8 bits per byte**). The right key gives readable text (**low entropy, about 4 to 4.5 bits per byte**). So the candidate with the **lowest entropy** is the correct key. Each unknown byte multiplies the search by 256 (3 bytes = 256³ = **16,777,216** keys); a full 128-bit key is impossible to brute force.

**F. Phishing email analysis (5 marks)**: write a table.
> | Indicator | Why it is suspicious |
> |---|---|
> | "Account suspended within 30 minutes" | **Urgency / fear** so you act without thinking |
> | Asks for username and password | Real IT never asks for your password by email |
> | Sender domain `university-verify.example` | Not the real university domain; anyone can register it |
> | Link goes to a look-alike site | Fake login page to steal credentials |
> | "Dear Student", no contact details | Generic greeting and signature |
> **Technique:** urgency + **authority** (pretends to be IT Support). **Action:** don't click; report to the real IT helpdesk; delete; if clicked, change the password from the official site and turn on MFA.

**G. Reading URLs (5 marks)**: the real domain is the part **just before the ending** (.com, .example), read from the **right**.
> - `https://accounts.google.com` → domain **google.com** → legitimate ("accounts" is a subdomain).
> - `https://google-login.example` → domain **google-login.example** → **fake** look-alike.
> - `https://hbl.com.verify-user.example` → domain **verify-user.example** → **fake**; "hbl.com" is only a subdomain label put first to fool you.

**H. Nmap TCP connect vs SYN scan (5 marks)**
> | | Connect scan `nmap -sT` | SYN scan `sudo nmap -sS` |
> |---|---|---|
> | Open port | SYN → SYN-ACK → **ACK** (full handshake), then RST | SYN → SYN-ACK → **RST** (half-open, never completes) |
> | Closed port | SYN → **RST-ACK** | SYN → **RST-ACK** (looks the same) |
> | Needs root? | No (uses the OS `connect()` call) | Yes (crafts raw packets) |
> | Logged by target? | Yes, more likely | Less likely, faster ("stealthier") |
> **UDP scan** `sudo nmap -sU`: no handshake; closed port replies **ICMP port unreachable (type 3, code 3)**; no reply = **open|filtered**; slow because of timeouts and ICMP rate limits.
> Results can differ between scans because firewalls/IPS treat half-open and full connections differently, plus timeouts and packet loss.

**I. Detecting ARP poisoning in Wireshark (5 marks)**
> ARP poisoning = the attacker sends **fake ARP replies** so the victim thinks the gateway's IP belongs to the attacker's MAC; all traffic passes through the attacker (**man-in-the-middle**).
> Detect: `arp -a` shows **two IPs with the same MAC**; Wireshark shows "**duplicate use of IP address detected**" (filter `arp.duplicate-address-detected`); many unsolicited ARP replies (`arp.opcode == 2`).
> Defend: **Dynamic ARP Inspection** + DHCP snooping on switches, static ARP for the gateway, and **encryption** (HTTPS, VPN, SSH) so captured traffic is useless.
> Lab 12 lesson: logging in over **HTTP** shows the password in plain text in the POST request (filter `http.request.method == "POST"`); HTTPS stops this.

**J. Signing with OpenSSL (5 marks)**
> ```
> openssl genpkey -algorithm RSA -out private_key.pem -aes256
> openssl rsa -in private_key.pem -pubout -out public_key.pem
> openssl dgst -sha256 -sign private_key.pem -out sig.bin data.txt
> openssl dgst -sha256 -verify public_key.pem -signature sig.bin data.txt
> ```
> Line 1 makes an RSA private key (file protected with AES-256). Line 2 extracts the public key. Line 3 **hashes the file with SHA-256 and signs the hash with the private key**. Line 4 checks it with the public key → "**Verified OK**". If one character of `data.txt` changes → "**Verification failure**". This proves **integrity, authenticity and non-repudiation**.

**K. Lab Assignment 4 style: fix the SQL injection (5 marks)**
> Unsafe: `"SELECT * FROM students WHERE id = '" + sid + "'"`: the input `' OR '1'='1` returns every row.
> Safe (parameterised): `cur.execute("SELECT * FROM students WHERE id = ?", (sid,))`. The input is treated as **data, never as SQL code**.
> For XSS, encode output: `html.escape(notice)`, so `<script>` shows as text and does not run.
> SAST (reads code), DAST (attacks the running app) and SCA (checks libraries) are **testing**; a WAF is a **runtime control**.

## 6.5 Likely viva questions (oral or MCQ) with short answers

1. **What does `-sS` do in Nmap?** SYN (half-open) scan: sends SYN, answers SYN-ACK with RST, never completes the handshake.
2. **Difference between `-sT` and `-sS`?** `-sT` completes the full TCP handshake (no root needed); `-sS` does not (needs root, faster, less logged).
3. **Why are UDP scans slow?** No handshake; the scanner must wait for timeouts, and hosts rate-limit ICMP replies.
4. **What is Wireshark?** A packet analyser that captures and shows network traffic packet by packet.
5. **Why could you see the password in lab 12?** The site used **HTTP**, which sends data in plain text.
6. **What does John the Ripper do?** Cracks password hashes with wordlist (dictionary), rules and incremental (brute-force) modes.
7. **What is `rockyou.txt`?** A large wordlist of real leaked passwords used for dictionary attacks.
8. **Hashcat `-m 0`, `-m 100`, `-m 1400`?** MD5, SHA-1, SHA-256.
9. **What is the avalanche effect?** A tiny change in input gives a completely different hash.
10. **Why is MD5 unsafe?** Collisions: two different files can have the same MD5, so it can't prove integrity.
11. **Which command gives a file's SHA-256?** Linux `sha256sum file`; Windows `certutil -hashfile file SHA256`.
12. **What does `gpg --clearsign` do?** Signs a text message with your private key, keeping the text readable; `gpg --verify` checks it.
13. **What does a digital signature prove?** Integrity, authenticity, non-repudiation.
14. **Why does Diffie-Hellman need authentication?** On its own it has no identity check, so a man-in-the-middle can swap keys; signatures/certificates fix it.
15. **What is CrypTool used for?** Learning and testing ciphers (Caesar, transposition, RSA, AES) and cryptanalysis (frequency analysis).
16. **DAC vs MAC vs RBAC?** DAC = owner sets permissions (NTFS); MAC = central labels/policies users can't change; RBAC = permissions by role.
17. **What does `icacls` do?** Shows and changes Windows NTFS permissions (DAC).
18. **What is broken access control?** The app lets a user do something their role shouldn't (e.g. reach `/admin` by changing a parameter); fix with server-side checks on every request.
19. **What is least privilege?** Give users only the access their job needs.
20. **MDM vs MAM?** MDM manages the whole device; MAM manages only work apps (better for BYOD).
21. **Smishing vs vishing?** Smishing = SMS phishing; vishing = voice/phone phishing.
22. **Best defence against phishing?** MFA (a stolen password alone isn't enough) plus awareness training.
23. **What is EDR?** Endpoint Detection and Response: watches endpoint behaviour, detects threats and can isolate the machine.
24. **Is scanning a network without permission legal?** No, under PECA 2016 it is unauthorized access.

For the **project viva** (10 MCQs, 10 marks), go through all 100 NSCT MCQs in [`04-viva-mcqs.md`](04-viva-mcqs.md) once, then again only the ones you got wrong.

## 6.6 Lab study plan
- **If you have 2 hours:** worked answers A, B, C, D, H above (45 min) → F and G phishing tables (20 min) → read the lab mid in [`05-lab-final-prep.md`](05-lab-final-prep.md) and cover the answers (40 min) → viva questions 6.5 (15 min).
- **If you have a full day:** morning, every worked answer above and the full lab mid; afternoon, Lab Assignment 4 in [`05-lab-final-prep.md`](05-lab-final-prep.md) and labs 9, 12, 13; evening, the 14 practice lab tasks at the end of that file, then the NSCT MCQs.
- **If you can use a lab PC or Kali VM:** actually type the commands for hashing (`sha256sum`), OpenSSL signing, GPG signing and one Nmap scan on the lab target. Typing them once makes them stick.

## 6.7 Lab practice questions (answers below each)
**L1.** Decrypt `Gur frperg cnffjbeq vf fnsr` (ROT13, shift 13).
> **The secret password is safe.**

**L2.** RSA: p = 5, q = 11, e = 3, m = 9. Find n, φ(n), d and c.
> n = **55**, φ = **40**, d = **27** (3 × 27 = 81 = 2 × 40 + 1), c = 9³ mod 55 = 729 mod 55 = **14**.

**L3.** Diffie-Hellman: P = 23, G = 5, Alice's secret 6, Bob's secret 15. Find A, B and the shared key.
> A = 5⁶ mod 23 = **8**; B = 5¹⁵ mod 23 = **19**; key = 19⁶ mod 23 = 8¹⁵ mod 23 = **2**.

**L4.** 10 people each need a separate shared symmetric key with every other person. How many keys?
> n(n − 1) ÷ 2 = 10 × 9 ÷ 2 = **45 keys**. This is the **key distribution problem**; asymmetric crypto (or DH) solves it.

**L5.** Write the Nmap command for a UDP scan of ports 53 and 161 on 192.168.56.101. What does "open|filtered" mean?
> `sudo nmap -sU -p 53,161 192.168.56.101`. "open|filtered" = **no reply** came, so the port is open or a firewall dropped the probe; Nmap cannot tell which.

**L6.** Classify: admissions notice, staff duty roster, student attendance with phone numbers, MFA recovery code.
> **Public**, **Internal**, **Confidential**, **Restricted**.

---

# Part 7. Easy, medium and hard (tricky) questions by topic

Teachers set papers to separate three groups: **easy** questions that every student who studied can answer, **medium** questions for average students, and **hard or tricky** questions that only toppers get right. To get full marks you must collect all three. This part gives you one of each for every major topic, with answers. For each hard question it shows **the trap** and **how a topper spots it**.

## 7.1 How hard questions trick students (learn these habits)
1. **Read the small words.** "**not**", "**only**", "**first**", "**independent**", "**best**", "**which CIA property is hit first**". One word changes the answer.
2. **Check the type, not the count.** Two biometrics are still one factor type. Two firewalls from one vendor with one password are not independent layers.
3. **Spot the distractor.** A story may mention encryption, a firewall or a big number that has nothing to do with the question. Ask: what does this question actually ask?
4. **Match the control to the weakness.** The right control fixes **that** weakness or protects **that** CIA property.
5. **In numericals, compare the right two numbers.** Compare the control's cost with the **loss it removes**, not always with the whole risk.
6. **Write the reason.** Tricky questions usually give marks for the "why", not the one-word answer.

## 7.2 Questions by topic

### T1. Authentication and biometrics
**Easy.** Name the four authentication factors with one example each.
> Know (password), have (phone OTP, ATM card), are (fingerprint), do (voice, typing rhythm).

**Medium.** A website asks for a password and then the answer to "What is your pet's name?". Is this 2FA? Why?
> **No.** Both are **something you know**. 2FA needs two **different** factor types. It is still single-factor authentication, done twice.

**Hard (tricky).** A bank's app unlocks with **fingerprint + face recognition**. The bank calls it "multi-factor authentication". Is it?
> **No, not in the strict sense.** Both are **something you are** (biometrics), so it is **one factor type** used twice (called multi-modal biometrics). True MFA would add a different type, e.g. a PIN (know) or the registered phone (have).
> **The trap:** "two checks" sounds like MFA. **How a topper spots it:** they sort each check into its factor type before answering, and count types, not checks.

### T2. Vulnerability, threat, control
**Easy.** Is a default password a vulnerability or a threat?
> A **vulnerability** (a weakness). The attacker who uses it is the threat.

**Medium.** An employee left the company, but their account was never disabled. Two weeks later the account was used to delete project files. Give one vulnerability, one threat, one control.
> Vulnerability: **no deprovisioning** (account of a departed employee still active). Threat: former employee (or anyone with their password) deletes files → **integrity and availability** lost. Control: offboarding procedure that **disables accounts on the last day**, plus regular access reviews and backups.

**Hard (tricky).** A hospital encrypts its patient database with strong AES. Ransomware then encrypts the whole server and the hospital cannot open any records for three days. Which CIA property was hit, and what is the best control?
> **Availability** was hit (records could not be used), not confidentiality. The best control is **offline (or immutable) backups with tested recovery**, plus patching and email filtering. Stronger encryption of the database would not help at all.
> **The trap:** the word "encrypts" pulls students towards confidentiality and "use better encryption". **How a topper spots it:** they ask "what did the victim lose?" Here they lost **access**, so availability, and the control must restore access.

### T3. Firewalls, DMZ, IDS/IPS, antivirus
**Easy.** What is the difference between an IDS and an IPS?
> An IDS **detects and alerts**; an IPS sits in the traffic path and **blocks**.

**Medium.** Can a packet-filtering firewall stop SQL injection typed into a website's form? What should be used?
> **No.** A packet filter only reads headers (IP, port, protocol); the SQL injection is inside the **content** of normal port 80/443 traffic. Use a **WAF**, and fix the code with **parameterised queries**.

**Hard (tricky).** A company's stateful firewall allows HTTPS on port 443. An attacker sends malware inside an HTTPS download. Does the stateful firewall stop it?
> **No.** The download is a legitimate, allowed session on port 443, and a stateful firewall tracks **connections**, not **content**; the content is also encrypted. You need **NGFW with TLS inspection / IPS**, plus **endpoint antivirus/EDR** on the PC.
> **The trap:** students think "stateful = smart = blocks everything". **How a topper spots it:** they ask what each firewall **looks at** (headers, sessions or content) and check whether the attack hides in what it ignores.

### T4. Risk management and the numerical
**Easy.** Buying cyber insurance is which risk strategy?
> **Transfer.**

**Medium.** A server is worth **$800,000**. The probability of a successful attack is **15% per year**. A control costs **$90,000 per year**. Decide.
> Risk = 0.15 × 800,000 = **$120,000 per year**. Control $90,000 < $120,000 → **reduce** (buy the control). Expected saving about **$30,000 per year**.

**Hard (tricky).** An asset is worth **$1,000,000**. The probability of loss is **10% per year**. A control costs **$60,000 per year**, but it only lowers the probability from 10% to **6%**. Should the company buy it?
> Risk before = 0.10 × 1,000,000 = **$100,000**. Risk after = 0.06 × 1,000,000 = **$60,000**.
> The control removes only 100,000 − 60,000 = **$40,000** of risk, but costs **$60,000**.
> $60,000 > $40,000 → **do not buy it**. Accept the remaining risk, transfer it, or find a cheaper or stronger control.
> **The trap:** comparing $60,000 with the whole $100,000 risk and saying "buy". **How a topper spots it:** when a question says the control "reduces" or "lowers" the probability, they calculate the risk **after** the control and compare the cost with the **reduction**.

### T5. Cryptography
**Easy.** Which is one-way: hashing or encryption?
> **Hashing.** Encryption can be reversed with the key.

**Medium.** Alice wants Bob to be sure a message really came from Alice. Which key does Alice use, and which key does Bob use?
> Alice **signs with Alice's private key**. Bob **verifies with Alice's public key**. This gives authenticity, integrity and non-repudiation.

**Hard (tricky).** Alice encrypts a secret message with **Alice's own private key** and sends it to Bob. Is the message confidential?
> **No.** Anyone can decrypt it with **Alice's public key**, which is public. This only proves it came from Alice (authenticity / non-repudiation). For confidentiality Alice must encrypt with **Bob's public key**.
> **The trap:** "private key" sounds secret, so students say "yes, confidential". **How a topper spots it:** they ask "who can **undo** this?" Whatever one key locks, the other key of the pair unlocks, and the public key is known to everyone.

### T6. Defense in depth and the six levels
**Easy.** Name the six levels of cyber security.
> Physical, Network, Host, Application, Data, User (human).

**Medium.** Match each control to its level: CCTV, EDR, input validation, encryption, awareness training, VPN.
> CCTV = **physical**; EDR = **host**; input validation = **application**; encryption = **data**; training = **user**; VPN = **network**.

**Hard (tricky).** A company has a firewall, an IDS and antivirus, all from one vendor and all managed from one console whose password is "admin". Is this defense in depth?
> **Not really.** The layers are **not independent**: one stolen console password switches **all of them off** at once (single point of failure). Defense in depth needs **independent** layers that back each other up, plus MFA on the admin console and separate administration.
> **The trap:** counting three tools and saying "three layers, yes". **How a topper spots it:** the past paper's own wording is "**multiple independent layers**". They check whether one failure would break every layer.

### T7. Cyber investigators and evidence
**Easy.** Give one example each of volatile and non-volatile evidence.
> Volatile: **RAM** contents (running processes, network connections). Non-volatile: **hard disk**, USB drive.

**Medium.** Put the six investigation steps in order.
> **Identification → Preservation → Collection → Examination → Analysis → Presentation.**

**Hard (tricky).** An investigator makes a perfect bit-by-bit image of a laptop and the SHA-256 hashes match. But nobody recorded who held the laptop during the two days between the crime scene and the lab. Is the evidence safe in court?
> **No, it can be challenged.** The matching hash proves the image equals the laptop **at the moment of imaging**. It does not prove nobody changed the laptop **before** that. The gap in the **chain of custody** lets the defence argue tampering, so the evidence may be ruled inadmissible.
> **The trap:** "hashes match" sounds like full proof. **How a topper spots it:** they ask "**what period** does this proof cover?" Hashing covers the copy; chain of custody covers the handling before and after.

### T8. Cyber law
**Easy.** What is Pakistan's main cybercrime law?
> **PECA 2016** (Prevention of Electronic Crimes Act).

**Medium.** A student finds a bug in the university portal by accident and posts the details on Facebook "to help". Was this ethical?
> **No.** Public disclosure breaks **responsible disclosure**: the bug should be reported **privately** to the university first. Any further probing without **written permission** would be unauthorized access under **PECA 2016 section 3**, whatever the intention.

**Hard (tricky).** Country A's government servers are hacked and secret documents are stolen. No damage, no injuries. Can Country A use **UN Charter Article 51** to respond with force?
> **Very unlikely.** Article 51 allows self-defence against an **armed attack**. Data theft (espionage) with no physical damage or deaths is generally **not** an armed attack. And Country A would still face the **attribution** problem (proving which state did it).
> **The trap:** "a cyber attack happened, so Article 51 applies". **How a topper spots it:** they check the **effect** of the attack. Only effects like deaths or physical destruction (as in the past paper's water-plant case) can reach the "armed attack" level.

### T9. Management models and mistakes
**Easy.** What is the motto of Zero Trust?
> "**Never trust, always verify.**"

**Medium.** A company has no backups and staff use the same password everywhere. Name the two mistakes and their fixes.
> **No backup strategy** → regular offline backups. **Weak/reused passwords** → unique strong passwords with a password manager, plus **MFA**.

**Hard (tricky).** A company is **ISO 27001 certified**. Does that mean it cannot be hacked?
> **No.** Certification shows the company has a working **ISMS** (policies, risk process, controls) that passed an audit. It does **not** guarantee security: new vulnerabilities, human error and skilled attackers still exist. **Compliance is a baseline, not a guarantee** (teacher's NSCT slides).
> **The trap:** "certified = secure". **How a topper spots it:** they remember that compliance and security are different things, and say so with a reason.

### Lab
**Easy.** What does `nmap -sS` do?
> A **SYN (half-open) scan**: it sends SYN and replies to SYN-ACK with RST, so the handshake never completes.

**Medium.** In Hashcat, what is the difference between `-m 0` and `-m 1400`?
> `-m` sets the **hash type**: `0` = **MD5**, `1400` = **SHA-256**. The wrong type means the hash is never cracked.

**Hard (tricky).** Nmap reports port 22 as "**filtered**". A student writes "port 22 is closed". Is that right?
> **No.** **Closed** means the target **answered** (RST, or ICMP port unreachable): it is reachable, but nothing listens. **Filtered** means **no answer** (or an ICMP "administratively prohibited"), so a **firewall is dropping** the probe; SSH may even be running behind it.
> **The trap:** treating "filtered" and "closed" as the same. **How a topper spots it:** they ask "**did the target reply?**" A reply means closed; silence means filtered.

**Hard (tricky) 2.** Two files have the same MD5 hash. Can you say they are identical?
> **No.** MD5 is **broken**: two different files can be made with the same MD5 (a **collision**), as the lab's MD5 collider showed. Compare with **SHA-256** instead.

---

# Practice questions with answers

Try each one on paper first, then check.

### T1. Authentication and biometrics
**1.1** A bank asks for your password and then a code from an authenticator app. Is this 2FA? Why?
> Yes. Password = something you **know**; app code = something you **have** (your phone). Two **different** factors = 2FA (and also MFA).

**1.2** A fingerprint system was tested: 2,000 impostor attempts, 30 accepted; 1,000 genuine attempts, 40 rejected. Find FAR and FRR. Which is a security problem?
> FAR = 30 ÷ 2,000 = **1.5%**. FRR = 40 ÷ 1,000 = **4%**. **FAR** is the security problem (strangers get in); FRR is an annoyance (real users locked out).

**1.3** Why is "Pakistan123" a weak password? Give two improvements.
> It is a common dictionary word plus a simple number pattern, short, no special characters, easy to guess from context, and it appears in leaked password lists, so a **dictionary attack** finds it fast. Improve: a long passphrase (16+ characters, mixed types) that is **unique**, plus **MFA**.

### T2. Vulnerability, threat, control
**2.1** A school's student database uses the default admin password "admin".
> Vulnerability: **default password** never changed. Threat: attacker logs in as admin and changes or steals student records (integrity, confidentiality). Control: change default credentials, strong unique password + **MFA**.

**2.2** A clinic stores all records on one server with no backup; ransomware encrypts it.
> Vulnerability: **no backup** strategy (single copy). Threat: ransomware makes records unusable (**availability**) and demands payment. Control: regular **offline backups** and tested recovery, plus patching and email filtering.

**2.3** A company website goes down because of huge traffic from many computers. Which CIA principle, and which attack?
> **Availability**; a **DDoS** attack (flood from a botnet). Control: DDoS protection service, load balancing, rate limiting.

### T3. Firewalls, DMZ, IDS
**3.1** How does a stateful firewall differ from a packet filter?
> A packet filter checks each packet's header (IP, port, protocol) **alone, with no memory**. A stateful firewall keeps a **state table** of active connections and allows only packets that belong to a legitimate session, so it blocks forged replies.

**3.2** A company wants to stop SQL injection on its website. Which firewall? And which antivirus type finds new malware?
> A **WAF** (web application firewall). **Heuristic / behaviour-based** antivirus (or EDR) detects zero-day malware; signature-based cannot.

**3.3** Where do these go: web server, mail server, payroll database?
> Web and mail servers in the **DMZ**; payroll database in the **internal LAN** behind the second firewall.

### T4. Risk
**4.1** An online shop's customer database is worth **$2,000,000**. Probability of a breach is **10% per year**. A security upgrade costs **$150,000 per year**. Calculate the risk and decide.
> Risk = 0.10 × 2,000,000 = **$200,000 per year**. Control $150,000 < $200,000 → **reduce** (buy the upgrade). Other option: transfer with insurance.

**4.2** A file server is worth **$500,000**. One incident destroys **40%** of its value. Incidents happen **once every 2 years** (ARO = 0.5). Find SLE and ALE. A control costs **$120,000 per year**. Buy it?
> SLE = 500,000 × 0.40 = **$200,000**. ALE = 200,000 × 0.5 = **$100,000 per year**. Control $120,000 > $100,000 → **do not buy**; **accept** the risk, or **transfer** it if insurance costs less than $100,000.

**4.3** A $1,000 laptop has a 20% yearly chance of theft. Tracking software costs $350 per year. Decide.
> Risk = 0.20 × 1,000 = **$200 per year**. Control $350 > $200 → **accept** (or use a cheaper control like a cable lock).

**4.4** Name the strategy: (a) buy cyber insurance; (b) install a firewall; (c) shut down an old risky website; (d) do nothing because the loss is tiny.
> (a) **Transfer**, (b) **Reduce**, (c) **Avoid**, (d) **Accept**.

### T5. Cryptography
**5.1** Alice wants only Bob to read the message. Which key does Alice use? And to prove Alice sent it?
> Encrypt with **Bob's public key** (only Bob's private key decrypts) → confidentiality. To prove Alice sent it, **sign with Alice's own private key**; Bob verifies with Alice's public key → authentication and **non-repudiation**.

**5.2** Give three differences between hashing and encryption.
> Hashing is **one-way**, encryption is **reversible** with a key. Hashing gives **integrity**, encryption gives **confidentiality**. Hash output has a **fixed length** (SHA-256 = 256 bits); ciphertext length depends on the input.

**5.3** Encrypt "HELLO" with a Caesar shift of 3. Why is Caesar insecure?
> **KHOOR**. Only **25 possible keys** (brute force in seconds), and letter frequencies are kept, so **frequency analysis** breaks it.

### T6 to T8. Layers, investigation, law
**6.1** Which security level does each belong to: CCTV, antivirus, input validation, awareness training, VPN, encryption?
> CCTV = **physical**; antivirus = **host**; input validation = **application**; training = **user**; VPN = **network**; encryption = **data**.

**7.1** Police find a running computer at a crime scene. What should the first responder do first, and why?
> **Secure the scene**, photograph the screen and devices, then **capture RAM (live acquisition)** before switching off, following the **order of volatility**, because RAM holds running processes, network connections and encryption keys that are **lost at power-off**. Then image the disk, hash it, and start the **chain of custody**.

**7.2** List the six steps of a cyber investigation.
> **Identification, Preservation, Collection, Examination, Analysis, Presentation.**

**8.1** A student scans the university portal "to test it" without permission. Is it legal in Pakistan?
> **No.** Scanning or probing a system without **written authorization** is unauthorized access under **PECA 2016 section 3** (up to 3 months and/or PKR 50,000), whatever the intention. Ethical hacking needs a signed scope (Rules of Engagement).

**8.2** A state-backed cyber attack shuts a dam and causes deaths. Which UN Charter article could justify a response, and what is the main obstacle?
> **Article 51** (self-defence against an armed attack). Main obstacle: **attribution**, proving which state was responsible (Tor, proxies, false flags).

### T9 and T12
**9.1** What is Zero Trust? Give one example.
> "**Never trust, always verify**": no user or device is trusted by default, even inside the network; every access is checked. Example: an employee on the office network must still pass MFA and device checks to open the HR system.

**12.1** Which document in the policy hierarchy is **not mandatory**?
> **Guidelines** (advice only). Policies, standards, baselines and procedures are mandatory.
