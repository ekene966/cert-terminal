from qlib import Q
T="Threats"
# ---------- 2.1 Threat and vulnerability characteristics ----------
Q(T,"2.1","A vulnerability scanner reports a flaw with a CVSS base score of 9.8. How should this finding generally be treated?",
 "As critical, to be prioritised for prompt remediation",[("As informational only","Scores of 9.0 and above are critical severity."),("As low risk because it is only a score","The score reflects severity and cannot be ignored."),("As a false positive by default","Scanners can produce false positives but a high score should be verified, not dismissed.")],
 "CVSS 9.0 to 10.0 is critical. Prioritise it alongside exposure and asset value.",ref="https://www.first.org/cvss/")
Q(T,"2.1","What does a CVE identifier such as CVE-2024-12345 represent?",
 "A unique public ID for one known vulnerability",[("A severity score from 0 to 10 for a flaw","That is the CVSS score."),("A patch released by a software vendor","A CVE entry identifies the flaw, not the fix."),("A type of malware family","CVE identifies vulnerabilities, not malware families.")],
 "The Common Vulnerabilities and Exposures list assigns IDs so that tools and vendors refer to the same flaw.")
Q(T,"2.1","A security team subscribes to an external service that provides indicators of compromise and attacker techniques. This is an example of:",
 "A threat intelligence feed",[("A vulnerability scan","A scan probes your own systems."),("A penetration test","A pen test simulates an attack."),("A change advisory board","A CAB approves changes.")],
 "Threat feeds supply structured indicators and context such as IP addresses, hashes and domains.")
Q(T,"2.1","Which factor is most useful when deciding which of two vulnerabilities with similar CVSS scores to patch first?",
 "Active exploitation and exposure on a critical system",[("Which vulnerability was reported to the vendor first","Discovery date alone does not indicate risk."),("Which one has the longer descriptive title","Name length is irrelevant."),("Which vendor has the bigger market share","Branding is irrelevant.")],
 "Risk-based prioritisation considers exploitability, exposure and asset criticality, not only the score.")
Q(T,"2.1","Risk is commonly described as a combination of which two factors?",
 "Likelihood and impact",[("Cost and schedule","Those are project management factors."),("Speed and capacity","Those are performance factors."),("Policy and procedure","Those are governance documents.")],
 "Risk reflects how likely a threat is to exploit a vulnerability and how severe the result would be.")
Q(T,"2.2","A group defaces a government website to protest a policy. Which threat actor type is this most likely?",
 "Hacktivist",[("Organised crime","Organised crime is motivated by money."),("Insider threat","Nothing indicates the actor works for the organisation."),("Competitor","Competitors seek business advantage.")],
 "Hacktivists use attacks such as defacement and DDoS to promote political or social causes.")
Q(T,"2.2","Which threat actor typically has the greatest resources and long-term strategic objectives such as espionage?",
 "Nation-state",[("Script kiddie","Unskilled attackers use existing tools with limited resources."),("Hacktivist","Hacktivists are usually less resourced."),("Insider acting alone","An individual insider usually has limited resources.")],
 "Nation-state actors are well funded and often run persistent campaigns aimed at intelligence or disruption.")
Q(T,"2.2","A person with little skill downloads a ready-made tool and uses it to attack a website for fun. Which actor type is this?",
 "Unskilled attacker",[("Advanced persistent threat","APTs are sophisticated and well resourced."),("Organised crime","Organised crime is structured and profit-driven."),("Nation-state","Nation-state actors are sophisticated and state sponsored.")],
 "Unskilled attackers (script kiddies) use pre-built tools and often act from curiosity or boredom.")
Q(T,"2.2","An employee accidentally emails a spreadsheet of customer data to the wrong external recipient. This is best categorised as:",
 "An accidental insider threat",[("A malicious insider","The scenario shows no intent."),("A hacktivist attack","No ideological motive is described."),("A supply chain attack","No third-party compromise is described.")],
 "Insider threats include unintentional actors whose mistakes cause exposure of data.")
Q(T,"2.2","Which motivation most commonly drives organised crime groups that deploy ransomware?",
 "Financial gain",[("Political change","That is associated with hacktivists."),("Curiosity","That is associated with unskilled attackers."),("Ethical research","That is associated with authorised researchers.")],
 "Ransomware groups run extortion for profit.")
Q(T,"2.2","A manager who has been passed over for promotion deletes critical project files before leaving. Which threat actor type applies?",
 "Malicious insider",[("Accidental insider","The act is deliberate."),("Unskilled attacker","The person has legitimate access, not a borrowed tool."),("Nation-state","No state sponsorship is described.")],
 "A malicious insider abuses legitimate access for revenge or personal gain.")
Q(T,"2.2","Shadow IT is a security concern primarily because it:",
 "Introduces systems that the security team does not manage or monitor",[("Always requires a nation-state to exploit","Anyone can exploit unmanaged systems."),("Replaces the need for firewalls","It has no effect on firewall necessity."),("Guarantees compliance","Unmanaged systems often cause compliance gaps.")],
 "Employees using unapproved services create unmanaged data stores and attack surface.")
# ---------- 2.3 Threat vectors and sources ----------
Q(T,"2.3","An attacker sends emails with a malicious attachment that launches malware when opened. Which threat vector is this?",
 "Message-based (email) vector",[("Removable media vector","No physical media is involved."),("Supply chain vector","No third-party compromise is described."),("Wireless vector","No wireless network is involved.")],
 "Email and messaging apps are common vectors for malicious attachments and links.")
Q(T,"2.3","A user finds a USB drive in the car park and plugs it into a work computer, infecting it. What is the vector?",
 "Removable media",[("Cloud storage","No cloud service is involved."),("VoIP","No voice service is involved."),("Default credentials","No credentials were exploited.")],
 "Unknown removable media can carry malware and autorun payloads.")
Q(T,"2.3","An attacker compromises a software vendor's update server so that customers install a trojanised update. This is an example of:",
 "Supply chain attack",[("Credential stuffing","That reuses leaked passwords on logins."),("Watering hole","A watering hole compromises a site that targets visit."),("Tailgating","That is physical entry behind a person.")],
 "Compromising a supplier lets attackers reach many downstream customers who trust the vendor.")
Q(T,"2.3","Attackers compromise a website that employees of a target company regularly visit to infect their browsers. This is called a:",
 "Watering hole attack",[("Phishing attack","Phishing lures via messages to the target."),("Evil twin","An evil twin is a rogue access point."),("Rainbow table attack","That is a password cracking technique.")],
 "Watering hole attacks infect a site the target group is known to use.")
Q(T,"2.3","A rogue access point with the same SSID as a legitimate network lures users to connect. Which attack is this?",
 "Evil twin",[("Bluesnarfing","Bluesnarfing steals data over Bluetooth."),("War driving","War driving is searching for wireless networks."),("Smurf attack","A smurf attack is an ICMP amplification DoS.")],
 "An evil twin impersonates a legitimate Wi-Fi network to capture traffic or credentials.")
Q(T,"2.3","Which vector is represented by a smart thermostat with default credentials exposed to the internet?",
 "IoT device",[("Removable media","No media is used."),("Email","No message is used."),("Supply chain","No vendor compromise is described.")],
 "Internet of Things devices often ship with weak defaults and rarely receive updates, making them common entry points.")
Q(T,"2.3","An attacker calls the help desk pretending to be an executive and persuades staff to reset a password. Which vector is this?",
 "Human-based social engineering",[("Network-based vulnerability","No flaw in the network is exploited."),("Image-based","No image file is used."),("Operational technology","No industrial system is targeted.")],
 "Pretexting by voice (vishing) exploits human trust rather than technical flaws.")
Q(T,"2.3","Which attack uses a QR code in a poster that leads victims to a malicious page?",
 "Quishing",[("Smishing","Smishing uses SMS."),("Vishing","Vishing uses voice calls."),("Pharming","Pharming redirects through DNS or host files.")],
 "Quishing is phishing delivered through QR codes.")
# ---------- 2.4 Vulnerability types and attack surfaces ----------
Q(T,"2.4","A server running an operating system that no longer receives vendor security updates is an example of which vulnerability type?",
 "Unsupported or end-of-life system",[("Race condition","That is a timing flaw."),("Cross-site scripting","That is a web application flaw."),("Zero-day","A zero-day is unknown to the vendor.")],
 "End-of-life software gains new unpatched flaws over time, so it is a high-risk attack surface.")
Q(T,"2.4","Two processes update the same resource and the result depends on which finishes first, letting an attacker exploit the gap. What is this called?",
 "Race condition",[("Buffer overflow","That writes past a memory boundary."),("SQL injection","That inserts database commands."),("Memory leak","That is gradual loss of free memory.")],
 "Race conditions (including TOCTOU) occur when timing between operations can be exploited.")
Q(T,"2.4","Which finding is a common misconfiguration in cloud storage?",
 "A storage bucket set to allow public read access to sensitive files",[("A bucket with encryption at rest enabled","That is a good practice."),("A bucket with versioning enabled","That is a good practice."),("A bucket with access logging enabled","That is a good practice.")],
 "Publicly readable buckets are a frequent cause of data exposure.")
Q(T,"2.4","A former employee's account is still active months after they left and has never been used since. What risk does this represent?",
 "Stale credentials that can be abused",[("Unused credentials strengthen security","Unused accounts increase the attack surface."),("A DNS poisoning risk","No DNS issue is described."),("A zero-day exploit","No unknown flaw is involved.")],
 "Orphaned or dormant accounts are attractive to attackers because they may go unnoticed.")
Q(T,"2.4","Which setting most reduces the attack surface of a server?",
 "Disabling unneeded services and closing unused ports",[("Enabling every optional service","That increases the surface."),("Leaving default accounts enabled","Defaults are well known to attackers."),("Using one shared admin password","Shared passwords reduce accountability and increase exposure.")],
 "Hardening removes unnecessary functionality so fewer entry points exist.")
Q(T,"2.4","A virtual machine escape vulnerability allows an attacker in one guest to access the host. Which area does this affect?",
 "Virtualization",[("Cryptographic algorithms","The scenario is about isolation between guests and the host."),("Physical access controls","No physical access is involved."),("Email gateways","No mail system is involved.")],
 "Hypervisor flaws can break the isolation that virtual machines rely on.")
Q(T,"2.4","A web application builds a database query by directly inserting user input. Which attack does this make possible?",
 "SQL injection",[("Session fixation","That concerns session IDs."),("ARP spoofing","That is a Layer 2 network attack."),("Bluejacking","That sends unsolicited Bluetooth messages.")],
 "Unsanitised input concatenated into queries lets attackers alter the query logic.")
Q(T,"2.4","Which weakness exists when an application uses a deprecated hashing algorithm with known collisions for security-critical checks?",
 "Cryptographic weakness",[("Hardware fault","No hardware is described."),("Mobile device issue","No mobile device is involved."),("Physical weakness","No physical element is involved.")],
 "Weak or outdated algorithms can be broken, undermining integrity and authentication.")
Q(T,"2.4","An attacker discovers an organisation's credentials in a public code repository. Which weakness enabled this?",
 "Secrets committed to a public code repository",[("Weak wireless encryption on the office network","No wireless issue is described."),("An unpatched hypervisor on a host server","No hypervisor issue is described."),("An expired TLS certificate on a web server","No certificate issue is described.")],
 "Hard-coded secrets committed to public repositories are routinely harvested by attackers.")
# ---------- 2.5 Indicators of malicious activity ----------
Q(T,"2.5","Which malware replicates itself across a network without needing a host file or user action?",
 "Worm",[("Trojan","A trojan disguises itself as legitimate software and needs a user to run it."),("Logic bomb","A logic bomb triggers on a condition."),("Spyware","Spyware gathers information.")],
 "Worms spread by themselves over networks, often exploiting vulnerabilities.")
Q(T,"2.5","Malware that hides its presence and the attacker's activity by modifying operating system components is a:",
 "Rootkit",[("Keylogger","A keylogger records keystrokes."),("Adware","Adware displays unwanted advertisements."),("Ransomware","Ransomware encrypts data for payment.")],
 "Rootkits conceal processes, files and connections, often with high privileges.")
Q(T,"2.5","A program that appears to be a free utility but installs a backdoor is a:",
 "Trojan",[("Worm","Worms self-propagate."),("Virus","A virus attaches to files and needs a host."),("Bloatware","Bloatware is unwanted preinstalled software.")],
 "A trojan disguises malicious functionality inside seemingly useful software.")
Q(T,"2.5","A script sits idle in a payroll system and deletes files only if a specific employee is removed from the HR database. What is this?",
 "Logic bomb",[("Botnet","A botnet is a network of controlled hosts."),("Rootkit","A rootkit hides presence."),("Spyware","Spyware gathers information covertly.")],
 "Logic bombs execute malicious actions when a defined condition is met.")
Q(T,"2.5","Which indicator best suggests that a workstation is part of a botnet?",
 "Periodic outbound traffic to an unknown server",[("A scheduled antivirus scan","That is normal."),("A monthly operating system update","That is normal."),("A user opening a spreadsheet","That is normal.")],
 "Bots beacon to command and control servers, creating periodic unusual outbound traffic.")
Q(T,"2.5","An attacker intercepts and relays communication between two parties who believe they are speaking directly. What is this called?",
 "On-path attack",[("Replay attack","A replay resends captured data."),("Brute force attack","That guesses secrets."),("Pharming","Pharming redirects to fake sites.")],
 "On-path (man-in-the-middle) attackers sit between the parties to read or alter traffic.")
Q(T,"2.5","An attacker captures a valid authentication message and resends it later to gain access. Which attack is this?",
 "Replay attack",[("Dictionary attack","That tries words from a list."),("Smurf attack","That is an ICMP amplification attack."),("Typosquatting","That registers look-alike domains.")],
 "Replay attacks reuse captured valid data; nonces and timestamps defeat them.")
Q(T,"2.5","Which attack floods a target with traffic from many compromised hosts to exhaust its resources?",
 "Distributed denial of service",[("SQL injection","That targets databases."),("Cross-site scripting","That targets browsers of site users."),("Session hijacking","That takes over a session.")],
 "A DDoS uses many sources to overwhelm bandwidth or services.")
Q(T,"2.5","Entering ' OR '1'='1 into a login field and gaining access indicates which vulnerability?",
 "SQL injection",[("Cross-site request forgery","CSRF abuses a user's authenticated browser."),("Directory traversal","That accesses files outside the web root."),("Buffer overflow","That overwrites memory.")],
 "The condition always evaluates to true, bypassing the login check, which shows the input reached the query unfiltered.")
Q(T,"2.5","A malicious script from a comment on a forum runs in other visitors' browsers. Which attack is this?",
 "Cross-site scripting",[("SQL injection","That targets database queries."),("Command injection","That runs OS commands on the server."),("Pass-the-hash","That reuses a captured credential hash.")],
 "Stored XSS places script in content served to other users.")
Q(T,"2.5","Which attack tricks a logged-in user's browser into sending an unwanted request to a site where they are authenticated?",
 "Cross-site request forgery",[("Cross-site scripting","XSS injects script into pages."),("Directory traversal","That reads files outside the intended directory."),("Phishing","Phishing steals information through deception.")],
 "CSRF abuses the browser's automatic inclusion of session cookies; anti-CSRF tokens mitigate it.")
Q(T,"2.5","An attacker tries a few common passwords against many accounts to avoid lockouts. Which indicator in the logs would reveal this?",
 "Many failed logins across many accounts from the same source",[("Many failed logins on one account only","That fits brute force against one account."),("One successful login from a trusted device","That is normal."),("A single password change","That is normal.")],
 "Password spraying shows low counts per account but broad failures across accounts.")
Q(T,"2.5","A user's account logs in from two countries within ten minutes. Which indicator does this represent?",
 "Impossible travel",[("Data exfiltration","No data transfer is described."),("Resource consumption","No resource usage is described."),("Missing logs","Logs exist in the scenario.")],
 "Geographically impossible logins suggest credential compromise.")
Q(T,"2.5","Which is a common indicator of a ransomware infection?",
 "Files renamed with a new extension and a ransom note on the desktop",[("A slight increase in screen brightness","That is unrelated."),("A new printer driver","That is unrelated."),("A scheduled backup","That is normal.")],
 "Mass encryption with ransom notes is the typical visible indicator.")
Q(T,"2.5","An employee receives a text message claiming to be from their bank with a link to 'verify' their account. Which attack is this?",
 "Smishing",[("Vishing","Vishing uses phone calls."),("Whaling","Whaling targets senior executives."),("Pharming","Pharming redirects through DNS.")],
 "Smishing is phishing carried out by SMS or other text messages.")
Q(T,"2.5","A phishing email targets the CFO using personal details gathered from social media. What is the term for this targeted attack?",
 "Spear phishing",[("Vishing","That uses voice calls."),("Typosquatting","That registers look-alike domains."),("Credential stuffing","That replays leaked passwords.")],
 "Spear phishing is tailored to a specific person; targeting executives is often called whaling.")
Q(T,"2.5","Attackers register 'examp1e.com' hoping users will mistype or misread the real 'example.com'. This is called:",
 "Typosquatting",[("Pharming","Pharming poisons name resolution."),("Domain hijacking","That takes control of a legitimate domain."),("DNS tunnelling","That hides data in DNS queries.")],
 "Typosquatting uses similar-looking domains to deceive users.")
Q(T,"2.5","A user receives a call from someone claiming to be IT support who asks for their password to 'fix an issue'. What is the best response?",
 "Refuse and report it to the real help desk using a known number",[("Provide the password if the caller sounds confident","Confidence does not prove identity."),("Provide only half of the password","Any part helps an attacker."),("Ask the caller to email the request","Email can also be spoofed.")],
 "IT staff never need your password; verify through a trusted channel and report the attempt.")
Q(T,"2.5","Which attack involves an attacker standing near a user to watch them enter a PIN?",
 "Shoulder surfing",[("Dumpster diving","That searches discarded items."),("Tailgating","That follows a person through a door."),("Whaling","That targets executives with phishing.")],
 "Shoulder surfing is visual observation of sensitive information; privacy screens help.")
Q(T,"2.5","Attackers take a leaked list of usernames and passwords from one breach and try them on other websites. Which attack is this?",
 "Credential stuffing",[("Password spraying","Spraying tries a few passwords across many accounts."),("Rainbow table attack","That looks up precomputed hashes."),("Pass-the-hash","That uses captured hashes without cracking.")],
 "Credential stuffing exploits password reuse; unique passwords and MFA reduce the risk.")
Q(T,"2.5","Which technique uses precomputed tables of hashes to speed up password cracking?",
 "Rainbow table",[("Dictionary attack","A dictionary hashes words one by one."),("Brute force","Brute force tries all combinations."),("Phishing","Phishing steals credentials by deception.")],
 "Rainbow tables trade storage for time; salts defeat them.")
# ---------- 2.6 AI-related threats ----------
Q(T,"2.6","An attacker inserts mislabelled or malicious samples into the data used to train a machine learning model so that it behaves incorrectly. What is this?",
 "Data poisoning",[("Prompt injection","That manipulates inputs at inference time."),("Model inversion","That tries to recover training data."),("Overfitting","That is a modelling flaw, not an attack.")],
 "Poisoning corrupts training data so the model learns attacker-chosen behaviour.",exams=["SY0-801"])
Q(T,"2.6","A generative AI assistant confidently states a non-existent software library in its answer. Which AI risk is this?",
 "Hallucination",[("Data poisoning","That is a training-time attack."),("Evasion","That is crafting inputs to avoid detection."),("Session hijacking","That takes over user sessions.")],
 "Hallucinations are fabricated outputs presented as fact, so results need verification.",exams=["SY0-801"])
Q(T,"2.6","A user crafts a message that convinces a chatbot to ignore its safety rules. Which term describes this?",
 "Jailbreaking",[("Data masking","That hides sensitive values."),("Tokenization","That replaces values with tokens."),("Key escrow","That stores keys with a third party.")],
 "Jailbreaking bypasses a model's built-in restrictions through crafted prompts.",exams=["SY0-801"])
Q(T,"2.6","An employee pastes confidential source code into a public AI chatbot. What is the primary risk?",
 "Sensitive data could be retained or exposed by the service",[("The chatbot will refuse all future requests","That is not a data risk."),("The employee's keyboard will be locked","That is not a realistic outcome."),("The code will be automatically patched","That is not guaranteed or relevant.")],
 "Data sent to third-party AI services may be stored or used outside organisational control, so policy and approved tools matter.",exams=["SY0-801"])
Q(T,"2.6","Which control best reduces the risk of prompt injection against an AI agent that can call internal tools?",
 "Treat model output and retrieved content as untrusted and limit the agent's permissions",[("Give the agent administrator rights so it never fails","Excess privilege makes injection more damaging."),("Disable all logging","Logs support detection and investigation."),("Allow unlimited access to all data sources","That expands the blast radius.")],
 "Least privilege, input and output validation and human approval for sensitive actions limit the impact.",exams=["SY0-801"],ref="https://genai.owasp.org/llm-top-10/")
Q(T,"2.6","A lender's AI model rejects applicants from certain postcodes at a much higher rate for reasons it cannot explain. Which AI concern is most directly raised?",
 "Bias and explainability",[("Network latency","No performance issue is described."),("Hardware failure","No hardware fault is described."),("Certificate expiry","No certificate issue is described.")],
 "Models trained on skewed data can produce unfair outcomes, and opaque decisions are hard to audit.",exams=["SY0-801"])
Q(T,"2.6","An attacker adds subtle noise to an image so that a vision model misclassifies it while it looks normal to people. What is this?",
 "Evasion (adversarial input)",[("Data exfiltration","That is stealing data."),("Denial of wallet","That drives up usage cost."),("Shadow IT","That is unapproved technology use.")],
 "Evasion attacks craft inputs that cause wrong predictions at inference time.",exams=["SY0-801"])
