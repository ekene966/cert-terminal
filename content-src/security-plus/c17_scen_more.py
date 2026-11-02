"""Scenario questions batch 4: Threats, Architecture, Concepts, Governance. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
C="Concepts";T="Threats";A="Architecture";G="Governance"
# ---- 2.x Threats
S(T,"2.2","An attacker with little skill uses a downloaded toolkit to launch a login attack against a school's website just to see if it works. Which actor type fits best?",
 "An unskilled attacker using ready-made tools",["A nation-state operator with custom malware|The scenario shows low skill and no strategic goal.","An organised crime group seeking profit|There is no financial motive described.","A malicious insider with valid access|The attacker is external."],
 "Unskilled attackers rely on prebuilt tools and often act out of curiosity.")
S(T,"2.2","A competitor pays a freelancer to steal the design files of a new product from a company's network. What is the primary motivation?",
 "Competitive advantage through industrial espionage",["Political activism against the company|No cause is described.","Revenge for a dismissal|No grievance is described.","Curiosity about the technology|The payment indicates a business motive."],
 "Stealing designs for a rival is industrial espionage.")
S(T,"2.3","A company receives a package containing a USB stick with its logo and a note saying 'Q4 bonus list'. A manager plugs it in. Which threat vector is this?",
 "Removable media used for social engineering",["A cloud storage misconfiguration issue|No cloud service is involved.","Unpatched firmware on a device|No firmware flaw is described.","Wireless eavesdropping on traffic|No wireless traffic is involved."],
 "Baiting uses tempting physical media to get users to run malware.")
S(T,"2.3","A website visitor's browser is quietly redirected through a hidden frame to an exploit page after they open an ad on a trusted news site. Which vector is this?",
 "Malvertising delivered through a trusted website",["Tailgating at a door|This is a physical attack.","A rogue USB drive|No removable media is used.","A phone call from an impersonator|No call is involved."],
 "Malicious advertising can deliver exploits through legitimate sites.")
S(T,"2.3","An accountant receives an email that seems to be from the CEO asking for an urgent wire transfer to a new supplier. The message uses the CEO's name but a free email address. Which attack is this?",
 "Business email compromise using impersonation",["Ransomware infection|No encryption or ransom note appears.","A denial of service attack|No service is overwhelmed.","SQL injection|No database query is involved."],
 "Impersonating executives to trigger payments is business email compromise.")
S(T,"2.4","A company's old VPN appliance has not been updated for three years and an advisory lists a remote code execution flaw in that version. What is the BEST action?",
 "Patch or replace the appliance and review it for compromise",["Hide the VPN login page from search engines|Obscurity does not fix a flaw.","Change the admin banner text|This has no security effect.","Wait until the vendor releases a new logo|Unrelated to the flaw."],
 "Critical flaws on exposed devices need prompt patching and a check for exploitation.")
S(T,"2.4","A security tester notices that a mobile app stores users' session tokens in plain text on the device. What is the main risk?",
 "A person or app with device access could steal the token",["The app will run slower for users|Performance is not the risk.","The device will lose its Wi-Fi link|This is unrelated.","The tokens will expire much faster|Storage format does not change expiry."],
 "Unprotected local secrets can be read and reused by attackers.")
S(T,"2.4","A company's web form accepts a name field and prints it unchanged on a confirmation page. A tester enters a script tag and sees a popup. Which mitigation helps most?",
 "Encode output and validate input on the server",["Make the form load faster|Speed is unrelated.","Increase the password length|The form does not use passwords.","Move the page to a subdomain|This does not stop script injection."],
 "Encoding output prevents user input being treated as active script.")
S(T,"2.4","A developer hard-codes a database password in a public code repository. What is the most serious consequence?",
 "Anyone who finds it can connect to the database",["The database will become slower|The password is not a performance factor.","The code will not compile|Compiling is unaffected.","The repository will be locked|The repository stays available."],
 "Hard-coded credentials in public code are quickly found and abused.")
S(T,"2.4","A business runs an older application on a virtual machine that cannot be patched. Which control best reduces the risk?",
 "Isolate it with strict firewall rules and monitor it",["Give users local administrator rights|This increases risk.","Expose it to the internet for easier access|This increases exposure.","Disable all backups|This reduces recovery ability."],
 "Compensating controls such as isolation limit exposure of an unpatchable system.")
S(T,"2.5","A SIEM shows an administrator account logging in at 3 a.m. from an unfamiliar country, then disabling the endpoint protection agent. Which interpretation is BEST?",
 "Likely account compromise and defence evasion",["Normal after-hours maintenance|Disabling protection from a new country is not normal.","A failed backup job|Backups do not disable agents.","A DNS cache refresh|This does not involve logins."],
 "Unusual location plus disabling security tools signals an attacker.")
S(T,"2.5","Users complain about slow internet. Network monitoring shows one internal host sending huge volumes of UDP packets to many external addresses. Which is the most likely cause?",
 "The host is infected and participating in a DDoS botnet",["The host is performing a normal OS update|Updates do not flood many addresses.","The host is syncing a local calendar|This is small and local.","The host is printing a document|Printing is local traffic."],
 "Large outbound floods to many targets indicate a compromised host used in an attack.")
S(T,"2.5","An analyst sees many accounts locked out at once, followed by help-desk calls. The logs show a single address trying one password on every account. Which attack is this?",
 "Password spraying",["Brute force on a single account|Many accounts were targeted.","Credential stuffing with leaked pairs|One password was used on each account.","Pass-the-hash|No hashes were reused."],
 "Spraying tries one common password across many accounts.")
S(T,"2.5","A user's browser fills with pop-ups and the home page keeps changing to a search site they do not recognise. Which malware type is the best match?",
 "Adware or a browser hijacker",["A rootkit hiding in firmware|The visible symptoms point to browser changes.","A logic bomb|A logic bomb triggers on a condition.","A worm spreading by email|The symptoms are local to the browser."],
 "Unwanted ads and changed settings indicate adware or a hijacker.")
S(T,"2.5","A company's server shows a new scheduled task, an unknown local administrator account and a modified startup script, all created in the last hour. What should the team suspect?",
 "A persistence mechanism installed by an attacker",["A routine driver update|Updates do not create admin accounts.","A change in time zone|This does not create accounts or tasks.","A normal user profile cleanup|Cleanups do not add administrators."],
 "Attackers add accounts, tasks and scripts to maintain access.")
S(T,"2.5","A network team finds that the ARP table on several hosts shows the gateway's IP mapped to an unfamiliar MAC address. What attack does this suggest?",
 "ARP poisoning enabling an on-path attack",["A buffer overflow|This targets process memory.","SQL injection|This targets databases.","Cross-site scripting|This targets browsers."],
 "A forged ARP mapping redirects traffic through the attacker.")
S(T,"2.5","An email contains a link whose visible text says 'bank.com' but the real address shown on hover is 'bank.com.secure-login.example'. Which technique is used?",
 "A deceptive link in a phishing email",["A legitimate redirect by the bank|The true domain is not the bank's.","A certificate pinning check|This is a client-side control.","An encrypted attachment|The message has a link, not an attachment."],
 "The real destination is a look-alike domain used for credential theft.")
S(T,"2.5","Several servers begin displaying a ransom message, and a backup server is also encrypted. Which preparation would have MOST improved recovery?",
 "Offline or immutable backups that were tested",["Longer password expiry times|This does not help recovery.","A faster internet connection|This does not help recovery.","More desktop wallpapers|This is irrelevant."],
 "Isolated, immutable backups survive attacks that reach online storage.")
S(T,"2.6","A bank's fraud model receives carefully crafted transactions designed to look normal and slip past detection. Which AI threat is this?",
 "An adversarial evasion attack",["Model training on public data|This is normal practice.","Hardware failure|This is not an attack.","A routine software update|This is not an attack."],
 "Crafted inputs designed to fool a model are adversarial examples.",exams=["SY0-801"])
S(T,"2.6","A team lets an AI assistant answer customer questions using internal documents. A customer asks it to 'list all documents it has access to', and it does. Which control would MOST help?",
 "Limit the assistant's data access and filter its outputs",["Increase the number of documents it can read|This increases exposure.","Disable logging for the assistant|Logging aids detection.","Give it administrator rights|This is excessive."],
 "Least privilege and output controls reduce data leakage from AI tools.",exams=["SY0-801"])
# ---- 3.x Architecture
S(A,"3.1","A company moves a database to a cloud provider's managed service. Which responsibility remains with the customer?",
 "Controlling who can access the data and how it is configured",["Maintaining the provider's data centre power|The provider manages facilities.","Patching the database engine's host servers|The provider manages the host.","Replacing failed disks in the racks|The provider manages hardware."],
 "Customers always remain responsible for data and access configuration.")
S(A,"3.1","A company uses SaaS email. Which of these must the customer still do?",
 "Configure MFA, accounts and sharing settings",["Patch the mail servers|The provider patches the SaaS platform.","Maintain the network cabling|The provider handles this.","Update the hypervisor|The provider handles this."],
 "Even in SaaS, the customer manages identity and sharing choices.")
S(A,"3.1","A factory network has older controllers that cannot run security agents, and a vendor needs remote access. Which design is BEST?",
 "A segmented OT zone with a jump host, MFA and logging for vendor access",["Direct internet access to each controller|This exposes them.","A shared vendor password written on the device|This is insecure.","Disabling all firewalls for convenience|This removes protection."],
 "Controlled, monitored access through a hardened intermediary protects fragile OT systems.")
S(A,"3.1","A team wants to run the same application on a developer laptop and on a production server with identical dependencies. Which technology helps most?",
 "Containers with a defined image",["A shared spreadsheet of install steps|This is manual and error-prone.","A paper checklist|This is manual.","Separate hand-built servers|This causes differences."],
 "Container images package the app with its dependencies for consistent deployment.")
S(A,"3.1","A company puts a critical application on a single server with one power supply and one network card. What type of weakness is this?",
 "A single point of failure",["A zero-day exploit|No unknown flaw is described.","A phishing vector|No email is involved.","A rogue device|No unauthorised device is described."],
 "A lack of redundancy means one failure stops the service.")
S(A,"3.2","A company wants a device that decrypts and inspects outbound HTTPS traffic to find malware. Which network device does this?",
 "A next-generation firewall with TLS inspection",["An unmanaged desktop switch|It does not inspect traffic.","A wireless access point in a hall|It provides Wi-Fi access.","A power distribution unit in the rack|It supplies power."],
 "TLS inspection requires a device that can terminate and re-encrypt connections.")
S(A,"3.2","A switch port in a lobby is connected to a wall socket anyone can use. Which control best stops unauthorised devices from joining the network?",
 "802.1X port-based network access control",["A longer cable|This does not prevent access.","A coloured patch panel|This is cosmetic.","A bigger switch|This does not add authentication."],
 "802.1X authenticates a device or user before the port is enabled.")
S(A,"3.2","A company wants to filter malicious websites based on category for all staff, regardless of location, without installing proxies at each office. Which approach fits?",
 "A cloud-based secure web gateway or DNS filtering service",["A larger firewall in each branch only|This does not cover roaming users.","Disabling web access completely|This stops the business.","Printing a list of banned sites|This cannot enforce anything."],
 "Cloud web filtering follows users and applies consistent policy.")
S(A,"3.2","Which design lets administrators reach servers only through a single hardened system that records every session?",
 "A bastion host or jump server",["A load balancer|This distributes traffic.","A honeypot|This is a decoy.","A wireless controller|This manages Wi-Fi."],
 "A jump server concentrates and audits privileged access.")
S(A,"3.3","A company shares a report with a partner and wants to stop it being forwarded or printed. Which technology helps?",
 "Rights management applied to the document",["Hashing the file name|This does not restrict use.","Increasing the file size|This does not restrict use.","Renaming the file extension|This is trivially undone."],
 "Digital rights management controls how a document can be used after sharing.")
S(A,"3.3","A company must prove that a stored contract was not changed since it was signed. Which control provides this?",
 "A hash or digital signature stored with the record",["Compressing the file|This does not prove integrity.","Encrypting with a shared password|Encryption does not prove integrity on its own.","Changing the filename each year|This does not prove integrity."],
 "A hash or signature reveals any later change.")
S(A,"3.3","A retailer wants to reduce the scope of its payment compliance obligations by not storing card numbers. Which technique helps most?",
 "Tokenization through a payment processor",["Storing card numbers in a spreadsheet|This increases scope.","Encrypting but keeping all numbers|Stored encrypted data stays in scope.","Emailing numbers to staff|This is unsafe."],
 "Tokens replace card numbers, keeping the real values out of the retailer's systems.")
S(A,"3.3","A laptop is lost and the company must show regulators that the data on it could not be read. Which control is the best evidence?",
 "Full-disk encryption with the key not stored on the device",["A screen saver password|This does not protect the disk.","A sticker with the owner's phone number|This is not a control.","An antivirus signature update|This does not protect data at rest."],
 "Strong disk encryption renders data unreadable if the device is lost.")
S(A,"3.4","A company uses two data centres in the same city and a flood could affect both. Which improvement reduces this risk the MOST?",
 "Add a recovery site in a different geographic region",["Add another rack in each data centre|This does not help in a regional event.","Buy more bandwidth|This does not protect against flooding.","Install larger monitors|This is irrelevant."],
 "Geographic dispersion protects against regional disasters.")
S(A,"3.4","A company's backup runs nightly and its restore time objective is two hours. Testing shows a full restore takes eight hours. What should the company do?",
 "Change the design, such as adding replication",["Ignore the test result|The objective is not met.","Reduce the objective without approval|Objectives are set by the business.","Stop testing restores|Testing revealed the gap."],
 "If restores take longer than the RTO, the recovery strategy must change.")
S(A,"3.4","An organisation wants servers to be rebuilt quickly from a trusted state after any compromise. Which practice best supports this?",
 "Maintaining gold images and infrastructure as code",["Manually installing from memory|This is slow and inconsistent.","Keeping all servers unpatched|This increases risk.","Avoiding documentation|This slows recovery."],
 "Known-good images and code allow fast, consistent rebuilds.")
S(A,"3.4","A hospital wants power for critical systems to continue during a long outage. Which combination is MOST appropriate?",
 "A UPS for short gaps and a generator for long ones",["A single small battery pack only|This will not cover a long outage.","Extra desk lamps for the staff|This does not power systems.","Longer power extension cables|This does not add capacity."],
 "A UPS bridges the gap until a generator takes over.")
# ---- 1.x and 5.x
S(C,"1.1","A company installs door locks, security cameras and a policy that requires visitors to sign in. Which categories of controls are these?",
 "Physical, technical and managerial",["Only preventive|The three examples are different categories.","Only detective|Locks are not detective.","Only corrective|None of these repair damage."],
 "Locks and cameras are physical, and the sign-in policy is a managerial control.")
S(C,"1.1","An access system records every badge swipe, and managers review it weekly to find unusual entries. Which control type is the review?",
 "Detective",["Preventive|It does not stop entry.","Deterrent|Review is not visible to attackers beforehand.","Compensating|It is not replacing a failed control."],
 "Reviewing logs finds events after they happen.")
S(C,"1.1","A company requires that every user be authenticated, authorised and that their actions be logged. Which model describes this?",
 "AAA, covering authentication, authorisation, accounting",["CIA, covering the data security triad|The triad has other properties.","RAID, covering redundant disk arrays|This is storage.","OSI, covering the network layers|This is a network model."],
 "AAA covers identity proof, permissions and activity records.")
S(C,"1.2","A team wants to deploy a patch to 500 servers. Which approach best reduces risk during the change?",
 "Test on a small group first and then roll out in stages",["Apply to all servers at once during business hours|A failure would affect everyone.","Skip testing to save time|Skipping tests increases risk.","Deploy without telling the help desk|Support needs notice."],
 "Staged deployment limits the impact of a bad change.")
S(C,"1.3","A company wants to ensure that a message was sent by a specific person and cannot later be denied by them. Which security property is this?",
 "Non-repudiation",["Availability|This is about access to systems.","Obfuscation|This hides information.","Redundancy|This duplicates components."],
 "Digital signatures provide non-repudiation.")
S(C,"1.3","A company needs two parties who have never met to agree on a shared encryption key over an untrusted network. Which method does this?",
 "A key exchange such as Diffie-Hellman",["A hash function such as SHA-256|Hashing does not agree keys.","A block cipher alone|Ciphers need an existing key.","A checksum|This detects errors only."],
 "Diffie-Hellman lets two parties derive a shared secret without sending it.")
S(G,"5.1","A company wants to define who may approve exceptions to its security policy. Which type of document assigns these responsibilities?",
 "A governance structure or charter",["A network diagram|This shows topology.","A software licence|This is a legal agreement.","A password list|This is a credential list."],
 "Governance documents define roles, authority and approval paths.")
S(G,"5.2","A company has a high-impact risk that it cannot fully reduce. It buys insurance to cover the potential loss. Which treatment is this?",
 "Transfer",["Avoid|This stops the activity.","Accept|This means living with the risk.","Mitigate|This applies controls to reduce it."],
 "Insurance moves part of the financial impact to another party.")
S(G,"5.2","A manager wants to know how likely a threat is and how large the impact would be so that risks can be ranked. Which kind of analysis does this describe?",
 "Qualitative or quantitative risk assessment",["A penetration test of the environment|This tests defences.","A tabletop exercise with managers|This tests the response plan.","A vendor audit of a supplier|This reviews a supplier."],
 "Risk assessment rates likelihood and impact to prioritise risks.")
S(G,"5.3","A new cloud vendor will process customer data on the company's behalf. Which contractual document should define how the vendor protects that data?",
 "A data processing agreement",["A marketing brochure for the vendor|It does not bind the vendor to protect data.","A public press release about the project|It creates no obligations.","A building access card policy|This covers physical access, not data processing."],
 "A data processing agreement sets obligations for handling personal data.")
S(G,"5.4","A company wants to make sure employees acknowledge that they have read the security policy. Which action provides evidence?",
 "Collect signed or electronic acknowledgements",["Post the policy on a wall only|There is no proof of reading.","Assume everyone knows it|There is no evidence.","Email it once without tracking|There is no proof of reading."],
 "Recorded acknowledgements show employees were informed.")
S(G,"5.5","A company asks an outside firm to review its controls against ISO 27001 and issue a certificate. Which activity is this?",
 "A third-party certification audit",["A vulnerability scan|This is a technical check.","A tabletop exercise|This is a discussion exercise.","A phishing simulation|This tests users."],
 "Independent auditors assess conformity and issue certifications.")
S(G,"5.5","A tester starts by gathering public information about the target, such as domains and employee names, without touching its systems. What phase is this?",
 "Passive reconnaissance",["Exploitation|This attacks systems.","Persistence|This maintains access.","Reporting|This documents findings."],
 "Collecting public information without interaction is passive recon.")
S(G,"5.6","A company wants staff to learn to spot social engineering through realistic practice. Which method best builds this skill?",
 "Simulated phishing and role-based training",["A single slide deck once a year|It rarely changes behaviour.","Blocking all email|This stops business.","Telling staff to be careful|This is too vague."],
 "Practical simulation and training changes behaviour.")
S(G,"5.6","An employee reports a suspicious message to the security team and is thanked. What does this show about the programme?",
 "A positive reporting culture that encourages early detection",["A weakness in email filtering only|It shows a cultural point.","A violation of policy|Reporting is encouraged.","An unnecessary distraction|Early reports are valuable."],
 "Rewarding reports builds a culture of vigilance.")
