"""Scenario questions batch 2: objectives 1.x, 2.x, 3.x, 5.x. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
C="Concepts";T="Threats";A="Architecture";G="Governance"
# ---- 1.x
S(C,"1.1","A bank's website must remain reachable during a regional outage, so it runs copies in two data centres with automatic failover. Which part of the CIA triad does this mainly serve?",
 "Availability",["Confidentiality|Failover does not restrict who reads data.","Integrity|Failover does not detect altered data.","Non-repudiation|Failover does not prove who did what."],
 "Redundancy and failover keep services usable, which is availability.")
S(C,"1.1","A policy requires two different employees to approve any payment over 10,000 dollars: one prepares it and the other releases it. Which principle does this show?",
 "Separation of duties",["Least privilege|This limits rights for a role rather than splitting one task.","Defense in depth|This layers different controls.","Obfuscation|This hides information."],
 "Splitting a sensitive task between two people prevents one person misusing it.")
S(C,"1.1","A security camera is installed at the loading dock mainly so that staff and visitors know they are being recorded. Which control type is it acting as?",
 "Deterrent",["Preventive|It does not physically stop entry.","Corrective|It does not repair anything after an event.","Directive|Directive controls are written instructions."],
 "Visible cameras discourage misbehaviour, so they act as deterrent controls.")
S(C,"1.2","A change to a production database is made on Friday evening without testing or a rollback plan, and the system fails over the weekend. Which change management step was most clearly missed?",
 "Testing and a documented backout plan",["Quarterly security awareness training|Training is unrelated to this change.","Updating the company logo|This is cosmetic.","An annual disaster recovery drill|This is a separate recovery exercise."],
 "Changes need testing and a way to reverse them before they are applied.")
S(C,"1.2","A team wants to know how a proposed firewall rule change will affect other applications and who must be told. Which document or step helps most?",
 "An impact analysis and notices",["A new employee handbook|This is a general HR document.","A vendor price quote|This covers cost only.","A guest Wi-Fi policy|This covers guest access."],
 "Impact analysis and notification identify dependencies and affected teams.")
S(C,"1.3","A user must prove that an email really came from the sender and was not altered in transit, without hiding its content. Which control should the sender use?",
 "A digital signature",["Symmetric encryption of the whole message|This hides content but does not prove origin on its own.","A longer message subject line|This has no security effect.","Compressing the message|Compression does not provide authenticity."],
 "A digital signature provides authenticity and integrity.")
S(C,"1.3","A company stores customer passwords. The architect wants a method that is one-way and slows attackers who steal the database. Which approach is best?",
 "A salted, slow password hashing function such as bcrypt or Argon2",["Reversible encryption with a single shared key|A stolen key would reveal every password.","Storing passwords in Base64|Base64 is easily decoded.","A fast unsalted hash such as MD5|This is quick to crack and vulnerable to rainbow tables."],
 "Salted slow hashes resist cracking and make precomputed tables useless.")
S(C,"1.3","A server's certificate expires tomorrow and several internal tools depend on it. Which action prevents an outage?",
 "Renew the certificate and install it before it expires",["Ask users to ignore the warning|This trains users to dismiss real warnings.","Revoke the certificate and wait|This causes the outage sooner.","Change the server's hostname|This does not fix the expiry."],
 "Certificates must be renewed and installed before they expire, ideally with tracking or automation.")
S(C,"1.3","A company wants cryptographic keys generated and stored in a tamper-resistant device that is shared by many servers in the data centre. Which device fits?",
 "A hardware security module",["A USB flash drive|It is not tamper-resistant key protection.","A network switch|A switch does not manage keys.","A standard file server|This is not a hardened key store."],
 "HSMs are hardened appliances designed to generate and protect keys at scale.")
# ---- 2.x
S(T,"2.1","A threat feed says an actor is exploiting a vulnerability in the exact web server software that a company runs. What should the security team do first?",
 "Check exposure and patch or mitigate the affected servers quickly",["Wait until the next quarterly patch cycle|Active exploitation justifies faster action.","Email the feed provider to complain|This does not reduce risk.","Remove the feed from the SIEM|This removes useful information."],
 "Intelligence about active exploitation should drive prompt prioritisation.")
S(T,"2.2","A contractor with legitimate network access begins downloading source code unrelated to their project and saves it to a personal drive. Which threat is most likely?",
 "A malicious insider",["A script kiddie|The person already has legitimate access.","A hacktivist group|There is no ideological campaign.","A nation-state APT|The behaviour is typical of an insider."],
 "Authorised users who steal data are malicious insiders.")
S(T,"2.2","A criminal group encrypts hospitals' systems and sells access to other criminals through an online marketplace. Which term describes this business model?",
 "Ransomware as a service",["Shadow IT|This is unapproved technology use by staff.","Zero trust|This is an access model.","Bring your own device|This is a device policy."],
 "Ransomware-as-a-service rents tools and infrastructure to affiliates.")
S(T,"2.3","An employee receives a phone call from someone claiming to be IT support who asks for their password to fix an urgent account problem. Which attack is this?",
 "Vishing",["Smishing|This uses text messages.","Pharming|This alters name resolution.","Tailgating|This is physical entry following someone."],
 "Social engineering by voice call is vishing.")
S(T,"2.3","Attackers compromise a website that employees of a target company visit regularly, so visitors' computers become infected. Which attack is this?",
 "A watering hole attack",["Business email compromise|This uses spoofed or hijacked email.","Evil twin|This uses a rogue wireless access point.","Pretexting|This is an invented scenario to get information."],
 "Infecting sites a target group frequents is a watering hole attack.")
S(T,"2.3","A user connects to free airport Wi-Fi named 'Airport_Free' and later finds their accounts were accessed. The network belonged to an attacker. What is this called?",
 "An evil twin attack",["A DNS amplification attack|This is a denial of service technique.","A SQL injection attack|This targets databases.","A replay attack|This resends captured valid messages."],
 "A rogue access point imitating a legitimate network is an evil twin.")
S(T,"2.4","A web server accepts file uploads and an attacker uploads a script that runs when browsed to. Which control best prevents this?",
 "Validate file types, store uploads outside the web root and block execution",["Allow any file type to improve user convenience|This enables the attack.","Rename the upload folder daily|Obscurity does not stop execution.","Increase the maximum file size|Size limits do not stop malicious scripts."],
 "Restricting upload types and execution prevents uploaded scripts from running.")
S(T,"2.4","An application builds a database query by joining user input into the text of the query. A tester enters a quote and a command and sees an error revealing table names. Which fix is best?",
 "Use parameterised queries and validate input",["Hide the error messages only|This hides symptoms but leaves the flaw.","Use a longer database password|The flaw is in the code, not the password.","Move the database to a larger server|Capacity does not fix injection."],
 "Parameterised queries separate code from data, preventing injection.")
S(T,"2.4","A developer includes a third-party library without checking its version, and it later proves to contain a known flaw. Which risk is this?",
 "A supply chain or vulnerable component risk",["A physical security gap|This is not about physical access.","A social engineering risk|No user was tricked.","A denial of service by design|Availability is not mentioned."],
 "Third-party components can introduce vulnerabilities that must be tracked and updated.")
S(T,"2.5","A workstation's CPU is at 100 percent overnight and a process uses the network to contact an unfamiliar domain. Which activity is the best explanation?",
 "Cryptomining malware",["A user printing a document|Printing does not use 100 percent CPU all night.","A routine screen saver|A screen saver does not contact unknown domains.","A normal backup to the local drive|A local backup would not contact an unfamiliar domain."],
 "High CPU plus outbound contact suggests resource hijacking for mining.")
S(T,"2.5","Users see their browser redirected to a fake bank page even though they typed the correct address, and the DNS records were found altered. Which attack is this?",
 "Pharming through DNS poisoning",["Smishing|This uses text messages.","Shoulder surfing|This is watching someone type.","Bluejacking|This sends unsolicited Bluetooth messages."],
 "Altering name resolution to send users to a fake site is pharming.")
S(T,"2.5","A file server suddenly shows thousands of files renamed within minutes by one user account. Which indicator is most likely?",
 "Ransomware activity encrypting files",["Normal indexing by the search service|Indexing does not rename files.","A scheduled antivirus update|Updates do not rename files.","Daily log rotation|Log rotation affects logs only."],
 "Mass file modification by a single account is a classic ransomware sign.")
S(T,"2.5","A user accidentally reuses their work password on a shopping site that is later breached. Attackers then try those credentials on the company VPN. Which attack is this?",
 "Credential stuffing",["Password spraying|This tries one password across many accounts.","Brute force of a single account|This tries many passwords on one account.","Rainbow table attack|This reverses hashes offline."],
 "Using leaked username and password pairs against other services is credential stuffing.")
S(T,"2.6","A company uses a public AI chatbot and an employee pastes confidential contract text into it. Which risk is this?",
 "Sensitive data disclosure to a third-party AI service",["Hardware failure of the chatbot server|This is not described.","Distributed denial of service|No availability attack occurred.","ARP spoofing on the LAN|No network manipulation occurred."],
 "Data entered into external AI tools may be stored or exposed, so policy should restrict it.",exams=["SY0-801"])
S(T,"2.6","A model that screens job applications starts rejecting certain groups more often because of skewed training data. Which AI risk is this?",
 "Algorithmic bias",["Prompt injection|This manipulates instructions at run time.","Model theft|This copies the model.","Denial of service|No availability issue is described."],
 "Skewed training data can produce unfair outcomes, called bias.",exams=["SY0-801"])
# ---- 3.x
S(A,"3.1","A startup runs code in a serverless function and wants to understand its responsibilities. Which is typically the customer's duty?",
 "Securing the application code and its access permissions",["Patching the physical servers|The provider handles hardware.","Maintaining the data centre cooling|The provider handles facilities.","Replacing failed disks in the hosts|The provider handles infrastructure."],
 "Even with serverless, the customer owns code, identities and data.")
S(A,"3.1","A company wants to quickly isolate applications from one another on the same host while sharing the operating system kernel. Which technology fits?",
 "Containers",["Air-gapped servers|This is physical isolation.","A hardware security module|This protects keys.","A cold site|This is a recovery location."],
 "Containers isolate processes while sharing the host kernel.")
S(A,"3.2","A company wants to restrict which workstations can talk to a sensitive finance server, even though they are on the same subnet. Which approach does this?",
 "Microsegmentation limiting access to approved sources",["Widening the subnet mask|This makes more hosts reachable.","Disabling the finance server's logs|This reduces visibility.","Adding more switches to the floor|This changes capacity, not access."],
 "Fine-grained segmentation controls east-west traffic inside a subnet.")
S(A,"3.2","A manager asks why traffic between two internal servers still goes through a firewall even though both are inside the company network. What is the best explanation?",
 "Zero Trust treats internal traffic as untrusted until verified",["Firewalls only work on external traffic|Firewalls can filter any traffic they see.","It slows down attackers by increasing latency|The goal is access control, not delay.","It is a mistake in the design|This is a deliberate control."],
 "Zero Trust applies controls to internal traffic, not just the perimeter.")
S(A,"3.2","A remote office needs a permanent encrypted link between its network and headquarters. Which solution fits?",
 "A site-to-site VPN",["A client VPN on each laptop only|This connects users, not whole sites.","An open guest Wi-Fi network|This is not encrypted or private.","A public FTP server|This is not a network link."],
 "Site-to-site VPNs connect entire networks securely over the internet.")
S(A,"3.3","A company stores customer data in a cloud database and wants to protect it if the storage disks are stolen. Which control addresses this?",
 "Encryption at rest with managed keys",["Encryption in transit only|This protects data moving across the network.","Larger backup retention|This does not protect stolen disks.","A stronger firewall rule|This does not protect data on removed disks."],
 "Encryption at rest protects stored data from physical or storage-level theft.")
S(A,"3.3","A developer needs real-looking data to test an application, but must not use real customer details. Which technique helps most?",
 "Data masking or generated synthetic data",["Copy production data to a laptop|This exposes real data.","Use the real data with a shorter retention|Real data remains exposed.","Give developers production admin rights|This increases risk."],
 "Masked or synthetic data keeps tests realistic without exposing real people.")
S(A,"3.3","A law firm wants to ensure that data sent to a client remains confidential on the internet. Which protocol is typically used for web traffic?",
 "TLS in HTTPS",["Telnet|Telnet sends data in clear text.","SNMPv1|This uses clear community strings.","TFTP|This has no encryption."],
 "TLS encrypts data in transit between clients and servers.")
S(A,"3.4","A company needs to continue operations after a regional disaster and wants its data at a second location updated within seconds. Which design fits?",
 "Real-time replication to a geographically separate site",["Weekly tape backups kept on site|Tapes on site can be lost in the same disaster and are not current.","A single RAID array in the same room|RAID does not protect against site loss.","Monthly archive to a USB drive|This is infrequent and hard to restore."],
 "Geographic replication keeps recent data safe from a single-site failure.")
S(A,"3.4","A backup administrator tests restoring last week's backup and finds it corrupted. Which lesson applies?",
 "Backups must be tested regularly to confirm they can be restored",["Backups never need testing if the job completes|A completed job does not prove a usable restore.","More frequent log rotation fixes corruption|Logs are unrelated to backup integrity.","Backup encryption always corrupts the data|Encryption does not itself corrupt backups."],
 "Restore testing proves that backups are usable.")
S(A,"3.4","A hospital needs its critical system to continue with no downtime if one server fails. Which design provides this?",
 "An active-active cluster with load balancing",["A nightly backup to tape|Restoring from tape takes time.","A cold standby kept in storage|This needs setup before use.","A snapshot taken every Sunday|Restoring a snapshot causes downtime."],
 "Active-active clustering keeps service running when a node fails.")
# ---- 5.x
S(G,"5.1","A company wants to define the minimum password length, complexity and rotation required on all systems. Which document type sets these required values?",
 "A standard",["A guideline|This is optional advice.","A charter|This defines authority of a body.","A memorandum of understanding|This is an agreement between parties."],
 "Standards define specific mandatory requirements that support a policy.")
S(G,"5.2","A company's analysis shows that fixing a risk would cost more than the loss it would prevent, and management formally agrees to live with it. Which risk response is this?",
 "Acceptance",["Avoidance|This stops the activity.","Transfer|This moves the risk to another party.","Mitigation|This applies controls to reduce the risk."],
 "Management may accept a risk when treatment costs exceed the potential loss.")
S(G,"5.2","A manager wants a recurring document that lists each identified risk, its owner, rating and planned response. What is this called?",
 "A risk register",["A service level agreement|This defines service commitments.","A rules of engagement document|This defines test limits.","A data classification policy|This defines data labels."],
 "A risk register tracks risks, owners, ratings and treatment.")
S(G,"5.2","After estimating that a flood could destroy a 200,000 dollar data centre fully, and that this happens once every 50 years, the team computes the yearly expected loss. What is it?",
 "4,000 dollars",["200,000 dollars|This is the single loss only.","50 dollars|This figure is not derived from the inputs.","10,000 dollars|This uses the wrong frequency."],
 "ALE equals 200,000 multiplied by 1/50, which is 4,000 dollars.")
S(G,"5.3","A company allows a supplier to access its network for support. Which control best limits the third-party risk?",
 "Provide least privilege, time-limited access with logging and monitoring",["Give the supplier a permanent admin account|This adds standing risk.","Share a single password among supplier staff|This breaks accountability.","Allow access without any logging|Activity cannot be reviewed."],
 "Third-party access should be limited, time-bound and monitored.")
S(G,"5.4","An organisation must show that it follows data privacy laws and review how it handles personal data. Which role often oversees this?",
 "A data protection officer or privacy lead",["The network cabling contractor|This role does not oversee privacy.","The catering supplier|This is unrelated.","The security camera installer|This is a technical vendor."],
 "Privacy oversight is commonly assigned to a data protection officer.")
S(G,"5.5","A company wants a tester to attempt to breach it without telling the security team, to test detection and response as well as technical controls. Which exercise is this?",
 "A red team engagement",["A vulnerability scan|A scan does not test detection and response.","A compliance audit|An audit reviews controls against requirements.","A tabletop exercise|A tabletop is a discussion."],
 "Red teams simulate real adversaries to test people, process and technology.")
S(G,"5.5","After an assessment, the report lists findings with severity and recommendations. What should management do next?",
 "Assign owners and track remediation to closure",["File the report and take no action|Findings left unaddressed remain risk.","Delete the findings that are hard to fix|Hiding findings is not remediation.","Share the report publicly|Reports are sensitive."],
 "Findings should be owned, prioritised and tracked until resolved.")
S(G,"5.6","An organisation notices that most phishing reports come from a small group of staff. Which action best raises awareness across the company?",
 "Run regular role-based training and simulations",["Stop all training to save time|Awareness fades without training.","Punish everyone who clicks|Punishment discourages reporting.","Send a single annual email|One message rarely changes behaviour."],
 "Regular, targeted training and simulation builds lasting awareness.")
S(G,"5.6","New hires are given a short briefing on reporting lost devices and suspicious emails on their first day. Which programme element is this?",
 "Onboarding security awareness training",["A penetration test|This tests technical controls.","A disaster recovery site test|This tests recovery.","A change advisory board meeting|This reviews changes."],
 "Security training at onboarding sets expectations from the start.")
