# Cyber Security lab: final prep (labs 1 to 13, lab mid solved, practice tasks)

Lab CLO (CDF): **develop a cyber security defence strategy to protect organisational assets**. Lab marks come from lab assignments, the **lab mid (45 marks, 100 min)** and the **lab project / lab final**. The lab final has not been announced; expect the **same format as the lab mid**: short answers, command/practical analysis (RSA, DH, Caesar, hashing, password-audit commands), scenario analysis (phishing email, URLs, risk table) and a network scanning question, plus possibly doing a task on the lab PC.

> Golden rule the teacher's papers repeat: **"one-word answers receive no marks; show reasoning and steps."** Write the command, then explain each option.

Scripts in `lab/`: `classical_ciphers.py` (Caesar, brute force, frequency analysis, transposition), `dh.js` (correct Diffie–Hellman with BigInt), `rbac_app.py` (Flask login + RBAC for lab 9). All tested.

---

## Lab map

| Lab | Topic | Tools |
|---|---|---|
| 1 | Browser, email and Windows hardening; phishing awareness | Browser settings, Gmail 2FA, Windows Security, Local Security Policy (`secpol.msc`), Group Policy (`gpedit.msc`), UAC, AutoPlay, GoPhish (awareness-training platform) |
| 2 | Password security auditing | John the Ripper on Ubuntu/Kali, `rockyou.txt` wordlist |
| 3 | Classical ciphers and cryptanalysis | **CrypTool 2** (Caesar, transposition, substitution, frequency analysis, AES key search with entropy) |
| 4 | Asymmetric crypto, RSA, digital signatures | CrypTool 2 (RSA Key Generator, RSA, String Decoder/Encoder) |
| 5 | Hashing and integrity | HashMyFiles, `sha256sum`, CrypTool **MD5 collider**, Gpg4win |
| 6 | Authentication and digital signatures | Burp Suite (PortSwigger authentication labs), **GnuPG** sign/verify |
| 7 | Diffie–Hellman and session management | JavaScript DH script, **OpenSSL** signing of session data |
| 7B / Lab Assignment 3 | Network attacks and port scanning (TCP vs UDP) | **Nmap, Wireshark**, Kali + target VM |
| 9 | Access control: DAC, MAC, RBAC | Windows NTFS permissions/`icacls`, Local Security Policy, AppLocker, Burp Suite, Flask |
| 10 | Broken access control (X-Original-URL header) | Burp Suite (PortSwigger lab) |
| 12 | Network security: packet capture, ARP poisoning, MitM | **Wireshark**, Ettercap (lab demo) |
| 13 | Social engineering / phishing awareness | Phishing analysis, smishing/vishing recognition |
| Assignment 4 | Application, endpoint, IAM, mobile, data security, drive-by evidence | Python starter scripts (`lab.py`), policy JSON, hash manifest |

---

## Lab 1: browser, email and Windows hardening
- **Browser:** block third-party cookies; clear cookies/cache; turn on "Safe Browsing / Enhanced protection"; HTTPS-only mode; don't save passwords in the browser without a master password; remove unknown extensions; check site permissions (camera, location).
- **Email:** recognise phishing (urgency, mismatched sender domain, generic greeting, link text vs real URL, unexpected attachments); turn on **2-Step Verification**; use encrypted email (S/MIME/PGP) for sensitive mail.
- **Windows hardening checklist:**
  1. Windows Update on (automatic).
  2. Strong authentication: password + Windows Hello PIN/biometric.
  3. Disable unnecessary services (`services.msc`), e.g. Remote Registry, Telnet.
  4. Microsoft Defender real-time protection, cloud protection and **tamper protection** on.
  5. App permissions audit (camera, microphone, location).
  6. Privacy settings: diagnostic data minimum, advertising ID off.
  7. **UAC** at default or "Always notify" (prompts before admin-level changes).
  8. **Password and account policies** in `secpol.msc` → Account Policies: minimum length 12+, "Password must meet complexity requirements" = Enabled, maximum password age (default 42 days), **account lockout threshold** (e.g. 5 attempts).
  9. **Windows Defender Firewall** on for domain/private/public profiles; block inbound by default.
  10. **AutoPlay** off or "Ask me every time" (stops malware auto-running from USB).
- Group Policy path: `gpedit.msc` → Computer Configuration → Windows Settings → Security Settings → Account Policies / Local Policies.
- Lab Assignment 1 answers: fake bank email = **phishing**; locks files for payment = **ransomware**; records keystrokes = **keylogger (spyware)**; flooding a server = **DoS/DDoS**. Passwords `123456` and `Pakistan123` weak (common, short, predictable); `P@ssw0rd` **looks** complex but is in every wordlist (predictable substitutions), so it is weak; `T9$kLm#2qR` strong (random, 10 chars, all character classes; 12+ is better).

## Lab 2: password security auditing with John the Ripper
What the lab showed (on your own test account): a common password like `password123` is cracked in about 2 seconds by a **wordlist (dictionary) attack** because it is near the top of `rockyou.txt`; **rules** mutate words (capitalise, add digits); **incremental (brute-force) mode** tries every combination and is far slower. Lesson: strength comes from **unpredictability and length**, not just from containing digits.
```bash
sudo apt install john                         # install
sudo unshadow /etc/passwd /etc/shadow > hashes.txt   # combine account info + hashes (lab VM only)
john --wordlist=/usr/share/wordlists/rockyou.txt hashes.txt   # dictionary attack
john --wordlist=rockyou.txt --rules hashes.txt                # dictionary + mangling rules
john --incremental hashes.txt                                 # brute force
john --show hashes.txt                                        # show cracked results
```
Defences to write: long passphrases, slow salted hashing (bcrypt/yescrypt/Argon2), lockout, MFA, banned-password lists.

## Lab 3: classical ciphers in CrypTool 2
- Workflow in CT2: drag **Text Input → cipher component (Caesar / Transposition / Substitution) → Text Output**, connect the pins, set **Action = Encrypt/Decrypt** and the key in the component's settings, press **Play**.
- **Frequency analysis:** template "Caesar Analysis using character frequencies" (Text Input → Frequency Test → Caesar analyser). The most frequent ciphertext letter usually stands for **E** (then T, A, O, I, N). Needs a long text (100+ letters) to be reliable.
- **AES key search with entropy (activity 2):** you are given most of the AES key (`FF FF … ?? ?? ??`), and the **AES Analyzer/KeySearcher** brute-forces the unknown bytes. For each candidate key it decrypts and measures the **entropy** of the output. Random-looking output (wrong key) has **high entropy (~8 bits per byte)**; real text has **low entropy (~4 to 4.5 bits per byte)**, so the **lowest-entropy result is the correct key**. That is the answer to lab mid Q9c.
- Each extra unknown byte multiplies the search by 256 (3 bytes = 256³ ≈ 16.7 million keys); a full 128-bit key (2¹²⁸) is impossible to brute force.

## Lab 4: RSA and digital signatures
- In CT2: **Text Input → String Decoder → RSA (encrypt, with RSA Key Generator) → RSA (decrypt) → String Encoder → Text Output**. RSA works on numbers/bytes, so text must be converted (that is why the String Decoder/Encoder are needed); long data must be split into blocks or use hybrid encryption.
- Hand calculation: see `03-numericals.md` section 2 (p = 17, q = 13, e = 5 → n = 221, φ = 192, **d = 77**, c(10) = **108**). The manual's printed d = 29 and c = 82 are wrong.
- Signature: hash the message, encrypt the hash with the **sender's private key**; verifier decrypts with the **public key** and compares hashes. RSA vs DSA: both sign; DSA is signature-only, RSA also encrypts.

## Lab 5: hashing and integrity
```bash
echo -n "Peace be upon you. How are you?" > file.txt
sha256sum file.txt          # Linux   (Windows: certutil -hashfile file.txt SHA256  or  Get-FileHash file.txt)
md5sum file.txt
echo " And how's your studies going?" >> file.txt
sha256sum file.txt          # completely different digest = avalanche effect
```
- HashMyFiles shows MD5, SHA-1, CRC-32, SHA-256, SHA-384, SHA-512 for a file at once.
- **MD5 collision (CrypTool "MD5 Collider"):** generates two **different** inputs with the **same MD5**. If you then append the **same** extra data to both, the MD5s stay equal (MD5's Merkle–Damgård structure), so an attacker can swap a good file for a bad one with the same hash.
- Implication: MD5 (and SHA-1) **cannot be trusted for integrity, signatures or certificates**; use SHA-256 or SHA-3.
- Gpg4win (Kleopatra) signs files with your private key; others verify with your public key.

## Lab 6: authentication and digital signatures with GnuPG
```bash
sudo apt install gnupg
gpg --full-generate-key          # choose (1) RSA and RSA, 4096 bits, 0 = no expiry, name, email, passphrase
gpg --list-keys                  # pub rsa4096 ... [SC] (sign/certify), sub rsa4096 ... [E] (encrypt)
echo "This is a digitally signed message." > message.txt
gpg --clearsign message.txt      # creates message.txt.asc (text + signature)
gpg --verify message.txt.asc     # "Good signature from ..."
# edit the text inside message.txt.asc, then verify again -> "BAD signature" (integrity check works)
gpg --armor --export you@example.com > pubkey.asc       # share public key
gpg --encrypt --recipient friend@example.com file.txt   # encrypt for someone (their public key)
gpg --decrypt file.txt.gpg                              # decrypt with your private key
```
- Burp Suite install (Kali: `sudo apt install -y burpsuite`; Windows: Community Edition installer). Set the browser proxy to **127.0.0.1:8080** and install Burp's CA certificate so HTTPS can be inspected.
- Authentication theory: factors (know / have / are), password login weaknesses, 2FA benefits (extra layer, reduced risk if a password leaks).

## Lab 7: Diffie–Hellman and session management with OpenSSL
- DH formula: public key = **G^private mod P**; shared key = **(other's public)^private mod P**. Use `lab/dh.js` (BigInt, square-and-multiply). The naive `G**n % P` in the class script breaks for big numbers (19¹⁵ mod 67 gives 65 instead of 40).
- Worked values: G = 9, P = 23, private 14 and 15 → public 16 and 6 → shared key **9**.
- **Signing session data with OpenSSL** (tested; this is the lab's main command set):
```bash
openssl version
openssl genpkey -algorithm RSA -out private_key.pem -aes256        # 2048-bit RSA private key, encrypted with AES-256 (asks a passphrase)
openssl rsa -in private_key.pem -pubout -out public_key.pem         # extract the public key
echo "UserID: 12345; SessionID: abc123; Timestamp: $(date)" > session_data.txt
openssl dgst -sha256 -sign private_key.pem -out session_signature.bin session_data.txt     # sign (hash + private key)
openssl dgst -sha256 -verify public_key.pem -signature session_signature.bin session_data.txt   # "Verified OK"
echo tamper >> session_data.txt   # change data, verify again -> "Verification failure"
```
  Option meanings: `genpkey` = generate private key; `-algorithm RSA`; `-out` = output file; `-aes256` = encrypt the key file; `rsa -pubout` = output the public part; `dgst -sha256` = hash with SHA-256; `-sign` = sign with private key; `-verify` = check with public key; `-signature` = signature file.
- Symmetric encryption with OpenSSL (useful practice): `openssl enc -aes-256-cbc -pbkdf2 -salt -in m.txt -out m.enc` and `openssl enc -d -aes-256-cbc -pbkdf2 -in m.enc`.
- Session management best practices: random, long session IDs; regenerate the ID after login; `HttpOnly`, `Secure`, `SameSite` cookies; short expiry + idle timeout; invalidate on logout; sign tokens (HMAC/RSA) and check expiry (JWT `exp`); always use HTTPS; protect against session fixation and hijacking.
- Perfect forward secrecy: use **ephemeral** DH keys per session (DHE/ECDHE), so stealing the long-term key later cannot decrypt old sessions. Mutual authentication: both sides sign their DH values with certificate keys (stops MitM).

## Lab 7B / Lab Assignment 3: TCP vs UDP port scanning (authorised lab VM only)
Commands (target is the instructor's VM, e.g. 192.168.56.101):
```bash
ip a                                    # Kali IP and interface (eth0)
sudo nmap -sn 192.168.56.0/24           # host discovery (ping scan, no port scan)
nmap -sT 192.168.56.101                 # TCP connect scan (full handshake)
sudo nmap -sS 192.168.56.101            # SYN (half-open) scan
sudo nmap -sU -p 53,67,69,123,161 192.168.56.101   # UDP scan of selected ports
sudo nmap -sV -p 21,22,80 192.168.56.101           # service/version detection
```
Wireshark filters: `ip.addr == 192.168.56.101`, `tcp.flags.syn == 1 && tcp.flags.ack == 0` (SYN probes), `tcp.flags.reset == 1`, `udp`, `icmp.type == 3` (destination unreachable), `http.request.method == "POST"`.

Answers to the analysis questions:
- **Host discovery vs port scanning:** discovery finds which hosts are up (ICMP echo, ARP on a LAN); port scanning finds which services are open on a live host.
- **Why connect completes the handshake:** it uses the OS `connect()` call, which always finishes SYN → SYN-ACK → ACK (then closes). A **SYN scan** crafts raw packets: on SYN-ACK it sends **RST** instead of ACK, so the connection never opens.
- **Packet-level difference for an open port:** connect = SYN, SYN-ACK, **ACK**, then RST/ACK; SYN scan = SYN, SYN-ACK, **RST**. **Closed port:** both get **RST-ACK** back from the target after the SYN; the scans look the same.
- **Why results can differ:** firewalls/IPS may treat full connections and half-open probes differently, rate limiting, packet loss/timeouts, stateful firewalls dropping unsolicited packets, services that close connections quickly.
- **UDP:** no handshake; an open port often sends **no reply**, a closed port replies **ICMP port unreachable (type 3, code 3)**, so no reply = **open|filtered**. UDP scans are slow because the scanner must wait for timeouts and hosts **rate-limit ICMP** replies. ICMP unreachable messages are what let Nmap mark ports closed.
- **Closed vs filtered:** closed = host answered (RST or ICMP port unreachable), nothing listening. Filtered = no answer or an ICMP "administratively prohibited", so a firewall is dropping the probe.
- **Scan patterns in logs:** many SYNs to many ports from one IP in a short time, many RSTs, sequential port numbers, packets with odd flag combinations (FIN/NULL/Xmas). **A single packet does not prove malicious intent** (could be a misconfiguration or a legitimate connection).
- **Open port vs vulnerability:** an open port only shows a listening service; a vulnerability needs a weakness in that service (old version, default password). Confirm with version checks/CVE lookups.
- **Defences:** close unused services, default-deny firewall rules, IDS/IPS rules for scans, patch exposed services, network segmentation, port knocking for admin services.

## Lab 9: access control (DAC, MAC, RBAC)
- **DAC on Windows** = NTFS permissions set by the owner: right-click → Properties → Security → Edit, or:
```bat
icacls D:\HR /grant HR_Group:(OI)(CI)M      :: modify rights for the HR group, inherited
icacls D:\HR /remove Users                   :: remove general users
icacls D:\Finance /grant Finance_Group:(OI)(CI)RX
icacls D:\HR                                  :: show the ACL
```
- **MAC-like controls on Windows** (central, users cannot override): Local Security Policy/Group Policy (password policy, user rights assignment, "deny log on locally"), **AppLocker / Software Restriction Policies** (only approved applications run), **Mandatory Integrity Control** levels (Low/Medium/High/System, e.g. `icacls file /setintegritylevel high`), BitLocker, USB device restrictions.
- **TechCorp scenario answer:** create groups per department (HR, Finance, IT); give each department folder permissions only to its group (DAC); central policies enforce password rules, AppLocker allow-lists and USB blocking (MAC principle: the admin decides, users can't change it).
- **Web app with RBAC:** `lab/rbac_app.py` (login with hashed passwords, roles in the server-side session, `/admin` returns **403** for normal users even if they add `?role=admin` or an `X-Original-URL` header; tested).
- **Typical access-control bugs found with Burp/ZAP:** role taken from a **request parameter or cookie** (e.g. `Admin=false` cookie or `?role=admin`), hidden admin URLs with no check (security through obscurity), IDOR (changing an ID number), missing checks on POST endpoints, method-based bypass.
- **Fixes:** enforce authorisation **on the server for every request**; deny by default; never trust client-side values (cookies, parameters, headers); RBAC/ABAC in one central place; least privilege; log and alert on 403s; test with a normal user account.

## Lab 10: broken access control via the X-Original-URL header (concept)
Some frameworks honour the non-standard **X-Original-URL / X-Rewrite-URL** headers, which tell the back end which URL was "really" requested. If the front-end proxy blocks `/admin` but the back end trusts this header, a request for `/` with `X-Original-URL: /admin` reaches the admin page, bypassing the front-end rule. **Fix:** don't let the back end accept these headers from clients (strip them at the proxy), and enforce authorisation in the application itself, not only at the URL filter.

## Lab 12: network security, packet capture, ARP poisoning and MitM
- **Packet capture:** Wireshark → select **eth0** (or Wi-Fi) → Start. Logging into the deliberately vulnerable test site `testphp.vulnweb.com` over **HTTP** and filtering `http` shows the **POST /userinfo.php** request with the username and password in **plain text** (expand "HTML Form URL Encoded"). Lesson: never send credentials over HTTP; use HTTPS.
- Capturing Wi-Fi on Windows needs **Npcap** and an adapter that supports **monitor mode**.
- **ARP poisoning (concept):** the attacker sends forged ARP replies so the victim maps the gateway's IP to the attacker's MAC; traffic flows through the attacker (MitM). Ettercap is the tool shown in the lab.
- **How to detect it:** `arp -a` shows two IPs (victim's gateway and attacker) with the **same MAC**; Wireshark warns "**duplicate use of IP address detected**" (filter `arp.duplicate-address-detected`); many unsolicited ARP replies (`arp.opcode == 2`); arpwatch/IDS alerts.
- **Defences:** static ARP entries for the gateway on critical hosts, **Dynamic ARP Inspection** + DHCP snooping on switches, port security, VLAN segmentation, and **encryption** (HTTPS, VPN, SSH) so intercepted traffic is useless.

## Lab 13: social engineering (awareness)
- Social engineering = manipulating people instead of breaking technology: pretending to be a bank employee, IT support, a new employee, a repair person; offering rewards to lure victims.
- **Phishing** (email, spoofed sender, link to a fake site), **spear phishing** (targeted, personal details), **whaling** (executives), **smishing** (SMS), **vishing** (voice/VoIP calls with scare tactics), **pretexting**, **baiting** (infected USB), **tailgating**.
- The lab demonstrated, in a closed lab, how attackers clone a login page to collect credentials, so that students recognise it. What to know for the exam: **how to spot it** (wrong domain in the address bar, HTTP instead of HTTPS, URL that is an IP address, urgency, unexpected login prompt) and **defences**: MFA (best defence: a stolen password alone is not enough), password managers (won't auto-fill on a fake domain), email filtering (SPF, DKIM, DMARC), URL inspection/VirusTotal, user awareness training and phishing simulations, reporting suspicious messages.
- Ethics: such simulations need **written authorisation** and must not collect real data.

---

## Lab mid (Fall 2026, 45 marks), fully solved

**Section I (2 marks each)**
1. **Phishing vs spear phishing vs smishing vs vishing:** phishing = mass fake email ("Your account is blocked, click here"); spear phishing = targeted with personal details ("Hi Ali, here is the FYP rubric from Dr X", fake link); smishing = SMS ("Your parcel is held, pay Rs 50 at this link"); vishing = phone/VoIP call ("This is your bank's fraud department, tell me the OTP").
2. **University site crashes and records altered:** **Availability** violated (site down during registration, students cannot register); **Integrity** violated (records altered without authorisation). If records were also viewed by the attacker, confidentiality too.
3. **Hashing vs encryption:** hashing is one-way, keyless, fixed-length output, used for integrity/password storage (SHA-256); encryption is reversible with a key, output length depends on input, used for confidentiality (AES, RSA).
4. **Three authentication factors:** something you know (password/PIN), something you have (phone OTP, smart card), something you are (fingerprint, face).
5. **Why MD5 is unsuitable for signatures:** it is broken: **collisions** can be generated quickly (two different documents with the same MD5), so a signature on one document would also validate a forged one; 128-bit output is also short. Use SHA-256.

**Section II (3 marks each)**
6. **Hashcat dictionary attack on a SHA-256 hash:**
   ```bash
   hashcat -a 0 -m 1400 hash.txt words.txt
   ```
   (hash.txt contains `948edbe7ede5aa7423476ae29dcd7d61e7711a071aea0d83698377effa896525`). **`-a 0`** = attack mode 0, **straight/dictionary**: try every word in the wordlist. **`-m 1400`** = hash type **SHA-256** (0 = MD5, 100 = SHA-1, 1400 = SHA2-256, 1700 = SHA2-512, 1000 = NTLM). `--show` displays cracked results.
7. **Rules turning `hello` into `Hello1`:** a rule file applies transformations to every wordlist word: `c` = capitalise the first letter, `$1` = append the character 1. So the rule `c $1` turns hello → Hello → Hello1 (used with `-r rules.txt`). Mask for one uppercase + four lowercase + one digit: **`?u?l?l?l?l?d`** (used with `-a 3`, the mask/brute-force mode). Charsets: `?l` lowercase, `?u` uppercase, `?d` digit, `?s` symbol, `?a` all.
8. **Caesar, key 3:** `Wkh vhfuhw lv vdih` → shift back 3 → **"The secret is safe"**. Insecure: only 25 keys (brute force instantly), letter frequency is preserved (frequency analysis), same plaintext letter always gives the same ciphertext letter.
9. **AES (same key):** (a) efficient because symmetric algorithms use fast operations (substitution, permutation, XOR) and short keys, so bulk data encrypts quickly, often in hardware (AES-NI); (b) key distribution is a risk because the secret key must be shared over some channel; if it is intercepted, all data is exposed, and n users need n(n−1)/2 keys; (c) during AES key searching, **entropy measures randomness of the decrypted output**: wrong keys give high-entropy (random) output, the correct key gives low-entropy, readable output, so the lowest-entropy candidate is the right key.
10. **RSA p = 17, q = 13, e = 5:** n = 221; φ(n) = 192; d = 77 (5 × 77 = 385 = 2 × 192 + 1); c = 10⁵ mod 221 = **108**; public key (e, n) = (5, 221), private key (d, n) = (77, 221). Check: 108⁷⁷ mod 221 = 10.

**Section III (5 marks each)**
11. **Phishing email "university-verify.example":**
    - Five indicators: urgency/threat ("suspended within 30 minutes", "permanent suspension"); asks for **username and password** (IT never does); sender domain **university-verify.example** is not the real university domain; the link goes to a look-alike domain; generic greeting "Dear Student"; generic signature with no contact details.
    - Sender address suspicious: display name says "IT Support" but the domain is an outside look-alike registered by anyone, not the official university domain.
    - Psychological technique: **urgency and fear** (pressure to act before thinking), plus **authority** (pretending to be IT Support).
    - Actions: don't click or reply; report to the real IT helpdesk/forward to the phishing report address; delete it; if already clicked, change the password immediately from the official site and enable MFA.
12. **URLs:** read the **registered domain** = the part just before the top-level domain, from the right.
    | URL | Actual domain | Verdict |
    |---|---|---|
    | https://google-login.example | google-login.example | **Suspicious**: look-alike domain, not owned by Google |
    | https://accounts.google.com | google.com | **Legitimate-looking**: "accounts" is a subdomain of google.com |
    | https://hbl.com.verify-user.example | verify-user.example | **Suspicious**: "hbl.com" is only a subdomain label of an attacker's domain |
    Attackers use **subdomains** to put a trusted brand at the start of the address (hbl.com.attacker.example) and **look-alike domains** (typosquatting: g00gle.com, google-login, homoglyphs like rn for m) because users read left to right and stop at the brand name.
13. **Employee credentials phished, email account taken over:**
    | Risk | CIA | Likelihood/Impact |
    |---|---|---|
    | Reading confidential university emails and attachments | Confidentiality | High/High |
    | Sending phishing/fraud emails to staff and students from a trusted account | Integrity (and trust) | High/High |
    | Changing or deleting emails, setting forwarding rules | Integrity | Medium/High |
    | Password reset of other linked accounts (portal, payroll) | Confidentiality/Integrity | Medium/High |
    | Account locked or mailbox deleted | Availability | Low/Medium |
    Mitigations for the top risks: **enforce MFA** on email; immediately reset the password, revoke sessions and remove malicious forwarding rules; email filtering with DMARC; phishing awareness training.

**Section IV (5 marks)**
14.1 Connect scan uses the operating system's normal `connect()` call, which must finish the three-way handshake, while a SYN scan sends a raw SYN and answers the SYN-ACK with RST, so the handshake is never completed.
14.2 Different results come from firewalls/IPS that handle half-open and full connections differently (e.g. a stateful firewall or rate limiting), or timeouts/packet loss.
14.3 For a **closed** port the target replies **RST/ACK** to the SYN in **both** scans, so the packets look the same (no SYN-ACK). The difference appears on **open** ports: connect sends **ACK** after SYN-ACK (then RST to close), SYN scan sends **RST** immediately.

---

## Lab Assignment 4 (10 Dec, 100 marks, 3 hours): six-part security lab, model answers

This assignment is the best guide to the lab final: it is the newest handout and covers application, endpoint, IAM, mobile, data security and evidence reading in one sitting. It came with a starter ZIP (`lab.py`, `app_controls.py`, `iam_policy.json`, `data_task.py`) that the class received on WhatsApp; the ZIP itself could not be opened here, so the answers below are written from the handout's tables and instructions.

**Task 1, application security (20).**
- A1 unsafe operations: the student search builds SQL by string concatenation → **SQL injection** (an input like `' OR '1'='1` returns every record or alters the query). The notice renderer inserts untrusted text into HTML → **stored/reflected XSS** (a `<script>` tag runs in other users' browsers, stealing sessions).
- A2 fixes: parameterised query, e.g. `cur.execute("SELECT * FROM students WHERE id = ?", (sid,))`, and HTML-encode text before output, e.g. `html.escape(notice)`. The valid search and plain notices must still work.
- A3 before/after: the SQL test string returns all rows before and no row (or an error-free "not found") after; the notice with HTML tags renders as active markup before and as literal text (`&lt;b&gt;`) after.
- A4 **SAST** Static Application Security Testing (reads source code, no execution); **DAST** Dynamic Application Security Testing (attacks the running app from outside); **SCA** Software Composition Analysis (finds vulnerable third-party libraries); **WAF** Web Application Firewall. SAST, DAST and SCA are **testing approaches**; the WAF is a **runtime control**.

**Task 2, endpoint security (15).** Baseline gaps from the handout table:

| Finding (observed → required) | Control type | Remediation | Verify |
|---|---|---|---|
| Patches 74 days old → ≤ 30 days | Preventive, technical | Install pending OS and app updates, turn on automatic updates | Patch age ≤ 30 days in the update history |
| Public-network firewall off → on | Preventive, technical | Enable the firewall for the public profile | Firewall status shows "on" for public networks |
| EDR disconnected → connected | Detective, technical | Reconnect/reinstall the EDR agent | Agent reports "connected" in the console |
| Daily account is administrator → standard user | Preventive, administrative (least privilege) | Use a standard account daily, separate admin account | `net user` / account settings show standard user |
| Disk encryption off → on | Preventive, technical | Turn on BitLocker / full-disk encryption | Encryption status "fully encrypted" |

Compliant already: real-time antimalware on, signatures ≤ 1 day, app control "approved only" (quote any of these for B4).
- B2 most urgent: **disk encryption** (the laptop holds institutional records and travels) and the **public firewall** (it uses public Wi-Fi). Patching is a close third.
- B3 antimalware blocks known malicious files using signatures/heuristics on the device; **EDR** continuously records endpoint behaviour (processes, files, registry, network), detects suspicious activity and lets responders isolate the host and investigate.

**Task 3, IAM (25).** Fix `iam_policy.json` to the role matrix: Student = view own record; Lecturer = view own, view all, edit marks; Helpdesk = reset accounts only; Administrator = manage users; Auditor = view all records **read-only**. Remove any extra permissions, give the auditor the auditor role (not admin), and **disable the departing user** (deprovisioning).
- Least privilege: each user gets only the permissions their job needs, so a stolen or misused account can do less damage. A corrected denial, e.g. "helpdesk edits marks → DENY", shows the policy no longer grants more than the matrix.
- C3: **identification** = claiming an identity (username); **authentication** = proving it (password, token, biometric); **authorization** = deciding what the identity may do; **provisioning** = creating the account and access; **deprovisioning** = removing access when someone leaves or changes role; **auditing/logging** = recording actions for accountability.
- C4: use **MFA** combining factor types (something you know + have + are); **SSO** for one login across campus systems; **federation** (SAML/OIDC) to trust the partner university's identity provider instead of creating local accounts; **device-compliance-based (conditional) access** so only patched, encrypted devices reach records; **just-in-time / time-limited privileged access** for admins; **periodic access reviews (recertification)** to remove stale rights. The handout notes that real systems must also check record ownership (object-level authorization), not only roles.

**Task 4, mobile (10).**
- D1 risks: patches 74 days old (install updates), **no screen lock / no auto-lock** (set a PIN/biometric lock and 1 to 2 minute auto-lock), **unapproved app sources enabled** (turn off sideloading), and work backups going to a personal cloud (use the approved work backup).
- D2 CampusNotes permissions: **camera: allow "while using the app"** if it is needed for QR or note scanning; **contacts, SMS, precise location: deny** (not needed for notes, high privacy risk).
- D3 **MDM** (Mobile Device Management) controls the whole device; **MAM** (Mobile Application Management) controls only work apps and their data. For **BYOD, recommend MAM**: it protects institutional data without managing the student's or staff member's personal phone.

**Task 5, data security (20).**
- E1 classification: admissions notice = **Public** (no restriction); duty roster = **Internal** (staff only); identifiable attendance and contact records = **Confidential** (need-to-know, encrypted); MFA recovery code = **Restricted** (never shared, stored offline or in a vault).
- E2 `verify` passes on the fresh copy because its hash matches the trusted manifest; after editing one attendance value the hash changes and verification **fails**. The manifest is a trusted baseline only because it came from the instructor and was kept separate from the data.
- E3 `restore` brings back the original file and verification passes again. Risk of a same-device backup: ransomware, disk failure or theft destroys the backup together with the original.
- E4 keep only student ID, section and attendance %. This is **pseudonymous, not anonymous**: anyone with the ID list can link records back to students.
- E5 lost laptop → **full-disk encryption**; browser to server → **TLS/HTTPS**; unapproved sharing → **DLP and access controls**; recovery after ransomware/deletion → **offline or immutable backups**, tested regularly.

**Task 6, drive-by download (10).**
- F1 timeline: D01 user opens a news page → D02 the page loads an external ad script → D03 the script requests a file with **no user click** → D04 the browser completes the download → D05 the endpoint logs the browser creating the file → D06 no new child processes appear.
- F2 unsolicited request = **D03**; completed delivery = **D04 and D05**.
- F3 conclusion: the file was **delivered**, but there is **no evidence it was executed or that the machine was compromised** (D06 shows no child processes). Do not overstate it.
- F4 prevention: ad/script blocking, browser isolation, keeping the browser patched. Detection/response: EDR alerting on new downloads, quarantining the file, reviewing proxy logs.

---

## Practice lab tasks with solutions

**Task 1.** Create `notes.txt`, record its SHA-256, change one character, record again, and explain.
Solution: `echo -n "exam" > notes.txt; sha256sum notes.txt; echo -n "exaM" > notes.txt; sha256sum notes.txt` → the two digests are completely different (avalanche effect). On Windows: `certutil -hashfile notes.txt SHA256`. Integrity is verified by comparing a received file's hash with the published one.

**Task 2.** Encrypt and decrypt a file with AES-256 using OpenSSL; explain each option.
Solution: `openssl enc -aes-256-cbc -pbkdf2 -salt -in secret.txt -out secret.enc` then `openssl enc -d -aes-256-cbc -pbkdf2 -in secret.enc -out back.txt`. `enc` = symmetric cipher tool; `-aes-256-cbc` = AES with a 256-bit key in CBC mode; `-pbkdf2` = derive the key from the passphrase securely; `-salt` = random salt so equal passwords give different keys; `-d` = decrypt.

**Task 3.** Generate an RSA key pair, sign `report.txt`, verify it, then show tampering is detected. → Lab 7 commands above (`Verified OK` → `Verification failure`).

**Task 4.** With GPG, create a key, clear-sign a message, verify, alter, verify again. → Lab 6 commands (`Good signature` → `BAD signature`).

**Task 5.** RSA by hand: p = 3, q = 11, e = 7, m = 2. → n = 33, φ = 20, d = 3 (7 × 3 = 21 ≡ 1 mod 20), c = 2⁷ mod 33 = **29**, decrypt 29³ mod 33 = 2.

**Task 6.** Diffie–Hellman: P = 23, G = 5, Alice's secret 6, Bob's secret 15. → A = 5⁶ mod 23 = **8**, B = 5¹⁵ mod 23 = **19**, shared key = 19⁶ mod 23 = 8¹⁵ mod 23 = **2**. Run `node lab/dh.js` after editing the values to check.

**Task 7.** Break `Gur frperg cnffjbeq vf fnsr` (hint: brute force). → key 13 (ROT13): "**The secret password is safe**". `python3 lab/classical_ciphers.py` has a brute-force function.

**Task 8.** Interpret this Nmap output and give two recommendations.
```
PORT    STATE     SERVICE
21/tcp  open      ftp
22/tcp  open      ssh
23/tcp  open      telnet
80/tcp  open      http
445/tcp filtered  microsoft-ds
161/udp open|filtered snmp
```
Solution: FTP (21) and **Telnet (23) send credentials in plaintext**: disable them, use SFTP and SSH. HTTP (80) should redirect to HTTPS (443). 445 is **filtered** (a firewall drops probes), which is good. SNMP is **open|filtered** (no reply to the UDP probe); if it is running, use SNMPv3 and restrict it to the management host. Check service versions with `-sV` against CVEs; an open port is not yet a vulnerability.

**Task 9.** Write a Wireshark filter to show only login form submissions to 192.168.56.101 and explain why the password is visible. → `ip.addr == 192.168.56.101 && http.request.method == "POST"`. HTTP is unencrypted; the form body travels as plain text. HTTPS (TLS) would encrypt it.

**Task 10.** Windows hardening via Local Security Policy: set minimum password length 12, complexity on, lockout after 5 attempts for 15 minutes, and explain which attack each stops. → `secpol.msc` → Account Policies → Password Policy / Account Lockout Policy. Length + complexity slow brute force/dictionary attacks; lockout stops online guessing (brute force against the login screen).

**Task 11.** Give the DAC permissions for this setup: HR staff modify `D:\HR`, managers read it, others nothing. → `icacls D:\HR /inheritance:r /grant HR:(OI)(CI)M /grant Managers:(OI)(CI)RX /grant Administrators:(OI)(CI)F` (remove inheritance so "Users" no longer have access).

**Task 12.** In a Flask app the admin check is `if request.args.get("role") == "admin":`. What is wrong and how do you fix it? → The role comes from the client, so anyone can add `?role=admin` (broken access control / vertical privilege escalation). Store the role server-side at login (session/database) and check it on every request with a decorator, as in `lab/rbac_app.py`; deny by default; log 403s.

**Task 13.** Classify each port state: target replies RST to a SYN; no reply to a SYN; ICMP type 3 code 3 to a UDP probe; no reply to a UDP probe. → closed; filtered; closed; open|filtered.

**Task 14.** Fill a phishing risk table for "a student's portal password was phished". → Risks: grades/fee data viewed (C, Medium/High), profile/contact details changed (I, Medium/Medium), account used to message others (I, High/Medium), account locked out (A, Low/Low). Top mitigations: MFA on the portal, password reset + session revocation, awareness training.
