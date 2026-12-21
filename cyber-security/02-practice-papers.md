# Practice: two mock finals plus a topic question bank (all with answers)

The mocks follow the Spring 2026 final's layout (see `01-past-final-solved.md`). Attempt them on paper first and time yourself (3 hours each), then check.

---

# Mock Final A

## Q1. MCQs (10)
1. A worm differs from a virus because it: (a) needs a host file (b) **spreads by itself without user action** (c) only infects Macs (d) cannot use networks
2. Which attack type is passive? (a) DoS (b) spoofing (c) **traffic analysis** (d) session hijacking
3. Nmap scan that sends FIN + PSH + URG: (a) NULL (b) **Xmas** (c) ACK (d) Connect
4. Which control mainly protects **integrity**? (a) load balancer (b) **hashing / digital signature** (c) UPS (d) CAPTCHA
5. Which firewall keeps a state table? (a) packet filter (b) **stateful inspection** (c) circuit proxy (d) none
6. Adding random data to a password before hashing defeats: (a) shoulder surfing (b) keylogging (c) **rainbow tables** (d) phishing
7. Cloud model where the customer manages only usage: (a) IaaS (b) PaaS (c) **SaaS** (d) private cloud
8. Encrypting a message with the **receiver's public key** gives: (a) non-repudiation (b) **confidentiality** (c) availability (d) integrity only
9. A disgruntled admin plants code that deletes payroll if his account is removed: (a) salami attack (b) **logic bomb** (c) worm (d) adware
10. Pakistan's main cybercrime law: (a) ETO 2002 (b) **PECA 2016** (c) GDPR (d) CFAA

## Q2. One vulnerability, one threat, one control (15)
1. A university's exam server runs Windows Server 2012 that has not been patched since 2023. A ransomware group exploits a known SMB flaw.
2. A bank's call centre agent resets a customer's password after a caller gives the customer's name and date of birth found on Facebook.
3. Students' marks spreadsheet is shared with "anyone with the link" and the link is posted in a public Telegram group.
4. A shopping site builds its SQL query by joining the user's search text directly into the query string.
5. A hospital's Wi-Fi uses WEP and the same password has not changed for 5 years.

**Answers**
1. Vulnerability: unpatched, end-of-life OS with known SMB flaw. Threat: ransomware encrypting exam data (availability, integrity). Control: patch management / upgrade the OS, block SMB (445) at the firewall, offline backups.
2. Vulnerability: weak identity verification at the help desk (uses public facts). Threat: social engineering / account takeover. Control: verify with OTP to the registered phone or security PIN; staff training on vishing.
3. Vulnerability: over-permissive sharing (no access control). Threat: disclosure and tampering of marks (confidentiality/integrity). Control: share only with named accounts (least privilege), turn off public links, audit sharing settings, view-only.
4. Vulnerability: unvalidated input concatenated into SQL. Threat: **SQL injection** (data theft, login bypass). Control: **prepared/parameterised statements**, input validation, WAF, least-privilege DB account.
5. Vulnerability: broken WEP encryption and an old shared key. Threat: eavesdropping on patient data, unauthorised network access. Control: WPA3/WPA2-Enterprise (802.1X with individual logins), rotate keys, separate guest network.

## Q3. Short answers with examples/diagrams (20)
1. Differentiate **authentication, authorisation and accounting (AAA)** with one example each.
2. Explain the **CIA triad**. Why can't an organisation maximise all three at once?
3. Compare **symmetric and asymmetric encryption** (three differences, one example each). How does TLS use both?
4. Draw and explain a **DMZ** with two firewalls. Where would you put a web server, a mail server and the HR database?

**Answers**
1. Authentication = proving who you are (password + OTP at login). Authorisation = what you are allowed to do (a student can view, not edit, marks). Accounting/auditing = recording what you did (log entry "user 052 downloaded file X at 10:05"), which gives accountability.
2. Confidentiality (only authorised people read), Integrity (data not altered without authorisation), Availability (accessible when needed). Trade-off: more controls (encryption, MFA, strict ACLs) slow access and add failure points (availability); more availability (copies, open access) increases exposure. Example: unplugging a server gives perfect C and I but zero A. Priorities differ: hospital/ICS → availability; bank → integrity; military → confidentiality.
3. Symmetric: one shared key, fast, key-distribution problem (AES, DES). Asymmetric: key pair, slow, solves key distribution, gives digital signatures (RSA, ECC). Key counts: n(n−1)/2 vs 2n. TLS: the client and server use asymmetric crypto (RSA/ECDHE + certificate) to authenticate and agree a symmetric session key, then encrypt the data with AES (hybrid).
4. Internet → Firewall 1 → DMZ → Firewall 2 → internal LAN. Web server and mail server in the **DMZ**; HR database on the **internal LAN** (never in the DMZ). Firewall 1 allows only 80/443/25 to the DMZ; firewall 2 allows only specific DMZ→LAN connections (e.g. web server to an app server), nothing from the internet directly into the LAN.

## Q4. Case study (10)
*A private university uses one shared "admin" account on its student portal. A lecturer's laptop is stolen from a car; it had no disk encryption and the browser had saved the admin password. Two days later, grades of 300 students are changed and the change logs are deleted. IT restores from a backup that is two weeks old. The FIA is called; the officer copies files from the server using a normal USB drive and does not record who touched the server.*
1. Which CIA properties were violated? (2)
2. Name two missing controls on the laptop. (2)
3. Which access-control principle did the shared admin account break, and what would accountability require? (2)
4. Name two forensic mistakes and what should have been done. (2)
5. Which Pakistani law and section(s) apply to changing the grades? (2)

**Answers**
1. Confidentiality (admin credentials and student data exposed), integrity (grades altered, logs deleted), and partly availability (two weeks of data lost on restore).
2. Full-disk encryption (BitLocker), no saved passwords / password manager with master password, MFA on the portal, remote wipe/MDM.
3. Least privilege and individual accountability: each person needs their **own account** with role-based rights (RBAC) and logged actions; a shared account makes it impossible to trace who did what. Logs should go to a separate, tamper-proof log server (with hashes).
4. (i) No forensic image with a **write blocker** and **hash** verification; copying files changes metadata and is not a full image. (ii) No **chain of custody** record. Also no capture of volatile data. Correct: image the disk with a write blocker, hash the original and the image, document every handling step.
5. **PECA 2016**: s3 unauthorised access to an information system, s5 interference with data/information system (altering grades), s13 electronic forgery (altering records); s16 unauthorised use of identity information may also apply.

## Q5. One-word answers (15)
1. Attack that redirects users by corrupting DNS caches. → **DNS spoofing / DNS cache poisoning**
2. Malware that hides its presence and keeps root access. → **Rootkit**
3. Testing that analyses source code without running it. → **SAST**
4. A decoy system to lure attackers. → **Honeypot**
5. Attack using leaked username/password pairs on many sites. → **Credential stuffing**
6. Security model: "never trust, always verify". → **Zero Trust**
7. Access model where the owner decides permissions. → **DAC**
8. Firewall rule that silently discards packets. → **Drop**
9. Protocol suite that secures network-layer VPNs. → **IPsec**
10. Records who handled evidence and when. → **Chain of custody**
11. Score from 0 to 10 for vulnerability severity. → **CVSS**
12. First known malware (1971). → **Creeper**
13. Stealing tiny amounts from many accounts. → **Salami attack**
14. Biometric point where FAR = FRR. → **CER (crossover error rate)**
15. Data being processed in RAM. → **Data in use**

## Q6. Numerical (10)
A company's customer database is worth $2,000,000. Each breach destroys 40% of its value. Breaches are expected once every 4 years. A DLP and encryption package costs $120,000 per year and would reduce breaches to once every 20 years.
1. SLE, ARO and ALE before the control. 2. ALE after. 3. Is the control worth it? Which strategy is this?

**Answer**
1. SLE = 2,000,000 × 0.4 = **$800,000**; ARO = 1/4 = **0.25**; ALE = 800,000 × 0.25 = **$200,000/year**.
2. ARO after = 1/20 = 0.05 → ALE = 800,000 × 0.05 = **$40,000/year**.
3. Reduction = 200,000 − 40,000 = $160,000 > cost $120,000 → net saving **$40,000/year**: worth it. Strategy: **mitigate (limit/reduce)**. Residual risk $40,000/year could be **transferred** with insurance.

## Q7. Long answers (any 2 of 4) (20)
1. Explain the seven stages of the **Cyber Kill Chain** and one defence at each stage.
2. Compare **IDS and IPS**; explain signature vs anomaly detection; where would you place a NIDS?
3. Explain **SQL injection** types (in-band, blind, out-of-band) and four prevention techniques.
4. Explain **privilege escalation** (vertical vs horizontal) with techniques and mitigations.

**Answer outlines**
1. Reconnaissance (limit public info, monitor scans) → Weaponization (threat intelligence, patching) → Delivery (email filter, user training, web filter) → Exploitation (patch, EDR, least privilege) → Installation (application whitelisting, EDR) → Command & Control (egress filtering, DNS monitoring, IPS) → Actions on objectives (DLP, encryption, segmentation, backups). Breaking any one stage stops the attack.
2. IDS detects and **alerts** (passive, often on a span/mirror port); IPS sits **inline** and **blocks** (drops packets, resets connections). Signature (misuse): matches known patterns, few false positives, misses zero-days. Anomaly: learns normal behaviour, catches new attacks (DoS, scans, worms), more false positives. Place a NIDS behind the perimeter firewall, in the DMZ and at internal segments with critical servers; HIDS on critical hosts.
3. In-band (error-based, union-based, results shown on the page), inferential/blind (boolean-based true/false page differences; time-based delays), out-of-band (data sent through DNS/HTTP to the attacker). Login bypass example `' OR '1'='1' --`. Prevention: parameterised queries/prepared statements, input validation (allow-lists), stored procedures, least-privilege DB accounts, WAF, error messages hidden from users.
4. Vertical = user → admin/root (higher privilege); horizontal = same level, another user's data (changing user_id in a URL, stolen session ID). Techniques: credential dumping (LSASS, SAM; Mimikatz, pass-the-hash), token manipulation, kernel exploits (Dirty COW), misconfigurations (SUID binaries, writable system files, services as SYSTEM, default credentials). Mitigation: patch management, secure configuration/hardening, least privilege, Privileged Access Management, MFA for admins, monitoring with SIEM/UEBA, proper server-side authorisation checks.

---

# Mock Final B (shorter answers)

## Q1 MCQs
1. Brain virus (1986) was created in: **Pakistan** (Lahore).
2. Malware that runs only in memory: **fileless malware**.
3. TCP handshake order: **SYN → SYN-ACK → ACK**.
4. Port for SSH: **22**; HTTPS: **443**; DNS: **53**; Modbus: **502**.
5. Email bombing by subscribing the victim to many lists: **list linking**.
6. Biometric that is behavioural: **gait / keystroke dynamics / voice**.
7. Hash function now considered broken for signatures: **MD5** (also SHA-1).
8. A firewall at Layer 7 that inspects HTTP for SQLi/XSS: **WAF**.
9. Which XSS never reaches the server: **DOM-based**.
10. Risk strategy "buy insurance": **transfer**.

## Q2 Vulnerability / threat / control
1. *An employee uses "Summer2024!" for email, VPN and a gaming site; the gaming site is breached.* Vuln: password reuse, no MFA. Threat: credential stuffing → VPN takeover. Control: MFA, password manager, breached-password checks.
2. *A web form lets users upload profile pictures but does not check file type; an attacker uploads a .php file.* Vuln: unrestricted file upload. Threat: remote code execution / web shell. Control: allow-list extensions and MIME types, store uploads outside the web root, rename files, scan with AV.
3. *CCTV cameras in a mall still use the factory password "admin/admin" and are reachable from the internet.* Vuln: default credentials + internet exposure. Threat: botnet recruitment (Mirai-style), spying. Control: change defaults, firmware updates, put cameras on an isolated VLAN behind a firewall/VPN.
4. *A company's only backup is a USB disk permanently attached to the file server.* Vuln: online backup on the same system. Threat: ransomware encrypts both. Control: 3-2-1 backups (3 copies, 2 media, 1 offsite/offline), test restores.
5. *A contractor's VPN account remains active six months after the contract ended.* Vuln: no de-provisioning. Threat: former contractor or anyone with the stolen credentials gets in. Control: identity lifecycle management (automatic revoke on contract end), periodic access reviews.

## Q3 Short
1. **Packet sniffing vs traffic analysis**: sniffing reads packet **contents** (e.g. plaintext passwords); traffic analysis studies **patterns/metadata** (who talks to whom, when, how much) even if content is encrypted. Both passive.
2. **Stored vs reflected XSS**: stored is saved on the server (comment box) and hits every visitor; reflected comes back in the response to a crafted link and hits only the victim who clicks.
3. **Three data states and a control for each**: at rest → disk/database encryption (BitLocker, TDE); in transit → TLS/VPN; in use → access control, memory protection, secure enclaves, screen locks.
4. **IaaS/PaaS/SaaS with examples and who secures what**: IaaS (AWS EC2: customer secures OS, apps, data), PaaS (Heroku/App Engine: customer secures app code and data), SaaS (Microsoft 365: customer secures accounts, access and data use). Shared responsibility model: the provider always secures the physical datacentre.

## Q5 One-word
SYN flood target layer → **Transport (L4)**; MAC address length → **48 bits**; first website address → **info.cern.ch**; first email sender → **Ray Tomlinson (1971)**; term "virus" coined by → **Fred Cohen (1983)**; Linux special permission running as owner → **SUID**; Windows process holding credentials → **LSASS**; tool for credential dumping → **Mimikatz**; temporary tokens replacing card numbers → **tokenization**; hiding real data in test systems → **data masking**; ICS operator screen → **HMI**; controller that opens valves → **PLC**; UN Charter article for self-defence → **Article 51**; first international cybercrime treaty → **Budapest Convention (2001)**; XML IDS alert format → **IDMEF**.

## Q6 Numerical
Asset $800,000; probability 15%/year; control costs $150,000/year. Risk = 0.15 × 800,000 = **$120,000/year**. Control costs more than the expected loss → **accept** the risk or **transfer** it (insurance cheaper than $120,000), or find a cheaper control. Do not spend $150,000 to protect against $120,000.

---

# Topic question bank (short answers)

### Unit 1: Introduction, data, CIA, motivations, cyber crimes
1. **Define cyber security.** Protecting systems, networks and data from attacks, unauthorised access and damage, so that confidentiality, integrity and availability are kept.
2. **Personal vs organisational data (3 differences).** Belongs to an individual vs to an organisation; privacy-focused vs business-focused; protected by privacy law vs by regulation/contracts; leak harms a person (identity theft) vs harms a business (fines, lost trust).
3. **Types of personal data.** Identifiable (name, CNIC), sensitive (health, biometric, financial), behavioural (browsing history, location).
4. **What is a security breach? Causes?** Unauthorised access where data is stolen, leaked or altered, or CIA is compromised. Causes: weak passwords, phishing, malware/ransomware, insider threats, misconfigured systems.
5. **Authenticity vs accountability.** Authenticity = the user/data is genuine (certificates, digital signatures). Accountability = actions can be traced to a specific user (logs, audit trails, user IDs).
6. **Reward-to-risk ratio.** From criminology: gain versus chance of being caught. Cyber fraud = high reward, low risk (anonymity, cross-border, low prosecution), so it attracts criminals more than physical theft (moderate reward, high risk).
7. **Hacktivism vs espionage.** Hacktivism: political/social cause, public (defacement, DDoS, leaks; e.g. Anonymous), usually non-financial. Espionage: covert theft of confidential information for strategic/economic advantage (state-sponsored, industrial).
8. **Three bases of cyber crime classification.** Target (individual, organisation, government), motivation (financial, political, espionage, hacktivism), nature of attack (malware, network, social engineering, web).
9. **Forms of cyber bullying.** Harassment, denigration, flaming, impersonation, outing and trickery, cyber stalking, exclusion.
10. **Cyber stalking vs cyber bullying.** Stalking is focused on creating **fear**, with persistent surveillance (GPS tracking, monitoring accounts) and escalating threats; bullying is mainly humiliation/insults.
11. **Logic bomb vs salami attack vs email bombing.** Dormant code with a trigger; many tiny thefts adding up; flooding an inbox (mass mailing or list linking).
12. **Black, white, grey hat.** Malicious; with permission to fix; without permission but not malicious, may ask a fee.
13. **Forms of software piracy.** End-user piracy, softlifting, counterfeiting, internet piracy (cracking, keygens, torrents), hard-disk loading.
14. **Virus vs worm vs Trojan.** Virus needs a host file and user action; worm is standalone and self-spreading over networks; Trojan disguises itself and does not replicate.
15. **Malware timeline (6 entries).** 1971 Creeper (first, Bob Thomas) / Reaper (first antivirus); 1981 Elk Cloner (Apple II); 1983 "virus" coined by Fred Cohen; 1986 Brain (Pakistan, first IBM PC virus); 1988 Morris worm; 2000 ILOVEYOU; 2010 Stuxnet; 2013 CryptoLocker; 2017 WannaCry/NotPetya.

### Unit 2: network, application, mobile, data, infrastructure security
16. **OSI layers with one attack each.** Physical: cable tapping. Data link: ARP poisoning, MAC spoofing, VLAN hopping. Network: IP spoofing, route manipulation. Transport: port scanning, SYN flood, session hijacking. Session: session hijacking. Presentation: SSL stripping. Application: SQLi, XSS, phishing.
17. **Zero-day: what, why dangerous, defences.** Unknown flaw with no patch; no signatures, high success; defend with behaviour-based detection, monitoring, least privilege, segmentation, fast incident response.
18. **Passive vs active attacks.** Passive only observes (sniffing, traffic analysis), hard to detect, prevent with encryption. Active changes or disrupts (DoS, MitM, spoofing), detectable, prevent with firewalls/IPS/authentication.
19. **Explain ARP poisoning and its defence.** Forged ARP replies map the attacker's MAC to the gateway's IP, so traffic flows through the attacker (MitM). Defences: static ARP entries for critical hosts, Dynamic ARP Inspection on switches, ARP monitoring tools, encryption (TLS/VPN) so intercepted traffic is unreadable.
20. **TCP connect vs SYN scan.** Connect completes the full three-way handshake (logged, no root needed); SYN sends SYN, gets SYN-ACK, replies RST (half-open, stealthier, needs root). Closed port → RST/ACK in both.
21. **FIN/NULL/Xmas responses.** Closed → RST; open → no response (open|filtered). Bypass simple SYN-only filters; unreliable against Windows.
22. **TCP vs UDP (5 differences).** Connection-oriented vs connectionless; reliable vs best-effort; ordered vs unordered; slower vs faster; handshake vs none. TCP: web, email, SSH. UDP: DNS, VoIP, streaming, gaming.
23. **Types of MitM.** ARP spoofing, DNS spoofing, IP spoofing, session hijacking, SSL stripping (HTTPS → HTTP), Wi-Fi evil twin, email hijacking. Prevention: HTTPS/HSTS, VPN, certificate checks, MFA.
24. **Insider threat types.** Malicious, negligent, compromised, third-party. Indicators: unusual logins, large downloads, access attempts. Controls: least privilege, training, SIEM/UEBA, DLP.
25. **RBAC vs MAC vs DAC.** Role-based (doctor role); central labels Top Secret/Secret/Confidential, users cannot change (military); owner decides (sharing your file). Security: MAC very high, RBAC high, DAC low. Flexibility: DAC high, RBAC medium, MAC low.
26. **SAST, DAST, IAST, pentest.** Static code analysis; testing the running app from outside; instrumented testing inside the running app; simulated real attack.
27. **Antivirus vs EDR vs XDR vs MDM.** Signature-based; behaviour-based monitoring and response on endpoints; extended across endpoints, network, cloud, email; manages and secures mobile devices.
28. **IAM solutions.** Directory services (LDAP/Active Directory), SSO (SAML, OIDC), identity federation (IdP ↔ SP), cloud IAM (AWS IAM, Entra ID).
29. **Mobile security features.** App sandboxing, permission model, secure boot, device encryption, PIN/biometric authentication.
30. **Drive-by download: how and prevention.** Visiting a compromised site/malvertising runs a script (hidden iframe) that exploits the browser and silently installs malware. Prevent: update browser/plugins, ad blockers, disable unneeded plugins, avoid suspicious links, antivirus web protection.
31. **Infrastructure security layers.** L1 perimeter (firewalls, IDS/IPS, VPN, DMZ, WAF), L2 OS and application server (hardening, patching, CIS benchmarks, logging), L3 host (AV, EDR, host firewall, disk encryption, USB control), L4 data (encryption, masking, tokenization, backup, DLP).
32. **Packet filter vs stateful vs NGFW.** Header rules per packet, L3, fast, no state; tracks connections in a state table, L3 to L4; DPI + application awareness + IPS + SSL inspection, L3 to L7, expensive.
33. **Data classification levels.** Public, internal, confidential, restricted.
34. **Backup types.** Full (everything; slow backup, fast restore); incremental (changes since the last backup of any kind; fastest backup, slowest restore: full + every incremental); differential (changes since the last full; restore = full + latest differential).

### Unit 3: defense against attacks
35. **Defense in depth layers.** Physical, network, host, application, data; example: locks/CCTV → firewall/IDS → AV/patching → secure coding/WAF → encryption/DLP.
36. **Access control principles.** Least privilege, need-to-know, separation of duties.
37. **Authentication techniques.** Password-based, token-based (smart card, TOTP), certificate-based (PKI), biometric-based.
38. **Biometric system phases and components.** Enrollment → template storage → matching; sensor, feature extractor, database, matching algorithm.
39. **Pros and cons of biometrics.** Pros: cannot forget, hard to duplicate, convenient, high security. Cons: privacy, cost, false accepts/rejects, cannot be changed if compromised, spoofing, template theft.
40. **Seven password attacks with a defence each.** Brute force → lockout/CAPTCHA/length; dictionary → complexity, banned-password lists; phishing → awareness, MFA; keylogging → anti-malware, MFA; credential stuffing → unique passwords, MFA, breach checks; rainbow tables → salting; shoulder surfing → privacy screens, awareness.
41. **Password managers: advantages and risks.** Unique strong passwords, auto-fill, generator, sync; but a single point of failure (master password), trust in the vendor. Examples: Bitwarden, 1Password, LastPass, Dashlane.
42. **IDS components and types.** Sensors, analysers, user interface; HIDS, NIDS, hybrid; anomaly vs signature (misuse).
43. **Honeypots: low vs high interaction, requirements.** Emulated services vs real OS; isolation, continuous monitoring, deception. Any traffic to a honeypot is suspicious; outbound traffic from it means it is compromised.

### Units 4 to 8: management, investigators, ICS, law, automation
See `notes/post-mid-topics.md`. Likely questions:
44. Six components of a cyber security management model, with a failure example of each.
45. Steps of risk management; four mitigation strategies with examples.
46. Order of volatility; why not to unplug a running machine; chain of custody.
47. Obstacles to digital evidence (encryption, anonymity, jurisdiction, anti-forensics, volume, volatility).
48. Why ICS are vulnerable; effects of ICS attacks; Stuxnet.
49. UN Charter 2(4) and 51; Tallinn Manual; attribution.
50. Budapest Convention; PECA 2016 offences; ETO 2002.
51. SNMP risks in SCADA and fixes; SCAP components (CVE, CCE, CPE, CVSS, XCCDF, OVAL); IDMEF.
