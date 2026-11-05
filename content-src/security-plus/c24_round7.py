"""Security+ round 7: topics not yet covered (attacks, protocols, wireless, mobile, ICS, forensics). Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"
X(T,"2.3","A web application is found to be vulnerable to injection attacks. Select TWO mitigations that BEST address this.",
 ["Use parameterised queries","Validate and sanitise input on the server"],["Hide the error page title|It does not prevent injection.","Increase the session timeout|It is unrelated.","Add a banner about security|It is unrelated."],
 "Parameterised queries and server-side validation prevent injection.")
X(T,"2.3","Which TWO are examples of memory-related software vulnerabilities? Select TWO.",
 ["Buffer overflow","Use after free"],["Cross-site request forgery|It abuses a session, not memory.","Directory traversal|It abuses file paths.","SQL injection|It abuses queries."],
 "Buffer overflows and use-after-free errors corrupt memory.")
X(A,"3.2","An industrial plant wants to protect its operational technology network. Select TWO appropriate controls.",
 ["Segment the OT network from the corporate network","Restrict remote access with MFA and a jump host"],["Place controllers directly on the internet|It exposes them.","Use default vendor passwords|They are widely known.","Allow any employee to connect personal laptops|It increases risk."],
 "Segmentation and controlled remote access reduce ICS exposure.")
X(O,"4.1","A company wants to secure mobile devices that access company email. Select TWO controls that help.",
 ["Mobile device management enrolment","Enforce screen lock and device encryption"],["Disable all passcodes for convenience|It weakens security.","Allow rooted devices to connect|They bypass protections.","Share one account among staff|It removes accountability."],
 "MDM and device protection controls secure mobile access.")
X(A,"3.2","Which TWO describe secure alternatives to cleartext protocols? Select TWO.",
 ["SSH instead of Telnet","HTTPS instead of HTTP"],["FTP instead of SFTP|It is the less secure choice.","SNMPv1 instead of SNMPv3|It is the less secure choice.","POP3 without TLS instead of IMAPS|It is the less secure choice."],
 "SSH and HTTPS encrypt traffic that earlier protocols sent in clear.")
X(O,"4.8","Which TWO items are important when collecting digital evidence? Select TWO.",
 ["Document the chain of custody","Create a forensic image and verify it with a hash"],["Edit the original files to fix errors|It alters evidence.","Share evidence freely by email|It breaks control.","Delete temporary files first|It destroys evidence."],
 "Custody records and hashed images preserve evidence integrity.")
X(T,"2.2","An attacker tries to get staff to reveal a password. Select TWO methods that are social engineering.",
 ["Pretexting by phone","Impersonating IT support in person"],["SQL injection|It is technical.","Port scanning|It is technical.","Packet sniffing|It is technical."],
 "Impersonation and observation exploit people rather than software.")
X(C,"1.3","Which TWO are purposes of a certificate authority in a PKI? Select TWO.",
 ["Issue digital certificates","Revoke certificates when needed"],["Store users' private keys by default|Private keys stay with their owners.","Encrypt all internet traffic centrally|CAs do not do that.","Host the company's website|CAs do not do that."],
 "CAs issue and revoke certificates, binding identities to public keys.")
S(T,"2.3","A website lets users post comments. An attacker posts a script that runs in other visitors' browsers and steals their session cookies. Which attack is this?",
 "Stored cross-site scripting",["Cross-site request forgery|It forges actions, not script execution.","SQL injection|It targets the database.","Session fixation|It sets a known session ID."],
 "Persistent scripts in content run in visitors' browsers.")
S(T,"2.3","An attacker discovers that two requests processed at almost the same time let them withdraw funds twice before the balance updates. Which weakness is this?",
 "A race condition",["A buffer overflow|It involves memory.","A directory traversal|It involves file paths.","A weak password policy|It involves credentials."],
 "Timing flaws in concurrent operations are race conditions.")
S(T,"2.4","A user notices a new wireless network with the same name as the office network, and devices connect to it automatically. Which attack is MOST likely?",
 "An evil twin access point",["A DHCP starvation attack|It exhausts addresses.","An ARP flood on the switch|It affects switching.","A buffer overflow on the router|It involves memory."],
 "A rogue AP mimicking the legitimate SSID captures connections.")
S(T,"2.4","A user's browser shows that traffic to the bank goes through an unknown proxy after they installed a free tool. Credentials are later stolen. Which attack describes this?",
 "An on-path (man-in-the-middle) attack",["A denial-of-service attack|Service stays available.","A brute-force attack|No guesses were made.","A logic bomb|It triggers on a condition."],
 "Intercepting traffic between user and service is an on-path attack.")
S(T,"2.4","A program activates on a specific date and deletes files at a company after an administrator leaves. Which malware type is this?",
 "A logic bomb",["A worm|It self-replicates across networks.","Adware|It displays ads.","A keylogger|It captures keystrokes."],
 "Logic bombs trigger on a condition such as a date or event.")
S(A,"3.2","A company must protect traffic between two offices over the internet and wants authentication and encryption of the whole IP packet. Which solution is BEST?",
 "An IPsec site-to-site VPN",["An unencrypted GRE tunnel|It provides no encryption.","SSH port forwarding for each user|It is not site wide.","HTTP basic authentication|It does not protect the whole packet."],
 "IPsec authenticates and encrypts IP traffic between sites.")
S(A,"3.2","A company wants a device that inspects traffic and can block malicious packets in line, not just alert. Which device BEST fits?",
 "An intrusion prevention system",["An intrusion detection system on a tap|It only alerts.","A hub|It does not inspect.","A load balancer only|It distributes traffic."],
 "IPS sits in line and blocks threats; IDS observes and alerts.")
S(A,"3.2","A company wants to stop unknown devices from connecting to wired ports unless they meet a health policy. Which control BEST fits?",
 "Network access control with 802.1X and posture checks",["A louder door alarm|It is physical.","A longer DHCP lease|It does not verify devices.","MAC randomisation on all hosts|It does not enforce policy."],
 "NAC authenticates and checks devices before network access.")
S(O,"4.5","Employees need to sign in once to several cloud apps using their corporate identity. Which technology fits BEST?",
 "Federated single sign-on using SAML or OIDC",["A shared team password|It lacks accountability.","Separate local accounts in every app|It is hard to manage.","Anonymous access|It has no authentication."],
 "Federation lets one identity provider assert identity to many services.")
S(O,"4.6","An employee leaves and their accounts remain active for two months. Which process failure is this?",
 "Poor offboarding and deprovisioning",["A failed backup job|Backups are unrelated.","A weak password policy|Passwords are not the issue.","A network outage|It is unrelated."],
 "Accounts must be removed promptly when staff leave.")
S(O,"4.8","A company's incident response plan lists preparation, detection, analysis, containment, eradication, recovery and lessons learned. In which phase is malware removed from affected systems?",
 "Eradication",["Preparation|It is before incidents.","Detection|It identifies the incident.","Lessons learned|It is after recovery."],
 "Eradication removes the cause of the incident.")
S(O,"4.3","A security team has the choice of a credentialed or a non-credentialed vulnerability scan on internal servers to find missing patches. Which is BEST and why?",
 "Credentialed, because it can inspect installed software and patch levels",["Non-credentialed, because it sees more internal detail|It sees less.","Neither, because scans cannot find patches|Scans can find patches.","Non-credentialed, because it never causes load|Load is not the reason."],
 "Credentialed scans read local configuration and software versions.")
S(G,"5.2","A company identifies a risk with a low probability and a catastrophic impact, such as a regional flood destroying its only data centre. Which treatment is MOST appropriate?",
 "Mitigate and transfer through a secondary site and insurance",["Accept it because probability is low|The impact is catastrophic.","Ignore it because it is unlikely|It still needs a response.","Avoid it by shutting the business|It is disproportionate."],
 "Low-likelihood, high-impact risks warrant resilience and transfer.")
S(G,"5.2","A company decides to stop offering a service that creates a regulatory risk it cannot control. Which risk response is this?",
 "Avoidance",["Mitigation|A control is not added.","Transfer|Nothing is shifted to another party.","Acceptance|The risk is eliminated."],
 "Ending the activity removes the risk.")
S(G,"5.4","A company handles payment cards. Which regulation or standard applies MOST directly?",
 "PCI DSS",["HIPAA|It covers health data.","FERPA|It covers education records.","SOX|It covers financial reporting."],
 "PCI DSS governs payment card data security.")
S(G,"5.4","A US healthcare provider stores patient records. Which regulation MOST directly requires safeguards for this data?",
 "HIPAA",["PCI DSS|It covers payment cards.","GLBA|It covers financial institutions.","COPPA|It covers children's online privacy."],
 "HIPAA governs protected health information.")
S(O,"4.2","A hospital keeps medical devices connected to its network. It does not have a list of them. Which step should come FIRST in managing their risk?",
 "Discover and inventory the devices",["Replace them all at once|It is costly and premature.","Disable all network ports|It stops operations.","Install games on them|It is unrelated."],
 "You must know what exists before securing it.")
S(A,"3.4","A company wants to be able to recover from accidental deletion of a file made three days ago. Which backup property is MOST relevant?",
 "Retention covering older versions",["Compression ratio|It does not provide older versions.","Encryption key length|It does not provide older versions.","Network speed|It does not provide older versions."],
 "Retention determines how far back you can restore.")
S(C,"1.2","A company wants to ensure data has not been altered between creation and use, and uses hashes for that. Which security goal does this support?",
 "Integrity",["Confidentiality|It concerns secrecy.","Availability|It concerns access.","Non-repudiation|It concerns proof of action."],
 "Hashes verify that data is unchanged.")
S(C,"1.1","A company posts a sign warning that surveillance is in progress and that trespassers will be prosecuted. Which control type is the sign?",
 "Deterrent",["Corrective|It does not repair damage.","Compensating|It does not replace another control.","Recovery|It does not restore."],
 "Warnings aim to discourage unwanted behaviour.")
S(O,"4.4","An analyst needs to find which user changed a firewall rule last night. Which data source is BEST?",
 "Firewall and administrator audit logs",["The printer queue|It is unrelated.","A DNS zone file|It is unrelated.","The user's calendar|It is unrelated."],
 "Audit logs record administrative actions and who performed them.")
S(T,"2.1","An attacker with advanced skills and long-term funding uses custom malware and stays hidden in a network for a year. Which category BEST describes this actor?",
 "An advanced persistent threat",["A script kiddie|The skill level is higher.","A hacktivist seeking attention|Stealth is the opposite.","A careless insider|It is deliberate."],
 "APTs are skilled, resourced and persistent.")
S(O,"4.7","A company wants new virtual servers to be created identically each time, with security settings applied automatically. Which approach is BEST?",
 "Infrastructure as code with a hardened template",["Manual installation by each administrator|It is inconsistent.","Copying the production server by hand|It is error-prone.","Letting developers choose settings|It is inconsistent."],
 "Templates and code make deployment repeatable and secure.")
