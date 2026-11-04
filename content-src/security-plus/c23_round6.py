"""Security+ round 6: long scenarios and multi-select. Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"
# ---- multi-select
X(O,"4.4","A SIEM correlates events from firewalls, servers and endpoints. Select TWO benefits of centralised log collection.",
 ["Events from different sources can be correlated","Logs are protected from tampering on a compromised host"],["Attacks are guaranteed to be blocked|SIEMs detect, they do not guarantee blocking.","Fewer log sources are needed|Collection increases sources.","Alerts no longer need tuning|Tuning is still needed."],
 "Central collection enables correlation and keeps copies attackers cannot easily alter.")
X(O,"4.5","A company is choosing controls to protect remote staff using cloud apps. Select TWO that BEST fit.",
 ["Conditional access based on device health","Multi-factor authentication"],["A longer password expiry period|It does not verify device or user strongly.","Disabling endpoint protection to save resources|It weakens protection.","A shared team account|It removes accountability."],
 "Context-aware access and MFA strengthen remote access.")
X(O,"4.3","A team is planning vulnerability management for a new quarter. Select TWO activities that are part of a mature programme.",
 ["Scan assets regularly","Prioritise fixes by risk and exposure"],["Patch only systems that complain|It is reactive.","Delete scan reports after a week|It removes tracking.","Scan only systems on the guest network|It ignores critical systems."],
 "Scheduled scanning and risk-based prioritisation drive remediation.")
X(A,"3.2","A company is segmenting its network to limit attacker movement. Select TWO design measures that help.",
 ["Place servers in separate VLANs behind firewall rules","Use a screened subnet for internet-facing services"],["Put all devices on one flat network|It allows easy lateral movement.","Allow any-to-any rules between zones|It defeats segmentation.","Use one shared administrator account everywhere|It increases risk."],
 "Segmentation and screened subnets contain compromise.")
X(T,"2.5","A company wants to reduce phishing risk. Select TWO mitigations that directly help.",
 ["Email filtering with sender authentication","Security awareness training with phishing simulations"],["Allow all attachments from any sender|It increases risk.","Disable multi-factor authentication for executives|It removes protection.","Use shorter passwords for easier typing|It weakens security."],
 "Filtering and training reduce the number of phishing messages that succeed.")
X(G,"5.5","An auditor reviews a company's access control process. Select TWO artefacts that would be MOST useful evidence.",
 ["Records of periodic access reviews","Logs showing removal of access for leavers"],["A marketing presentation about security|It is not evidence.","A list of favourite security tools|It is not evidence.","An employee social event schedule|It is unrelated."],
 "Review records and removal logs show the control operates.")
X(G,"5.2","A manager is choosing how to respond to a medium risk. Select TWO valid risk responses.",
 ["Mitigate by adding a control","Transfer part of the risk with insurance"],["Deny that the risk exists|It is not a response.","Increase the likelihood by removing controls|It worsens risk.","Delete the risk register|It hides the risk."],
 "Mitigation and transfer are standard risk treatments.")
X(O,"4.8","After an incident is contained, which TWO activities belong to the recovery phase? Select TWO.",
 ["Restore systems from verified clean backups","Monitor restored systems for signs of reinfection"],["Delay restoration until the next audit|Recovery should be timely.","Delete all incident records|They are needed for lessons learned.","Reconnect infected hosts to speed up|They could reinfect others."],
 "Recovery restores trusted systems and watches for recurrence.")
X(C,"1.2","Which TWO statements describe the principle of least privilege? Select TWO.",
 ["Users receive only the access needed for their job","Elevated rights are removed when no longer needed"],["Every employee gets administrator rights|It breaks the principle.","Access is granted by seniority regardless of need|Need matters.","Passwords are shared within teams|It is unrelated to least privilege."],
 "Least privilege restricts rights to what is required, for as long as required.")
X(A,"3.3","A company wants to protect sensitive data in transit. Select TWO controls that do this.",
 ["TLS for web and API traffic","An IPsec VPN between sites"],["Full-disk encryption on a laptop|It protects data at rest.","A screen privacy filter|It protects against shoulder surfing.","Tokenising a database column|It protects stored values."],
 "TLS and IPsec encrypt data while it moves.")
X(T,"2.4","A user reports slow performance and odd pop-ups. Select TWO indicators of malicious activity an analyst should look for.",
 ["Unknown processes using high CPU","Connections to rare external addresses"],["A scheduled antivirus scan at night|It is normal.","A known update service download|It is normal.","A user opening a spreadsheet|It is normal."],
 "Unknown resource-heavy processes and rare outbound connections suggest compromise.")
X(O,"4.1","A new laptop image is prepared. Select THREE settings that belong in a secure baseline.",
 ["Full-disk encryption enabled","Host firewall enabled","Automatic security updates enabled"],["Local administrator rights for all users|It breaks least privilege.","Remote desktop open to the internet|It increases exposure.","Unused services left running|They increase attack surface."],
 "Encryption, a firewall and updates are common baseline settings.")
# ---- long scenarios
S(O,"4.4","A SOC receives an alert that a domain controller made a connection to an unusual external IP. The analyst checks a threat feed and finds the address linked to a known command-and-control server. What should the analyst do FIRST?",
 "Escalate as a high-severity incident and isolate the host",["Mark it a false positive because it is a server|The threat intelligence says otherwise.","Wait for a second alert before acting|Delay could allow compromise to spread.","Reboot the domain controller during business hours|It could destroy evidence and cause outages."],
 "A match with known C2 infrastructure on a critical server needs immediate escalation and containment.")
S(O,"4.7","A company's help desk creates dozens of accounts for new hires and often forgets to apply the correct group memberships. The CISO wants consistent access. Which approach BEST fixes this?",
 "Automate account creation with role-based templates from HR data",["Give new hires copies of a colleague's access|It spreads excess permissions.","Let each manager email IT whatever they remember|The process stays inconsistent.","Create generic accounts for departments|It removes accountability."],
 "Automation with role templates gives consistent least-privilege access.")
S(T,"2.3","A penetration tester finds that a company's web application includes an outdated library with a known critical vulnerability. The development team says the library is rarely used. What should the security manager decide?",
 "Update or remove the library because the vulnerability can still be exploited",["Ignore it because the feature is rarely used|Attackers can still reach it.","Hide the version string in the page header|It does not remove the flaw.","Add a banner to the login page|It does not fix the vulnerability."],
 "A known exploitable component must be patched or removed regardless of usage.")
S(A,"3.2","A company must let a third-party contractor access one internal application for two weeks. The contractor uses their own laptop. Which approach BEST limits risk?",
 "Provide time-limited access to that application only through a controlled gateway with MFA",["Give a full VPN with access to the whole network|It is far more than needed.","Share an employee's account|It removes accountability.","Connect the contractor's laptop directly to the server VLAN|It exposes the internal network."],
 "Scope, time and strong authentication limit contractor risk.")
S(O,"4.8","A company receives a ransom note and finds files encrypted on one file server. The backup server is reachable from the same network and shows no problems. What should the incident commander do NEXT?",
 "Verify backups are clean, then restore after containment",["Restore immediately onto the infected server|Reinfection is possible.","Pay the ransom first to save time|It does not guarantee recovery.","Delete the backups to prevent spread|Recovery would be impossible."],
 "Confirm backup integrity and contain before restoring.")
S(G,"5.1","A new law requires the company to review security policies annually and keep evidence. The policy owner has not reviewed any in three years. What is the BEST action?",
 "Schedule reviews with owners, track versions and record approvals",["Update only the date on each policy|It is not a real review.","Delete outdated policies without replacing them|It leaves a gap.","Wait for an auditor to ask|It risks non-compliance."],
 "A governance cycle with owners and records meets review requirements.")
S(G,"5.4","A company wants to demonstrate to enterprise customers that its controls meet a recognised standard. Which approach is MOST appropriate?",
 "Undergo an independent audit and share the report under NDA",["Publish a marketing page claiming compliance|It is not evidence.","Send customers the internal policy documents|They are not independent.","Offer a verbal assurance on a call|It is not evidence."],
 "Independent assurance carries more weight than self-statements.")
S(C,"1.1","A company records every badge swipe at the server room and also fits an alarm that alerts guards if the door is forced. Which control type BEST describes both measures?",
 "Detective controls",["Preventive controls|Neither measure stops entry by itself.","Corrective controls|Neither measure repairs damage.","Directive controls|Neither measure is a policy instruction."],
 "Logs and alarms identify events after or as they happen, which makes them detective.")
S(T,"2.2","A company discovers that attackers entered by compromising a managed service provider's remote tool and then pushed malware to several customers. Which risk does this MOST clearly illustrate?",
 "Supply chain and third-party risk",["Insider threat from a disgruntled worker|The entry was through a provider.","Physical theft of a laptop|There was no physical theft.","A brute-force attack on one account|The entry point was a provider's tool."],
 "Trusted providers can become an attack path to many customers.")
S(O,"4.3","A legacy application cannot be patched and runs on an unsupported server. The vulnerability scan flags it as critical. The business refuses to retire it for a year. What should the security team record?",
 "Documented risk acceptance with compensating controls",["No record because nothing can be done|Decisions must be documented.","A statement that the scanner is wrong|The finding is valid.","A request to remove it from future scans|It hides the risk."],
 "Accepted risk needs sign-off, compensating controls and a review.")
S(A,"3.4","A manufacturing company has two data centres. The business needs automatic failover with no manual steps and data replicated continuously. Which design BEST meets the need?",
 "Active-active or active-passive clustering with synchronous replication",["Weekly tape backups shipped to storage|Recovery is slow and manual.","A single data centre with a spare server in a cupboard|It is a single site.","Daily snapshots stored on the same array|They are lost with the array."],
 "Clustering and synchronous replication provide automatic failover with minimal loss.")
S(O,"4.6","A company has contractors who access systems through a shared jump host using a single shared password. The CISO wants accountability. Which change is BEST?",
 "Individual accounts on the jump host with MFA and session logging",["Change the shared password monthly|Attribution remains impossible.","Allow direct access from contractor laptops|It increases exposure.","Remove logging to avoid disputes|It removes accountability."],
 "Individual identities and logging are required for attribution.")
S(T,"2.4","A help desk receives several calls from staff who say their files have unfamiliar extensions and cannot be opened. No ransom note is shown yet. What does this MOST likely indicate?",
 "Early-stage ransomware encryption",["A normal software upgrade|It would not rename and lock files.","A printer driver conflict|It does not change file extensions.","An expired certificate|It does not affect local files."],
 "Unreadable files with new extensions suggest ransomware has started encrypting.")
S(G,"5.3","A company is offboarding a vendor that had access to customer data. Which action BEST reduces the remaining risk?",
 "Revoke access, retrieve or destroy data and obtain a signed confirmation",["Leave access active in case it is needed later|It increases exposure.","Trust the vendor to delete data eventually|It lacks verification.","Delete the vendor's emails only|It does not address data."],
 "Offboarding requires access removal and verified data return or destruction.")
S(A,"3.1","A developer asks to store API keys in the source code repository so builds are easier. Which response is BEST?",
 "Store secrets in a managed secrets vault and inject them at build time",["Allow it if the repository is private|Leaks of private repositories still expose keys.","Encrypt them with a key stored in the same repository|The key is exposed too.","Email the keys to the whole team|It spreads the secrets."],
 "Secrets should live in a vault with access control and rotation.")
S(O,"4.2","A company loses a laptop with customer data. The inventory shows the laptop had no encryption and no remote wipe agent. Which preventive control should be added to the process?",
 "Require encryption and management enrolment before issuing laptops",["Ask staff to be more careful with devices|It is not a control.","Buy more laptops to replace lost ones|It does not protect data.","Remove the asset tags to reduce clutter|It reduces tracking."],
 "Baseline controls must be mandatory before a device is issued.")
S(T,"2.1","A hacktivist group announces it will target companies that fund a controversial project. A small supplier to that project notices unusual scanning against its public website. Which response is MOST appropriate?",
 "Increase monitoring, review exposure and prepare to respond to DDoS or defacement",["Ignore the scanning because the company is small|Suppliers can be targeted.","Take the website offline permanently|It is disproportionate.","Publish the group's names on social media|It does not protect systems."],
 "Threat intelligence about a motivated actor justifies proportionate defensive measures.")
S(C,"1.3","A web application must store user passwords so that even a database leak does not reveal them, and users can still log in. Which approach is BEST?",
 "Hash each password with a unique salt using a slow algorithm",["Encrypt passwords with a key stored on the web server|A server compromise reveals the key.","Store passwords in plain text in a protected table|A leak exposes them.","Encode passwords with Base64|It is trivially reversible."],
 "Salted slow hashing protects stored credentials against cracking.")
S(G,"5.6","A company's security awareness programme has a low completion rate. Employees say the modules are long and unrelated to their work. Which change is MOST likely to help?",
 "Use short role-based modules with realistic examples",["Make the training longer and harder|It could reduce engagement further.","Remove training and rely on filters|People remain a risk.","Penalise everyone by cutting bonuses|It does not improve learning."],
 "Relevant, concise training improves engagement and retention.")
S(O,"4.4","An analyst notices that a SIEM alert for repeated failed logins did not trigger for a critical server. The log source stopped sending data two days ago. What does this show?",
 "A gap in log coverage that could hide attacks",["The server is now fully secure|There is no evidence of that.","The alert rule was too sensitive|The rule had no data to evaluate.","The SIEM is working correctly|Missing logs mean it cannot detect."],
 "Monitoring depends on reliable log ingestion.")
S(A,"3.2","A company wants a lightweight way to run untrusted code from customers without risking its main systems. Which approach is BEST?",
 "Execute it in an isolated sandbox with strict resource limits",["Run it on the main database server for speed|It risks critical systems.","Run it as a domain administrator|It maximises privilege.","Disable logging to save disk|It removes visibility."],
 "Sandboxes contain untrusted code.")
S(O,"4.8","During an incident, the legal team asks that all communications about the breach be preserved and that employees not delete anything related. Which concept does this describe?",
 "A legal hold",["Data minimisation|It limits collection.","Secure disposal|It requires destruction.","Business continuity|It covers operations."],
 "Legal holds require preserving potentially relevant information.")
S(G,"5.2","A company wants to understand which of its assets would hurt it most if lost. It plans a structured exercise to rank systems by impact and set recovery priorities. Which activity is this?",
 "A business impact analysis",["A penetration test|It tests attacks.","A vendor questionnaire|It assesses suppliers.","A firewall rule review|It examines rules."],
 "A BIA ranks processes and assets by impact and sets recovery priorities.")
