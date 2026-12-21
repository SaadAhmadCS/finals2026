# CYC205 Introduction to Cyber Security: Lectures 16–22 (+ two older reference decks)

Faithful extraction of the slide content, for final-exam revision. Terminology is kept as on the slides.
Lectures 16–22 are the current course slides (post-midterm). The last two sections are older slides from another university's Cyber Security module (6COSC019W), shared for extra coverage of firewalls/IDS/honeypots and software/web security.

> Note: the terms IDMEF and SCAP do **not** appear in any of these nine decks. DMZ appears in Lecture 18; firewall types appear in Lectures 17, 18, 20 and the older Lecture 11.

---

## Lecture 16: Application, Endpoint Security & Identity and Access Management (IAM)
(Drive title: "Application Security and Types, Endpoint Security and Types – Lecture-16")

### Learning objectives
- Understand application security concepts
- Identify endpoint security types
- Explore Identity and Access Management (IAM) features and terminology
- Apply security principles in real systems

### Why security matters
- Increasing cyber threats
- Data breaches and financial loss
- Regulatory compliance (**GDPR, HIPAA**)
- Trust and reputation

### Application Security
- **Definition:** implementing security measures to prevent unauthorized access, data breaches, and attacks targeting applications (**web, mobile, desktop, APIs**).
- Protecting applications from threats; protecting software from threats
- Covers **development + deployment**
- Focus on **vulnerabilities and exploits**
- **Importance:** prevent data leaks; secure user inputs; protect APIs and backend systems

### Types of Application Security (4)
1. Web Application Security
2. Mobile Application Security
3. API Security
4. Cloud Application Security
- **Web, Mobile, and API Security:** protects applications and interfaces (websites, mobile apps, APIs) from threats like injection, authentication flaws, and data leakage.
- **Cloud Application Security:** securing cloud-hosted apps and infrastructure by managing access, configurations, and data protection in platforms like **Amazon Web Services** and **Microsoft Azure**.

### Application threats (4)
1. **SQL Injection**
   - Definition: a vulnerability where an attacker injects malicious SQL queries into input fields to manipulate the database.
   - How it works: application does not properly validate user input; attacker inserts SQL code into forms (login, search, etc.).
2. **Cross-Site Scripting (XSS)**
   - Definition: injection of malicious **JavaScript** into web pages viewed by other users.
   - Types (3):
     - **Stored XSS:** malicious script is permanently stored on the server (e.g., database) and executed whenever users load the affected page.
     - **Reflected XSS:** script is reflected off the server via user input (e.g., URL) and executed immediately in the victim's browser.
     - **DOM-based XSS:** attack happens entirely in the browser by manipulating the Document Object Model, **without server involvement**.
3. **Cross-Site Request Forgery (CSRF)**
   - Definition: tricks a user into performing actions on a website where they are **already authenticated**.
   - How it works: user logged into bank site → attacker sends malicious link → action executed without user consent.
4. **Remote Code Execution (RCE)**
   - Definition: a critical vulnerability allowing attackers to execute code on a server.
   - How it happens: unsafe file uploads; command injection; deserialization flaws.

### Techniques (Validation, Auth, Encryption)
- **Authentication** → verifying user identity (login)
- **Authorization** → granting permissions (access control)
- **Data Protection** → encryption (at rest & in transit); secure storage of sensitive data (password hashing)

### Testing (SAST, DAST, IAST, Pentest)
- **SAST** = Static Application Security Testing
- **DAST** = Dynamic Application Security Testing
- **IAST** = Interactive Application Security Testing
- **Penetration Testing (Pentest)** = a simulated cyberattack performed on a system, application, or network to identify and exploit vulnerabilities before real attackers do.

### Secure SDLC (security in all phases)
| Phase | Security activity |
|---|---|
| Requirements | Define security needs |
| Design | Threat modeling |
| Development | Secure coding |
| Testing | Security testing |
| Deployment | Secure configuration |
| Maintenance | Patch and monitor |

### Endpoint Security
- **Definition:** a combination of **tools, policies, and practices** used to secure endpoints against: malware; unauthorized access; data breaches; **advanced persistent threats (APTs)**. Protect devices.
- **Endpoints:** PCs, mobile, servers, IoT → laptops & desktops, mobile devices, servers, IoT devices, workstations.
- **Common endpoint threats:** malware (viruses, ransomware, spyware); phishing attacks; zero-day exploits; insider threats; fileless attacks.
- **Security techniques:** input validation; authentication & authorization; encryption (TLS/SSL); secure coding practices.

### Types of Endpoint Security Solutions (4)
1. Antivirus/Anti-malware
2. **Endpoint Detection & Response (EDR)**
3. **Extended Detection & Response (XDR)**
4. **Mobile Device Management (MDM)**

### Antivirus vs EDR
- Antivirus: **signature-based**
- EDR: **behavior-based** detection; provides **real-time monitoring**
- "Signature vs Behavior"
- Example products: **Microsoft Defender for Endpoint**, **Symantec Endpoint Protection**, **McAfee Endpoint Security**, **SentinelOne**
- **SentinelOne:** an AI-powered cybersecurity platform whose center of gravity is endpoint protection, but whose scope now extends across cloud, identity, and security operations. Not an IAM system itself, but a **security control plane** that consumes identity signals and feeds endpoint risk data back into IAM enforcement.

### Key features of endpoint security
- Real-time protection; threat detection; device control; data encryption

### Best practices
- Regular updates/patching; strong passwords; disable unused ports; user awareness training

### Zero Trust for Endpoints
- "**Never trust, always verify**"
- Continuous monitoring
- Device health checks

### Identity & Access Management (IAM)
- **What is IAM?** Managing digital identities; controlling access to resources.
- **Objectives:** Right user, Right access, Right time.
- **IAM components (4):** Authentication; Authorization; User management; Audit & reporting.

### Identity Management Solutions (4)
1. **Directory services (e.g., LDAP)**
   - LDAP is a **protocol** for accessing a directory service: a specialized, **hierarchical database** optimized for reading identity and access information. Centralized source of truth for users, groups, devices; many applications share a single user database.
   - Primary role: **identity storage and lookup** ("Does this user exist, and what are their attributes?").
   - Typical context: historically **on-premises**, often the authoritative identity store (e.g., **Active Directory**).
2. **Single Sign-On (SSO)**
   - Authentication method: user logs in **once** and gains access to multiple applications without re-entering credentials.
   - Built on trust protocols: **SAML** (XML-based, enterprise-focused) and **OpenID Connect (OIDC)** (JSON-based, modern and API-friendly).
   - Primary role: user experience and credential consolidation.
   - Relationship to LDAP: SSO often sits in front of LDAP; authenticates user (possibly against LDAP), then issues **tokens** to downstream apps, so apps never see the user's actual password.
3. **Identity Federation**
   - The trust mechanism that makes SSO possible **across organizational boundaries**. An **Identity Provider (IdP)** in one domain asserts a user's identity to a **Service Provider (SP)** in another domain, without sharing credentials or syncing directories.
   - Primary role: extending identity and trust ("How can a user from my organization securely access a third-party service using their existing corporate login?").
   - Protocols: Federation is the umbrella concept; **SAML and OIDC** are the standard protocols.
4. **Cloud IAM systems**
   - IAM built natively into cloud platforms: **AWS IAM, Microsoft Entra ID / Azure AD, Google Cloud IAM**. Manage **principals** (human users and machine workloads), credentials, and policies defining allowed actions on cloud resources.
   - Primary role: securing cloud resources with **fine-grained authorization** ("Which principal can perform which action on which cloud resource under which conditions?").
   - Integration: consume identities from enterprise directories (via federation), support SSO, and machine-to-machine auth (e.g., **IAM roles, OIDC federation for workloads**).

### Comparison table
| Concept | Primary function | Scope | Key protocols/standards | Typical role in IAM |
|---|---|---|---|---|
| Directory Services (LDAP) | Identity storage & lookup | Organizational (often on-prem) | LDAP | Source of truth for identities |
| SSO | Unified authentication experience | User-facing applications | SAML, OIDC | Access convenience & credential reduction |
| Identity Federation | Cross-domain trust & identity sharing | Inter-organizational | SAML, OIDC, WS-Federation | Trust bridge between identity domains |
| Cloud IAM | Cloud resource authorization & policy | Cloud platform resources | Platform-specific (JSON policies, RBAC), plus SAML/OIDC for federation | Fine-grained access control in the cloud |

### IAM features & capabilities
- Multi-Factor Authentication (**MFA**)
- Role-Based Access Control (**RBAC**)
- Access provisioning/de-provisioning
- Identity lifecycle management

### Advanced IAM capabilities
- Adaptive authentication
- Privileged Access Management (**PAM**)
- Behavioral analytics
- Risk-based access

### IAM terms (key concepts)
- Identity; Authentication; Authorization; Privilege; Session
- More: **RBAC** (Role-Based Access Control); **ABAC** (Attribute-Based Access Control); **Least Privilege**; **Federation**; **SSO** (Single Sign-On)

### IAM challenges
- Identity sprawl; insider threats; complex policies; integration issues

### Integration of security domains
- Application + Endpoint + IAM
- **Defense in depth** strategy
- Example: secure login system

### Case study / discussion (exam-style question)
- Scenario: a **phishing attack compromises a user account**.
- Questions: Which security failed? How could IAM prevent it? (Likely answer points: user awareness/application/endpoint controls failed; IAM could prevent via MFA, adaptive/risk-based authentication, least privilege, monitoring/behavioral analytics.)

### Summary
- Application security protects **software**; endpoint security protects **devices**; IAM controls **access**; combined approach = strong security.

---

## Lecture 17: Mobile Security, Data Security & Drive-By Downloads
(Drive title: "Mobile Data Security – Lecture-17")

### Learning objectives
- Mobile security concepts; data security principles; data security technologies; drive-by download attacks; prevention techniques.

### Mobile Security
- **What:** protection of mobile devices (phones, tablets, laptops); secures data, apps, and networks; prevents unauthorized access and attacks.
- **Importance:** smartphones store sensitive data; used for banking, communication, work; increasing threats on mobile platforms.
- **Mobile security threats (5):** malware (viruses, spyware); phishing attacks; data leakage; unsecured Wi-Fi; malicious apps.

### Types of mobile malware (5)
- **Trojan apps:** disguise themselves as legitimate software to trick users into installing them, then steal data or create backdoors. **Do not self-replicate** (unlike viruses).
- **Ransomware:** encrypts a victim's files or locks the system, demanding ransom (often cryptocurrency); spreads via phishing emails or malicious downloads.
- **Spyware:** secretly monitors and collects user activities (keystrokes, browsing habits, personal data) without consent and sends it to a third party; often hides in free software or fake updates.
- **Adware:** automatically displays unwanted ads (pop-ups, banners), slowing performance and redirecting browsers; some track behavior or install more malware.
- **Worms:** **self-replicating** malware that spreads across networks **without needing a host file or user action**; exploits vulnerabilities to consume bandwidth, deliver payloads, or crash systems.

### Mobile security features (5)
- **App sandboxing:** restricts an app's access to only the resources/data it explicitly needs; cannot read/modify other apps' files or system components; limits damage of a compromised app.
- **Permission model:** apps must request user approval before accessing sensitive data/hardware (camera, location, contacts); grant/deny individually; temporary or one-time access.
- **Secure boot:** device boots only software trusted by the manufacturer; each boot component **cryptographically verifies the next**; blocks unauthorized OSes or **rootkits**.
- **Device encryption:** converts all stored data into unreadable **ciphertext** using a cryptographic key (often tied to the user's password); data inaccessible even if device is stolen.
- **Authentication (PIN, biometrics):** PIN = shared secret numeric code; biometrics (fingerprint, face, iris) use unique physical traits.

### Mobile security best practices
- Install apps from trusted sources; keep OS updated; use antivirus; avoid public Wi-Fi; enable device lock.

### Data Security
- **What:** protection of digital data from unauthorized access; ensures confidentiality, integrity, availability (**CIA triad**).
- **CIA Triad:** Confidentiality → data **privacy**; Integrity → data **accuracy**; Availability → data **accessibility**.
- **Types of data (states):** Data at Rest; Data in Transit; Data in Use.
- **Data security threats:** data breaches; insider threats; malware attacks; unauthorized access.
- **Data protection methods:** encryption; access control; backup & recovery; **data masking**.
  - **Data Masking:** a data protection technique used to hide or obscure sensitive information while keeping the data usable for testing, analysis, or sharing.

### Encryption basics
- Converts data into unreadable format; only authorized users can decrypt.
- **Symmetric:** **one single key** for both encryption and decryption.
- **Asymmetric:** **two keys**: public key (shared) and private key (secret).

### Authentication mechanisms
- Passwords; biometrics (fingerprint, face); multi-factor authentication (MFA).

### Access Control Models (3)
- **Role-Based Access Control (RBAC):** access granted based on a user's **role** in an organization. Users → assigned roles; roles → assigned permissions. Example: Doctor → can view/edit patient records; Receptionist → can only view basic info.
- **Mandatory Access Control (MAC):** access controlled by a **central authority** based on **security labels**. Every user and data has a classification: **Top Secret – Secret – Confidential**. System decides access; **users cannot change permissions**.
- **Discretionary Access Control (DAC):** the **data owner** decides who can access their resources; users can grant/revoke access. Example: you share a file and choose who can view/edit.

### Data Security Technologies (4)
1. **Encryption tools:** protect data by converting it into ciphertext. Examples: **VeraCrypt, BitLocker, OpenSSL**. Purpose: secure sensitive data (files, emails, storage); protect data in transmission. Use cases: encrypting a laptop hard drive; securing online transactions.
2. **Firewalls:** monitor and control incoming/outgoing network traffic based on security rules. Examples: **pfSense, Cisco ASA**. Types: **Network firewall; Host-based firewall; Next-Generation Firewall (NGFW)**. Use: block unauthorized access; protect internal networks.
3. **Intrusion Detection Systems (IDS):** monitor network/system activity to detect suspicious behavior or attacks. Examples: **Snort, Suricata**. Types: **Network IDS (NIDS); Host IDS (HIDS)**. Use: detect malware, scanning, hacking attempts; alert administrators.
4. **Data Loss Prevention (DLP):** prevents sensitive data from being leaked, lost, or misused. Examples: **Symantec DLP, McAfee DLP**. Functions: monitor data movement; block unauthorized sharing; enforce security policies. Use: preventing employees from emailing confidential files; protecting customer data.

### Comparison
| Tool | Main function | Focus area |
|---|---|---|
| Encryption | Protect data (confidentiality) | Data security |
| Firewall | Control traffic | Network security |
| IDS | Detect attacks | Monitoring |
| DLP | Prevent data leakage | Data protection |

### Cloud data security
- Encryption in cloud; secure APIs; identity management; backup and disaster recovery.

### Mobile data security
- Secure storage; app-level encryption; secure communication (HTTPS); VPN usage.

### Drive-By Download
- **What:** unintentional download of malicious software; happens **without user awareness or consent**.
- **How it works:** user visits compromised website → malicious script executes → malware automatically downloads → system gets infected.
- **Sources:** malicious ads (**malvertising**); compromised websites; fake software updates; pop-ups and redirects.
- **Attack techniques:** exploit browser vulnerabilities; malicious scripts; **hidden iframes**; social engineering tricks.
- **Example scenario:** user clicks ad → redirected → fake app download page → malware installed silently.
- **Impact:** data theft; financial loss; device compromise; unauthorized subscriptions.
- **Detection techniques:** behavior analysis; signature-based detection; sandbox testing; monitoring system change.
- **Prevention techniques:** keep browser updated; disable unnecessary plugins; use ad blockers; avoid suspicious links.
- **Role of antivirus:** detect malicious downloads; block unsafe websites; real-time protection.

### Summary
- Mobile devices are highly vulnerable; data security ensures protection of information; encryption & MFA are critical; drive-by downloads are **stealthy** attacks.

### Discussion questions (from slides)
- What is the biggest mobile threat today?
- How can users prevent data breaches?
- Real-world examples of attacks?

---

## Lecture 18: Infrastructure Security Layers
(Perimeter Defense, OS & Server Security, Host Protection; "after midterm")

### Learning objectives
- Understand layered security (**Defense-in-Depth**)
- Identify **3 key infrastructure layers**
- Learn tools & techniques at each layer

### What is infrastructure security?
- Protection of IT infrastructure (networks, servers, endpoints); prevents unauthorized access & attacks.

### Defense-in-Depth concept
- Multiple security layers; if one fails → others protect; reduces risk significantly.

### Infrastructure security layers (3)
- **Layer 1: Perimeter Defense** (external protection)
- **Layer 2: OS & Application Server Security** (system security)
- **Layer 3: Host Protection** (endpoint protection)
- (Lecture 19 continues with **Security Layer-4: Data/Information Protection**.)

### LAYER 1: PERIMETER DEFENSE
- **First line of defense**; protects internal network from external threats.
- **Firewall basics:** filters incoming/outgoing traffic. Types: **Packet filtering – Stateful firewall – Next-Gen firewall**.

#### 1. Packet Filtering Firewall
- Basic firewall; inspects packets **individually** based on predefined rules.
- Checks **source IP, destination IP, port numbers, protocol (TCP/UDP)**; allow/deny without understanding the full connection.
- Fast and simple; works at **Network Layer (Layer 3)**.
- Advantages: low cost; minimal resource usage.
- Disadvantages: no awareness of connection state; vulnerable to **spoofing**; cannot inspect payload/content.

#### 2. Stateful Firewall
- Tracks the **state of active connections**; decides based on context.
- Maintains a **state table** of active sessions; allows only packets belonging to a legitimate session.
- Example: you request a webpage; it allows the response because it recognizes it as part of an existing session.
- Works at **Layer 3 & Layer 4**; tracks connection state (e.g., **SYN, ACK**).
- Advantages: more secure than packet filtering; prevents unauthorized access.
- Disadvantages: more resource-intensive; limited application-level inspection.

#### 3. Next-Generation Firewall (NGFW)
- Combines traditional firewall features with advanced capabilities.
- How: **Deep packet inspection (DPI)**; application awareness; integrates with **IPS**.
- Works across **Layer 3 to Layer 7**; identifies applications (e.g., Facebook, WhatsApp); detects malware and threats.
- Capabilities: Intrusion Prevention (IPS); **SSL/TLS inspection**; user identity awareness; threat intelligence integration.
- Advantages: high-level security; protection against modern attacks (malware, ransomware).
- Disadvantages: expensive; requires skilled configuration.

#### Firewall comparison
| Feature | Packet Filtering | Stateful | NGFW |
|---|---|---|---|
| Security level | Low | Medium | High |
| Connection tracking | No | Yes | Yes |
| Application control | No | No | Yes |
| Performance | Very fast | Moderate | Slower |
| Cost | Low | Medium | High |

#### Other perimeter controls
- **IDS (Intrusion Detection System):** monitors traffic; detects suspicious activity; **alerts** administrators.
- **IPS (Intrusion Prevention System):** detects **+ blocks** attacks; works **inline** with traffic.
- **VPN (Virtual Private Network):** secure remote access; encrypts communication; used by remote employees.
- **DMZ (Demilitarized Zone):** **isolated network area**; hosts **public services (web, email)**; protects internal network.
- **WAF (Web Application Firewall):** protects web apps; blocks **SQL Injection, XSS**; filters **HTTP** traffic.
  - XSS (as defined on slide): a web security vulnerability where an attacker injects malicious scripts (usually JavaScript) into trusted websites, which then execute in a victim's browser.
- Perimeter defense summary: controls external access; **reduces attack surface**; critical for network security.

### LAYER 2: OS & APPLICATION SERVER SECURITY
- Focus on internal systems; secures OS and servers.
- **Operating System Hardening:** remove unnecessary services; disable unused ports; apply security configurations.
- **Patch Management:** regular updates; fix vulnerabilities; prevent exploitation.
- **Authentication & Authorization:** strong passwords; MFA; RBAC.
- **Secure Configuration:** default settings are risky; apply security baselines; follow **CIS benchmarks** (security configuration guidelines developed by the **Center for Internet Security** to securely configure systems, networks, and applications).
- **Logging & Monitoring:** track system activities; detect anomalies; useful for **forensic analysis**.
- **Database Security:** encrypt sensitive data; limit access; prevent SQL injection.
- **Application Server Security:** secure APIs; input validation; protect against XSS, CSRF.
- Layer 2 summary: protects core systems; prevents internal attacks; ensures secure operations.

### LAYER 3: HOST PROTECTION
- Endpoint-level protection; focus on individual systems.
- **Antivirus & Anti-malware:** detects malicious software; real-time protection; regular updates required.
- **EDR (Endpoint Detection & Response):** advanced monitoring; detects suspicious behavior; incident response capability.
- **Host-based Firewall:** controls traffic at device level; blocks unauthorized access.
- **Disk Encryption:** protects **data at rest**; tools: **BitLocker, FileVault**.
- **Device Control:** restrict **USB** devices; prevent data leakage.
- **User Awareness:** avoid phishing; safe browsing; strong password habits.

### Final summary
- Layer 1: External protection; Layer 2: System security; Layer 3: Endpoint protection; together = strong defense.

---

## Lecture 19: Security Layer-4: Data/Information Protection; Cloud Computing Categories & Threats

### Learning objectives
- Data protection fundamentals; data protection methods; cloud computing models; cloud threats and risks.

### Data Protection
- Safeguarding data from **loss, theft, or corruption**; ensuring CIA.
- **Importance:** protect sensitive information; maintain user trust; ensure compliance:
  - **GDPR (General Data Protection Regulation):** data privacy law enforced in the **European Union** protecting personal data and privacy of individuals.
  - **HIPAA (Health Insurance Portability and Accountability Act):** **U.S.** law protecting sensitive **patient health information**.

### Types of data (3)
- **Structured data:** organized in a fixed format, rows and columns (tables). Easy to store and query; predefined schema; stored in databases. Examples: student records (ID, Name, Marks); bank transactions; Excel spreadsheets; SQL databases.
- **Unstructured data:** no fixed format. Hard to analyze directly; no predefined schema; requires advanced processing (AI/ML). Examples: emails, videos, images, social media posts, audio recordings (e.g., a Facebook post or a YouTube video).
- **Semi-structured data:** not fully structured but has some organization using **tags or markers**. Flexible structure; contains metadata (labels/tags); easier than unstructured but less rigid than structured. Examples: **JSON, XML, HTML documents, NoSQL databases**.

| Feature | Structured | Semi-Structured | Unstructured |
|---|---|---|---|
| Format | Fixed | Flexible | None |
| Schema | Strict | Partial | No schema |
| Examples | SQL DB | JSON, XML | Video, Image |
| Ease of analysis | Easy | Medium | Difficult |

### Data states (3)
1. **Data at Rest:** stored, not actively used. Where: HDD/SSD, databases, USB drives, cloud storage. Examples: files on laptop; customer data in a database; backup data on a server. Security: encryption (disk/database); access control (passwords, permissions).
2. **Data in Transit:** moving over a network. Where: internet communication, emails being sent, file transfers. Examples: sending a WhatsApp message; online banking; uploading a file to cloud. Security: encryption protocols (**HTTPS, SSL/TLS**); **VPN**.
3. **Data in Use:** actively processed/accessed. Where: **RAM**, during application processing. Examples: editing a document; running a program processing user data; viewing data in an app. Security: **secure enclaves / memory protection**; access control; runtime security.

### Data protection challenges
- Insider threats; data breaches; misconfigurations.

### Data Classification (4 levels)
- **Public; Internal; Confidential; Restricted**

### Data protection methods
- Overview: Encryption; Access Control; Backup & Recovery.
- **Encryption:** converts data into unreadable form; requires key for decryption. Types: Symmetric; Asymmetric.
- **Data Masking:** hides sensitive data; used in **testing environments**.
- **Tokenization:** replaces data with **tokens**; used in **payment systems**.
- **Access control mechanisms:** RBAC; MAC.
- **Authentication methods:** passwords; MFA.
- **Backup strategies (3):** **Full Backup; Incremental Backup; Differential Backup**.
- **DLP:** monitors and protects sensitive data; prevents data leakage.

### Cloud Computing
- **Definition:** delivery of computing services over the internet.
- **Benefits:** scalability; cost efficiency; accessibility.

### Cloud Service Models (3)
1. **IaaS (Infrastructure as a Service):** basic computing infrastructure (virtual machines, storage, networking) over the internet.
   - You manage: OS, applications, data. Provider manages: hardware, virtualization, networking.
   - Examples: **AWS (EC2)**, **Microsoft Azure (Virtual Machines)**, **Google Cloud Platform (GCP)**.
   - Use: hosting websites; running custom applications.
2. **PaaS (Platform as a Service):** platform to build, run, and deploy apps without managing infrastructure.
   - You manage: applications, data. Provider manages: OS, runtime, middleware, infrastructure.
   - Examples: **Google App Engine, Microsoft Azure App Services, Heroku**.
   - Use: web app development; API development.
3. **SaaS (Software as a Service):** ready-to-use software over the internet.
   - You manage: only usage. Provider manages: everything (app, data storage, infrastructure).
   - Examples: **Google Docs, Microsoft 365, Dropbox**.
   - Use: email services; file storage; online collaboration.

| Feature | IaaS | PaaS | SaaS |
|---|---|---|---|
| User control | High | Medium | Low |
| Management (by user) | OS & Apps | Apps only | None |
| Flexibility | High | Medium | Low |
| Example use | VM hosting | App development | Using software |

### Cloud Deployment Models (3)
- **Public Cloud; Private Cloud; Hybrid Cloud**

### Cloud security
- **Shared Responsibility Model:** provider vs customer responsibilities.
- **Cloud threats overview:** data breaches; **account hijacking**; **insecure APIs**.
- **Common cloud attacks:** DDoS attacks; **malware injection**; insider threats.
- **Mitigation strategies:** encryption; strong IAM policies; regular audits.

### Conclusion
- Data protection is critical; cloud security requires **shared responsibility**; continuous monitoring is essential.

---

## Lecture 20: Fighting Cyber Attacks: Defense in Depth & Security Mechanisms (Week 14)

### Learning objectives
- Cyber attack defense strategies; Defense in Depth; Physical, System & Network Security; Biometrics & Access Control Policies.

### Cyber attacks
- Unauthorized attempts to access systems. Types: **Malware – Phishing – Ransomware – DDoS**.
- **Need for cyber defense:** protect sensitive data; ensure business continuity; prevent financial loss; maintain privacy & trust.

### SECTION 1: DEFENSE IN DEPTH
- **What:** multi-layered security approach; **no single point of failure**; combines multiple defenses.
- **Layers of Defense in Depth (5):**
  1. **Physical Security**
  2. **Network Security**
  3. **Host Security**
  4. **Application Security**
  5. **Data Security**

#### Physical Security
- Goal: protect hardware, facilities, infrastructure from physical access or damage.
- Methods: **Access control systems** (biometric systems: fingerprint, iris; smart cards / ID badges); **Surveillance** (CCTV with monitoring); **Environmental controls** (fire suppression; temperature & humidity control); **Physical barriers** (locked doors, fences, security guards); **Device protection** (cable locks for laptops; secure server rooms/data centers).
- Example: prevent an unauthorized person from entering a server room.

#### Network Security
- Goal: protect data during transmission and prevent unauthorized network access.
- Methods: **Firewalls** (packet filtering, stateful, next-gen); **IDS/IPS**; **Encryption** (VPN; SSL/TLS); **Network segmentation** (**VLANs** to isolate sensitive systems); **Access control** (**NAC – Network Access Control**); **Monitoring** (**SIEM** tools for traffic analysis).
- Example: blocking malicious traffic using firewall rules.

#### Host Security
- Goal: secure individual systems (servers, laptops, endpoints).
- Methods: antivirus/anti-malware; **EDR/XDR**; patch management (regular OS/software updates); access control (**least privilege principle**); system hardening (disable unused services/ports); log monitoring (event log analysis).
- Example: detecting malware on a user's computer using EDR.

#### Application Security
- Goal: protect software apps from vulnerabilities and attacks.
- Methods: secure coding (input validation; avoid **hardcoded credentials**); authentication & authorization (MFA); web security controls (against SQL Injection, XSS); regular testing (penetration testing; code reviews); **WAF**.
- Example: preventing SQL injection in a login form.

#### Data Security
- Goal: protect data from unauthorized access, loss, or leakage.
- Methods: encryption (data at rest: disk encryption; data in transit: TLS); access control (RBAC); data backup (regular backups & disaster recovery plans); data masking & tokenization; DLP; **integrity controls – hashing (e.g., SHA-256)**.
- Example: encrypting sensitive customer data in a database.

#### Layered security concept
- All layers work together; if one fails, others still protect.
- Example: even if attacker enters the building (physical breach), they still face network firewall → host protection → application authentication → data encryption.

#### Quick summary table
| Layer | Main focus | Key controls |
|---|---|---|
| Physical | Hardware & facility | Locks, CCTV, biometrics |
| Network | Data in transit | Firewalls, VPN, IDS |
| Host | Individual systems | Antivirus, patching |
| Application | Software security | Secure coding, WAF |
| Data | Information protection | Encryption, DLP |

- **Benefits of Defense in Depth:** reduces attack success; slows attackers; improves detection; provides redundancy.
- Example of defense layers: **Firewall + Antivirus + Encryption + MFA**.

### SECTION 2: PHYSICAL SECURITY
- Protection of hardware & infrastructure.
- **Physical threats:** theft; fire; flood; unauthorized access.
- **Controls:** CCTV; security guards; locks & barriers; biometric entry.
- **Environmental controls:** fire suppression systems; temperature control; power backup (**UPS**).

### SECTION 3: SYSTEM & APPLICATION SECURITY
- **System security:** protect OS and endpoints. Techniques: patch management; antivirus/EDR; secure configuration; logging & monitoring.
- **Application security:** securing software applications.
  - Common threats: **SQL Injection; XSS; Buffer overflow**.
  - Measures: input validation; secure coding; code reviews; WAFs.

### SECTION 4: NETWORK SECURITY
- Protecting data in transit.
- **Network threats:** **Man-in-the-Middle; Packet sniffing; DDoS attacks**.
- **Tools:** firewalls; IDS/IPS; VPNs.
- **Techniques:** network segmentation; encryption (TLS/SSL); **access control lists (ACLs)**.

### SECTION 5: BIOMETRICS
- Authentication using biological traits.
- **Types:** fingerprint; face recognition; **iris scan** (advanced biometric method using the unique patterns in a person's eye/iris); voice recognition.
- **Advantages:** high security; hard to replicate; convenient.
- **Limitations:** privacy concerns; false positives/negatives; cost.

### SECTION 6: ACCESS CONTROL POLICY
- Access control = restricting access to resources.
- **Models:** RBAC (Role-Based); DAC (Discretionary); MAC (Mandatory).
- **Principles (3):** **Least Privilege; Need-to-Know; Separation of Duties**.
- **Authentication methods:** passwords; biometrics; MFA.

### Conclusion
- Layered defense; combine physical, system, network security; use biometrics and access control; continuous monitoring.

---

## Lecture 21: Authentication & Biometrics in Cybersecurity (Week 14)

### Topics
- Authentication: Two-Factor and Multi-Factor Authentication and Authentication Techniques.
- Biometrics: Physiological Characteristics, Behavioral Characteristics.
- Pros and cons of using biometrics.

### Learning objectives
- Authentication concepts; differentiate 2FA and MFA; authentication techniques; biometric systems; pros and cons.

### Authentication
- **Process of verifying identity**; ensures authorized access; **first step** in security systems.
- **Authentication vs Authorization:** Authentication = **who you are**; Authorization = **what you can access**. Example: login vs file permissions.

### Factors of Authentication (3)
1. **Something you know** (password)
2. **Something you have** (OTP, token)
3. **Something you are** (biometrics)

### Levels
- **Single Factor Authentication (SFA):** only one factor (password); weak security; vulnerable to attacks.
- **Two-Factor Authentication (2FA):** uses two **different** factors (e.g., password + OTP); stronger than SFA.
  - Examples: **ATM card + PIN**; email password + SMS code; banking apps.
- **Multi-Factor Authentication (MFA):** uses **2 or more** factors; enhances security significantly; used in enterprise systems.
- **2FA vs MFA:** 2FA = exactly 2 factors; MFA = 2 or more factors; MFA offers higher flexibility.
- **Common MFA methods:** OTP (SMS/Email); authenticator apps; hardware tokens; biometrics.

### Authentication Techniques (4)
1. **Password-based:** most common; easy to implement; weak if poorly managed.
2. **Token-based:** physical or digital tokens; example: smart cards; time-based OTP.
3. **Certificate-based:** digital certificates; **Public Key Infrastructure (PKI)**; secure communication.
4. **Biometric-based:** unique human traits; difficult to replicate; increasingly popular.

### Biometrics
- **Measurement of biological traits** used for identity verification.
- **Types (2): Physiological; Behavioral.**
- **Physiological characteristics:** fingerprint; face recognition; iris/retina scan; **DNA**.
  - Examples: mobile fingerprint unlock; Face ID systems; airport security systems.
- **Behavioral characteristics:** typing patterns (**keystroke dynamics**); voice recognition; **gait** (walking style).

### How biometrics work (3 phases)
1. **Enrollment** phase
2. **Storage of biometric template**
3. **Matching** during authentication

### Biometric system components (4)
- **Sensor** (input device); **Feature extractor**; **Database**; **Matching algorithm**.

### Advantages of biometrics
- High security; cannot be forgotten; difficult to duplicate; convenient.

### Disadvantages of biometrics
- Privacy concerns; expensive systems; false positives/negatives; **cannot be changed if compromised**.

### Security issues in biometrics
- **Spoofing attacks; data breaches; template theft.**

### Biometrics in real life
- Smartphones; border control; banking systems.

### Future of authentication
- **Password-less systems; AI-based authentication; continuous authentication.**

### Summary
- Authentication ensures identity; MFA improves security; biometrics offer strong protection; challenges still exist.

---

## Lecture 22: Password Security, Attacks & Password Managers

### Learning objectives
- Password importance; identify password attacks; defense techniques; password managers.

### Password basics
- **What:** a secret string used for authentication; most common security mechanism; **first line of defense**.
- **Importance of strong passwords:** prevent unauthorized access; protect personal & organizational data; reduce attack risks.
- **Characteristics of strong passwords:** minimum **12–16 characters**; mix of letters, numbers, symbols; avoid dictionary words.
- **Weak password examples:** `123456`; `password`; `qwerty`; name + date of birth.
- **Common mistakes:** reusing passwords; writing passwords down; sharing passwords; simple patterns.

### PASSWORD ATTACKS (7)
- Overview: methods used to steal passwords; target users and systems.
1. **Brute Force Attack:** tries **all possible combinations**; time-consuming but effective; can be automated.
2. **Dictionary Attack:** uses **common word lists**; **faster than brute force**; exploits weak passwords.
3. **Phishing Attack:** fake emails/websites; tricks users into entering passwords; **social engineering** technique.
4. **Keylogging Attack:** malware **records keystrokes**; captures login credentials; hard to detect.
5. **Credential Stuffing:** uses **leaked credentials**; exploits **password reuse**; automated login attempts.
6. **Rainbow Table Attack:** **precomputed hash tables**; cracks hashed passwords; fast attack method.
7. **Shoulder Surfing:** observing a user typing a password; **physical** attack method.

### REMEDIES / DEFENSES
- **Strong password policies:** enforce complexity rules; regular updates; prevent reuse.
- **MFA:** adds extra security layer; protects even if password is stolen; reduces risk significantly.
- **Account lockout mechanism:** lock account after failed attempts; prevents **brute force**.
- **CAPTCHA:** distinguishes humans from bots; prevents automated attacks.
- **Password hashing & salting:** store hashed passwords; add **salt to prevent rainbow (table) attacks**; example: **SHA-256 + salt**.
- **User awareness training:** recognize phishing; avoid suspicious links; secure password practices.
- **Secure password storage:** never store **plaintext** passwords; use encryption & hashing.

(Attack → defense mapping implied by slides: brute force → account lockout, CAPTCHA, strong policy; dictionary → complexity rules; phishing → awareness training, MFA; keylogging → anti-malware, MFA; credential stuffing → prevent reuse, MFA, password manager; rainbow table → salting; shoulder surfing → awareness.)

### PASSWORD MANAGERS
- **What:** a tool that stores and manages passwords; **encrypts the password database (vault)**; user remembers **one master password**.
- **Features:** auto-fill login forms; generate strong passwords; secure storage; sync across devices.
- **Advantages:** strong, unique passwords; reduces password reuse; improves security & convenience.
- **Disadvantages:** **single point of failure**; requires trust in software; risk if master password is compromised.
- **Examples:** **LastPass, 1Password, Bitwarden, Dashlane**.
- **Best practices:** use strong master password; enable MFA; back up vault securely.

### Real-world case study
- Data breaches due to weak passwords; impact on organizations.

### Summary
- Passwords are critical; attacks are evolving; strong defenses + password managers improve security.

---

## (Older reference deck) Lecture 11: Defensive Technologies: Intrusion Detection, Honeypots and Firewalls
(Module 6COSC019W Cyber Security; reference: Chapter 9, *Computer Security Fundamentals*)

### Overview
1. Firewall Systems 2. Intrusion Detection Systems (IDS) 3. Intrusion Prevention Systems (IPS) 4. Honeypots

### The need for firewalls
- Internet connectivity is essential but brings threats.
- Placed **between the premises network and the Internet** to establish a **controlled link**; can be a single computer system or a set of two or more systems working together.
- Used as a **perimeter defence**: **single choke point** to impose security and auditing; separates internal systems from external networks.

### Firewall characteristics: design goals (3)
1. All traffic from inside to outside, and vice versa, must pass through the firewall.
2. Only authorised traffic as defined by the local security policy will be allowed to pass.
3. The firewall itself is immune to penetration.

### Firewall policies (3)
- **Forward (Permit):** explicitly permits certain traffic based on predefined rules.
- **Discard (Deny):** explicitly blocks matching traffic; **sender is informed** that access is denied.
- **Drop (Deny):** **silently discards** packets that don't match any rules, **without notifying the sender**.

### Types (levels) of firewall (4)
- Firewall can monitor traffic at many levels: low-level packets (individually or as a flow), all traffic within a transport connection, up to application protocol details. Choice depends on the desired access policy.
1. **Packet filtering firewall**
2. **Stateful filtering firewall**
3. **Application proxy firewall**
4. **Circuit level proxy firewall**

### What do they filter? (4)
- **IP address and protocol values:** used by packet filter and stateful inspection firewalls; limits access to specific services.
- **Application protocol:** used by an application-level gateway that relays and monitors exchange for specific application protocols.
- **User identity:** typically for inside users who identify themselves via secure authentication.
- **Network activity:** time of request, rate of requests, or other activity patterns.

### Packet Filtering Firewall
- Also called **Stateless filtering firewall**.
- Applies rules to each incoming and outgoing IP packet; typically a list of rules based on matches in the **IP or TCP header**.
- Rules based on: **source IP address; destination IP address; source and destination transport-level address; IP protocol field; interface**.

### Stateful filtering firewall
- Tightens rules for TCP traffic by creating a **directory of outbound TCP connections**; an entry for each established connection; allows incoming traffic to **high-numbered ports** only for packets fitting an entry.
- Reviews packet info and records TCP connection info; **keeps track of TCP sequence numbers** to prevent sequence-number-based attacks.
- Disadvantage: can become **resource-intensive** tracking every connection; impacts performance at high traffic volume.

### Circuit-Level firewall
- Also called **"Circuit-Level proxy"**.
- Sets up **two TCP connections**: one between itself and an inner-host TCP user, one with an outside host.
- **Relays TCP segments without examining contents.**
- Security function: determining which connections are allowed based on predefined rules (source/destination IP, ports, etc.).
- Typically used when **inside users are trusted**; may use application-level gateway inbound and circuit-level gateway outbound; lower overheads.
- Disadvantage: doesn't inspect individual packet contents; assumes internal users and outbound traffic are trusted.

### Application proxy firewall
- Also called **"Application-Level Gateway"**.
- Acts as a relay of application-level traffic: user contacts gateway via a TCP/IP application → user is authenticated → gateway contacts application on remote host and relays TCP segments between server and user.
- **Must have proxy code for each application**; may restrict supported application features.
- Tends to be **more secure than packet filters**.
- Disadvantage: **additional processing overhead** on each connection.

### Web Application Firewall (WAF)
- Specialises in protecting web applications from common vulnerabilities.
- Operates at the **Application Layer (Layer 7)**; monitors and filters **HTTP/HTTPS** traffic.
- Defends against **SQL injection**, **XSS**, and blocks **DDoS** attacks.
- Features: **URL filtering; input validation; rate limiting**.
- Real-time alerts and detailed logging; ensures compliance with standards (e.g., **OWASP Top 10**).
- Disadvantage: may require frequent updates to adapt to new threats.

### Next-Generation Firewall (NGFW)
- Also called **"Advanced Firewall"**.
- Combines traditional functions with: **DPI; IPS; application awareness and control**.
- Operates across OSI **Layers 3 to 7**.
- Identifies/blocks threats in real time: malware detection; URL filtering; **SSL/TLS decryption**.
- Detailed logging and reporting; security without significantly impacting performance.
- Disadvantage: higher cost and complexity.

### Host-Based Firewalls / Personal Firewall
- Secures an individual host; available in OS or as add-on; can be housed in a router connecting home computers to the Internet.
- Filters and restricts packet flows; primary role: **deny unauthorised remote access**; may monitor outgoing traffic to detect/block worms and malware.
- Advantages: rules tailored to host environment; protection **independent of topology**; additional layer of protection.

### Port scanning countermeasures (6)
- **Deny all:** block traffic to all ports unless approved.
- **Proper design:** an aspect of a carefully planned attack (as worded on slide).
- **Firewall testing:** verify a firewall's capability to detect and block undesirable traffic.
- **Port scanning:** use the same tools an attacker would use.
- **Security awareness training:** teach employees to look for behaviours and follow security policies.
- **Port knocking:** protects against unauthorised access and port scanning attacks.

### Port knocking
- Attempting connections to **blocked ports in a certain order** to open a port.
- Very susceptible to **replay attacks** (recorded knocks can be repeated).
- Fairly secure against brute force: **65536^k combinations**, where **k** = number of ports knocked.
- Protection against replay: a **time-dependent knock sequence**.

### Intrusion definitions
- **Security intrusion:** an unauthorised act of bypassing the security mechanisms of a system.
- **Intrusion detection:** a hardware or software function that gathers and analyses information from areas in a computer or network to identify possible security intrusions.

### IDS: three logical components
1. **Sensors:** collect data. Common data sources: **system call traces, audit (log file) records, file integrity checksums, registry access**.
2. **Analysers:** determine if intrusion has occurred.
3. **User interface:** view output or control system behaviour.
- Approaches: **Anomaly detection** or **Signature/Heuristic detection**.
- Three IDS types: **Host-based IDS (HIDS)**, **Network-based IDS (NIDS)**, **Distributed or hybrid IDS** (combines both).

### Analysis approaches
- **Anomaly detection:** collect data on legitimate users' behaviour over a period; analyse current behaviour to decide legitimate user vs intruder.
- **Signature/Heuristic detection:** compares known malicious data patterns/attack rules with current behaviour; also known as **misuse detection**; can only identify **known attacks**.

### Signature or anomaly?
- Suitable for **signature** detection: application layer reconnaissance and attacks; transport layer reconnaissance and attacks; network layer reconnaissance and attacks; unexpected application services; policy violations.
- Suitable for **anomaly** detection: **Denial-of-service (DoS) attacks; scanning; worms**.

### HIDS
- Adds a specialised layer of security software to vulnerable/sensitive systems; can use anomaly or signature/heuristic approaches.
- Monitors activity; primary purpose: detect intrusions, log suspicious events, send alerts; detects **both external and internal** intrusions.

### NIDS
- Monitors traffic at selected points on a network; examines traffic **packet by packet** in (near) real time.
- May examine network, transport, and/or application-level protocol activity.
- Comprises **sensors**, one or more **servers** for NIDS management, and one or more **management consoles** for the human interface.
- Traffic analysis at the sensor, the management server, or both.

### Intrusion Prevention Systems (IPS)
- Also known as **Intrusion Detection and Prevention System (IDPS)**; an extension of IDS that can **block or prevent** detected malicious activity.
- Can be host-based, network-based, or distributed/hybrid.
- **HIPS (Host-Based IPS):** protects individual hosts by monitoring system resources/activities; e.g., prevents **privilege escalation, buffer overflow exploits, unauthorised resource access**.
- **NIPS (Network-Based IPS):** monitors/protects network by analysing traffic **inline**; handles flow data by **reassembling application payloads across packets**; can block malicious packets and terminate connections.

### IPS methods for identifying malicious packets (4)
- **Signature-based:** compares traffic to known attack patterns.
- **Anomaly-based:** detects deviations from normal behaviour.
- **Heuristic-based:** uses rules to identify unknown threats, like **Zero-Day attacks**.
- **Protocol analysis:** detects protocol abnormalities or violations.

### IPS methods for blocking malicious packets (5)
- **Packet dropping:** discards malicious packets.
- **Connection termination:** ends sessions associated with threats.
- **Traffic rate limiting:** throttles traffic from suspicious sources.
- **Quarantine:** isolates suspicious traffic for analysis without disrupting legitimate traffic.
- **Policy enforcement:** blocks traffic violating predefined rules/policies.

### Key features of IDS/IPS
- Operates continuously with minimal supervision.
- Fault-tolerant and resists subversion.
- Minimal system overhead; scalable for large networks.
- Adapts to changes in behaviour; allows dynamic reconfiguration.
- **Graceful degradation** to maintain functionality during failures.

### Honeypots
- **Decoy systems** designed to: lure attackers away from critical systems; collect information about the attacker's activity; encourage the attacker to stay long enough for administrators to respond.
- Filled with **fabricated information** a legitimate user wouldn't access.
- Resources with **no production value**: so incoming communication is most likely a probe, scan, or attack; **initiated outbound communication suggests the system has probably been compromised**.
- A collection of honeypots = **HoneyNet(s)**.

### Honeypot classifications (2)
- **Low interaction honeypot:** software package that **emulates** particular IT services/systems well enough for a realistic initial interaction; less realistic target; often sufficient as a component of a distributed IDS to warn of imminent attack.
- **High interaction honeypot:** a **real system** with full OS, services, and applications, instrumented and deployed for attackers to access; more realistic target that may occupy an attacker for an extended period.

### Requirements of honeypots/honeynets (3)
- **Isolation:** isolated from production system/network; contain and study malicious activity without risking production.
- **Continuous monitoring:** monitored continuously to analyse threats and attacker behaviour.
- **Deception:** as realistic as possible; relies on the principle of deception; attractive target so experts can observe attackers without exposing real assets.

---

## (Older reference deck) Lecture 7: Software and Web Security
(Module 6COSC019W Cyber Security; readings: Ch. 9 "Web and Database Attacks", *Hacker Techniques, Tools, and Incident Handling*; Ch. 6 "Techniques Used by Hackers", *Computer Security Fundamentals*)

### Overview
1. Introduction to threats 2. Key web threats 3. Application threats 4. Countermeasures

### What are web threats?
- Attacks on web apps: servers, browsers, or both.
- Why care? **80% of breaches exploit web flaws (2024 estimate)**.
- Common themes: **Unvalidated input** (apps trust users too much); **Exploitable code** (injection, scripting flaws).

### OWASP Top 10 (2025 edition, released **November 2025**)
- Standard awareness document for developers/web app security about the most critical web application security risks.
- **A01** Broken Access Control
- **A02** Security Misconfiguration
- **A03** Software Supply Chain Failures
- **A04** Cryptographic Failures
- **A05** Injection
- **A06** Insecure Design
- **A07** Authentication Failures
- **A08** Software or Data Integrity Failures
- **A09** Security Logging and Alerting Failures
- **A10** Mishandling of Exceptional Conditions

### Key web threats covered (6)
- **SQL Injection (SQLi):** manipulates databases.
- **Cross-Site Scripting (XSS):** targets browsers.
- **XML External Entity (XXE):** exploits XML parsers.
- **Command Injection:** runs OS commands.
- **File Traversal:** accesses unintended files.
- **CSRF:** forges user requests.
- Why they matter: SQLi → data theft (e.g., 2023 retail breach); XSS → **session hijacking** (banking apps); XXE → server file leaks (e.g., `/etc/passwd`); File traversal → exposes system files; CSRF → tricks users into actions (e.g., money transfers). All preventable with the right approach.

### SQL Injection
- Exploits the nature of web apps; insertion/"injection" of a SQL query via input data from client to application.
- Goal: **bypass auth, steal data**.
- A successful exploit can: read sensitive data; modify data (Insert/Update/Delete); execute administration operations (e.g., **shutdown the DBMS**); recover the content of a file on the DBMS file system; in some cases issue commands to the OS.
- How: injects SQL via input (e.g., `' OR '1=1'`).
- **Technique:** prematurely terminates a text string and appends a new command; attacker terminates the injected string with a comment mark **`--`** so subsequent text is ignored.
- **Attack avenues:** **User input** (crafted input); **Server variables** (forging values in HTTP and network headers).

### Types of SQL injection (4)
- **Tautology:** injects code into conditional statements so they **always evaluate to true**.
- **End-of-line comment:** after injecting code, legitimate code that follows is nullified using end-of-line comments.
- **Piggybacked queries:** attacker adds **additional queries** beyond the intended query.
- **Inferential attack:** no actual data transfer, but attacker reconstructs information by sending requests and **observing behaviour** of the website/DB server.

### SQLi example (login)
- Standard query: `select * from users where user='$username' AND pwd='$password'`
- Normal: `SELECT * FROM users WHERE user='admin' AND pwd='1234'` → access if valid.
- Injected: `SELECT * FROM users WHERE user='admin' OR '1=1' --'` → `--` skips the rest; auth bypassed; access obtained without password.
- Input `user=admin' OR '1=1`, `pass=xyz` → access granted without valid password.
- Explanation: server-side code takes `$username` and `$passwd` from the web form and inserts them **without proper sanitisation**, letting the attacker change query logic.

### Cross-Site Scripting (XSS)
- Uses the **web server to attack the client side**; injects a script fragment (e.g., a `<script></script>` block) into an input field to execute in the browser of users visiting the site.
- Flow: 1) hacker injects malicious script into an input field (comments, search bars); 2) website stores or reflects it; 3) victim visits and browser executes it as trusted content; 4) script steals sensitive data (e.g., **session cookies**) and sends to hacker.
- **Three types** (difference = whether the script is stored):
  - **Persistent (stored) XSS:** stored on the server; executed whenever users visit the page.
  - **Reflected XSS:** not stored; embedded in a **URL**; executed when the victim clicks the link.
  - **DOM-based XSS:** manipulates the browser's DOM, causing the browser to execute the script when the page renders.

### XML External Entity (XXE)
- XML is commonly used to pass data between client and server.
- XML entity injection comes from server code accepting client data **without validation**; can tamper with an XML page and parse different commands.
- Goal: **access server files**; how: exploits XML parsers with **external entities**.
- Flow: hacker sends malicious XML with an external entity reference → vulnerable parser processes it → external entity retrieves data (e.g., sensitive system files) and sends to hacker.

### Command Injection
- Similar to XXE; application takes a user value and passes it to a **system function or evaluate function**; focus on the **operating system**.
- Without input validation, any OS command can be executed.
- Example: `ping -c 5 192.168.56.111 && cat /etc/passwd` → output of ping plus contents of passwd file.
- Goal: execute OS commands.

### File Traversal
- Getting out of what the web server wanted you to see.
- Goal: access files **outside web root**; how: paths like `../../etc/passwd`; risk: exposes sensitive system files.
- Normal: `/var/www/html/index.html`; Injected: `/var/www/html/../../etc/passwd` → server leaks file contents.

### CSRF
- Web vulnerability letting an attacker induce a user to perform actions **without consent**; exploits the **trust a website has in the user's browser**.
- Goal: trick users into unwanted actions; how: forges requests using the victim's session.
- Bank example: 1) victim logs into bank; 2) bank assigns a **validation token**; 3) hacker sends forged request disguised as from the bank; 4) victim unknowingly forwards it to the bank; 5) bank executes it using the previously assigned token.

### Buffer Overflow (application threat)
- Programming error when a process stores data **beyond the limits of a fixed-sized buffer**.
- Overwrites adjacent memory → overwriting other variables, parameters, or program control flow data.
- Consequences: corruption of program data; unexpected transfer of control; memory access violations; **execution of code chosen by attacker**.
- Prevention techniques known but still a major concern.
- Attacker's ultimate goal: **getting a shell** to execute arbitrary commands with high privileges.
- **Overflow types (3):**
  - **Stack:** affects local variables, function arguments, **return addresses**.
  - **Heap:** corrupts memory on the heap (typically above program code); memory requested for dynamic data structures (e.g., linked lists).
  - **Global/static data area:** buffers in the program's global (static) data, loaded from the program file, above program code.

### Countermeasures
- **NIST approaches** to reduce software/web vulnerabilities (3):
  1. **Stopping** vulnerabilities before they occur (improved specification and building methods)
  2. **Finding** vulnerabilities before exploitation (better testing)
  3. **Reducing the impact** (more resilient architectures)
- **Writing safe program code:** security issues: correct algorithm implementation; correct machine instructions for algorithm; valid manipulation of data.
- **Correct use of memory:** dynamic memory allocation issues; **memory leak** = steady reduction in available heap memory until exhausted; older languages lack explicit support (use standard library routines); modern languages handle automatically.
- **SQLi countermeasures (3 categories):**
  - **Defensive coding:** manual defensive coding practices; **parametrised query insertion**.
  - **Detection:** signature based; anomaly based; code analysis.
  - **Run-time prevention:** check queries at runtime against a model of expected queries.
- **Buffer overflow defences:** programmers assume max input size and testing may miss it; safe coding treats **all input as dangerous**. Two approaches:
  - **Compile-time:** harden **new** programs to resist attacks.
  - **Run-time:** detect and abort attacks in **existing** programs.
- **Mitigating web threats:**
  - Validate input (size, type, source)
  - **Parametrized queries → stop SQLi**
  - **Escape output → block XSS**
  - **Disable entities → prevent XXE**
  - **Sanitise paths → block file traversal** (reject `..`)
  - **CSRF tokens** (unique codes per request)
  - **Input filtering → stop command injection**

### Secure SDLC
- Phases: **Requirements → Design → Development → Test → Deployment**.
- Security must be built into the SDLC; **the earlier security is implemented, the cheaper** development will be.
- Security activities mapped across phases: map security and privacy requirements; threat modeling; security design review; security test cases; static analysis; dynamic analysis; peer review; final security review; application security monitoring and response plan.
- Examples: Requirements → define input and path rules; Design → plan CSRF tokens, validation; Coding → use safe APIs (e.g., **PDO – PHP Data Objects**, a PHP extension providing a consistent, secure way to interact with databases like MySQL, PostgreSQL, SQLite); Testing → test traversal, forgery attempts.

---

## Quick recall lists (all from the slides above)
- **Defense-in-depth layers (Lecture 20, 5):** Physical, Network, Host, Application, Data.
- **Infrastructure security layers (Lectures 18–19):** L1 Perimeter Defense; L2 OS & Application Server Security; L3 Host Protection; L4 Data/Information Protection.
- **Authentication factors (3):** something you know / have / are.
- **Authentication techniques (4):** password, token, certificate (PKI), biometric.
- **Biometric types:** Physiological (fingerprint, face, iris/retina, DNA); Behavioral (keystroke dynamics, voice, gait).
- **Biometric system components (4):** sensor, feature extractor, database, matching algorithm.
- **Password attacks (7):** brute force, dictionary, phishing, keylogging, credential stuffing, rainbow table, shoulder surfing.
- **Access control models:** RBAC, MAC, DAC (+ ABAC in IAM terms). **Principles:** least privilege, need-to-know, separation of duties.
- **Firewall types:** packet filtering (stateless), stateful, application proxy (application-level gateway), circuit-level proxy, NGFW (advanced), WAF, host-based/personal. Policies: forward/permit, discard, drop.
- **IDS types:** HIDS, NIDS, distributed/hybrid. **Approaches:** anomaly vs signature/heuristic (misuse). **IDS components:** sensors, analysers, user interface.
- **Cloud:** IaaS/PaaS/SaaS; public/private/hybrid; shared responsibility model.
- **Data states:** at rest, in transit, in use. **Data types:** structured, semi-structured, unstructured. **Classification:** public, internal, confidential, restricted. **Backups:** full, incremental, differential.
- **Endpoint solutions:** antivirus, EDR, XDR, MDM. **App testing:** SAST, DAST, IAST, Pentest.
- **XSS types:** stored/persistent, reflected, DOM-based. **SQLi types:** tautology, end-of-line comment, piggybacked, inferential.
