"""Scenario questions batch 2: Operations (4.1-4.8). Wrong options are 'text|reason'."""
from qlib import Q
def S(obj,q,c,w,why,dom="Operations",**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
# ---- 4.1
S("4.1","A laptop fleet is found running a legacy protocol that sends credentials in clear text. The service is unused by the business. What is the best hardening step?",
 "Disable the protocol and block its port on every endpoint",
 ["Add a banner warning users about the protocol|A banner does not stop credentials being exposed.","Move the laptops to a different VLAN only|Segmentation leaves the weak protocol running.","Increase the log retention period for the laptops|Longer logs do not remove the exposure."],
 "Removing unneeded services and closing their ports shrinks the attack surface.")
S("4.1","A company wants to stop malware from running from user-writable folders such as Downloads and temp on workstations. Which control best does this?",
 "Application control that only allows signed or approved executables",
 ["A daily full scan of the Downloads folder|Scans are reactive; the malware may already have run.","A longer minimum password length for users|Passwords do not control which programs execute.","A screen lock after five minutes of inactivity|A lock does not restrict program execution."],
 "Execution control stops untrusted programs from starting regardless of where they are saved.")
S("4.1","An internet-facing web application is being scanned and attacked with SQL injection attempts. Which control placed in front of the application inspects HTTP requests and blocks these patterns?",
 "A web application firewall",
 ["A network-layer stateless packet filter|A stateless filter checks addresses and ports, not request content.","A DHCP snooping switch feature|This protects against rogue DHCP servers.","A VPN concentrator at the perimeter|A VPN secures remote access, not web request content."],
 "A WAF understands application-layer traffic and can block injection and similar attacks.")
S("4.1","Company policy requires that employees cannot copy customer files to USB drives or personal cloud storage. Which control type enforces this at the endpoint and network?",
 "Data loss prevention",
 ["Intrusion detection system with passive alerts|An IDS only alerts and cannot block copying.","Network time protocol synchronisation|NTP keeps clocks aligned and has no data controls.","Load balancing across web servers|Load balancing distributes traffic, not data movement."],
 "DLP monitors and blocks transfers of sensitive data to unauthorised destinations.")
S("4.1","Users report that a trusted internal site is slow, and the firewall shows that several internal hosts are scanning one another's ports. The team wants to limit lateral movement between workstations. What is the best control?",
 "Host firewalls and network segmentation that block workstation-to-workstation traffic",
 ["A longer certificate validity on the internal site|Certificate length has no effect on scanning.","A stronger password policy for the web server|Passwords do not limit port scanning between hosts.","A faster internet circuit for the office|Bandwidth does not restrict lateral movement."],
 "Blocking unneeded east-west traffic limits how far an infected host can reach.")
S("4.1","An administrator wants every new Windows server to start with the same secure settings, and to detect when anyone changes them. Which approach fits best?",
 "Apply a hardened baseline with configuration management and drift detection",
 ["Let each administrator configure servers as they see fit|This creates inconsistent, unreviewed settings.","Disable all patching to keep settings stable|Stopping patches creates vulnerabilities.","Rely on antivirus to restore changed settings|Antivirus does not manage configuration compliance."],
 "A baseline plus monitoring keeps systems consistent and exposes unauthorised change.")
S("4.1","A branch office needs wireless access for staff using their own credentials, not a shared passphrase, so that access can be removed per user. Which design meets this?",
 "WPA3-Enterprise with 802.1X authentication against a RADIUS server",
 ["WPA3-Personal with one shared passphrase|A shared passphrase cannot be revoked per user.","An open network with a captive portal banner|An open network provides no per-user encryption.","MAC address filtering on the access point|MAC filters are easily spoofed and not identity based."],
 "802.1X with RADIUS authenticates each user individually and allows per-account control.")
S("4.1","A mail administrator finds that attackers send messages that appear to come from the CEO, using the company's domain. Which mail setting tells receiving servers how to treat messages that fail authentication checks?",
 "A DMARC policy of quarantine or reject",
 ["A longer TTL on the MX record|TTL affects caching and not how failures are treated.","A wildcard certificate on the mail server|Certificates do not state handling for spoofed mail.","An additional A record for the mail host|This adds a name record with no handling policy."],
 "DMARC tells receivers what to do with mail that fails SPF or DKIM alignment.")
# ---- 4.2
S("4.2","A technician finds an unlabelled server in a rack with no record in the asset database. What should be done first?",
 "Identify the owner and purpose, then add it to the inventory or decommission it",
 ["Power it off and remove it without telling anyone|This could interrupt an unknown business service.","Leave it as it is because nobody complained|Unknown assets are unmanaged risk.","Install the corporate wallpaper and leave it running|Cosmetic changes do not address ownership."],
 "Unknown assets must be traced and either managed or removed.")
S("4.2","A company wants to dispose of old hard drives that held regulated data and may be resold. Which method best ensures the data cannot be recovered while keeping the drives usable?",
 "Cryptographic erase or secure overwrite following a sanitisation standard",
 ["Delete all files and empty the recycle bin|Deletion leaves recoverable data on disk.","Format the disk once with a quick format|A quick format does not remove data.","Rename the partitions and reinstall the OS|Reinstalling can leave old data recoverable."],
 "Approved sanitisation methods make data unrecoverable; physical destruction is used when reuse is not needed.")
S("4.2","Procurement buys software licences, but nobody tracks who uses them. The audit finds unlicensed copies in use. Which practice would have prevented this?",
 "Software asset management that tracks licences against installed software",
 ["Disabling the corporate firewall during installs|This increases risk and does not track licences.","Allowing staff to install any software they want|This produces the unlicensed copies found.","Printing licence keys and filing them in a drawer|Storing keys does not track usage."],
 "Software asset management reconciles purchased entitlements with deployed software.")
S("4.2","A stolen laptop contained unencrypted client files. The company cannot say what was on it. Which asset practice would have limited the damage?",
 "Data classification and enforced full-disk encryption on mobile devices",
 ["Longer password expiry for email accounts|Password expiry does not protect data on a stolen disk.","A second monitor policy for desks|This does not address stolen data.","A larger asset tag on each laptop|A tag helps identify devices but does not protect the data."],
 "Encryption protects data at rest on lost devices, and classification shows what needs it.")
S("4.2","An organisation retires a virtual machine that held credentials. The ticket is closed, but the VM's snapshot and DNS record remain. What process step was missed?",
 "Formal decommissioning that removes data, access and records",
 ["Acceptance testing of the replacement system|Testing a replacement does not clean up the old VM.","A fresh quarterly phishing simulation|Simulations are about user awareness.","Renewal of the company's wildcard certificate|Certificates are unrelated to the leftover VM."],
 "Decommissioning must remove snapshots, records and access, not just stop the VM.")
# ---- 4.3
S("4.3","A scan of a payment server returns a high CVSS score for a flaw that needs local access. The server accepts no local logins from users and sits in a locked zone. What does risk-based analysis suggest?",
 "The effective risk may be lower, but the flaw should still be scheduled for patching",
 ["Ignore it permanently because the score is only a number|Low exposure does not remove the flaw.","Shut down the payment system until the next quarter|This is disproportionate to the exposure.","Raise the score to critical because it is a payment server|Context adjusts priority; the base score stays the same."],
 "Context such as exposure and compensating controls adjusts priority, but flaws are still tracked.")
S("4.3","A security team needs to confirm whether a flaw reported by a vendor advisory exists on a given server without exploiting it. Which activity best does this?",
 "An authenticated vulnerability scan",
 ["A denial of service test against the server|This could crash the server and exploits nothing useful here.","A phishing campaign against server staff|It tests user behaviour, not the server flaw.","A review of the server's physical location|Location does not show software flaws."],
 "Credentialed scans check patch levels and configuration without exploiting the host.")
S("4.3","A vendor announces that a product will not receive further patches, but a critical flaw is found in it. The business needs it for six more months. Which treatment is best?",
 "Isolate or virtually patch it and plan its replacement",
 ["Accept the risk with no controls or end date|Unlimited acceptance leaves a known critical flaw.","Wait for the vendor to release a patch|The vendor has stated none will come.","Delete the vulnerability record from the report|Hiding a finding does not reduce risk."],
 "When patching is impossible, compensating controls and a retirement plan manage the risk.")
S("4.3","A web developer wants a test that sends crafted requests to a running staging site to find injection flaws. Which type of test is this?",
 "Dynamic application security testing",
 ["Static code analysis of the repository|Static analysis reads source code and does not run it.","A tabletop incident response exercise|This is a discussion exercise.","A software composition analysis of libraries|This lists third-party components and their known flaws."],
 "DAST tests a running application from the outside.")
S("4.3","A company offers payment to outside researchers who responsibly report vulnerabilities in its public apps. What is this programme called?",
 "A bug bounty programme",
 ["A red team exercise|A red team is an internal or contracted attack simulation.","A tabletop exercise|This is a discussion of scenarios.","A compliance attestation|This is a formal statement about controls."],
 "Bug bounty programmes reward researchers for responsible disclosure.")
# ---- 4.4
S("4.4","A SIEM shows 300 failed logins on one account in five minutes, followed by one successful login from the same address. What should be the analyst's first action?",
 "Treat the account as likely compromised, lock it and investigate the session",
 ["Close the alert as a normal user typing error|300 attempts are not a typing error.","Wait a week to see if more failures appear|Delay increases attacker dwell time.","Reset the SIEM's rule set to defaults|This does not address the possible compromise."],
 "A burst of failures followed by success is a classic brute-force compromise pattern.")
S("4.4","An alert fires when a database server sends 20 GB of data to an external address at 3 a.m., which never happens normally. Which detection approach caught this?",
 "Baseline-based anomaly detection",
 ["Signature matching against known malware|No known malware signature is described.","A static firewall allow rule|An allow rule would permit rather than flag the traffic.","A scheduled vulnerability scan|A scan does not watch live data transfers."],
 "Comparing behaviour with a baseline reveals unusual activity that has no signature.")
S("4.4","A team collects logs from servers in three time zones, and events cannot be lined up during an investigation. What should they fix first?",
 "Synchronise all systems to a common time source such as NTP",
 ["Increase the log file size on each server|Size does not align timestamps.","Disable logging on the least important server|Removing logs reduces visibility.","Encrypt the log files with a new key|Encryption does not fix timing."],
 "Consistent time across systems is needed to correlate events.")
S("4.4","An engineer needs to see which source and destination addresses and ports are consuming bandwidth on a router, without capturing packet contents. Which data source fits?",
 "NetFlow or IPFIX flow records",
 ["Full packet capture of every interface|This captures contents and is heavy.","DNS zone transfer data|Zone data lists names, not traffic volumes.","Badge access logs for the server room|These record physical entries."],
 "Flow records summarise conversations between hosts without payload.")
S("4.4","A monitoring tool raises hundreds of low-value alerts each day and analysts begin ignoring them. What is the best way to improve results?",
 "Tune thresholds and prioritise alerts by risk",
 ["Turn off all alerting and review logs monthly|This removes timely detection.","Hire an extra analyst to read every alert|It does not improve alert quality.","Raise every alert to the highest severity|All alerts being critical makes prioritising impossible."],
 "Tuning reduces noise and focuses attention on meaningful events.")
S("4.4","A security team wants one dashboard that triggers a ticket when endpoint, firewall and email logs together show signs of a phishing compromise. Which capability is needed?",
 "Log correlation in a SIEM",
 ["A larger hard drive in each endpoint|Storage does not correlate events.","A separate antivirus per laptop|Antivirus does not combine different log types.","A faster backup schedule|Backups do not correlate alerts."],
 "Correlation links events from different sources into one detection.")
# ---- 4.5
S("4.5","A new hire starts on Monday and needs access to systems for the sales team. Which process best gives them the right access?",
 "Provision accounts based on the sales role with manager approval",
 ["Copy all permissions from an existing senior executive|This gives excessive access.","Give administrator rights to avoid future requests|This violates least privilege.","Share the previous employee's login with them|Shared accounts break accountability."],
 "Role-based provisioning with approval grants only the access the job needs.")
S("4.5","An auditor finds employees from three years ago still hold active accounts. Which periodic activity would catch this?",
 "An access review that recertifies accounts and removes unneeded access",
 ["A vulnerability scan of the domain controller|A scan does not check account need.","A review of the data centre fire suppression|This is a physical control.","A test of the backup restoration|This checks recovery, not account validity."],
 "Access recertification removes stale or excessive permissions.")
S("4.5","An application needs to let users sign in with their existing accounts from another trusted provider, without the app storing their passwords. Which standard is commonly used for authentication in this case?",
 "OpenID Connect or SAML federation",
 ["Telnet with a shared account|Telnet is clear text and not a federation standard.","A local password file on the app server|This stores passwords, which the design avoids.","FTP with anonymous login|Anonymous FTP provides no identity assertion."],
 "Federation protocols let a trusted identity provider authenticate users for other applications.")
S("4.5","A server administrator needs temporary elevated rights to patch a system for two hours. Which approach is best?",
 "Just-in-time privileged access that expires automatically",
 ["Permanent domain admin rights for the engineer|Standing privilege increases exposure.","A shared root password kept in a spreadsheet|Shared and exposed passwords are unsafe.","Disabling the logging on the server|Logging should capture privileged actions."],
 "Time-limited privilege reduces the window for misuse.")
S("4.5","A bank wants to require stronger proof of identity whenever a login comes from a new country or device. Which approach does this?",
 "Risk-based or conditional access requiring additional factors",
 ["Lowering the password length for travelling users|This weakens security.","Allowing a trusted device list never to expire|Static trust does not respond to risk.","Removing multifactor authentication for managers|This reduces assurance."],
 "Conditional access adds step-up authentication when risk signals change.")
S("4.5","After a breach, the team discovers that attackers reused a service account whose password had not changed in five years and was never reviewed. Which control would have reduced this risk?",
 "Vaulting and regularly rotating service account credentials",
 ["Adding a second monitor to the help desk|This does not change account risk.","Increasing the screen resolution on servers|This is unrelated.","Switching the logo on the login page|Branding does not affect security."],
 "Vaulting and rotating privileged and service credentials limits long-lived secrets.")
# ---- 4.6
S("4.6","A team writes a script that automatically blocks an IP at the firewall when an alert is raised for a known malicious address. What risk should be considered?",
 "Automation could block legitimate addresses if the alert is wrong",
 ["Scripts always run slower than people|This is not a typical or primary risk.","Firewalls cannot accept scripted rules|Many firewalls support APIs and automation.","Automation removes the need for logging|Actions should still be logged."],
 "False positives can cause automated actions to disrupt valid traffic, so guardrails are needed.")
S("4.6","A developer pushes code, and tests and security scans run automatically before deployment. What is this practice called?",
 "A CI/CD pipeline with automated security checks",
 ["Manual change approval at the end of the quarter|This is slow and not automated.","A cold site failover test|This is a recovery site exercise.","A tabletop exercise on ransomware|This is a discussion exercise."],
 "Continuous integration and delivery automate build, test and security steps.")
S("4.6","Security wants a standard way to create a user, assign groups and send a welcome email, triggered from the HR system. Which concept orchestrates these steps?",
 "A workflow that connects the systems through APIs",
 ["Manual tickets for each step|This is slow and error-prone.","A shared spreadsheet of tasks|It does not trigger actions automatically.","A printed checklist on the wall|This is manual."],
 "Orchestration links tools into automated end-to-end workflows.")
S("4.6","An organisation keeps adding scripts that nobody documents, and when the author leaves, the scripts break. Which downside of automation is this?",
 "Technical debt from undocumented automation",
 ["Reduced speed of response|The issue is maintainability, not speed.","Lower consistency in results|Scripts are consistent when they run.","Fewer integration options|The problem is documentation and ownership."],
 "Poorly maintained automation becomes a risk when knowledge is not shared.")
# ---- 4.7
S("4.7","A user reports a suspicious attachment they opened an hour ago. Before analysing it, the team wants to limit damage. What is the best immediate action?",
 "Isolate the user's device from the network and preserve its state",
 ["Wipe the device and reinstall the OS at once|This destroys evidence and root cause information.","Tell the user to keep working normally|The device may be infected and spreading.","Send an all-staff email naming the user|This is premature and harms the user."],
 "Containment limits spread while preserving evidence for analysis.")
S("4.7","After an incident is contained and the malware removed, the team returns systems to production. Which phase follows?",
 "Lessons learned and review of the response",
 ["Preparation of a new incident response policy from scratch|Preparation continues but the review is the immediate next step.","Detection and analysis of the original alert|This took place earlier in the process.","Containment of additional hosts|Containment is already complete."],
 "A post-incident review improves the plan and prevents repeat events.")
S("4.7","A company's incident response plan lists who calls whom, what to say to the press, and when to involve legal. Which element does this describe?",
 "A communication plan",
 ["A disaster recovery site agreement|This covers alternate site arrangements.","A vulnerability scanning schedule|This covers scan frequency.","A data retention schedule|This covers how long data is kept."],
 "Communication planning defines who is told what, and when, during an incident.")
S("4.7","The analysis shows that the attacker entered through a phishing email, escalated privileges and then exfiltrated data. Mapping each step to known attacker behaviour uses which resource?",
 "The MITRE ATT&CK framework",
 ["The OSI model layers|This describes networking layers, not attacker tactics.","The CIA triad|This describes security properties.","The change advisory board charter|This is a governance document."],
 "ATT&CK catalogues tactics and techniques used by adversaries.")
S("4.7","A responder collects data in order, starting with memory and running processes, then disk images, then archived backups. Which principle is being followed?",
 "Order of volatility",
 ["Least privilege|This limits access rights.","Separation of duties|This divides tasks between people.","Defense in depth|This layers controls."],
 "The most volatile evidence is collected first because it is lost soonest.")
# ---- 4.8
S("4.8","An investigator needs to prove who logged into a server and which commands were run during a breach. Which logs are most useful?",
 "The server's authentication and audit logs",
 ["Printer queue logs from the print server|These record print jobs.","Weather station feeds from the roof sensor|These are unrelated to the server.","HVAC temperature logs from the data hall|These record environmental data."],
 "Authentication and audit logs link users to actions on a system.")
S("4.8","An analyst wants to know whether an email actually came from the claimed sender. Which part of the message is most useful to examine?",
 "The full headers with server path and SPF/DKIM results",
 ["The font and colours used in the message body|Fonts do not show the source.","The size of the attached file in megabytes|Size does not show the origin.","The signature block at the bottom of the email|It is trivially forged."],
 "Headers record the path and SPF, DKIM and DMARC results for a message.")
S("4.8","A responder wants a record of which users accessed a sensitive file share and when. Which artifact provides this?",
 "File server access logs with user and timestamp",
 ["The server's installed software list|This shows what is installed, not access.","A screenshot of the share's folder icon|A screenshot is not an audit record.","The server's serial number|It does not describe access."],
 "Access logs record who opened which resource and at what time.")
S("4.8","A team wants to identify the files, hosts and IP addresses tied to a known piece of malware to look for them elsewhere. What is this set of artifacts called?",
 "Indicators of compromise",
 ["Key risk indicators|These measure risk exposure over time.","Service level objectives|These set performance targets.","Recovery point objectives|These set tolerable data loss."],
 "IOCs are observable artifacts that suggest a system is compromised.")
