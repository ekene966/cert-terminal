"""CISSP scenario batch 2: longer situations, a qualifier (BEST/FIRST/MOST) and plausible distractors. Original wording.
Wrong options are 'text|reason'. Style: reason about risk to the organisation, not the most technical fix."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
R="CS-Risk";A="CS-Asset";H="CS-Arch";N="CS-Net";I="CS-IAM";X="CS-Assess";O="CS-Ops";D="CS-SDLC"

# ---- Domain 1: Security and Risk Management
S(R,"1.3","A security team reports to the CIO, whose bonus depends on uptime and low IT spend. Twice this year, security recommendations that would cause downtime were postponed. Which change BEST addresses the underlying problem?",
 "Give security a reporting line that can brief executives independently of IT goals",
 ["Add a monthly security slide to the CIO's review|The conflict of interest would remain.","Let the CIO approve all security exceptions in writing|This keeps the decision with the conflicted role.","Hire more analysts to find problems earlier|Staffing does not fix the reporting conflict."],
 "Governance works when security can advise leadership without being overruled by competing operational incentives.")
S(R,"1.9","A company wants to prioritise 300 newly identified risks within a week. It has almost no loss history and the board wants a ranked list, not exact dollar values. Which approach is MOST appropriate?",
 "Qualitative assessment using likelihood and impact ratings",
 ["Quantitative analysis with annualised loss figures for each risk|There is not enough data to calculate reliable values.","Accept all risks until data is available|Unassessed risks cannot be prioritised.","Transfer every risk through insurance|Transfer is a treatment, not a prioritisation method."],
 "Qualitative methods rank risks quickly when data is scarce; quantitative methods need reliable loss data.")
S(R,"1.9","A retailer finds that a legacy loyalty feature costs 400,000 dollars a year to secure and earns 90,000 dollars. Management removes the feature and deletes its data. Which risk treatment is this?",
 "Risk avoidance, because the activity creating the risk has stopped",
 ["Risk mitigation, because a control was applied|No control reduced the risk; the activity ended.","Risk transfer, because the cost moved elsewhere|Nothing was shifted to a third party.","Risk acceptance, because management agreed to the loss|The risk no longer exists to be accepted."],
 "Avoidance eliminates the risk by ceasing the activity that causes it.")
S(R,"1.4","A breach has exposed personal data of residents in four countries. The incident is contained. What should the security manager do NEXT?",
 "Ask legal counsel to confirm notice duties and deadlines",
 ["Email all affected customers within the hour|Notices sent without legal review may be wrong or incomplete.","Wait for regulators to make contact first|Many laws set a notification clock that already runs.","Publish a technical post-mortem for transparency|Public detail before legal review can create liability."],
 "Notification duties differ by jurisdiction and have deadlines, so counsel must confirm them before communicating.")
S(R,"1.1","A CISSP-certified manager learns that a colleague changed audit findings to hide a control failure from the regulator. Which action BEST follows professional ethics?",
 "Report it through the proper channels, including the certifying body if required",
 ["Discuss it privately and let the colleague fix it|This ignores the duty to protect the public and the profession.","Say nothing, since the colleague is not a direct report|Ethics duties apply regardless of reporting lines.","Post the details on a public forum to force action|Public disclosure bypasses due process and may cause harm."],
 "The code of ethics puts duty to society and the profession first and expects issues to be reported properly.")
S(R,"1.7","A payment system can be down for at most four hours before losses become severe. Recovery tests show it takes twelve hours to restore. What should management do FIRST?",
 "Change the recovery strategy so the recovery time meets the four-hour limit",
 ["Accept the gap and extend the stated limit to twelve hours|The business set the limit; recovery must meet it.","Document the test result and file it|This leaves a known gap unaddressed.","Add more monitoring to the payment system|Monitoring does not shorten recovery."],
 "Recovery objectives come from the business impact analysis; strategies must be adjusted to meet them.")
S(R,"1.6","Staff ignore a security policy because it contains long, step-by-step instructions that change with each software release. What is the BEST fix?",
 "Keep the policy high level and move the steps into separate procedures",
 ["Make the policy longer to cover each release|This makes the problem worse.","Remove the policy and rely on training only|Policy gives management's required direction.","Turn the steps into optional guidelines|Required steps should not become optional."],
 "Policies state direction; procedures hold detailed, frequently changing steps.")

# ---- Domain 2: Asset Security
S(A,"2.5","A lawsuit against the company is reasonably expected. An automated job will delete seven-year-old email tonight under the retention schedule. What should the manager do?",
 "Suspend deletion of potentially relevant data under a legal hold",
 ["Let the job run, since it follows the schedule|Destroying relevant data after litigation is expected can be sanctioned.","Move the email to a personal archive first|This breaks the chain of custody and control.","Delete the data sooner to reduce exposure|Early deletion is the opposite of preservation."],
 "Legal holds override normal retention schedules once litigation is reasonably anticipated.")
S(A,"2.4","A company is leaving a cloud provider and wants strong assurance that data on the provider's shared storage cannot be recovered. Which approach is MOST practical?",
 "Cryptographic erasure by destroying the encryption keys it controls",
 ["Ask the provider to physically shred the shared disks|Shared disks hold other customers' data.","Delete the files and empty the recycle bin|Deletion leaves recoverable data.","Overwrite the files once from the client|Overwriting from the client does not reach all copies."],
 "When you cannot reach the media, destroying the keys makes the encrypted data unreadable.")
S(A,"2.1","Analysts keep copying customer records into personal spreadsheets with no labels, so nobody knows which files need protection. Which step should come FIRST?",
 "Classify the data and require labels based on its sensitivity",
 ["Block all spreadsheet software company-wide|This disrupts work without fixing the cause.","Encrypt every file with the same key|Protection must match sensitivity.","Ask staff to delete files they no longer need|Without classification, nobody can judge what to keep."],
 "Controls and handling rules depend on first knowing how sensitive the data is.")
S(A,"2.6","An analytics team needs real card numbers in a test database to check that reports match. Which control BEST reduces exposure while keeping the data usable?",
 "Tokenise the card numbers so tests use stand-in values",
 ["Give the team read access to production directly|This exposes real card data widely.","Remove the card column from the report|This breaks the reports being tested.","Store the numbers in a spreadsheet with a password|A shared password is weak protection for card data."],
 "Tokenisation replaces sensitive values with stand-ins and keeps the mapping in a protected vault.")
S(A,"2.2","A courier delivers a box of backup tapes holding regulated data to an off-site vault. Which handling control is MOST important during transport?",
 "Encrypted media with a tracked chain of custody",
 ["A clearly labelled box so drivers can find it|Labels advertise the contents to anyone.","A signed delivery note only|This records delivery but does not protect the data.","Unmarked packaging with no records|Hiding the box leaves no accountability."],
 "Encryption protects the data if lost; custody records show who held it.")

# ---- Domain 3: Security Architecture and Engineering
S(H,"3.1","An auditor finds that one developer can write code, approve it, and deploy it to production without anyone else involved. Which design principle is MOST directly violated?",
 "Separation of duties",
 ["Fail secure|This concerns behaviour when a component fails.","Open design|This concerns not relying on secret design.","Economy of mechanism|This concerns keeping designs simple."],
 "Separation of duties splits critical tasks so no single person can complete a harmful process alone.")
S(H,"3.2","A system must stop a low-integrity process from modifying high-integrity records, even if the process can read them. Which model addresses this requirement?",
 "Biba",
 ["Bell-LaPadula|This protects confidentiality, not integrity.","Clark-Wilson|This governs well-formed transactions, not simple levels.","Brewer-Nash|This prevents conflicts of interest between clients."],
 "Biba enforces integrity with no write up and no read down.")
S(H,"3.3","A team moves a server to an infrastructure-as-a-service cloud. Who is responsible for patching the guest operating system?",
 "The customer",
 ["The cloud provider, because it owns the hardware|The provider secures the underlying platform only.","The software vendor of the guest operating system|Vendors supply patches; the customer applies them.","Both parties equally under every contract|Responsibility splits by service model, not equally."],
 "In IaaS the customer manages the guest operating system and above.")
S(H,"3.6","A company must prove that a signed supplier contract came from the supplier and cannot later be denied. Which cryptographic service BEST provides this?",
 "A digital signature made with the supplier's private key",
 ["A hash of the contract stored beside it|Anyone could recompute the hash.","Symmetric encryption with a shared key|A shared key cannot prove which party signed.","A message authentication code from a shared secret|Both parties know the secret, so origin cannot be proven."],
 "Digital signatures give authenticity and non-repudiation because only the signer holds the private key.")
S(H,"3.6","A private signing key was committed to a public code repository for two hours before being removed. What should the manager do FIRST?",
 "Revoke the key and issue a new one",
 ["Delete the commit from history and continue|Copies of the key may already exist.","Confirm nobody downloaded the repository|Absence of proof is not proof of safety.","Wait for signs of misuse before acting|The key must be treated as compromised."],
 "A key that has been exposed must be treated as compromised and replaced.")
S(H,"3.9","A server room is staffed during the day and holds expensive equipment. Management wants fire suppression that is safe for people and limits water damage. Which option is BEST?",
 "A clean-agent gaseous system with early smoke detection",
 ["A wet-pipe sprinkler system over the racks|Water risks damaging equipment.","Handheld extinguishers only|Response would depend on a person being present.","A carbon-dioxide flooding system in an occupied room|High concentrations are dangerous to people."],
 "Clean-agent systems suppress fires without water damage and are designed to be safe for occupied spaces.")

# ---- Domain 4: Communication and Network Security
S(N,"4.1","Security cameras, badge readers and the finance servers share one flat network. An attacker compromised a camera firmware update. What should be the PRIMARY design change?",
 "Segment the devices into separate zones with firewall rules between them",
 ["Change the passwords on all cameras|This does not limit movement after a compromise.","Replace the cameras with a different brand|A new vendor can be compromised too.","Disable logging on the camera network|Less logging reduces visibility."],
 "Segmentation limits lateral movement, so one compromised device cannot reach critical systems.")
S(N,"4.2","Security wants to inspect encrypted web traffic for malware, but staff use the same connection for personal banking. Which approach BEST balances risk and privacy?",
 "Inspect traffic under a policy that exempts sensitive categories, after legal review",
 ["Inspect everything and keep all decrypted data|This invites privacy and legal problems.","Stop inspecting any encrypted traffic|Encrypted channels can carry malware.","Ask staff to disable their browsers' encryption|This weakens protection for everyone."],
 "Decryption should be governed by policy, with exemptions and counsel's approval, not applied blindly.")
S(N,"4.3","A company allows guests and personal phones to use its Wi-Fi. Which design is MOST appropriate?",
 "A separate guest network on its own VLAN with internet-only access",
 ["The corporate network with a shared password|Guests would reach internal systems.","A hidden network name on the corporate segment|Hiding the name is not access control.","The corporate network with a MAC allow list|MAC addresses are easy to spoof."],
 "Separating guests from corporate resources keeps untrusted devices away from internal systems.")
S(N,"4.2","Several users on one office switch report that their traffic sometimes passes through an unknown machine. Logs show gratuitous ARP replies claiming the gateway's address. Which control is MOST effective?",
 "Dynamic ARP inspection on the access switches",
 ["A longer password on the wireless network|The attack is on the wired switch.","A stricter email spam filter|The problem is layer 2.","Disabling ICMP on the gateway|This does not stop forged ARP replies."],
 "Dynamic ARP inspection drops ARP replies that do not match trusted bindings.")

# ---- Domain 5: Identity and Access Management
S(I,"5.5","A staff member moved from finance to marketing a year ago and can still open payroll files. Which control would have BEST prevented this?",
 "Removing access on transfer, plus periodic access reviews",
 ["Stronger passwords for every account|The problem is excess access, not weak credentials.","A longer session timeout|Timeouts do not remove permissions.","Annual security awareness training|Training does not change permissions."],
 "Privilege creep is stopped by removing access on transfer and reviewing it regularly.")
S(I,"5.2","Executives are repeatedly targeted by phishing that steals one-time codes in real time. Which authentication method is MOST resistant?",
 "Hardware security keys that use public-key authentication",
 ["Codes sent by text message|Codes can be relayed or intercepted.","Longer passwords changed monthly|Phishing steals long passwords too.","Security questions about personal history|Answers can be researched or phished."],
 "Hardware-bound public-key methods bind to the real site and cannot be replayed on a fake one.")
S(I,"5.4","A policy states that contractors may open a file only from a managed device, inside business hours, and from approved countries. Which model fits BEST?",
 "Attribute-based access control",
 ["Role-based access control|Roles alone do not capture device and time.","Discretionary access control|The owner decides, not a rule set.","Mandatory access control with labels|Labels do not describe these context rules."],
 "ABAC evaluates user, resource and environment attributes such as device, time and location.")
S(I,"5.6","Ten administrators know the shared password of a domain admin account, and nobody can say who made a recent change. Which solution BEST fixes this?",
 "Privileged access management with checkout and session recording",
 ["Change the shared password every year|Ten people still share it.","Remove logging so nobody is blamed|This removes accountability.","Give every administrator the same account for convenience|Shared accounts prevent attribution."],
 "Privileged access management gives individual accountability and records privileged sessions.")
S(I,"5.3","A company lets employees sign in to a partner's portal using their corporate credentials, without sharing passwords with the partner. Which arrangement is this?",
 "Federated identity through the company's own identity provider",
 ["Password synchronisation with the partner|This shares credentials with the partner.","A shared service account for all employees|Individual accountability is lost.","Single sign-on with no trust agreement|Federation relies on an established trust."],
 "In federation the identity provider asserts who the user is and the partner relies on that assertion.")

# ---- Domain 6: Security Assessment and Testing
S(X,"6.1","An outside firm will test the company's web application. Which item must be in place BEFORE testing starts?",
 "Written authorisation and agreed rules of engagement",
 ["A list of every known vulnerability|Testers should find issues, not receive the answers.","Approval from the testers' own manager|Authorisation must come from the system owner.","A plan to tell staff after testing ends|Scope, timing and contacts must be agreed beforehand."],
 "Testing without explicit written authorisation and clear rules can be illegal and disruptive.")
S(X,"6.2","An unauthenticated scan reports few findings, but the team suspects many servers are missing patches. Which change would BEST improve the results?",
 "Run credentialed scans so the scanner can inspect installed software",
 ["Run the same scan more often|The same method gives the same blind spots.","Scan only the external firewall|The suspected problem is inside the servers.","Disable the scanner's detection signatures|This would reduce findings further."],
 "Credentialed scans see local patch levels that unauthenticated scans cannot.")
S(X,"6.3","A customer asks for evidence that a provider's controls worked consistently over the past six months. Which report is MOST appropriate?",
 "A SOC 2 Type II report",
 ["A SOC 2 Type I report|Type I covers design at one point in time.","A vulnerability scan from last week|This does not cover control operation over time.","A marketing summary of security features|It is not independently audited."],
 "Type II reports test whether controls operated effectively over a period.")
S(X,"6.4","After an audit, management disagrees with a high-severity finding and asks the auditor to remove it. What should the auditor do?",
 "Keep the finding if the evidence supports it and record management's response",
 ["Remove it to keep the relationship friendly|This compromises the audit's independence.","Downgrade it without new evidence|Severity must follow the evidence.","Hide it from the report and tell the board verbally|Findings belong in the formal report."],
 "Auditors report what the evidence shows and let management respond formally.")

# ---- Domain 7: Security Operations
S(O,"7.1","A laptop is suspected of holding evidence in a possible disciplinary case. What should the investigator do FIRST?",
 "Create a verified forensic copy using a write blocker and record the chain of custody",
 ["Browse the files to find evidence quickly|This alters timestamps and may taint evidence.","Reinstall the operating system for the next user|This destroys evidence.","Let the manager keep the laptop on their desk|Custody must be controlled and recorded."],
 "Evidence must be preserved and documented before analysis so it stays reliable.")
S(O,"7.6","Ransomware is confirmed encrypting files on a shared file server. Which action should come FIRST?",
 "Isolate the affected systems from the network",
 ["Pay the ransom to restore access quickly|Payment does not guarantee recovery and funds crime.","Restore backups onto the infected server|The infection could spread again.","Write the lessons-learned report|This comes after containment and recovery."],
 "Containment limits damage before eradication and recovery.")
S(O,"7.8","A critical vulnerability is announced with exploitation in the wild. The patch has not been tested with a key application. Which action is MOST appropriate?",
 "Test the patch quickly in staging and deploy under an emergency change with rollback",
 ["Wait for the next quarterly patch window|Active exploitation makes waiting risky.","Deploy to all production servers immediately without testing|An untested patch could break the application.","Ignore the patch because the application is internal|Internal systems can still be reached by attackers."],
 "Urgent risk justifies an expedited, controlled change rather than skipping process or waiting.")
S(O,"7.9","An unplanned configuration change caused a four-hour outage. Nobody knows who made it or why. Which control would MOST directly prevent a repeat?",
 "A formal change management process with approval and records",
 ["More powerful servers for the affected system|Hardware did not cause the outage.","Removing monitoring tools to reduce noise|This reduces visibility.","A policy that lets any administrator change anything|This is the cause of the problem."],
 "Change control requires review, approval and a record of every change.")
S(O,"7.12","Management wants to check disaster recovery procedures with the LEAST disruption to production. Which test should come first?",
 "A tabletop walkthrough with the recovery team",
 ["A full interruption test during business hours|This carries the highest risk of disruption.","A parallel failover of all critical systems|This takes more effort and coordination.","No test until a real disaster happens|Untested plans often fail."],
 "Walkthroughs validate the plan on paper and find gaps without touching production.")
S(O,"7.10","A ransomware attack encrypted both production data and the backup server, which was in the same domain. Which change BEST improves recovery?",
 "Keep backup copies offline or immutable and separate from the production domain",
 ["Take backups twice as often to the same server|They would be encrypted too.","Store the backup password on the production server|An attacker could read it.","Stop testing restores to save time|Untested backups are unreliable."],
 "Offline or immutable copies survive an attacker who controls the production environment.")
S(O,"7.14","Staff regularly hold the door open for people they do not know in a secure area. Which control would BEST reduce this tailgating?",
 "A mantrap or turnstile combined with awareness training",
 ["A louder alarm on the exit door|The problem is entry, not exit.","A visitor sign that says Please Do Not Follow|Signs are easy to ignore.","Removing the badge readers to avoid delays|This removes the control."],
 "Physical barriers that admit one person at a time, plus training, address tailgating.")

# ---- Domain 8: Software Development Security
S(D,"8.1","A penetration test on a release candidate found a design flaw that needs a month to fix. Which earlier practice would MOST likely have caught it cheaply?",
 "Threat modelling during the design phase",
 ["A second penetration test after release|This finds problems even later.","More testing of the login page only|The flaw was in the design, not one page.","Stronger passwords for developers|This does not find design flaws."],
 "Finding flaws in design is far cheaper than finding them in a finished product.")
S(D,"8.2","A pipeline builds an application from many open-source libraries. Which control BEST reveals known vulnerable components before release?",
 "Software composition analysis with a software bill of materials",
 ["A code review that only checks the company's own source|Libraries are not covered.","Penetration testing after release|This is later and less complete.","A policy asking developers to avoid vulnerabilities|A policy does not detect anything."],
 "Composition analysis lists dependencies and checks them against known vulnerabilities.")
S(D,"8.5","A web form builds database queries by joining user input into the SQL string, and testers extracted other customers' records. Which fix is MOST effective?",
 "Use parameterised queries and validate input on the server",
 ["Hide the database error messages|Errors are not the cause.","Validate input only in the browser|Client-side checks can be bypassed.","Block the testers' IP addresses|Attackers can change address."],
 "Parameterised queries keep data separate from commands, which prevents injection.")
S(D,"8.4","A company buys a third-party application and is unsure of its security. Which step is MOST valuable BEFORE rollout?",
 "Assess it against requirements with testing and review of the supplier's evidence",
 ["Trust the supplier's marketing page|Marketing is not evidence.","Deploy it only on the executives' laptops first|This puts critical users at risk.","Skip assessment because it is a paid product|Price does not prove security."],
 "Acquired software should be evaluated before it is trusted with company data.")
