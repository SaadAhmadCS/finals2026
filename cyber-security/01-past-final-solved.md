# Cyber Security (CYC205): past final paper, fully solved

This is the **Spring 2026 terminal paper** of the same course (another section, 10 June 2026, 180 minutes, 100 points scaled to 50%). It is the best guide we have to the shape of your final. Every question below is answered the way it should be written in the exam.

## Paper pattern (learn this)

| Q | Type | Marks | What it tests |
|---|---|---|---|
| 1 | 10 MCQs | 10 | Definitions, types, CIA, threats |
| 2 | 5 scenarios: give **one vulnerability, one threat, one control** each | 15 | Applying the vulnerability / threat / control idea |
| 3 | 4 short conceptual answers with example or diagram | 20 | Authentication factors, crypto vs CIA goals, biometrics, firewall types |
| 4 | One long case study (water utility ICS attack), 5 sub-questions | 10 | Defense in depth, forensics, management model, crypto objectives, cyber law |
| 5 | 10 one-word answers | 15 | Exact terms |
| 6 | Quantitative risk numerical | 10 | Risk = probability × asset value, risk strategies |
| 7 | Any 2 of 4 long answers | 20 | Biometrics, 2FA vs MFA, DMZ, antivirus types |

So: about **25% definitions/one-word**, **25% scenario analysis**, **10% numerical**, **40% explain-and-compare**. Post-mid topics (authentication, biometrics, passwords, cryptography, management model, risk, investigators, ICS, law) are heavy.

---

## Question 1: MCQs (10)

1. Father of computer security: **(a) August Kerckhoffs** (Kerckhoffs's principle: a system must stay secure even if everything except the key is public).
2. "An attempt to steal, spy, damage or destroy computer systems, networks or their associated information": **(a) Cyber attack**.
3. A type of cyber security: **All** (cloud, network, application security).
4. Features of cyber security: **All** (compliance, defence against internal threats, threat prevention).
5. Objective of network security: **All** (confidentiality, integrity, availability).
6. Not a cybercrime: **(c) AES** (it is an encryption algorithm; DoS, MitM and malware are crimes/attacks).
7. Component of cyber security: **All** (the expected key here is "All"; IoT, AI and databases each have their own security).
8. A type of cyber attack: **(d) All** (phishing, SQL injection, password attack).
9. Act that violates cyber security: **(b) Attack**. (An exploit is the tool/technique, a vulnerability is the weakness, a threat is the potential; the attack is the act.)
10. Not a threat to information security: **(d) default password**. A default password is a **vulnerability** (weakness), not a threat. Disaster, eavesdropping and information leakage are threats.

> Trap to remember: **vulnerability = weakness**, **threat = something that can exploit it**, **attack = the act**, **risk = likelihood × impact**, **control = the safeguard**.

---

## Question 2: one vulnerability, one threat, one control (15)

Write each as a 3-row answer. One good line per row is enough.

**1) Memory stick with 700 patients' records left in a car; car-wash attendant read the unencrypted data.**
- Vulnerability: patient data stored **unencrypted** on a portable USB drive (and the drive left unattended).
- Threat: unauthorised person (car-wash attendant, thief) reads or leaks the data, a **confidentiality** breach.
- Control: **encrypt** removable media (BitLocker To Go / VeraCrypt) and a policy/DLP rule banning patient data on USB sticks; staff awareness training.

**2) A code update disabled Dropbox authentication for 3+ hours; anyone could log in without the correct password.**
- Vulnerability: **faulty code change** deployed without proper testing; authentication check could be switched off by an update.
- Threat: attackers (or any user) log into other people's accounts and read/alter files (confidentiality + integrity).
- Control: **change management + security testing** before release (code review, automated authentication tests, staged rollout), plus monitoring that alerts on abnormal logins; MFA.

**3) Hackers took Sony PlayStation Network offline; attackers verified members' IDs and passwords.**
- Vulnerability: weak protection of the user credential store / unpatched servers (passwords not strongly hashed and salted).
- Threat: attackers steal and verify credentials (account takeover, credential stuffing on other sites) and cause **loss of availability** (network offline).
- Control: store passwords **hashed + salted** (e.g. bcrypt / SHA-256 + salt), patch management, IDS/IPS, MFA for members, force password resets.

**4) Misconfigured cloud storage bucket left publicly writable; attacker uploaded a script that replaced login pages and captured credentials for two days.**
- Vulnerability: **misconfiguration**: bucket publicly writable (no least privilege on cloud storage).
- Threat: attacker modifies web content (integrity) and steals patient/staff credentials (confidentiality).
- Control: correct cloud IAM policies (**least privilege**, block public write), regular configuration audits/CSPM, file-integrity monitoring and alerts, MFA so stolen passwords alone are useless.

**5) Insider with legitimate read access copied customer PII to a USB drive; no logging or DLP; data sold on dark web.**
- Vulnerability: **no DLP and no logging/monitoring** of large outbound transfers; USB ports allowed.
- Threat: **malicious insider** exfiltrates PII.
- Control: **Data Loss Prevention** + USB device control, logging and **user behaviour analytics / SIEM** alerts on bulk copies, least privilege and need-to-know.

---

## Question 3: short conceptual answers (20)

**3.1 Four user characteristics for authentication (with examples)**
1. **Something you know**: password, PIN, security question answer.
2. **Something you have**: phone receiving an OTP, smart card, hardware token (YubiKey), ATM card.
3. **Something you are** (static biometrics): fingerprint, face, iris, retina.
4. **Something you do** (dynamic biometrics / behaviour): voice pattern, handwriting/signature, typing rhythm (keystroke dynamics), gait.
(Some books add "somewhere you are", e.g. location/IP. The lecture lists know / have / are, and Lecture 1 adds "something you do".)

**3.2 Three goals of cybersecurity and whether cryptography can achieve each**
- **Confidentiality: yes.** Encryption (AES for data at rest, TLS for data in transit) makes data unreadable without the key.
- **Integrity: yes.** Hashes (SHA-256), MACs/HMAC and **digital signatures** detect any change. Crypto detects modification; it does not stop someone deleting data.
- **Availability: mostly no.** Cryptography cannot keep a service up; it does not stop DDoS, power failure or disk crashes. Availability needs redundancy, backups, load balancing and DDoS protection. (Crypto can even hurt availability if keys are lost, as with ransomware.)
- Bonus: crypto also gives **authentication** (certificates, PKI) and **non-repudiation** (digital signatures).

**3.3 For or against biometrics on an unsupervised after-hours entrance door of the main building**
A balanced answer gets full marks. Example (against biometrics alone):
- For: cannot be forgotten, lent or shared like a card/PIN; gives accountability (who entered when); convenient.
- Against: **unsupervised**, so nobody stops **spoofing** (fake fingerprint, photo of a face) unless the reader has liveness detection; **false acceptance/false rejection** (rejecting a real staff member at night locks them out); weather/dirt affect sensors; **privacy**: templates of all staff stored, and a stolen biometric **cannot be changed** like a password; cost.
- Recommendation: use **multi-factor**: card + PIN or card + fingerprint with liveness detection, plus CCTV recording and logging; biometrics alone are not enough at an unsupervised door.

**3.4 Two firewall types other than a packet-filtering gateway, and how they differ**
- **Stateful inspection firewall**: keeps a **state table** of open connections (tracks SYN/ACK, sequence numbers) and only allows packets that belong to a legitimate session. A packet filter checks each packet on its own (IP, port, protocol) with no memory of connections.
- **Application-level gateway (application proxy)**: works at **Layer 7**; the user connects to the proxy, the proxy authenticates and relays traffic for each specific application (HTTP, FTP) and can inspect content/commands. A packet filter only looks at headers (Layers 3/4), never content.
- Also acceptable: **circuit-level gateway** (sets up two TCP connections and relays segments without examining content), **NGFW** (deep packet inspection, application awareness, IPS, Layers 3 to 7), **WAF** (filters HTTP traffic against SQLi/XSS).

---

## Question 4: water utility ICS case study (10)

Scenario: phishing → stolen password → VPN without MFA → scan finds SCADA server → default password into HMI → Modbus command opens chlorine valve → logs deleted. Investigator unplugged the running SCADA workstation. Defence argues contaminated evidence and impossible attribution (Tor, foreign compromised email).

**Q1. Missing principle (multiple independent layers backing each other up):** **Defense in depth** (layered security). Also missing: network **segmentation** between IT and ICS (a DMZ between them).

**Q2. Volatile evidence lost by unplugging:** contents of **RAM (system memory)**: running processes, **active network connections**, encryption keys, logged-in sessions, clipboard. Correct practice: follow the **order of volatility** and capture a memory image (e.g. with a RAM capture tool) **before** powering off.

**Q3. Two of the six management-model components violated:**
- Leadership/rules: **Policy** (or "Governance / leadership and policy"): no password policy, no access-revocation (de-provisioning) policy.
- People/behaviour: **People** (or "People / training and awareness"): staff wrote a shared admin password on a whiteboard and did not revoke the contractor.
(The model's six components are covered in notes/post-mid-topics.md, section 2.)

**Q4. Crypto objective that proves the original content and authenticity of deleted logs:** **Integrity together with non-repudiation**, achieved by **hashing and digitally signing** logs (and sending them to a separate, write-once log server). Hashes/signatures let you prove what the logs said and that they were not altered.

**Q5. UN Charter exception, and the biggest legal obstacle:**
- **Article 51: the inherent right of self-defence** against an **armed attack** (a state-sponsored cyber attack causing bodily harm can count as an armed attack).
- Biggest obstacle: **attribution**: proving which state or person was responsible (Tor exit nodes, compromised third-country accounts, false flags), plus chain-of-custody problems with the evidence.

---

## Question 5: one-word answers (15)

| # | Question | Answer |
|---|---|---|
| 1 | Multiple independent layers of protection | **Defense in depth** |
| 2 | Fingerprints, iris, face (not behavioural) | **Physiological** biometrics |
| 3 | Party cannot deny sending a message | **Non-repudiation** |
| 4 | Buffer zone between LAN and internet hosting web/email servers | **DMZ (Demilitarized Zone)** |
| 5 | First malware built to destroy physical infrastructure (centrifuges) | **Stuxnet** (2010) |
| 6 | XML-based format for IDS alerts | **IDMEF (Intrusion Detection Message Exchange Format)** |
| 7 | Stress from creating/remembering many complex passwords | **Password fatigue** |
| 8 | Sharing risk with a third party (insurance) | **Risk transfer** (transference) |
| 9 | International treaty on cybercrime cooperation | **Budapest Convention** (Council of Europe Convention on Cybercrime, 2001) |
| 10 | NIST protocol standardising exchange of security content (flaws, configurations) | **SCAP (Security Content Automation Protocol)** |

---

## Question 6: quantitative risk (10)

Data: patient database worth **$10,000,000**, probability of successful ransomware **5% per year**, control (backup and recovery) costs **$300,000 per year**.

1. Risk = Probability × Asset value = 0.05 × $10,000,000 = **$500,000 per year** (expected annual loss).
2. Decision: the control costs $300,000, which is **less than** the $500,000 expected loss. So the hospital should **not accept** the risk; it should **limit (mitigate/reduce)** it by implementing backup and recovery, saving about $200,000 per year in expected loss (and protecting patient care). Avoidance (shutting down the database) is not realistic for a hospital.
3. Another strategy besides limiting: **transfer** (buy cyber-insurance), or **avoid** (stop the risky activity, e.g. take the database off the internet).

Rule to write in every risk answer: **if cost of control < expected loss, mitigate; if cost of control > expected loss, accept (or transfer)**.

---

## Question 7: long answers (any 2 of 4) (20)

**7.1 Physiological vs behavioural biometrics; biggest privacy risk**
- Physiological = what the body **is**, stable over time: fingerprint, face, iris, retina, hand geometry, DNA. Example: Face ID on a phone.
- Behavioural = how a person **acts**, can vary with mood/illness: voice, keystroke dynamics, gait, signature dynamics. Example: banks checking typing rhythm.
- Physiological is generally more accurate; behavioural is cheaper/continuous but has more false rejections.
- Biggest privacy risk versus passwords: a biometric **cannot be changed or revoked** once the template is stolen (you can reset a password, not your fingerprint). Templates in a breach expose people for life, and biometrics can be used to track people across systems without consent.

**7.2 2FA vs MFA; real examples; why SMS 2FA is weaker than hardware tokens**
- 2FA = exactly **two different** factors. Example: ATM card (have) + PIN (know); Gmail password + SMS code.
- MFA = **two or more** factors; 2FA is a subset of MFA. Example: corporate VPN login with password + authenticator push + fingerprint; bank app with PIN + device binding + biometric.
- Two passwords is **not** 2FA (same factor twice).
- SMS is weaker because: **SIM swapping** (attacker moves your number to their SIM), SS7 interception, malware that reads SMS on the phone, and real-time phishing where the user types the SMS code into a fake site. A **hardware token** (FIDO2/U2F key) holds a private key that never leaves the device and signs a challenge bound to the real website's domain, so it cannot be phished or intercepted.

**7.3 DMZ and two services placed in it**
- A DMZ (perimeter network) is an **isolated network segment between the external firewall (internet) and the internal firewall (LAN)**. Public-facing servers live there so that if one is compromised, the attacker still faces another firewall before reaching the internal network.
- Diagram: Internet → firewall 1 → **DMZ (web, mail, DNS)** → firewall 2 → internal LAN.
- Typical services: **web server**, **email (SMTP) server**, also public DNS, FTP, reverse proxy, VPN gateway.

**7.4 Signature-based vs behaviour-based (heuristic) antivirus; which detects zero-day**
- Signature-based: compares files against a database of **known malware signatures** (hash or byte patterns). Fast, few false positives, but **cannot detect new or modified malware** until the signature database is updated.
- Behaviour/heuristic-based: looks at **what the program does** or suspicious code features (modifying system files, encrypting many files quickly, injecting into processes); can run it in a sandbox. Detects **unknown/zero-day** and polymorphic malware, but gives more false positives.
- **Heuristic/behaviour-based** detection (and EDR) can detect **zero-day** malware; signature-based cannot.
