# CYC205 Introduction to Cyber Security: Lectures 1 to 6, Syllabus and CDF (full extraction)

Instructor: Dr. Sulma Rashid (COMSATS University Islamabad, Dept. of Computer Science).
Source: the course slide PDFs. Content is kept close to the slide wording so that it can be used for MCQs, one-word answers and short questions.

---

## Lecture 1: Topics in Cyber Security / Introduction to Cyber Security Overview (updated Fall 26)

### Introduction to Cyber Security
- **Cyber Security** is the practice of protecting **systems, networks, and data** from cyber attacks.
- It ensures **confidentiality, integrity, and availability** of information.
- With digital transformation, cyber security has become a **national and organizational priority**.

### CIA Triad (Core Principles)

**1. Confidentiality**
- **Definition:** Ensuring that only authorized users can access specific data or information.
- **Purpose:** Protect sensitive information from being disclosed to unauthorized people.
- **How it is enforced:**
  - Passwords and PINs
  - Multi-factor authentication (MFA)
  - Encryption of data (e.g., emails, databases)
  - Access control lists (ACLs)
- **Example:** Your bank account information should be accessible only to you. If someone else gains access without permission, confidentiality is violated.

**2. Integrity**
- **Definition:** Ensuring that data remains accurate, consistent, and unaltered except by authorized actions.
- **Purpose:** Prevents unauthorized modification, corruption, or tampering of information.
- **How it is enforced:**
  - Hashing (checksums to detect changes)
  - Digital signatures
  - File permissions
  - Version control systems
- **Example:** When you transfer $100 online, integrity ensures that exactly $100 is transferred and the transaction is not altered in transit.

**3. Availability**
- **Definition:** Ensuring that data, services, and systems are accessible when needed by authorized users.
- **Purpose:** Prevents downtime and ensures business continuity.
- **How it is enforced:**
  - Redundant systems / backup servers
  - Load balancing
  - DDoS protection
  - Regular maintenance
- **Example:** You want to access your online banking account at 10 PM; availability ensures the service is online and responsive.

### Rising Cyber Attack Statistics (infographic slide; text extraction partly garbled)
- Number of attacks by year: **2021: 31 Million**, **2022: 42 Million**, **2023: 51 Million**.
- **+65% increase** (overall growth shown in the infographic).
- **8.5 billion records exposed**.
- **+88%** (another growth figure on the slide; label unclear in extraction).
- **54% increase in ransomware attacks**.
- **$10.5 trillion yearly cost (of cybercrime) by 2025**.

### 1. What Are Cyber Attacks?
- A **cyber attack** is any attempt by hackers or malicious actors to **access, damage, or steal** digital information from computers, networks, or devices **without authorization**.
- **Common targets:**
  - Individuals (personal data, financial accounts)
  - Organizations (companies, hospitals, banks)
  - Governments (critical infrastructure, defense systems)
- **Types of cyber attacks (6 on the slide):**
  - **Phishing:** Tricking people into giving sensitive info via fake emails or messages.
  - **Malware:** Malicious software like viruses, ransomware, or spyware.
  - **Ransomware:** Hackers encrypt your data and demand payment to unlock it.
  - **Denial of Service (DoS/DDoS):** Overwhelming a system to make it unavailable.
  - **Man-in-the-middle attacks:** Intercepting communication between users.
  - **SQL Injection / Web Exploits:** Attacks targeting websites and databases.

### 2. Why Are Cyber Attacks Rising? (5 reasons)
- **Digital Transformation:** More businesses, governments and individuals are online, increasing the **"attack surface"**. E.g., cloud services, remote work and IoT devices all create new vulnerabilities.
- **Sophisticated Tools:** Hackers now have access to advanced hacking tools, AI and malware kits, making attacks easier even for less experienced attackers.
- **Financial Motivation:** Cybercrime is highly profitable. Ransomware, data theft and fraud can earn millions, attracting more cybercriminals.
- **Weak Security Practices:** Weak passwords, outdated software, or failure to implement basic security measures make attacks easier.
- **Global Events:** Pandemics or political conflicts increase attacks. Hackers exploit crises to launch phishing campaigns, ransomware or misinformation attacks.

### 3. Consequences of Rising Cyber Attacks (5)
- **Financial Losses:** Billions of dollars lost globally every year.
- **Data Breach & Privacy Issues:** Personal, financial or medical records can be stolen.
- **Reputation Damage:** Organizations lose trust among customers and partners.
- **Operational Disruption:** Critical services can be halted (hospitals, transport systems, power grids).
- **National Security Threats:** Attacks on government infrastructure or defense systems.

### 4. How to Mitigate Cyber Attacks (6)
- Strong Passwords & Multi-Factor Authentication (MFA)
- Regular Software Updates & Patches
- Employee Awareness & Cybersecurity Training
- Firewalls, Antivirus, and Endpoint Security
- Regular Backups of Critical Data
- Network Monitoring & Incident Response Plans

### 5. Trend Overview
- Cyber attacks are increasing not just in number but also in **sophistication**.
- **Ransomware attacks on hospitals and schools** have risen dramatically in the **past 5 years**.
- **AI-driven attacks** are becoming common, automating phishing and malware spread.

### Why Cyber Security is Important
- Increasing cyber crimes (data theft, ransomware, identity fraud)
- Heavy reliance on the internet and cloud systems
- Protection of sensitive data (personal, financial, medical)
- Compliance with laws and regulations

### Common Cyber Threats (5)
- Malware (Virus, Worms, Trojans, Ransomware)
- Phishing attacks
- Denial of Service (DoS/DDoS)
- Man-in-the-Middle attacks
- Insider threats

### Malware Types (graphic)
- Graphic labels: **Virus, Ransomware, Spyware, Adware, Trojan, Rootkit**.

### Types of Malware (text slide)
- **Virus:** Attaches to files and spreads.
- **Worm:** Self-replicates **without user action**.
- **Trojan:** Disguised as legitimate software.
- **Ransomware:** Encrypts data for ransom.

### Malware Lifecycle (graphic)
- Stages shown: **Delivery → Exploitation → Infection → Deployment → Payload** (labels on a cycle diagram; the exact order is not explicit in the extracted text).

### Cyber Security Domains (list slide, 6)
- Network Security
- Application Security
- Information Security
- Cloud Security
- Endpoint Security
- Mobile Security

### Cyber Security Domains Wheel (graphic)
- Around a central "Cyber Security": **Data Security, Security Operations, Network Security, Application Security, Cloud Security, Identity & Access Management, Governance Risk & Compliance (GRC), Endpoint Security**.

### Network Security
- Firewalls
- Intrusion Detection & Prevention Systems (**IDS/IPS**)
- Virtual Private Networks (**VPNs**)
- Secure network architecture

### Application Security
- Secure coding practices
- Vulnerability assessment
- Penetration testing
- Protection against **SQL injection, XSS, CSRF**
- **XSS: Cross-Site Scripting.** A web security vulnerability where an attacker **injects malicious script (usually JavaScript) into a trusted website**.
- **CSRF: Cross-Site Request Forgery.** Tricks a **logged-in user's browser** into sending an **unwanted request** to a website where the user is already authenticated.
  - Example: A victim is logged into a banking website. A malicious website attempts to trigger a money-transfer request using the victim's existing session.

### Authentication & Authorization
- Passwords & PINs
- Multi-Factor Authentication (MFA)
- Biometric systems
- Role-Based Access Control (**RBAC**)

### MFA (Multi-Factor Authentication) Flow ("More than one factor = Stronger security")
1. **User enters username and password** (first factor).
2. **System verifies the credentials** against the authentication server.
3. **System requests the second factor** (e.g., OTP / SMS code, authenticator app, biometric scan, or security key).
4. **User provides the second factor** (enters the OTP, approves the request in the authenticator app, or uses a biometric or security key).
5. **System verifies the second factor** (validates it with the authentication server).
6. **Access granted** (if both factors are valid, the user is authenticated).
- **Why MFA?** Protects against stolen passwords; reduces the risk of unauthorized access; helps prevent account takeover; essential for sensitive data and systems.
- **Common MFA factors (4):**
  - **Something you know** (password, PIN)
  - **Something you have** (phone, security key)
  - **Something you are** (biometric)
  - **Something you do** (behavioral / gesture)

### Cryptography Basics
- Encryption vs Decryption
- Symmetric & Asymmetric Encryption
- Hashing
- Digital signatures

### Encryption Process (diagram slide)
- **Encryption** converts readable data (**plain text**) into unreadable form (**cipher text**) using a **key**, so that only authorized parties can access it.
- Steps:
  1. **Plain Text:** original data (message or file) in readable form.
  2. **Encryption Algorithm:** data processed using an algorithm (e.g., **AES, RSA, or ChaCha20**) with a secret key.
  3. **Cipher Text:** unreadable output, even if intercepted.
  4. **Decryption:** the authorized receiver uses the correct key and the same algorithm to reverse the process.
  5. **Plain Text (Recovered):** original data restored.
- Example in diagram: "Hello World!" → encryption algorithm → "9F4A3B6C 2D8E7F1A 5C9D0E3B" → decryption algorithm → "Hello World!".
- **Key components:**
  - **Encryption Key:** secret information used to encrypt the data.
  - **Decryption Key:** used to decrypt the data (often the same key, or a related key).
  - **Algorithm:** mathematical process that transforms the data using the key.
- **Types of Encryption:**
  - **Symmetric Encryption:** **same key** for encryption and decryption; faster, simpler. Examples: **AES, ChaCha20**.
  - **Asymmetric Encryption:** **public and private keys**; more secure for key exchange and digital signatures. Examples: **RSA, ECC**.
- **Formula (in short):** **Encryption = Plain text + Algorithm + Key → Cipher text**; **Decryption = Original data**.
- **Why it matters:** protects sensitive data (passwords, financial information); ensures confidentiality (even if intercepted); provides data integrity (prevents tampering); builds trust in communication (e.g., **HTTPS**, secure messaging).

### Cyber Security Attacks Lifecycle (5 phases, hacking phases)
1. Reconnaissance
2. Scanning
3. Gaining Access
4. Maintaining Access
5. Covering Tracks

### The Cyber Kill Chain (**Lockheed Martin**), 7 stages
Describes the stages an attacker goes through to achieve a cyber objective, from initial reconnaissance to completing the mission.
1. **Reconnaissance:** attacker gathers information about the target to identify vulnerabilities and valuable assets. (OSINT, target profiling, scanning)
2. **Weaponization:** attacker crafts a malicious payload and delivers it in a way that bypasses defenses. (Malware creation, exploit development, malicious documents/links/files)
3. **Delivery:** attacker transmits the payload to the target (e.g., via email, web, removable media). (Phishing, drive-by download, USB / removable media)
4. **Exploitation:** attacker exploits a vulnerability to execute the payload on the target system. (Software flaws, configuration errors, privilege escalation)
5. **Installation:** attacker installs malicious software (e.g., backdoor, rootkit) to maintain access. (Persistence, registry changes, scheduled tasks)
6. **Command & Control (C2):** attacker establishes a channel to communicate with the compromised system. (C2 communication, encrypted channels, remote access)
7. **Actions on Objectives:** attacker achieves the final goal, such as data theft, disruption, or espionage. (Data exfiltration, lateral movement, system destruction)
- Adversary goal shown as: **Gain access → Maintain access → Achieve objective**.

### Cyber Security Tools (list slide)
- Antivirus software
- Firewalls
- SIEM systems
- Vulnerability scanners
- Malware analysis tools

### Cyber Security Tools Dashboard (graphic): tools by category
- **Malware Analysis:** PEStudio, Ghidra, IDA Pro, Cuckoo Sandbox
- **Network Analysis:** Wireshark, tcpdump, Nmap, Zeek
- **SIEM:** Splunk, ELK Stack, Graylog, QRadar
- **Endpoint Detection & Response (EDR):** CrowdStrike, Microsoft Defender, SentinelOne, Carbon Black
- **Threat Intelligence:** MISP, OpenCTI, AlienVault OTX, VirusTotal
- **Forensics:** Volatility, EnCase, FTK, Autopsy
- **Vulnerability Assessment:** Nessus, OpenVAS, Qualys, Vega
- **Web Application Security:** Burp Suite, OWASP ZAP, Nikto, SQLMap
- Dashboard tagline: "Detect. Analyze. Respond." Sample "Threats by Type" (12 total): Malware 5 (42%), Phishing 3 (25%), Suspicious Login 2 (17%), Data Exfiltration 1 (8%), Other 1 (8%). (Illustrative numbers only.)

### Cyber Laws & Ethics
- Data protection laws
- Cyber crime laws
- Ethical hacking principles
- Responsible disclosure
- Graphic ("Cyber Law & Justice: Protecting Rights | Regulating Technology | Building a Safer Digital World") areas: **Cybercrime Laws, Data Privacy & Protection, Digital Evidence, International Cooperation, Compliance & Regulation** (also labels: Privacy Rights, International Law, Security, Justice).

### Careers in Cyber Security
- Security Analyst
- Penetration Tester
- SOC Analyst
- Digital Forensics Expert
- Malware Analyst

### Cyber Security Career Roadmap (graphic): "Learn → Gain Experience → Build Expertise → Grow Your Career"
1. **Get Started (0 to 6 months):** understand the field & career options; take online courses (e.g., Coursera, TryHackMe); build a home lab (VirtualBox, Kali Linux); join cybersecurity communities.
2. **Learn the Fundamentals (6 to 12 months):** cyber security concepts; risk & threats; security frameworks (**NIST, ISO 27001**); basic programming & scripting.
3. **Build Core Skills (1 to 2 years):** networking & operating systems; security tools & SIEM; scripting & automation (Python, Bash); vulnerability assessment & penetration testing.
4. **Hands-on Experience (2 to 3 years):** work on real-world projects; participate in **Capture The Flag (CTF)**; contribute to open source; gain industry certifications.
5. **Advanced Specialization (3 to 5 years):** threat intelligence & incident response; cloud security (AWS/Azure/GCP); DevSecOps / security automation; advanced forensics & malware analysis.
6. **Leadership & Specialization (5+ years):** Cyber Security Architect / Consultant; Security Manager / **CISO**; Researcher / Faculty; specialized roles (Cloud Security, IoT Security, AI Security, GRC).
- **Key skills:** Networking & Security; Operating Systems (Linux/Windows); Programming (Python, Shell, C); Security Tools (Wireshark, Nmap, Metasploit); Problem Solving & Analytical Thinking; Communication & Teamwork.
- **Popular certifications:** CompTIA Security+; **CEH** (Ethical Hacking); **CISSP**; **OSCP** (Pentesting); **CISM** (Security Management); **GIAC** (Specialized).
- **Career opportunities:** Security Analyst, SOC Analyst, Penetration Tester, Incident Responder, Security Engineer, Security Consultant, Cyber Security Manager, Researcher / Academic.

### Future Trends in Cyber Security
- Artificial Intelligence in security
- **Zero Trust Architecture**
- Cloud-native security
- IoT security challenges
- AI + Cyber Security graphic ("Smarter Defenses, Safer Tomorrow"):
  - **Machine Learning:** detects patterns and anomalies
  - **Threat Detection:** identifies malware, attacks and insider threats
  - **Predictive Analytics:** forecasts threats and risks
  - **Automation:** responds to incidents faster
  - **Natural Language Processing:** analyzes text & user behavior
  - **Intelligent Agents:** monitor and assist continuously
  - **Access Control:** prevents unauthorized access
  - **Data Protection:** secures sensitive information
  - **Incident Response:** quickly contains and mitigates threats
  - **Risk Management:** reduces vulnerabilities and ensures compliance

### Summary
- Cyber security protects digital assets.
- Threats are increasing rapidly.
- Strong security requires **technology + people + processes**.
- Cyber security is a growing and essential field.

### Discussion Questions (Lecture 1)
- Why is cyber security important for individuals?
- Can technology alone stop cyber attacks? (Expected angle: no, it needs technology + people + processes.)
- What area of cyber security interests you?

---

## Lecture 2a: Introduction to Data Security: Personal & Organizational Data

### Learning Objectives
- Understand personal vs organizational data
- Identify types of sensitive data
- Explain what a security breach is
- Analyze impacts of data breaches
- Understand why data protection is critical

### What is Data?
- Data = **raw facts and information**.
- Can be **digital or physical**.
- Valuable asset for individuals and organizations.
- Requires protection from misuse.

### Classification of Data (4)
- Personal Data
- Organizational Data
- Public Data
- Sensitive / Confidential Data

### What is Personal Data?
- Information related to an **identifiable individual**.
- Examples: name, address, phone number; **CNIC / Passport number**; email, social media profiles; health and financial records.

### Types of Personal Data (3)
- **Identifiable Data:** Name, CNIC
- **Sensitive Personal Data:** health records, biometric data, financial information
- **Behavioral Data:** browsing history, location data

### Importance of Protecting Personal Data
- Prevents identity theft
- Maintains privacy
- Protects individuals from fraud
- Builds trust in digital systems

### What is Organizational Data?
- Information **owned, created, or managed by an organization**.
- Examples: employee records; customer databases; financial statements; intellectual property.

### Types of Organizational Data (5)
- Operational Data (daily operations)
- Financial Data
- Customer Data
- Strategic Data
- Intellectual Property

### Sensitive Organizational Data
- Trade secrets
- Product designs
- Research data
- Business strategies
- Security credentials

### Why Organizational Data is Valuable
- Competitive advantage
- Business continuity
- Legal compliance
- Reputation and trust

### Personal vs Organizational Data (comparison table)
| Personal Data | Organizational Data |
|---|---|
| Belongs to individuals | Belongs to organizations |
| Privacy-focused | Business-focused |
| Legal protection | Regulatory compliance |

### What is a Security Breach?
A security breach occurs when:
- There is unauthorized access
- Data is stolen, leaked, or altered
- Confidentiality, integrity, or availability is compromised

### Common Causes of Security Breaches (5)
- Weak passwords
- Phishing attacks
- Malware and ransomware
- Insider threats
- Misconfigured systems

### Types of Security Breaches (4)
- Data theft
- Data leakage
- Data loss
- System compromise

### Impact of Security Breach on Personal Data (5)
- Identity theft
- Financial loss
- Privacy violation
- Emotional stress
- Long-term reputation damage

### Real-Life Examples (Personal Data)
- Bank account hacking
- Social media account takeover
- Medical record exposure

### Impact of Security Breach on Organizations (5)
- Financial losses
- Legal penalties
- Loss of customer trust
- Business disruption
- Reputation damage

### Financial Impact on Organizations
- Fines and penalties
- Lawsuits
- Recovery and incident response costs
- Loss of revenue

### Legal and Regulatory Impact
- Violation of data protection laws
- **GDPR** = General Data Protection Regulation; **HIPAA** = Health Insurance Portability and Accountability Act; local cyber laws
- Audits and investigations

### Reputational Damage
- Loss of customer confidence
- Negative media coverage
- Brand value reduction

### Operational Impact
- Downtime
- Loss of productivity
- Disruption of services
- Delayed decision-making

### Impact on Employees
- Job insecurity
- Loss of morale
- Increased monitoring and controls

### Long-Term Consequences
- Reduced market position
- Increased security costs
- Trust rebuilding challenges

### Case Study (Brief)
- A company suffers a customer data breach; millions of records exposed; financial loss + legal action; loss of customer trust.

### Role of Cybersecurity in Data Protection (4)
- Prevent unauthorized access
- Detect threats early
- Respond to incidents
- Ensure compliance

### Best Practices to Protect Data
- Strong passwords & MFA
- Encryption
- Regular updates
- Employee awareness training

### Shared Responsibility Model (3 parties)
- **Individuals:** safe online behavior
- **Organizations:** security policies & controls
- **Governments:** laws and regulations

### Key Takeaways
- Data is a critical asset.
- Personal and organizational data need protection.
- Security breaches have serious impacts.
- Cybersecurity is essential for trust and safety.

### Discussion Questions (Lecture 2a)
- Why is personal data protection important?
- How can organizations reduce breach risks?
- What would you do if your data was breached?

---

## Lecture 2b: History of the Internet, Cyber Security & Cyber Crime

### Learning Objectives
- Understand the origin of the Internet
- Identify the first email and first website
- Explain the positive and negative impacts of the Internet
- Define Cyber Security
- Understand the evolution of cybercrime

### PART 1: History of the Internet

**What is the Internet?**
- A **global network of interconnected computers**.
- Enables communication, information sharing, and services.
- Backbone of modern digital life.

**Early History**
- **1960s:** concept of **packet switching**.
- Developed for **military and academic research**.
- Funded by the **U.S. Department of Defense**.

**ARPANET**
- Created in **1969**.
- **First operational packet-switching network**.
- Connected universities and research centers.

**First Email**
- Sent in **1971**.
- By **Ray Tomlinson**.
- Introduced the **@ symbol**.
- First message was a **test message** (not meaningful text).

**Importance of Email**
- Revolutionized communication.
- Faster than postal mail.
- Still widely used today for formal communication.

**Development of the World Wide Web (WWW)**
- The WWW is a system of **interlinked web pages** accessed using a **web browser** (Chrome, Edge, Firefox, Safari).
- **The Internet existed before the Web.**
- The Web made the Internet user-friendly.
- Introduced websites and hyperlinks.
- **Key components (5):**
  - **Web pages:** written mainly in **HTML**
  - **Web browsers:** software to view pages (Chrome, Firefox, etc.)
  - **Web servers:** computers that store and deliver websites
  - **URLs:** website addresses (e.g., https://www.example.com)
  - **HTTP/HTTPS:** rules (protocols) for transferring web data

**First Website**
- Launched in **1991**.
- By **Tim Berners-Lee**.
- Address: **info.cern.ch**.
- Explained how the World Wide Web works.

**Growth of the Internet**
- **1990s:** public access expands.
- **2000s:** e-commerce and social media.
- **2010s:** mobile internet & cloud computing.

### PART 2: Impact of the Internet

**Positive Impact**
- Global communication
- Easy access to information
- Online education
- E-commerce and digital banking

**Impact on Education:** online courses and virtual classrooms; research and knowledge sharing; distance learning opportunities.

**Impact on Business:** online marketing; global reach; remote work; digital entrepreneurship.

**Social Impact:** social media connectivity; cultural exchange; community building.

**Negative Impact**
- Privacy issues
- Cyber crime
- Internet addiction
- Spread of misinformation

**Social and Psychological Issues:** cyberbullying; online harassment; reduced face-to-face interaction.

### PART 3: Introduction to Cyber Security
- **Cyber Security** is the practice of protecting **systems, networks, and data** from cyber attacks and unauthorized access.
- **Why important:** protects personal data; secures organizational assets; ensures business continuity; builds user trust.
- **Cyber Security Objectives (CIA Triad):**
  - **Confidentiality:** prevent unauthorized access
  - **Integrity:** ensure data accuracy
  - **Availability:** ensure systems are accessible
- **Common Cyber Threats:** Malware; Phishing; Ransomware; Denial of Service (DoS).

### PART 4: History of Cyber Crime
- **Cyber crime** refers to illegal activities carried out using **computers, networks, the Internet**.
- **Early Cyber Crimes (1970s to 1980s):** unauthorized access (hacking); **phone phreaking**.
- **First Known Malware:** **Creeper Virus (1971)**. Displayed the message: **"I'm the Creeper, catch me if you can!"**
- **Evolution of Cyber Crime:**
  - **1990s:** viruses and email worms
  - **2000s:** financial fraud
  - **2010s:** ransomware and data breaches
- **Modern Cyber Crimes:** identity theft; online scams; banking fraud; cyber terrorism.
- **Cyber Crime Targets:** individuals; businesses; governments; critical infrastructure.
- **Impact of Cyber Crime:** financial losses; privacy violations; national security threats; loss of trust.
- **Role of Cyber Laws (4):** prevent cyber crime; protect users; punish offenders; promote safe internet usage.
- **Future Trends:** increase in cyber attacks; AI-powered attacks; greater need for cyber security professionals.

### Key Takeaways
- Internet changed the world.
- It has both positive and negative impacts.
- Cyber security is essential.
- Cyber crime is evolving rapidly.

### Discussion Questions (Lecture 2b)
- Is the Internet more beneficial or harmful?
- How can individuals stay safe online?
- What role does cyber security play in daily life?

### Quick date/fact table (Lecture 2b)
| Fact | Answer |
|---|---|
| Packet switching concept | 1960s |
| ARPANET created | 1969 |
| ARPANET funded by | U.S. Department of Defense |
| First email | 1971, Ray Tomlinson, introduced @ |
| First known malware | Creeper Virus, 1971 |
| First website | 1991, Tim Berners-Lee, info.cern.ch |
| Web pages written in | HTML |
| Early cyber crime era | 1970s to 1980s (hacking, phone phreaking) |

---

## Lecture 4 (Syllabus Lecture 3): Introduction to Cyber Security: CIA Triad, Authenticity and Accountability

### Learning Objectives
- Define Cyber Security
- Explain the CIA Triad
- Understand Confidentiality, Integrity, and Availability
- Explain Authenticity and Accountability
- Understand the importance of these principles

### What is Cyber Security?
- The practice of protecting **computers, networks, systems, data** from **unauthorized access, attacks, and damage**.

### Why Cyber Security is Important
- Increasing cyber attacks
- Protection of personal and organizational data
- Secure online transactions
- Trust in digital systems

### Areas of Cyber Security (5)
- Network Security
- Application Security
- Information Security
- Endpoint Security
- Cloud Security

### Cyber Threat Landscape (5)
- Malware
- Phishing
- Ransomware
- Insider threats
- Denial of Service (DoS)

### Core Principles of Cyber Security (5)
- **Confidentiality**
- **Integrity**
- **Availability**
- **Authenticity**
- **Accountability**

### What is the CIA Triad?
- A **model that guides cyber security policies**.
- **C = Confidentiality, I = Integrity, A = Availability**.

### Importance of CIA Triad
- Foundation of information security
- Helps in risk assessment
- Guides security controls
- Ensures data protection

### Confidentiality
- **Definition:** Information is accessible **only to authorized users**; data is protected from **unauthorized disclosure**.
- **Examples:** password-protected accounts; encrypted emails; bank account details; medical records.
- **Controls:** authentication (passwords, biometrics); encryption; access control; data classification.

### Integrity
- **Definition:** Data remains **accurate**; data is **not altered without authorization**.
- **Examples:** exam results; financial records; medical data; software source code.
- **Controls:** hash functions; digital signatures; version control.

### Availability
- **Definition:** Systems and data are **accessible when needed**; authorized users are **not denied access**.
- **Examples:** online banking systems; hospital information systems; university portals; e-commerce websites.
- **Controls:** backups; redundancy; disaster recovery plans; protection against DoS attacks.

### Relationship Between CIA Elements
- Balance is essential.
- **Too much security can reduce availability.**
- **Poor integrity affects trust.**

### Authenticity
- **Definition:** Users are **who they claim to be**; data comes from a **genuine source**.
- **Examples:** digital certificates; email sender verification; secure login systems.
- **Mechanisms:** authentication systems; digital signatures; certificates (**PKI**, Public Key Infrastructure).

### Accountability
- **Definition:** Actions can be **traced to a specific user**; users are **responsible for their actions**.
- **Examples:** system logs; audit trails; user activity monitoring.
- **Mechanisms:** logging and monitoring; user IDs; time-stamped records; security audits.

### CIA Triad + Authenticity & Accountability
- Strengthens overall security.
- Supports legal and compliance requirements.
- Builds trust and transparency.

### Real-Life Example: Online Banking (mapping)
| Principle | Online banking example |
|---|---|
| Confidentiality | Encrypted data |
| Integrity | Transaction verification |
| Availability | 24/7 access |
| Authenticity | User authentication |
| Accountability | Transaction logs |

### Common Attacks on CIA Triad
| Principle | Attack |
|---|---|
| Confidentiality | Data breaches |
| Integrity | Data tampering |
| Availability | DoS attacks |

### Importance in Daily Life
- Online shopping; social media; digital healthcare; e-learning platforms.

### Key Takeaways
- Cyber Security protects digital assets.
- CIA Triad is the foundation.
- Authenticity and Accountability enhance security.
- Balance between principles is critical.

### Discussion Questions (Lecture 4)
- Which CIA element is most important and why?
- How does poor availability affect users?
- Can security exist without accountability?

---

## Lecture 5 (Syllabus Lecture 4): Reasons and Motivations Behind Cyber Crimes

### Learning Objectives
- Understand why cyber crimes occur
- Explain factors that make cyber crime easy
- Discuss the **Reward-to-Risk ratio** in cyber crimes
- Understand anonymity, espionage, and hacktivism
- Analyze motivations behind cyber attacks

### What is Cyber Crime?
- Cyber Crime = **illegal activity using computers, networks, or the Internet**.
- Targets: individuals, organizations, governments.
- Examples: hacking, identity theft, ransomware, espionage.

### Why Do People Commit Cyber Crimes? (5)
- Financial gain
- Political motives
- Personal revenge
- Curiosity / Challenge
- Social recognition

### Main Reasons Behind Cyber Crimes (6)
- Financial Gain
- Power / Influence
- Ideological Motivation
- Espionage
- Hacktivism
- Anonymity and Low Risk

### Financial Gain
- **Most common motivation.**
- Includes: online fraud; identity theft; ransomware attacks; credit card theft.

### Power and Influence
- Hackers seeking **prestige in hacker communities**.
- Gaining unauthorized access to systems.
- Control over data or networks.

### Ideological / Political Motivation
- Cyber attacks to promote ideas or beliefs.
- Political defacement of websites.
- Online propaganda.

### Espionage
- **Definition:** **Unauthorized access to confidential information**.
- Targets: companies, governments, competitors.
- Goal: **strategic or economic advantage**.
- Examples: corporate trade secret theft; **state-sponsored hacking**; industrial espionage.

### Hacktivism
- **Definition:** Cyber attacks for **activism or political agendas**.
- Combines **"hacking" + "activism"**.
- **Usually non-financial motivation.**
- Examples: website defacements with protest messages; DDoS attacks against governments or corporations; leaking sensitive info to promote a cause.

### Ease of Committing Cyber Crimes
- Low technical barriers
- Easy access to hacking tools
- Availability of tutorials online
- Automation and malware kits

### Factors Increasing Ease
- Global Internet access
- Weak security in many systems
- Lack of awareness among users
- Limited law enforcement reach

### Reward-to-Risk Ratio
- **Definition:** A concept **from criminology** applied to cyber crime.
- **Reward:** financial, political, or social gain.
- **Risk:** chance of getting caught or punished.
- **Example:**
  - **Cyber fraud:** **high reward, low risk** → attractive to criminals.
  - **Physical theft:** **moderate reward, high risk** → less attractive.
- **How it drives cyber crime:** criminals weigh effort vs gain; anonymity reduces perceived risk; minimal legal consequences increase participation.

### Anonymity in Cyber Crimes
- Hackers can hide identity online.
- Use **VPNs, proxies, Tor network**.
- Difficult to trace the source.
- **Effects of anonymity:** encourages bold attacks; increases cyber crime volume; makes investigation and prosecution harder.

### Case Study: Espionage vs Hacktivism (table)
| Motivation | Target | Example | Outcome |
|---|---|---|---|
| Espionage | Company / Govt | Trade secret theft | Economic loss |
| Hacktivism | Govt / NGO | Website defacement | Political message |

### Motivational Factors Summary
- Financial gain → fraud, ransomware
- Ideology / Politics → hacktivism
- Curiosity / Challenge → hacking communities
- Espionage → corporate / state spying
- Anonymity → reduces perceived risk

### Real-Life Examples
- **Hacktivism:** **Anonymous** (group) attacks government and corporate websites. Goal: protest policies, spread awareness.
- **Cyber Espionage:** **state-sponsored attacks** to steal intellectual property, e.g., industrial espionage targeting tech companies.

### Key Takeaways
- Cyber crimes are motivated by rewards, ideology, and anonymity.
- Ease of committing crime makes cyber attacks attractive.
- Reward-to-risk ratio is crucial in understanding cyber criminal behavior.
- **Espionage and hacktivism are specialized forms of cyber crime.**

### Discussion Questions (Lecture 5)
- Why do hackers prefer anonymity?
- How does reward-to-risk ratio affect cyber crime?
- Can hacktivism be justified ethically?

---

## Lecture 6 (Syllabus Lecture 5): Need for Cyber Security & Evolution of Cyber Crimes

### Learning Objectives
- Explain why cyber security is necessary
- Identify damages caused by cyber attacks to organizations
- Understand the history and evolution of cyber crimes
- Classify different types of cyber crimes

### PART 1: Why We Need Cyber Security
**Digital World Today:** heavy reliance on computers and Internet; online banking, e-commerce, cloud services; massive data generation and storage.

**What is Cyber Security? (Quick recall):** protection of systems, networks, and data; prevents unauthorized access and attacks; ensures safe digital operations.

**Why Do We Need Cyber Security?**
- Increase in cyber attacks
- Protection of sensitive data
- Business continuity
- Trust in digital systems

**Growth of Cyber Threats**
- Rise in malware and ransomware
- **Advanced persistent threats (APTs)**
- AI-driven attacks
- Targeting of critical infrastructure

**Data as a Valuable Asset:** personal data; financial data; intellectual property; competitive business information.

**Cyber Security for Individuals:** protects privacy; prevents identity theft; secures online transactions; safe use of social media.

**Cyber Security for Organizations:** protects customer data; ensures operational continuity; maintains reputation; meets legal and regulatory requirements.

### PART 2: Damage to Organizations
**What happens when security fails?** Unauthorized access; data theft or leakage; service disruption; financial loss.

**Types of damage:**
- **Financial Damage:** direct financial loss; ransom payments; cost of system recovery; loss of revenue.
- **Reputational Damage:** loss of customer trust; negative media coverage; brand value decline; **customer churn**.
- **Legal and Regulatory Damage:** violation of cyber laws; heavy fines and penalties; legal actions and lawsuits; compliance audits.
- **Operational Damage:** downtime of systems; business process disruption; reduced productivity; delayed services.
- **Intellectual Property Theft:** loss of trade secrets; competitor advantage; long-term business impact.

**Real-Life Example:** company data breach; millions of customer records leaked; financial loss + trust issues.

### PART 3: History & Evolution of Cyber Crime
- **Cyber crime:** illegal activities using computers or the Internet; targets individuals, organizations, governments.
- **Early history (1970s to 1980s):** **phone phreaking**; unauthorized system access; **curiosity-driven hacking**.
- **First known malware:** **Creeper Virus (1971)**. Displayed a message, **no damage**. Marked the **beginning of the malware era**.
- **1990s:** computer viruses; email worms; website defacements.
- **2000s:** online fraud; credit card theft; **botnets**; spam campaigns.
- **Modern (2010s to present):** ransomware attacks; data breaches; cyber espionage; cyber terrorism.

**Evolution Timeline (as on the slide):**
| Era | Characteristic |
|---|---|
| 1970s | Curiosity-based hacking |
| 1990s | Malware & defacement |
| 2000s | Financial fraud |
| 2010s+ | Organized cyber crime & state-sponsored attacks |

### PART 4: Cyber Crime Classification
Cyber crimes can be classified based on **3 bases**: **Target, Motivation, Nature of attack**.

**1. Classification Based on Target**
- Crimes against individuals
- Crimes against organizations
- Crimes against governments

**Crimes Against Individuals (with definitions on the slide)**
- **Identity theft:** occurs when someone steals another person's personal information (such as **CNIC number, bank details, passwords, or credit card data**) and uses it **without permission**, usually for financial fraud or other crimes.
- **Cyber stalking:** a form of online harassment where a person **repeatedly** uses the internet, social media, email or other digital platforms to **threaten, harass, monitor, or intimidate** someone.
- **Online harassment:** the use of digital platforms to **threaten, insult, intimidate, or harm** someone emotionally, socially, or psychologically.
- **Financial fraud:** the **intentional deception** of a person, bank or organization **for financial gain**; involves stealing money, assets or financial information through dishonest means, often using digital technologies.

**Crimes Against Organizations**
- Data breaches
- Ransomware
- Intellectual property theft
- Insider attacks

**Crimes Against Governments**
- Cyber espionage
- Attacks on critical infrastructure
- Cyber warfare
- Election interference

**2. Classification Based on Motivation**
- Financial gain
- Political / ideological
- Espionage
- Hacktivism

**3. Classification Based on Nature of Attack**
- Malware attacks
- Network attacks
- Social engineering attacks
- Web-based attacks

### Summary Diagram
- Central node: **Cyber Crime**; branches: **Target, Motivation, Attack Type**.
- Targets: Individuals, Businesses, Governments.
- Motivations: Financial Gain, Data Theft, Political & Revenge.
- Attack Types: Phishing, Malware, DDoS Attacks.

### Key Takeaways
- Cyber security is essential in a digital world.
- Cyber attacks cause serious damage to organizations.
- Cyber crimes have evolved over time.
- Understanding classification helps in defense planning.

### Discussion Questions (Lecture 6)
- Why is cyber security critical for organizations?
- Which cyber crime type is most dangerous today?
- How has cyber crime evolved with technology?

---

## CYC205 Syllabus (Version 3.1)

### Course information
- **Course Code:** CYC205
- **Course Title:** Introduction to Cyber Security
- **Credit Hours:** 3(3,0) (lecture hours/week: 3; lab hours/week: 0 in this version)
- **Pre-requisites:** None
- **Catalogue Description:** Overview of cyber security. Topics: Introduction to Cyber Security; Network Security; Types of Network Attacks; Application Security; Mobile Security; Data Security; Infrastructure Security; Defense Against Cyber Attack; Management of Cyber Security; Cyber Investigators; Cyber Security & Industrial Control Systems; Legal Framework for Cyber Security; Cyber Security & Automation.

### Textbooks
1. *Introduction to Cyber Security: Guide to the World of Cyber Security*, **Shinde, A.**, Notion Press, 2021.
2. *Cyber Security*, **Padallan, J. O.** (Jocelyn O. Padallan), Packt, 2019.

### Reference Books
1. *Cybersecurity for Beginners*, **Meeuwisse, R.** (Raef Meeuwisse), Cyber Simplicity Ltd, 2017.
2. *Cybersecurity Essentials*, **Brooks, C. J., Grow, C., Craig, P., Short, D.**, John Wiley & Sons, 2018.

### Week-wise plan (Lecture #, CDF Unit #, Topics, Reference)
| Lec | Unit | Topics covered | Reference |
|---|---|---|---|
| 1 | 1 | Basic Concepts of Personal Data and Organizational Data, and the Impact of a Security Breach on Personal and Organizational Data | Shinde Ch 1 |
| 2 | 1 | History of Internet, Impact of Internet in terms of Positive and Negative | Shinde Ch 1 |
| 3 | 1 | Introduction to Cyber Security: What is CIA Triad, Confidentiality, Integrity, Availability, Authenticity and Accountability | Shinde Ch 2 |
| 4 | 1 | Reasons of Cyber Crimes, Ease of Committing Crime, Reward to Risk Ratio, Anonymity, Espionage, and Hacktivism | Shinde Ch 2 |
| 5 | 1 | Why We Need Cyber Security, Damage to Organizations, History of Cyber Crime (Evolution of Cyber-crimes, Cyber Crime Classification) | Shinde Ch 2 |
| 6 | 1 | Types of Cyber Crimes: Phishing Scams; Cyber Bullying (Forms of Cyber Bullying, Cyber Bullying Places, Effects of Cyber Bullying); Identity Theft; Cyber Stalking; Logic Bombs; DDoS Attack; Salami Attack; Email Bombing; Hacking | Shinde Ch 2 |
| 7 | 1 | Piracy: Software Piracy; Malware: History of Malware and Types of Malware | Shinde Ch 2 |
| 8 | 2 | Cyber Security Components: Attacks: Risks of Zero Days, OSI Layer, and Zero Day | Shinde Ch 3 |
| 9 | 2 | Types of Network Attacks, Common Types of Network Attacks, Port Scanning Techniques, and Difference Between TCP and UDP | Shinde Ch 3 |
| 10 | 2 | Unauthorized Access, Man in the Middle Attacks (MitM; syllabus typo "Idle") and Types of MitM Attacks, Code and SQL Injection Attacks (Types of SQL Injections and Inferential SQLi) | Shinde Ch 3 |
| 11 | 2 | Privilege Escalation, Insider Threats, and Types of Insider Threats | Shinde Ch 3 |
| 12 | 2 | Application Security and Types, Endpoint Security and Types, Identity and Access Management (IAM): Identity Management Solutions Features and Capabilities, IAM Terms | Shinde Ch 3 |
| 13 | 2 | Mobile Security, Data Security, Data Security Technologies, and Drive-By Download | Shinde Ch 3 |
| 14 | 2 | Infrastructure Security: Security Layer-1: Perimeter Defense Security System; Security Layer-2: OS and Application Server Security Systems; Security Layer-3: Host Protection | Shinde Ch 3 |
| 15 | 2 | Security Layer-4: Data/Information Protection, Data Protection Methods, Cloud Computing Categories and Cloud Computing Threats | Shinde Ch 3 |
| 16 | 3 | Fighting Cyber Attacks: Defense in Depth, Physical Security: System/Application Security, Network Security and Biometrics, and Access Control Policy | Shinde Ch 4 |
| 17, 18 | | **Mid Term Exam** | |
| 19 | 3 | Authentication: Two-Factor, Multi-Factor Authentication & Authentication Techniques. Biometric: Physiological Characteristics, Behavioral Characteristics, Pros and Cons of using Biometrics | Shinde Ch 4 |
| 20 | 3 | Passwords: Password Security Attacks and Remedy, and Password Manager | Shinde Ch 4 |
| 21 | 3 | Cryptography: History of Cryptography, Types of Cryptography Schemes, Encryption Applications, and Encryption Protocol | Shinde Ch 4 |
| 22 | 4 | Management of Cyber Security: Digital Security Mistakes, Management Model | Jocelyn (Padallan) Ch 3 |
| 23 | 4 | Levels of Cyber Security Model, Risk Management, Risk Assessment, Risk Mitigation and Assessment | Jocelyn Ch 3 |
| 24 | 5 | Cyber Investigators: Examining Cyber Crime, Cyber Crime Scene Processing, and Obstacles to Evidence | Jocelyn Ch 4 |
| 25 | 6 | Cyber Security and Industrial Control Systems: Vulnerabilities of ICS, and Effects on ICS | Jocelyn Ch 6 |
| 26 | 6 | Boundaries to Improving Cyber Security | Jocelyn Ch 6 |
| 27 | 7 | Legal Framework for Cyber Security: Law Restricting Cyber War | Jocelyn Ch 7 |
| 28 | 7 | International & Pakistan Cyber Crime Act | Jocelyn Ch 7 |
| 29 | 8 | Cyber Security and Automation: Guidelines for Dependable Automation, Honeypot Front-End Interface, and Event Monitor | Jocelyn Ch 8 |
| 30 | 8 | Usage of SNMP in SCADA Environments, Automatic Operation of Security Controls, and Security Content Automation Protocol (SCAP) | Jocelyn Ch 8 |
| | | **Final Term Exam** | |

Note on numbering: the slide files are numbered differently from the syllabus. Slide "Lecture 2a" = syllabus Lec 1; "Lecture 2b" = Lec 2; slide "Lecture 4" = Lec 3 (CIA); slide "Lecture 5" = Lec 4 (reasons of cyber crime); slide "Lecture 6" = Lec 5 (need for cyber security, evolution, classification). Slide "Lecture 1" is an overview of the whole course.

### Student Outcomes (SOs) referenced
- **SO 1:** Apply knowledge of computing fundamentals, a computing specialization, and mathematics, science and domain knowledge to the abstraction and conceptualization of computing models from defined problems and requirements.
- **SO 2:** Identify, formulate, research literature, and solve complex computing problems reaching substantiated conclusions using fundamental principles of mathematics, computing sciences and relevant domain disciplines.
- **SO 7:** Understand and assess societal, health, safety, legal and cultural issues within local and global contexts, and the consequential responsibilities relevant to professional computing practice.
- **SO 8:** Understand and commit to professional ethics, responsibilities and norms of professional computing practice.

### Course Learning Outcomes (CLOs), syllabus version
| CLO | Unit | Outcome | Bloom level | SO |
|---|---|---|---|---|
| CLO-1 | 1 | State the fundamental concepts of cyber security | Understanding | 1 |
| CLO-2 | 2 | Recognize various types of security including network, application, mobile, data and infrastructure | Understanding | 1 |
| CLO-3 | 3 | Determine different mitigating strategies against cyber-attacks | Applying | 1, 2 |
| CLO-4 | 4 to 8 | Comprehend the concepts of cyber security management, legal issues and automation | Understanding | 1, 7, 8 |

### CLO Assessment Mechanism (syllabus)
| Tool | CLO-1 | CLO-2 | CLO-3 | CLO-4 |
|---|---|---|---|---|
| Quizzes | Quiz 1 | Quiz 2 | Quiz 3 | Quiz 4 |
| Assignments | - | Assignment 1 | Assignment 2 & 3 | Assignment 4 |
| Mid Term Exam | Mid Term | Mid Term | Mid Term | - |
| Final Term Exam | (one or more cells say "Final Term Exam"; column placement is lost in the PDF text extraction; since CLO-4 is not covered in the mid and units 4 to 8 come after the mid, the final certainly assesses CLO-4 and likely CLO-3) | | | |

### Course Assessment (Theory) weightage
| Quizzes | Assignments | Mid Term Exam | Terminal (Final) Exam | Total |
|---|---|---|---|---|
| 15 | 10 | 25 | 50 | 100 |

### Policies
- **Attendance:** every student must attend **80%** of lectures (and lab); students short of attendance are **not allowed to appear in the terminal exam**.
- **Passing:** minimum passing marks **50%** (if there is a lab, also 50% in the lab).
- **Missing exam:** **no makeup exam for the final exam under any circumstance**; for a missed mid-term with a legitimate reason, the grade is determined by Department policy; official excuse must be given within **one week**.
- **Academic integrity / plagiarism:** CUI policies apply; plagiarism and copying prohibited with serious consequences.

### CUI Grading scale
| Grade | Marks | Credit points |
|---|---|---|
| A | >= 85 | 3.67 to 4.00 |
| A- | 80 to 84 | 3.34 to 3.66 |
| B+ | 75 to 79 | 3.01 to 3.33 |
| B | 71 to 74 | 2.67 to 3.00 |
| B- | 68 to 70 | 2.34 to 2.66 |
| C+ | 64 to 67 | 2.01 to 2.33 |
| C | 61 to 63 | 1.67 to 2.00 |
| C- | 58 to 60 | 1.31 to 1.66 |
| D+ | 54 to 57 | 1.01 to 1.30 |
| D | 50 to 53 | 0.10 to 1.00 |
| F | < 50 | 0.00 |

---

## CYC205 Course Description Form (CDF Version 4.0)

### Course information
- **Course Code:** CYC205; **Title:** Introduction to Cyber Security
- **Credit Hours: 3(2,1)**: Lecture Hours/Week: **2**; Lab Hours/Week: **1** (note: differs from Syllabus V3.1, which says 3(3,0); the CDF V4.0 includes a lab component)
- **Pre-requisites:** None

### Course Objectives
- To provide basic concepts and terminology used in the information and cyber security fields.
- To provide an introduction to common cyber security threats, vulnerabilities and risks related to web applications, networks, software and mobile applications.
- To differentiate between the various forms of malware and how they affect computers and networks.

### Course Content
Same catalogue description as the syllabus (13 topic areas listed above).

### Unit-wise Major Topics (teaching hours)
| Unit | Topics | Hours |
|---|---|---|
| 1 | Introduction to Cyber Security: CIA Triad (Confidentiality, Integrity, Availability), Reasons for Cyber Crimes, History of Cyber Crime, and Types of Cyber Crimes | 3 |
| 2 | Network Security; Types of Network Attacks; Application Security; Mobile Security; Data Security; Infrastructure Security | 6 |
| 3 | Defense Against Cyber Attack: Physical Security, Authentication, Cryptography, Firewall, Data Loss Prevention, Antivirus Software, Virtual Private Network, Web Browser, and Data Backup | 6 |
| 4 | Management of Cyber Security: Digital Security Mistakes, Management Model, Levels of Cyber Security Model, Risk Management, Risk Assessment, Risk Mitigation, and Assessment | 3 |
| 5 | Cyber Investigators: Examining Cyber Crime, Cyber Crime Scene Processing, Obstacles to Evidence | 3 |
| 6 | Cyber Security & Industrial Control Systems: Vulnerabilities of ICS, Effects on ICS, Boundaries to Improving Cyber Security | 3 |
| 7 | Legal Framework for Cyber Security: Law Restricting Cyber War, International & Pakistan Cyber Crime Act | 3 |
| 8 | Cyber Security & Automation: Guidelines for Dependable Automation, Honeypot Front-End Interface, Event Monitor, Usage of SNMP in SCADA Environments, Automatic Operation of Security Controls, Security Content Automation Protocol | 3 |
| | **Total contact hours** | **30** |

### CLOs and Graduate Attributes (GA), CDF version
| CLO | Unit | Outcome | Bloom level | GA |
|---|---|---|---|---|
| CLO-1 (Theory) | 1 | State the fundamental concepts of cyber security | Understanding | 2 |
| CLO-2 (Theory) | 2 | Recognize various types of security including network, application, mobile, data and infrastructure | Understanding | 2 |
| CLO-3 (Theory) | 3 | Determine different mitigating strategies against cyber-attacks | Applying | 2, 3 |
| CLO-4 (Theory) | 4 to 8 | Comprehend the concepts of cyber security management, legal issues and automation | Understanding | 2, 8, 9 |
| **CLO-5 (Lab)** | 1 to 8 | **Develop a cyber security defense strategy to protect organizational assets from cyber threats** | **Creating** | 2 to 5 |

### CLO Assessment Mechanism (CDF)
| Tool | CLO-1 | CLO-2 | CLO-3 | CLO-4 | CLO-5 (Lab) |
|---|---|---|---|---|---|
| Quizzes | Quiz 1 | Quiz 2 | Quiz 3 | Quiz 4 | - |
| Assignments | - | Assignment 1 | Assignment 2 | Assignment 3 & 4 | Lab Assignments |
| Mid Term Exam | Mid Term | Mid Term | Mid Term | - | Lab Mid Term Exam |
| Final Term Exam | (Final Term Exam entries; columns lost in extraction, as in the syllabus) | | | | **Lab Project / Lab Final Term Exam** |

### Lab topics
- Neither the Syllabus V3.1 nor the CDF V4.0 gives a list of individual lab topics. The CDF only defines the lab CLO-5 (develop a cyber security defense strategy, Creating level, covering units 1 to 8) and lab assessment through **Lab Assignments, a Lab Mid Term Exam, and a Lab Project / Lab Final Term Exam**.

### Textbooks and references (CDF)
Same as the syllabus: Shinde (Notion Press, 2021); Padallan (Packt, 2019); Meeuwisse (Cyber Simplicity, 2017); Brooks, Grow, Craig, Short (Wiley, 2018).

### What this implies for the final exam
- Final (terminal) exam = **50 marks of 100** (theory); no makeup.
- Topics after the mid (syllabus lectures 19 to 30: authentication/biometrics, passwords, cryptography, management of cyber security, risk management, cyber investigators, ICS, legal framework incl. Pakistan cyber crime act (PECA), automation/SNMP/SCADA/SCAP) carry CLO-3/CLO-4 and are certain to be in the final; COMSATS finals are usually comprehensive, so lectures 1 to 16 (covered in these slides and later ones) can also appear. The documents themselves do not state the question format (MCQ/short/long).
