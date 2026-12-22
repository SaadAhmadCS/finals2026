# Lectures 23 to 26, Cyber Law & Ethics in Pakistan, Standards/Certifications/Laws (from the teacher's slides)

> **Source.** These are the teacher's own slide decks, shared only in the class WhatsApp group (13 to 21 Dec) and read in full on 22 Dec. They replace the guesses in `post-mid-topics.md` wherever the two differ: **go with this file**. Each section follows the slide order. Lab Assignment 4 is solved in `../05-lab-final-prep.md`.

**Lists the teacher uses that differ from the textbook versions in `post-mid-topics.md`:**
- Lecture 25 "levels of cyber security" = **six layers: Physical, Network, Host, Application, Data, User (human)**. Not strategic/tactical/operational.
- Lecture 25 risk process = **identification → assessment → treatment → monitoring**; treatment = **Avoid, Reduce, Transfer, Accept**; Risk = **Threat × Vulnerability × Impact**.
- Lecture 24 "management models" = **CIA triad, risk management model, defense in depth, Zero Trust, NIST CSF, ISO/IEC 27001, access control models (DAC/MAC/RBAC), incident response model (Preparation, Detection, Containment, Recovery), security governance model**.
- Lecture 26 investigation process = **Identification, Preservation, Collection, Examination, Analysis, Presentation** (6 steps).
- PECA 2016 penalties are in the "Cyber Law & Ethics in Pakistan" section below (table).


---

## Lecture 23: Cryptography Fundamentals — History, Types, Applications & Protocols (30 slides, CYC205)
Objectives: cryptography basics; history and evolution; identify schemes; real-world applications; encryption protocols.
- What: technique to secure communication; converts plaintext -> ciphertext; ensures confidentiality, integrity, authentication.
- Key terms: plaintext, ciphertext, encryption, decryption, key.
- Goals: confidentiality, integrity, authentication, non-repudiation.
- History, ancient era: Egyptian hieroglyphics, Spartan scytale, Julius Caesar cipher. Caesar: shift letters by a fixed number (A -> D, shift 3); simple but insecure.
- Middle ages: monoalphabetic substitution; frequency analysis introduced; Arab mathematicians' contributions.
- Modern (WWI & WWII): Enigma machine; codebreaking by Alan Turing; beginning of machine cryptography.
- Digital era: computers revolutionized encryption; modern algorithms; rise of internet security.
- Types: symmetric key, asymmetric key, hash functions.
- Symmetric: same key for encryption and decryption; fast and efficient. Examples AES, DES, Blowfish. Advantages: fast processing, suitable for large data. Limitations: key distribution problem; less secure for communication.
- Asymmetric: two keys, public & private; public key -> encryption, private key -> decryption. Examples RSA, Diffie-Hellman, ECC. Advantages: secure key exchange; enables digital signatures. Limitations: slower than symmetric; computationally expensive.
- Hash functions: one-way, no decryption, used for integrity. Examples: MD5 (insecure now), SHA-1 (deprecated), SHA-256 (secure).
- Encryption applications: secure communication (WhatsApp, email), online banking, e-commerce. Daily life: ATM transactions, Wi-Fi security, password protection.
- Data security types: data at rest, data in transit, data in use.
- Encryption protocols = rules for secure communication; define how encryption is applied. SSL/TLS: secures web communication, used in HTTPS, provides encryption + authentication. HTTPS = HTTP + SSL/TLS (secure browsing, online payments). Others: IPsec (VPN security), SSH (secure remote login), PGP (email encryption).
- Challenges: key management, quantum computing threats, human errors.
- Summary: cryptography essential; evolved from simple to complex; used in almost every digital system.

---

## Lecture 24 (CLO-4): Digital Security Mistakes & Management Models (34 slides)
Topics: management of cyber security; digital security mistakes & management models. Objectives: identify common digital security mistakes; understand cybersecurity management models; apply best practices in real-world scenarios.
- Cybersecurity management = process of protecting digital assets using policies, tools and strategies. Importance: prevents data breaches and financial loss; ensures business continuity.
Part 1: Digital security mistakes
- Human factor: humans are the weakest link.
- Weak passwords (simple/reused -> compromise); no MFA (single-layer security increases unauthorized-access risk); ignoring software updates (unpatched systems vulnerable); lack of phishing awareness (users fall for fake emails and links); poor access control (excessive privileges increase insider threats); lack of backup strategy (no backups = permanent data loss after attacks); misconfigured systems (open ports, default settings); no security policies (inconsistent practices); ignoring security logs (attacks go unnoticed without monitoring); use of unauthorized software (shadow IT introduces vulnerabilities).
Part 2: Cybersecurity management models (security model = framework for implementing and managing security controls)
- CIA triad (confidentiality, integrity, availability); risk management model (identify, assess, mitigate risks); defense in depth (multiple layers of controls); Zero Trust ("never trust, always verify"); NIST CSF (Identify, Protect, Detect, Respond, Recover); ISO/IEC 27001 (international standard for information security management); access control models (DAC, MAC, RBAC for permission management); incident response model (Preparation, Detection, Containment, Recovery); security governance model (policies, compliance, leadership involvement).
Part 3: Best practices & implementation
- Strong authentication (complex passwords + MFA); regular updates & patch management; security awareness training; monitoring & logging (SIEM for real-time detection).
- Conclusion: avoid mistakes + apply models = strong security posture.

---

## Lecture 25: Cyber Security Levels & Risk Management (40 slides)
Objectives: understand security layers (defense-in-depth); learn the risk management process; perform risk assessment; apply risk mitigation strategies.
PART 1: Levels of cyber security model
- Cyber security model: structured approach to protect systems; based on the defense-in-depth principle; multiple layers reduce attack success.
- Why multi-layer: no single control is perfect; attackers who bypass one layer are stopped by another; improves detection + response.
- Six levels: Physical, Network, Host, Application, Data, User (human layer).
- Layer 1 Physical: protect hardware and facilities; e.g. CCTV, biometric systems (iris scan), access cards, locks. Risks: theft of devices, unauthorized access, hardware tampering.
- Layer 2 Network: protect data in transit; tools firewalls, IDS/IPS, VPN. Threats: DDoS, packet sniffing, MITM.
- Layer 3 Host: protect endpoints (PCs, servers); tools antivirus, EDR/XDR, OS hardening. EDR (Endpoint Detection and Response) = agent on endpoints (laptops, desktops, servers, mobiles, VMs) that continuously monitors process execution, file changes, registry/kernel activity and local network connections, then supports containment (isolating a host), forensic collection and remediation. XDR (Extended D&R) = expands telemetry and correlation beyond endpoints to network traffic/firewalls, identity providers, email gateways, cloud workloads and SaaS, enabling cross-domain attack-path reconstruction and automated playbooks. OS hardening = shrinking the OS attack surface by removing unnecessary features and tightening defaults. Threats: malware (.exe, .scr), unauthorized access, privilege escalation.
- Layer 4 Application: secure software and apps (input validation, secure coding). Threats: SQL injection, XSS, broken authentication.
- Layer 5 Data: protect sensitive data (encryption, data classification). Threats: data breaches, data leakage, insider threats.
- Layer 6 Human: users are the weakest link; risks phishing, social engineering. Controls: security awareness training, strong passwords, MFA.
PART 2: Risk management
- Risk = Threat x Vulnerability x Impact; possibility of damage or loss.
- Risk management: process to identify, analyze and reduce risks. Process: risk identification -> risk assessment -> risk treatment -> risk monitoring.
- Risk types: Operational (loss from inadequate/failed internal processes, people, systems or external events; e.g. downtime, supply chain disruption, human error); Financial (direct monetary loss, revenue decline, unexpected costs e.g. fines, incident response, ransomware payments, fraud, market fluctuation); Cyber (loss/disruption/damage to systems, data, infrastructure from cyberattacks, malware, unauthorized access, vulnerabilities); Reputational (damage to public standing, customer trust, stakeholder confidence, often after a publicized breach/outage/ethical failure -> lost business, lower market value).
PART 3: Risk assessment = identifying and evaluating risks.
- Steps: identify assets (hardware, software, sensitive data, IP, network infrastructure, personnel); identify threats (cybercriminals, malware, insider threats, human error, natural disasters); identify vulnerabilities (unpatched OS, weak passwords, misconfigurations); analyze impact (financial loss, operational downtime, reputational damage if exploited).
- Types: qualitative (High/Medium/Low) and quantitative (numeric values).
- Risk matrix: combines likelihood and impact; e.g. high likelihood + high impact = critical risk.
- Example scenario: asset = database; threat = hacker attack; vulnerability = weak password; impact = data breach.
PART 4: Risk mitigation = reducing risk to an acceptable level.
- Treatment strategies: Avoid, Reduce, Transfer, Accept. Examples: install firewall -> reduce; cyber insurance -> transfer; stop the risky system -> avoid.
- Control types: administrative (policies), technical (firewalls, encryption), physical (locks, CCTV).
PART 5: Risk evaluation & monitoring
- Evaluation: compare risk against the acceptable level; decide action priority.
- Continuous monitoring: log analysis (SIEM), vulnerability scanning, incident response. Importance: detect attacks early, improve security posture.
Summary: layered defense; risk management is continuous; assessment identifies risks; mitigation reduces impact.
Discussion questions: why is the human layer weakest? difference between risk assessment and mitigation? real-world example of risk transfer?

---

## Lecture 26 (CLO-5): Cyber Investigators
Title: Cyber Investigators: Examining Cyber Crime, Cyber Crime Scene Processing, and Obstacles to Evidence.
Learning objectives: define cyber crime and cyber investigation ... identify evidence challenges.
- Intro to cyber crime: illegal activities using computers or networks; includes hacking, phishing, malware, fraud.
- Types: unauthorized access, ransomware, social engineering, identity theft, cyber stalking.
- Cyber investigators: collect and analyze digital evidence; support legal investigations; prepare forensic reports.
- Skills: networking, digital forensics, malware analysis, incident response, legal awareness.
- Cyber investigation process (6): Identification, Preservation, Collection, Examination, Analysis, Presentation.
- Cyber crime scene: location containing digital evidence; includes computers, mobiles, cloud, IoT devices.
- Physical vs digital crime scene: physical = fingerprints, weapons; digital = logs, malware, browser history.
- Digital evidence: emails, chat messages, system logs, USB drives, cloud accounts.
- Characteristics of digital evidence: fragile, easy to duplicate, time-sensitive, requires careful handling.
- Crime scene processing: identify evidence; collect and preserve evidence; avoid contamination.
- First responder responsibilities: secure scene, document devices, prevent unauthorized access.
- Securing the scene: restrict access, photograph devices, record system status.
- Documentation: photos and diagrams, record timestamps, maintain activity logs.
- Chain of custody: tracks evidence handling; maintains authenticity and integrity.
- Evidence collection techniques: bit-by-bit imaging, live acquisition, network capture.
- Live vs dead acquisition: live captures RAM; dead analyzes powered-off systems.
- Volatile vs non-volatile: volatile = RAM, processes; non-volatile = disks, USB storage.
- Forensic imaging: exact storage copy; uses hashing for verification.
- Role of hashing: MD5, SHA-1, SHA-256; verifies evidence integrity.
- Analysis: recover deleted files, analyze logs, timeline analysis.
- Network forensics: analyze packets and logs; tools Wireshark, Zeek, Snort.
- Mobile forensics: calls, SMS, apps; challenges encryption and remote wiping.
- Cloud forensics: multi-tenant issues, jurisdiction challenges, limited investigator access.
- Obstacles to digital evidence: encryption, data deletion, huge data volumes, anonymous networks.
- Anti-forensics: log deletion, steganography (hiding secret info inside an ordinary file/image/video so no one suspects a hidden payload; unlike encryption, which scrambles data, steganography hides the existence of the communication), VPNs, malware obfuscation.
- Legal and ethical issues: privacy laws, search warrants, evidence admissibility.
- Real-world example: ransomware incident investigation steps; log analysis and malware tracing.
- Conclusion: digital forensics is essential; proper evidence handling ensures successful investigations.

---

## Cyber Law & Ethics in Pakistan (9 slides)
Subtitle: Legal frameworks, PECA 2016 & 2025 amendments, offenses, and ethical hacking rules of engagement.
Overview: (1) core legal framework: PECA 2016, ETO 2002, National Cyber Security Policy 2021; (2) 2025 amendments: NCCIA, social media regulation, Section 26A; (3) offenses & penalties under PECA 2016 Sections 3-24; (4) cyber ethics: lawful hacking, Rules of Engagement (RoE), constitutional tensions.

Core framework:
- PECA 2016 (Prevention of Electronic Crimes Act, main statute): Pakistan's primary law for digital offenses; criminalizes unauthorized access, data tampering, electronic fraud, identity theft, spoofing, cyberstalking; addresses attacks on critical information infrastructure.
- PECA (Amendment) Act 2025: passed January 2025 to modernize enforcement; established the National Cyber Crime Investigation Agency (NCCIA); introduced Section 26A penalizing false or fake information.
- Electronic Transactions Ordinance (ETO) 2002: foundational statute for e-commerce and digital documentation; legal recognition to electronic documents and digital signatures; criminalizes unlawful access to protected information systems.
- National Cyber Security Policy 2021: strategic policy defending national critical infrastructure; promotes public-private coordination; guides institutional readiness and cyber-resilience standards.

Key offenses & penalties under PECA 2016 (slide table, "maximum penalty (typical)"):
| Offense | Section | Max penalty |
| Unauthorized access to system or data | 3 | up to 3 months and/or PKR 50,000 |
| Unauthorized copying/transmission of data | 4 | imprisonment and/or fine as determined by court |
| Interference with information system or data | 5 | up to 2 years and/or PKR 500,000 |
| Critical infrastructure attacks | 6-8 | up to 7 years and/or PKR 10 million |
| Unauthorized use of identity information | 16 | up to 3 years and/or PKR 5 million |
| Cyberstalking & harassment | 24 | up to 3 years and/or PKR 1 million (higher if minor) |
Note: offenses involving critical infrastructure, terrorism or minors carry heavier sentences.

PECA (Amendment) Act 2025 highlights: enacted January 2025; restructures enforcement and expands online content regulation.
- NCCIA establishment: dedicated federal agency for investigating cyber offenses.
- Social media regulation: new regulatory structures for platforms; expanded compliance and content-moderation mandates.
- Section 26A (fake news): penalties for disseminating false or fake information; debate on verification standards and speech rights.

Cyber ethics & lawful hacking. Golden rule: ethical hacking is legal in Pakistan ONLY with explicit, prior written authorization.
- Authorized/ethical testing: signed engagement letter or written permission; confined to defined IP ranges, domains and testing windows; personal virtual labs or authorized platforms (TryHackMe, Hack The Box); vulnerabilities disclosed confidentially to the owner.
- Unauthorized/illegal: port scanning, probing or exploiting without permission (= cybercrime under PECA Sections 3-5 regardless of intent); testing live third-party networks, university portals, public Wi-Fi; publicly disclosing vulnerabilities or retaining exposed data.

Rules of Engagement: (1) written scope & authorization (engagement letter: exact IP ranges, domains, testing windows, emergency contacts); (2) respecting boundaries (testing outside scope, even if found from an in-scope target = unauthorized access); (3) responsible disclosure & privacy (stop on unauthorized data, handle confidentially, report privately); (4) bug bounty compliance (lawful only within the program's published policy).

Ongoing ethical & constitutional debates: freedom of expression (Section 26A vs protected speech; broad content-removal powers); due process (judicial oversight of investigations and takedowns; clear statutory definitions); right to privacy (protect personal data from surveillance; align with comprehensive data-protection standards).

Key takeaways: know the law (PECA 2016 amended 2025 + ETO 2002 are the backbone); permission first (written RoE; practice only in legal labs); balance security & rights (privacy, integrity, responsible disclosure).

---

## Cyber Security Standards, Certifications & Laws (30 slides)
Info security governance & compliance. Topics: standards & procedures, security evaluation, legal & professional issues, policy frameworks (SPFs), FISMA, COBIT, ISO/IEC 27001, HIPAA.
Part I: governance, evaluation & law — standards & procedures (hierarchy of policies, standards, baselines, guidelines, procedures); security evaluation (Common Criteria ISO 15408, EAL levels, product assurance); legal & professional issues (cybercrime laws, liability, IP, ethical codes); policy frameworks (structure and lifecycle of InfoSec Policy Frameworks).
Part II: FISMA (federal infosec mandates, FIPS, NIST RMF); COBIT (IT governance, business alignment, control objectives); ISO/IEC 27001 (international ISMS standard, PDCA cycle, Annex A controls); HIPAA (healthcare data privacy, security rules, breach notification).

### Module 01: Standards, procedures & security evaluation
Slide 4 — documentation hierarchy:
- Policies (mandatory): high-level statements from senior management defining strategic security goals and acceptable risk.
- Standards (mandatory): specific uniform rules specifying technologies, configurations or methodologies required to enforce policy.
- Baselines (mandatory): minimum acceptable security configurations (e.g. CIS Benchmarks) applied to systems and networks.
- Guidelines (ADVISORY): recommended best practices, flexible advice when no strict standard applies.
- Procedures (mandatory): step-by-step operational instructions on exactly how to execute tasks securely.
- Takeaway: policies state WHAT must be done; standards define WITH WHAT; procedures explain HOW.
Slide 5 — standards bodies:
- International/industry: ISO/IEC (ISO/IEC 27000 family for ISMS); IEEE (802.1X, 802.11i); IETF (TLS, IPsec, OAuth RFCs); PCI SSC (PCI DSS).
- National/government: NIST (US; SP 800 series, FIPS, NIST CSF); ENISA (EU; guidance, certification schemes, threat reports); BSI (Germany) & NCSC (UK) (national baseline catalogs, technical assurance); CIS (consensus secure configuration benchmarks and CIS Controls).
Slide 6 — designing effective procedures: repeatable execution (no ambiguity in routine admin e.g. onboarding and high-stress incidents); clear scope & roles (target systems, prerequisites, responsible personnel, escalation paths); verification & auditability (checkpoints and logging so auditors can verify); lifecycle maintenance (scheduled reviews, update when systems/threats/policies change); incident playbooks (containment, eradication, recovery). Takeaway: procedures bridge compliance requirements and daily technical operations.
Slide 7 — security evaluation concepts: purpose = independent objective verification that a product/system meets claimed security properties; history = US DoD TCSEC (Orange Book) and European ITSEC; Target of Evaluation (TOE) = the specific hardware/firmware/software boundary being tested; Protection Profile (PP) = implementation-independent set of security requirements for a product category (e.g. firewalls); Security Target (ST) = a vendor's specific claims and architecture mapped to a PP. Takeaway: evaluation shifts trust from vendor marketing to repeatable third-party lab testing.
Slide 8 — Common Criteria (ISO/IEC 15408) & EAL:
- Components: Functional requirements (SFRs) = what security features the product provides (encryption, access control, audit); Assurance requirements (SARs) = rigor of testing and design review used to verify them; Mutual recognition (CCRA) = certified in one member nation, recognized across 30+ countries.
- EAL 1-7: EAL1 functionally tested, EAL2 structurally tested (basic design docs); EAL3 methodically tested and checked, EAL4 methodically designed, tested and reviewed; EAL5 semi-formally designed ... EAL7 formally verified design and tested (high-assurance defense).
Slide 9 — crypto & system certification programs: FIPS 140-3 (US/Canada standard validating cryptographic modules, security Levels 1-4); Certification vs Accreditation (certification = technical evaluation of controls; accreditation/ATO = formal management approval to operate); SOC 2 Type I vs Type II (audits service organizations against Trust Services Criteria: Security, Availability, Confidentiality, Privacy, Processing Integrity; Type I = design at a point in time, Type II = operating effectiveness over a period — standard meaning, not on slide); FedRAMP (US federal program for security assessment, authorization and continuous monitoring of cloud services); continuous assurance (shift from point-in-time certification to automated ongoing control telemetry).

### Module 02: Legal, regulatory & professional issues (cyber law, forensics, IP, privacy, ethics)
Slide 11 — legal systems: Criminal law (offenses against society prosecuted by the state, e.g. hacking, ransomware, identity theft; fines or imprisonment); Civil (tort) law (disputes between private parties seeking damages for negligence, breach of contract, data exposure); Administrative/regulatory law (rules issued by agencies e.g. FTC, HHS, SEC). Practitioner principles: Due care (acting responsibly to protect assets as a reasonable prudent organization would); Due diligence (ongoing effort to investigate, monitor and maintain controls so due care stays effective); Jurisdiction & cross-border data (cloud spans countries -> conflicting obligations).
Slide 12 — key laws: CFAA (primary US federal anti-hacking statute, unauthorized access to protected computers); ECPA (government and third-party interception of wire, oral, electronic communications); GDPR (EU; strict consent, data-subject rights, extraterritorial enforcement); GLBA (financial institutions explain info-sharing and safeguard customer data); breach notification laws (timely disclosure to individuals and regulators).
Slide 13 — IP: copyright (original expression: source code, docs, media); patents (novel inventions, crypto mechanisms, processes); trade secrets (formulas, algorithms, customer lists via NDAs and access control); trademarks (brand names, logos, domains vs spoofing and cybersquatting). Forensics & admissibility: chain of custody (chronological record of who collected, handled, transferred, analyzed); order of volatility (CPU registers, RAM, network connections before disk); cryptographic hashing (SHA-256 at collection proves integrity); legal hold (suspend routine deletion when litigation/investigation is anticipated).
Slide 14 — ethics & certifications: ISC2 Code of Ethics (protect society, common good, public trust; act honorably, honestly, justly, responsibly, legally); ISACA Code (appropriate standards, objectivity, due diligence, confidentiality); authorized testing boundaries (written authorization/RoE); coordinated vulnerability disclosure (report privately to vendor first); certifications: CISSP (security leadership), CISM (governance), CISA (auditing), CEH/OSCP (offensive testing), Security+ (foundations).

### Module 03: Information Security Policy Frameworks (SPFs)
Slide 16 — SPF = structured cohesive collection of policies, standards and governance mappings aligning security with business goals. Enterprise InfoSec Policy (EISP): strategic direction, assigns security roles, defines overall risk appetite. Issue-Specific Security Policies (ISSP): specific technologies/behaviors (acceptable use, remote work, BYOD, AI usage, email). System-Specific Security Policies (SysSP): technical rules and ACLs for individual servers, databases, firewalls. Common industry frameworks: NIST CSF, ISO/IEC 27001/27002, CIS Critical Security Controls, COBIT. Takeaway: an SPF translates executive risk tolerance into enforceable rules across every layer of IT.
Slide 17 — policy development lifecycle: (1) risk & regulatory assessment; (2) drafting & stakeholder review (IT, Legal, HR, business); (3) executive approval & publication (C-suite sign-off, central repository); (4) awareness & enforcement (train, record acknowledgments, monitor); (5) periodic review & retirement (audit annually, update/retire). NIST CSF 2.0 core functions: Govern (GV) risk strategy, expectations, policy; Identify (ID) assets, suppliers, risks; Protect (PR) safeguards for identity, data, platform, infrastructure; Detect (DE) find and analyze attacks; Respond (RS) & Recover (RC) act on incidents and restore assets.

### Module 04: FISMA & COBIT
Slide 19 — FISMA (Federal Information Security Modernization Act): enacted 2002 (E-Government Act), modernized 2014; applies to all US federal agencies, state agencies administering federal programs, and federal contractors; agencies need annual security program reviews, inventory of information systems, continuous monitoring; OMB oversees compliance, NIST develops mandatory FIPS and SP 800 guidelines; key mandatory standards FIPS 199 (security categorization), FIPS 200 (minimum security requirements), NIST SP 800-53 (security controls). Takeaway: from checklist compliance to continuous risk-based authorization.
Slide 20 — FISMA via NIST SP 800-37 RMF: Step 1 Prepare (context, roles, monitoring strategy); 2 Categorize (FIPS 199: Low/Moderate/High impact on C, I, A); 3 Select (SP 800-53 baseline controls, tailored); 4 Implement (deploy technical/operational/management controls, document in the SSP = System Security Plan); 5 Assess (SP 800-53A independent testing); 6-7 Authorize & Monitor (Authorizing Official grants ATO, then continuous monitoring).
Slide 21 — COBIT (Control Objectives for Information & Related Technologies): developed by ISACA to bridge business goals, technical execution and risk governance; separates board-level Governance (EDM) from executive Management (APO, BAI, DSS, MEA); COBIT 2019 principles: provide stakeholder value, holistic approach, dynamic governance system, tailored to enterprise needs, end-to-end governance; design factors: enterprise strategy, risk profile, threat landscape, compliance requirements, IT role; performance management via CMMI-based capability levels 0-5. Takeaway: ISO 27001 = information security; COBIT governs the entire enterprise IT ecosystem.
Slide 22 — domains: Governance (board): EDM Evaluate, Direct and Monitor (stakeholder needs evaluated, direction set, performance/compliance monitored; focus: benefits realization, risk optimization, resource optimization). Management (executive): APO Align, Plan and Organize (IT strategy, enterprise architecture, budget, HR, risk mgmt); BAI Build, Acquire and Implement (solutions, change management, asset configuration, projects); DSS Deliver, Service and Support (daily ops, service desk, incident response, security controls); MEA Monitor, Evaluate and Assess (internal control assessments, external audits, performance tracking).

### Module 05: ISO/IEC 27001 (benchmark for establishing, implementing, maintaining and continually improving an ISMS)
Slide 24 — leading international standard specifying requirements for an ISMS. Clauses 4-10 (mandatory core): Context of the organization (4), Leadership (5), Planning (6), Support (7), Operation (8), Performance evaluation (9), Improvement (10). Statement of Applicability (SoA): mandatory document listing all Annex A controls, included/excluded, with justification. Risk Treatment Plan (RTP): how risks will be mitigated, accepted, avoided or transferred. Third-party certification: accredited registrars do Stage 1 (documentation) and Stage 2 (implementation) audits for a 3-year certificate.
Slide 25 — PDCA: Plan (clauses 4-6: scope, leadership commitment, risk methodology, objectives); Do (7-8: resources, awareness, execute risk treatment and controls); Check (9: metrics, internal ISMS audits, management reviews); Act (10: corrective actions, continual improvement). ISO/IEC 27001:2022 Annex A = 93 controls in 4 themes: Organizational (37: policies, threat intelligence, supplier relationships, cloud security, incident mgmt); People (8: background screening, terms of employment, awareness training, remote working); Physical (14: perimeters, entry controls, equipment maintenance, clear desk); Technological (34: endpoint security, access management, cryptography, network security, secure coding).

### Module 06: HIPAA (Health Insurance Portability and Accountability Act) — safeguarding PHI
Slide 27 — HIPAA 1996: modernize healthcare admin + national standards to protect patient data. Covered Entities (CEs): providers (hospitals, clinics), health plans (insurers), healthcare clearinghouses transmitting data electronically. Business Associates (BAs): vendors/subcontractors (cloud hosts, billing firms, IT providers) handling PHI. Business Associate Agreements (BAAs): contracts requiring BAs to implement safeguards and report breaches. PHI = individually identifiable health info in any form; ePHI governed by the Security Rule.
Slide 28 — Privacy Rule: all forms of PHI (paper, verbal, electronic) held/transmitted by CEs; permitted uses without authorization for Treatment, Payment, Healthcare Operations (TPO); minimum necessary standard; patient rights (inspect/copy records, request amendments, Notice of Privacy Practices). Breach Notification Rule: breach = impermissible acquisition, access, use or disclosure of unsecured PHI compromising security/privacy; notify individuals in writing without unreasonable delay and no later than 60 days; breaches affecting 500+ residents of a state need immediate notice to HHS and prominent media; encryption safe harbor (properly encrypted ePHI per NIST = 'secured', exempt from breach reporting).
Slide 29 — Security Rule, three pillars: Administrative safeguards (risk analysis/management, security official, workforce training, access authorization, contingency plans); Physical (facility access, workstation use/security, device/media disposal and reuse); Technical (unique user IDs, emergency access, automatic logoff, audit controls, integrity checks, transmission encryption). Required vs Addressable (required must be implemented; addressable implemented or replaced with documented equivalent). Enforcement: HITECH, HHS Office for Civil Rights (OCR), tiered civil monetary penalties, criminal charges for willful neglect.
Slide 30 — comparison:
| Framework/law | Governing body | Primary focus | Scope | Compliance nature |
| FISMA | US Congress / NIST / OMB | federal risk management & system ATO | US federal agencies & contractors | Mandatory (federal law) |
| COBIT | ISACA | enterprise IT governance & business alignment | all industries / global enterprises | Voluntary best practice |
| ISO/IEC 27001 | ISO / IEC | ISMS | global organizations, all sectors | Voluntary / certifiable |
| HIPAA | US Congress / HHS OCR | privacy & protection of PHI | healthcare entities & business associates | Mandatory (federal law) |
Unified strategy: map common controls across ISO 27001, NIST/FISMA, COBIT, HIPAA -> "test once, comply many".
