# Post-mid topics not in the lecture files I could read (syllabus lectures 21 to 30)

> **Update 22 Dec:** the teacher's slides for lectures 23 to 26, Cyber Law and Standards have now been read in full; see [`lectures-23-26-law-standards.md`](lectures-23-26-law-standards.md). Where this file and that one differ, **that file is the teacher's version**. The biggest differences: "levels of cyber security" = the six layers Physical, Network, Host, Application, Data, User; the management models are the list in Lecture 24; PECA penalties are in its law section. This file stays useful for the topics the slides do not cover (ICS, cyber-war law, automation/SCAP).
>
> **Original source note.** The class received lectures 23 to 26, "Cyber Law & Ethics in Pakistan" and "Standards, Certifications & Laws" as PDFs in the WhatsApp group (13 to 21 Dec). I could not open those PDFs. This file is written from the syllabus topic list, the course textbooks' standard content, and what the **Spring 2026 final paper actually asked** (management model, risk, volatile evidence, UN Charter, Budapest Convention, IDMEF, SCAP, Stuxnet, password fatigue). Where the teacher's slides may use different wording or lists (for example the exact six components of the management model), check the slide and go with it. Lines marked **(check slide)** are the ones most likely to differ.

Syllabus order after the mid: 19 Authentication/biometrics, 20 Passwords (both are in `lectures-16-22.md`), **21 Cryptography, 22 Management of cyber security, 23 Levels and risk management, 24 Cyber investigators, 25 ICS, 26 Boundaries, 27 Law restricting cyber war, 28 International and Pakistan cybercrime law, 29 to 30 Automation, SNMP in SCADA, SCAP.**

---

## 1. Cryptography (Lecture 23 in the class numbering)

### 1.1 Terms
- **Plaintext** (readable), **ciphertext** (scrambled), **key** (secret value), **cipher/algorithm** (the method), **encryption** (plain → cipher), **decryption** (cipher → plain).
- **Cryptography** = science of secret writing; **cryptanalysis** = breaking ciphers; **cryptology** = both.
- **Kerckhoffs's principle** (August Kerckhoffs, 1883): a cryptosystem must be secure even if everything about it except the key is public. ("Father of computer security" MCQ.)

### 1.2 Objectives (goals) of cryptography
| Objective | Meaning | Tool |
|---|---|---|
| Confidentiality | Only the intended reader can read it | Encryption (AES, RSA) |
| Integrity | Any change is detected | Hash, MAC/HMAC, digital signature |
| Authentication | Proves who sent it / who you are | Certificates, MAC, signatures |
| **Non-repudiation** | Sender cannot deny sending | **Digital signature** (private key) |

### 1.3 History (MCQ dates)
- ~1900 BC Egyptian non-standard hieroglyphs; ~500 BC **Spartan scytale** (transposition: strip wound on a rod).
- **Caesar cipher** (Julius Caesar): shift each letter by 3 (substitution).
- 9th century **Al-Kindi** invents **frequency analysis** (breaks substitution ciphers).
- 1553/1586 **Vigenère cipher** (polyalphabetic, keyword).
- WWII **Enigma** (German rotor machine), broken at Bletchley Park (Alan Turing).
- 1977 **DES** (56-bit key, US standard; now broken by brute force) → 3DES.
- 1976 **Diffie–Hellman** key exchange (first public-key idea). 1977 **RSA** (Rivest, Shamir, Adleman).
- 1985 ECC proposed; 1991 **PGP** (Phil Zimmermann); 1995 SSL → TLS.
- 2001 **AES** (Rijndael, by Daemen and Rijmen) replaces DES: 128-bit block, 128/192/256-bit keys.

### 1.4 Types of cryptography schemes (3)
1. **Symmetric (secret-key)**: one shared key for both encryption and decryption. Fast; good for bulk data. Problem: **key distribution** (how do both sides get the key safely?) and n(n−1)/2 keys for n users. Examples: **AES, DES, 3DES, Blowfish, RC4, ChaCha20**.
   - Block ciphers (AES, DES) vs stream ciphers (RC4, ChaCha20).
2. **Asymmetric (public-key)**: key pair; **public key encrypts / private key decrypts**; for signatures, **private key signs / public key verifies**. Slow; solves key distribution; gives non-repudiation. Examples: **RSA, ECC, Diffie–Hellman (key exchange), DSA, ElGamal**. Needs 2n keys for n users.
3. **Hash functions** (one-way, no key): fixed-length digest; any change → completely different hash (**avalanche effect**). Properties: pre-image resistance, second pre-image resistance, **collision resistance**. Examples: **MD5 (128-bit, broken: collisions)**, **SHA-1 (160-bit, broken)**, **SHA-256/SHA-512 (SHA-2)**, SHA-3. Used for integrity and password storage (with **salt**).
- **Hybrid** encryption (used by TLS, PGP): asymmetric crypto exchanges a random symmetric session key; the data is encrypted with the fast symmetric key.

### 1.5 Hashing vs encryption (very common question)
| Hashing | Encryption |
|---|---|
| One-way, cannot be reversed | Two-way, reversible with the key |
| No key | Needs a key |
| Fixed-length output | Output length depends on input |
| Gives integrity | Gives confidentiality |
| e.g. SHA-256, MD5 | e.g. AES, RSA |

### 1.6 Digital signature (process)
1. Sender hashes the message: h = H(M).
2. Sender encrypts h with **sender's private key** → signature.
3. Sends M + signature (and certificate).
4. Receiver decrypts the signature with **sender's public key** → h, computes H(M) again, compares. Match → integrity + authentication + non-repudiation.
- **Digital certificate** (X.509) binds a public key to an identity, signed by a **Certificate Authority (CA)**. The whole system of CAs, certificates and revocation lists = **PKI**.

### 1.7 Encryption applications
HTTPS/online banking, VPNs, full-disk encryption (BitLocker, FileVault, VeraCrypt), end-to-end messaging (WhatsApp/Signal), secure email (PGP, S/MIME), Wi-Fi (WPA2/WPA3), digital signatures for software updates and documents, password storage (hashing), cryptocurrency/blockchain, payment cards (EMV chips).

### 1.8 Encryption protocols
| Protocol | Where | Notes |
|---|---|---|
| **SSL/TLS** | Web (HTTPS, port 443), email | TLS 1.2/1.3 current; SSL is deprecated |
| **IPsec** | Network layer VPNs | AH (integrity/auth) and ESP (encryption); tunnel and transport modes |
| **SSH** | Remote login, port 22 | Replaces Telnet (23, plaintext) |
| **PGP / GPG, S/MIME** | Email and files | Sign + encrypt |
| **WPA2 / WPA3** | Wi-Fi | AES-CCMP; WEP is broken |
| **Kerberos** | Network authentication (Windows AD) | Tickets from a KDC, symmetric keys |
| **SFTP / FTPS** | Secure file transfer | Replace FTP |

---

## 2. Management of cyber security: digital security mistakes, management model (Lecture 24)

### 2.1 Common digital security mistakes (by people and organisations)
- Weak, reused or default passwords; writing passwords down (whiteboards, sticky notes); sharing accounts.
- No MFA; single-factor VPN/remote access.
- Not patching OS/software; running unsupported systems.
- Clicking links/attachments in phishing emails; trusting caller IDs.
- No backups, or backups never tested; backups on the same network (ransomware encrypts them too).
- Misconfigured cloud storage/firewalls; leaving default settings and open ports.
- Not revoking access of leavers/contractors (**de-provisioning failure**); too many admin rights (no least privilege).
- Using public Wi-Fi without VPN; oversharing on social media.
- No logging/monitoring, so breaches go unnoticed; no incident response plan.
- Treating security as an IT-only problem, with no management support or budget.

### 2.2 Cyber security management model, six components (check slide)
The Spring 2026 paper asked for "two of the six components ... one related to leadership/rules and one related to people/behaviour". The usual six-part breakdown is:
1. **Governance / Leadership**: top management commitment, roles (CISO), accountability, budget.
2. **Policies and Standards**: written rules (password policy, acceptable use, access control, BYOD), compliance with laws/standards.
3. **People**: awareness training, security culture, behaviour, HR controls (hiring, leaving).
4. **Processes / Procedures**: risk management, change management, incident response, access provisioning and revocation.
5. **Technology**: firewalls, IDS/IPS, encryption, MFA, DLP, backups.
6. **Monitoring, audit and continuous improvement**: logging, audits, metrics, reviews (Plan-Do-Check-Act cycle).
In the water-utility case: shared password on a whiteboard and unrevoked contractor = failures of **Policy/Governance** (rules) and **People** (behaviour/awareness).

Related ideas worth one line each: **People–Process–Technology** triad; **ISO/IEC 27001** (ISMS standard, PDCA); **NIST Cybersecurity Framework** functions: **Identify, Protect, Detect, Respond, Recover** (CSF 2.0 adds **Govern**).

---

## 3. Levels of cyber security, risk management, assessment and mitigation (Lecture 25)

### 3.1 Levels of cyber security (check slide)
Common ways the "levels" are taught:
- **Organisational levels**: **strategic** (board/senior management: policy, risk appetite), **tactical** (managers: standards, programmes), **operational** (staff/IT: day-to-day controls, monitoring).
- **Maturity levels** (capability): initial/ad hoc → repeatable → defined → managed → optimised.
- **Protection levels** (layers): physical, network, host, application, data (same as defense in depth, Lecture 20).

### 3.2 Risk vocabulary
- **Asset**: anything of value (data, systems, people, reputation).
- **Threat**: potential cause of harm (hacker, malware, flood). **Threat agent/actor**: who carries it out.
- **Vulnerability**: weakness that a threat can exploit (unpatched software, default password).
- **Risk**: likelihood that a threat exploits a vulnerability × impact. Often written **Risk = Threat × Vulnerability × Impact** or **Risk = Probability × Asset value (impact)**.
- **Control / countermeasure / safeguard**: what reduces risk. Types: **preventive, detective, corrective** (also deterrent, recovery, compensating); **administrative, technical, physical**.
- **Residual risk**: risk left after controls. **Risk appetite**: how much risk the organisation will accept.

### 3.3 Risk management process
1. **Identify** assets, threats and vulnerabilities.
2. **Assess / analyse** likelihood and impact (qualitative: High/Medium/Low matrix; quantitative: money).
3. **Evaluate / prioritise** (risk register, heat map).
4. **Treat** (mitigation strategy, below).
5. **Monitor and review** (risks change; repeat).

### 3.4 Risk assessment: qualitative vs quantitative
- **Qualitative**: Low/Medium/High scales, likelihood × impact matrix; quick, subjective.
- **Quantitative**: money values. Formulas:
  - Course formula: **Risk = Probability × Asset value**.
  - **SLE = AV × EF** (Single Loss Expectancy = Asset Value × Exposure Factor, the fraction of the asset lost per incident).
  - **ALE = SLE × ARO** (Annualised Loss Expectancy = SLE × Annual Rate of Occurrence).
  - **Value of a control = ALE(before) − ALE(after) − annual cost of control**. Positive → worth it.
- Worked examples are in `../03-numericals.md`.

### 3.5 Risk mitigation strategies (4, sometimes 5)
| Strategy | Meaning | Example |
|---|---|---|
| **Avoid** | Stop the activity that creates the risk | Don't put the SCADA system on the internet; stop storing card data |
| **Mitigate / limit / reduce** | Apply controls to lower likelihood or impact | Backups, MFA, patching, firewall |
| **Transfer / share** | Move the financial impact to a third party | **Cyber insurance**, outsourcing to a managed provider |
| **Accept** | Live with it (cost of control > expected loss, or low risk) | Accept minor website defacement risk |
| (Deter) | Discourage attackers | Warning banners, legal action |

---

## 4. Cyber investigators (Lecture 26): examining cybercrime, crime scene processing, obstacles to evidence

### 4.1 Digital forensics basics
- **Digital forensics** = identifying, preserving, collecting, analysing and presenting digital evidence so it is **admissible in court**.
- Process: **Identification → Preservation → Collection/Acquisition → Examination/Analysis → Reporting/Presentation**.
- **Locard's exchange principle**: every contact leaves a trace (digital too: logs, metadata).

### 4.2 Processing a cyber crime scene
1. **Secure the scene**; keep unauthorised people away; photograph and document everything (screen, cables, devices).
2. **Live vs dead acquisition**: if the computer is **on**, do **not** switch it off first. Capture **volatile data** following the **order of volatility** (RFC 3227): CPU registers/cache → **RAM** (processes, network connections, encryption keys, logged-in users) → network state → running processes → temporary files → disk → remote logs/backups → archival media.
3. Then power down properly (or pull the plug, depending on policy) and seize media.
4. Make a **bit-by-bit forensic image** using a **write blocker**; compute **hash values (MD5/SHA-256)** of the original and the copy to prove they are identical.
5. Work only on the **copy**, never the original.
6. Keep a **chain of custody** record: who handled the evidence, when, where, why; every transfer signed.
7. Analyse (file recovery, timelines, logs, registry, browser history) with tools like **Autopsy, FTK, EnCase, Volatility** (memory).
8. Write a clear report; be ready to testify.

### 4.3 Obstacles to evidence
- **Volatility**: RAM evidence lost when power is cut (the water-utility mistake).
- **Encryption** (full-disk, encrypted messaging) and passwords.
- **Anonymity**: Tor, VPNs, proxies, compromised third-party machines, crypto payments → **attribution** problem.
- **Jurisdiction**: attacker, servers and victim in different countries; slow mutual legal assistance.
- **Anti-forensics**: log deletion, wiping, timestamp changes, steganography, fileless malware.
- **Volume** of data, cloud storage (provider holds it), IoT variety.
- **Contamination** and broken chain of custody → evidence ruled inadmissible.
- Lack of trained investigators and tools; legal limits on search and privacy.

---

## 5. Cyber security and Industrial Control Systems (ICS) (syllabus lectures 25 and 26)

### 5.1 Terms
- **ICS**: computers that control physical processes (water, power, oil and gas, factories).
- **SCADA** (Supervisory Control And Data Acquisition): monitors and controls geographically spread plants.
- **PLC** (Programmable Logic Controller): rugged computer that opens valves, runs motors.
- **RTU** (Remote Terminal Unit), **HMI** (Human-Machine Interface: operator screen), **DCS** (Distributed Control System), **historian** (process data database).
- **OT** (Operational Technology) vs **IT**: OT puts **availability and safety first** (C-I-A priority is reversed: A-I-C).
- ICS protocols: **Modbus** (TCP port 502), **DNP3**, Profibus/Profinet, OPC: designed for closed networks with **no authentication or encryption**.

### 5.2 Vulnerabilities of ICS
- Legacy systems that run for 15 to 30 years; outdated, unsupported OS; **cannot easily be patched** (patching needs downtime).
- Insecure protocols (Modbus, DNP3) send commands in plaintext with no authentication: anyone on the network can send "open valve".
- **Default/hard-coded passwords**, shared accounts.
- IT/OT convergence: ICS connected to corporate networks and the internet; flat networks without segmentation.
- Insecure remote access for vendors (VPN without MFA, TeamViewer).
- Little logging/monitoring or IDS on the OT network; weak physical security at remote sites.
- Supply-chain risks; lack of security awareness among engineers.

### 5.3 Effects of attacks on ICS
- **Physical damage** to equipment (Stuxnet destroyed centrifuges).
- **Safety**: injury or death (chlorine release, explosions); **environmental** damage (sewage spills, chemical leaks).
- Outages of critical services (power, water) → economic loss and public panic; national security impact.
- Examples: **Stuxnet** (2010, Iran's Natanz centrifuges, PLCs, multiple zero-days, first destructive cyber-weapon); **Maroochy Shire** (2000, ex-contractor released sewage in Australia, an insider case); **Ukraine power grid** (2015, BlackEnergy; 2016 Industroyer); **Triton/Trisis** (2017, attacked safety systems in a Saudi petrochemical plant); **Oldsmar, Florida water plant** (2021, attempt to raise sodium hydroxide via remote access); **Colonial Pipeline** (2021, ransomware, fuel shortage).

### 5.4 Protecting ICS
Network **segmentation** (IT/OT DMZ, Purdue model), **defense in depth**, remove default passwords, MFA on remote access, revoke leavers, whitelisting, ICS-aware IDS, secure backups, physical security, incident response plans, standards such as **IEC 62443** and **NIST SP 800-82**.

### 5.5 Boundaries (barriers) to improving cyber security
- **Cost** and limited budgets; security seen as a cost, not an investment.
- **Legacy** systems that cannot be replaced or patched; uptime requirements.
- **Skills shortage**; lack of awareness at management level.
- Usability vs security trade-offs (users resist strict controls → **password fatigue**).
- Complex supply chains; vendors that don't support security.
- Laws lag behind technology; jurisdiction and attribution problems; weak international cooperation.
- Information-sharing reluctance (companies hide breaches).

---

## 6. Legal framework for cyber security (syllabus lectures 27 and 28)

### 6.1 Law restricting cyber war
- **UN Charter Article 2(4)**: states must not use **force** against another state.
- **Article 51**: the **inherent right of self-defence** if an **armed attack** occurs (exception to 2(4)). A cyber operation causing death, injury or physical destruction comparable to a kinetic attack can count as an "armed attack".
- **Chapter VII (Articles 39 to 42)**: the UN Security Council can authorise force (the second exception).
- **Tallinn Manual** (NATO CCD COE, 2013; **Tallinn Manual 2.0**, 2017): experts' view of how existing international law applies to cyber operations. Not a treaty.
- **Jus ad bellum** (when force is allowed) vs **jus in bello / International Humanitarian Law** (how war is fought): **distinction** (civilian vs military targets), **proportionality**, **necessity**, **humanity**.
- Biggest practical obstacle: **attribution** (proving which state is responsible) and proving state control over hackers.

### 6.2 International cybercrime laws
- **Budapest Convention on Cybercrime** (Council of Europe, signed **2001**, in force 2004): **first international treaty** on cybercrime. Harmonises offences (illegal access, illegal interception, data/system interference, misuse of devices, computer fraud/forgery, child abuse material, copyright), procedural powers (preservation and search of data) and **international cooperation** (24/7 contact network, mutual legal assistance). **Pakistan has not signed it.**
- **UN Convention against Cybercrime**: adopted by the UN General Assembly in December 2024 (first UN treaty on cybercrime).
- USA: **Computer Fraud and Abuse Act (CFAA, 1986)** (Morris was the first person convicted under it), HIPAA (health data), ECPA. UK: **Computer Misuse Act 1990**. EU: **GDPR** (2018, data protection; fines up to 4% of global turnover or €20 million). India: IT Act 2000.

### 6.3 Pakistan
- **Electronic Transactions Ordinance (ETO) 2002**: legal recognition of electronic documents and **electronic signatures**; certification providers.
- **Prevention of Electronic Crimes Act (PECA) 2016**: Pakistan's main cybercrime law. Main offences (section numbers are often asked; penalties: check slide):
  - s3 **unauthorised access** to an information system or data; s4 unauthorised copying or transmission of data; s5 **interference** with an information system or data.
  - s6 to s8 the same offences against **critical infrastructure** (higher punishments).
  - s9 glorification of an offence; s10 **cyber terrorism**.
  - s13 **electronic forgery**; s14 **electronic fraud**.
  - s15 making/supplying devices for use in an offence; s16 **unauthorised use of identity information**; s17 unauthorised issuance of SIM cards.
  - s20 offences against the **dignity** of a person; s21 offences against the **modesty** of a person (sexual images); s22 child pornography; s24 **cyber stalking**; s25 **spamming**; s26 **spoofing**.
  - Procedure: designated investigation agency, preservation of data by service providers, warrants for search/seizure, international cooperation, special courts.
- Investigation agency: **FIA Cyber Crime Wing** (NR3C), replaced in **2025** by the **National Cyber Crime Investigation Agency (NCCIA)** under the **PECA (Amendment) Act 2025**, which also added the offence of spreading false/fake information and created a social media regulatory authority.
- **National Cyber Security Policy 2021** (Pakistan); **PTA** regulates telecom/content; **Personal Data Protection Bill** (drafted, not yet law as far as I know).

### 6.4 Ethics (one-line points)
Ethical hacking needs **written permission and a defined scope**; **responsible disclosure** (tell the vendor privately, give time to fix); respect privacy and intellectual property (no piracy); professional codes (ACM, IEEE, (ISC)²).

### 6.5 Security standards and certifications (likely from the "Standards, Certifications & Laws" PDF)
- Standards: **ISO/IEC 27001** (ISMS requirements) and **27002** (controls); **NIST CSF**; **NIST SP 800-53** (controls), SP 800-61 (incident handling); **PCI DSS** (card data); **HIPAA** (US health); **GDPR** (EU privacy); **SOC 2**; **COBIT** (IT governance); **IEC 62443** (ICS); **CIS Controls/Benchmarks**.
- Certifications: **CompTIA Security+** (entry), **CEH** (ethical hacking, EC-Council), **OSCP** (hands-on pentest, Offensive Security), **CISSP** (senior, (ISC)²), **CISM** and **CISA** (management/audit, ISACA), **GIAC** family, CCNA Security.

---

## 7. Cyber security and automation (syllabus lectures 29 and 30)

- **Guidelines for dependable automation**: automate only well-understood, repeatable tasks; keep a human in the loop for high-impact actions; fail safe (if the automation breaks, the system stays secure/safe); log every automated action; test in a staging environment; use authentication between automated components; have a rollback.
- **Honeypot front-end interface**: the decoy's visible "face" (fake login page, fake services/banners) that attracts attackers, while a back-end records and analyses everything they do. Low- vs high-interaction honeypots are in `lectures-16-22.md`.
- **Event monitor**: component (often inside a SIEM) that collects and correlates logs/events from hosts, network devices and sensors in real time and raises alerts. **SIEM** = Security Information and Event Management (Splunk, QRadar, ELK).
- **IDMEF (Intrusion Detection Message Exchange Format)**: **XML-based** standard (RFC 4765) for representing and exchanging IDS alerts between different products.
- **SNMP in SCADA environments**:
  - Simple Network Management Protocol: **manager** polls **agents** on devices; data organised in a **MIB**; agents send **traps** (alerts). Ports **UDP 161** (queries) and **162** (traps).
  - SNMPv1/v2c use **community strings** ("public"/"private") sent in **plaintext**: an attacker who sniffs or guesses them can read or **change** device settings. **SNMPv3** adds authentication and encryption: use v3, change defaults, allow SNMP only from the management station, read-only where possible.
  - In SCADA it is used to monitor the health of routers, switches, RTUs and power supplies.
- **Automatic operation of security controls**: auto-patching, automatic blocking by IPS, auto-quarantine by EDR, scheduled vulnerability scans, **SOAR** (Security Orchestration, Automation and Response) playbooks.
- **SCAP (Security Content Automation Protocol)**: **NIST** suite of specifications that standardise the format and naming of security content so tools can automatically check configurations and vulnerabilities. Components:
  - **CVE** (Common Vulnerabilities and Exposures: IDs for software flaws, e.g. CVE-2016-5195 Dirty COW)
  - **CCE** (Common Configuration Enumeration: IDs for configuration settings)
  - **CPE** (Common Platform Enumeration: names for products/platforms)
  - **CVSS** (Common Vulnerability Scoring System: severity score 0 to 10)
  - **XCCDF** (Extensible Configuration Checklist Description Format: checklists/benchmarks)
  - **OVAL** (Open Vulnerability and Assessment Language: tests of system state)
  - (newer: OCIL, ARF, CCSS, SWID tags)
