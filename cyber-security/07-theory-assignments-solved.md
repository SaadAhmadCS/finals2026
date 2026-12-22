# Theory assignments 1 to 3, model answers

The three handwritten theory assignments (24 Sep, 10 Oct, 23 Nov) from the class Drive. They are scenario questions in the same style as the final paper, so practise writing these answers in full sentences. Answers here are short model answers: expand each bullet into one or two sentences in the exam. Remember the teacher's rule: one-word answers get no marks.

---

## Assignment 1 (25 + 30 marks): internet history, CIA, data security, threats

**Q1 (a) ARPANET.** The US Department of Defense's ARPA funded ARPANET (1969) to link research computers in a network that could keep working if parts failed. **Packet switching** breaks a message into small packets that travel independently by any available route and are reassembled at the destination. It was revolutionary because telephone networks used dedicated circuits; packets share links efficiently and route around damage.
**(b) Email 1971.** Ray Tomlinson's email made instant, asynchronous person-to-person messages across machines possible, the base of modern communication. The **@** separates the user from the host (user@host), so one address names both a person and a machine; it was a character not used in names.
**(c) Internet vs Web.** The **Internet** is the global network infrastructure (hardware, TCP/IP). The **World Wide Web** (1991) is a service running on it: hyperlinked pages over HTTP. Email, FTP and VoIP use the Internet without the Web. The distinction shows the Web came 20 years after the network.

**Q2 (a) Positive impacts.** Education: online courses (Coursera), digital libraries (research papers), virtual classes (Zoom/LMS). Business: e-commerce (Daraz/Amazon), global communication and remote work, digital marketing/online payments.
**(b) Negative.** Social/psychological: internet addiction and isolation (hours on social media). Security: cybercrime such as phishing and data breaches. Misinformation/fake news spreading quickly. (Also cyberbullying, privacy loss.)

**Q3 (a, b) CIA.**

| | Definition | Why essential | Control and how it works |
|---|---|---|---|
| Confidentiality | Only authorised people can see the data | Protects privacy and secrets | Encryption (data unreadable without the key); access control |
| Integrity | Data is accurate and not changed without authorisation | Wrong data leads to wrong decisions and fraud | Hashing/digital signatures (any change alters the hash) |
| Availability | Systems and data are usable when needed | Downtime stops business | Backups, redundancy, DDoS protection |

**(c) Online banking:** confidentiality keeps balances and passwords private (TLS, MFA); integrity makes sure a transfer amount cannot be altered (hashes, signed transactions); availability keeps the service up so customers can pay (redundant servers). All three are needed: a secret but unavailable or tampered system is useless.

**Q4 (a) Authenticity:** assurance that data, a message or a user is genuine and really from the claimed source. Examples: verifying a bank website's certificate before logging in; a digitally signed software update.
**(b) Accountability:** every action can be traced to the person who did it. It deters misuse, helps investigations, and supports legal/compliance requirements (audit trails for regulators, evidence in court, laws such as PECA/GDPR need proof of who accessed data).
**(c)** Authentication proves who the user is; accountability mechanisms (audit logs, monitoring) record what that proven user did. Without authentication, logs cannot be tied to a person; without logs, a verified user's actions cannot be checked. Both are needed for non-repudiation.

**Q5 (a)** Personal data identifies an individual: name, CNIC, phone number. Organisational data belongs to a company: financial reports, customer databases, trade secrets/source code.
**(b)** Sensitive data is data whose exposure causes serious harm. Identifiable data (name, CNIC) identifies a person; sensitive personal data (health records, biometrics, religion, financial details) can lead to discrimination, fraud or harm that cannot be undone (you cannot change your fingerprint), so laws protect it more strongly.

**Q6 (a)** A security breach is any incident where unauthorised people access, change or steal data or systems. Causes: phishing/social engineering, weak or stolen passwords, unpatched software, misconfiguration (open cloud storage), insiders, lost devices.
**(b) Impacts:** financial (fines, ransom, recovery cost), legal (lawsuits, regulator penalties), reputational (lost customer trust, falling share price), operational (systems down, work stopped). Example: a retailer breach leads to card fraud, regulator fines and customers leaving.

**Q7 (a) Evolution:** 1970s to 80s phone phreaking, early viruses and hackers (Morris worm 1988); 1990s viruses spread by floppy/email, website defacement; 2000s worms (ILOVEYOU, Code Red), identity theft, botnets, phishing; 2010s to now ransomware, state-sponsored attacks (Stuxnet), large data breaches, AI-powered attacks.
**(b)** Phishing: fake email/site tricks users into giving credentials; targets everyone; damage = account takeover. Ransomware: malware encrypts files and demands payment; targets businesses, hospitals; damage = downtime, data loss. DDoS: botnet floods a server; targets websites, banks; damage = service outage. (Or MitM, SQL injection, insider.)

**Q8 (a)** AI attacks (opportunity: AI-based detection; challenge: convincing deepfakes and automated phishing). Zero Trust (opportunity: limits lateral movement; challenge: complex to deploy). IoT (opportunity: smart services; challenge: weak, unpatched devices). Cloud security (opportunity: scalable security tools; challenge: misconfiguration and shared responsibility).
**(b)** Demand grows because attacks increase as everything goes online, and there is a skills shortage plus new laws requiring security staff.

**Q9 (bonus, ransomware case).** (a) **Phishing** (credential phishing) leading to ransomware; it exploited lack of user awareness and no MFA. (b) Confidentiality broken (customer and card data exposed), integrity broken (files encrypted/altered), availability broken (project files unusable); authenticity failed (fake IT email accepted); accountability weak (no detection or logging of the compromise). (c) Technical: email filtering, MFA, EDR, offline backups, patching, encryption of card data. Training: phishing awareness and simulations, how to verify IT requests. Policy: password-reset procedure through official channels, incident response plan, least privilege, PCI DSS compliance.

---

## Assignment 2 (80 marks): threats and attacks

**Q1 Social engineering.** (a) **Vishing/pretexting** (phone social engineering): the attacker pretends to be IT to get the password. (b) **Authority** (posing as admin) and **urgency/fear** (account suspension). (c) Lack of training, trust in authority, pressure to act fast, wish to be helpful. (d) Policy that IT never asks for passwords plus awareness training; MFA so a password alone is not enough; call-back verification.

**Q2 Identity theft.** (a) Using someone's personal information to impersonate them for gain; here the attacker used the student's name and email to open accounts and apply for credit. (b) CNIC/ID number, date of birth, bank/card details (also address, phone). (c) Financial loss and debt; damaged credit record and reputation. (d) Report to the shop/bank and freeze credit; change passwords and enable MFA; file a complaint with the cyber crime agency (NCCIA under PECA s16).

**Q3 Spyware.** (a) **Spyware / keylogger** (delivered as a trojan): runs hidden, records keystrokes and saved passwords and sends them to a remote server. (b) Spyware secretly steals information; ransomware openly encrypts files and demands money. (c) Stolen credentials let attackers into company systems, leak data and spread. (d) Install software only from official sources; antimalware/EDR scans; application allow-listing and least privilege; monitor outbound traffic.

**Q4 Password attacks.** (a) **Password spraying** (trying a few common passwords across many usernames) to avoid lockout. (b) Brute force tries every possible combination; dictionary tries words from a list of likely passwords. (c) Weak passwords are guessed quickly; a reused password leaked from one site opens others (credential stuffing). (d) MFA; strong password policy and checks against leaked lists; account lockout/rate limiting and monitoring.

**Q5 Insider threat.** (a) **Malicious insider** (data theft for money): intentional misuse of legitimate access. (b) Malicious = deliberate harm; accidental = mistakes such as emailing the wrong person or falling for phishing. (c) Loss of customers and competitive advantage, legal penalties, reputational damage. (d) Least privilege and role-based access; DLP and USB blocking; monitoring/audit logs and background checks, prompt deprovisioning.

**Q6 XSS.** (a) **Stored XSS**: malicious script saved in a comment runs in every viewer's browser. (b) Stored is saved on the server and hits all viewers; reflected comes in a crafted link and runs only for the victim who clicks. (c) Session cookie theft (account hijack); redirects to phishing pages or defacement. (d) Validate input; encode output (HTML escaping); Content Security Policy and HttpOnly cookies.

**Q7 Wireless.** (a) No encryption/open Wi-Fi, no network separation for guests, shared folders open without authentication. (b) Encryption turns traffic into ciphertext so captured packets cannot be read without the key. (c) WPA2 uses AES-CCMP with a pre-shared key and is open to offline dictionary attacks on the handshake; WPA3 uses SAE (resists offline guessing), forward secrecy and stronger protection on open networks. (d) WPA3 (or WPA2-AES) with a strong passphrase; separate guest network; disable open sharing, change default router passwords, update firmware.

**Q8 Data breach (cloud).** (a) Unauthorised exposure of confidential data; here a public link misconfiguration exposed patient records. (b) Misconfiguration is an accidental exposure by the organisation; malicious hacking is an attacker actively breaking in. (c) Patient privacy loss and discrimination, identity/medical fraud, legal penalties (HIPAA-type laws) and lost trust. (d) Private-by-default storage and access reviews; encryption; configuration monitoring/audits (CSPM) and logging.

**Q9 Web app.** (a) **IDOR (Insecure Direct Object Reference) / broken access control**: the server trusts the account ID in the request without checking ownership. (b) Identity must come from the authenticated session, and the server must authorise each object access; an ID is just a label. (c) Users get only the access they need; the user should only reach their own account. (d) Server-side ownership checks on every request; indirect/random references instead of sequential IDs; testing (DAST/pentest) and logging of access failures.

**Q10 Ethics.** (a) Ethical hacking is done with written permission and a defined scope; unauthorised hacking is without permission and is a crime. (b) Illegal access and data theft (PECA s3 to s5), privacy violation of students, public disclosure harming the university. (c) Report the flaw privately to the owner and allow time to fix before any public disclosure. (d) Stop testing, do not download data, document minimal evidence, report privately to the university's IT/security contact, keep it confidential until fixed.

---

## Assignment 3 (80 marks): application, endpoint, IAM, mobile, data, drive-by

**Q1 Login form.** (a) **SQL injection**: input such as `' OR '1'='1' --` changes the query so it always returns true and logs in without a password. (b) **Parameterised queries (prepared statements)** with input validation: user input is passed as data, never as SQL code. (c) **SAST**, because it analyses source code before deployment and finds string-built queries; DAST/pentest need a running app.

**Q2 Comment XSS.** (a) **Stored XSS**: the script is stored in the database and executes in every visitor's browser when the comment loads. (b) Stolen session cookies let the attacker hijack accounts without passwords. (c) Output encoding/escaping and input validation (also CSP, HttpOnly cookies).

**Q3 Remote laptop.** (a) An endpoint is a device at the edge of the network that connects to company systems. Threats: malware, network eavesdropping/MitM on weak Wi-Fi, unauthorised access/data theft. (b) **EDR**: monitors behaviour continuously, detects unknown and fileless threats, and can isolate the laptop; signature antivirus misses new threats. (c) **Fileless malware** (macro, memory-only): disable macros from the internet, use EDR/behaviour monitoring, user awareness and patching.

**Q4 Intern.** (a) **Least privilege**. (b) Authentication = the intern proves identity at login; authorization = what the intern is then allowed to do. (c) Risk of mistakes or misuse wrecking the whole domain, and a big target if the account is stolen. Use **RBAC**: assign an intern role with only needed rights, add more temporarily if justified.

**Q5 Flashlight app.** (a) **Trojan/spyware app** (malicious app posing as useful): it requests permissions unrelated to its function and secretly sends data. (b) Sandboxing keeps the app's data and processes isolated; the permission model would have let the user deny contacts/SMS/location, so the app could not reach them. (c) Installed from an unofficial store; granted unnecessary permissions; no mobile security app/updates.

**Q6 Lost phone.** (a) Device encryption stores data as ciphertext; the key is tied to the PIN and hardware, so reading the storage chip gives unreadable data. (b) A PIN can be shoulder-surfed or guessed; biometrics are harder to guess but can be spoofed and cannot be changed. A strong PIN plus biometric is best; against guessing, biometrics resist better; against legal or forced unlock, a PIN is safer. (c) Secure boot checks digital signatures of the bootloader and OS at start-up and refuses to load anything unsigned, blocking rootkits and modified OSes.

**Q7 Hospital.** (a) Confidentiality broken because the receptionist and insider saw records they should not; integrity broken because records were modified. (b) **RBAC**: doctors get read/write on medical records, receptionists only scheduling and contact data, defined by role. (c) **Data masking** (or anonymisation/pseudonymisation/tokenisation) for testing and analysis.

**Q8 Drive-by.** (a) Malware installed just by visiting a page, exploiting browser/OS flaws with no user action; dangerous because mobile users often skip updates and cannot see what runs. (b) Keep OS and browser updated; use a secure browser with script/ad blocking and safe browsing; install a mobile security app and avoid untrusted sites. (c) Confidentiality: data stolen; integrity: apps and files altered; availability: device slowed or locked by adware/ransomware.
