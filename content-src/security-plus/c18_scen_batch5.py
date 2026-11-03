"""Security+ scenario batch 5: longer situations with a qualifier (BEST/FIRST/MOST likely). Original wording. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"
# ---- Concepts
S(C,"1.1","A hospital posts guards at the pharmacy door and also records every entry on camera. Which pair of control types do these two measures BEST represent?",
 "Physical preventive and physical detective",
 ["Technical preventive and managerial corrective|Neither measure is a technical or corrective control.","Operational deterrent and technical compensating|The guard and camera are physical, not compensating.","Managerial detective and physical corrective|Nothing here repairs a problem after the fact."],
 "Guards stop entry (preventive) and cameras record it (detective); both are physical controls.")
S(C,"1.1","A bank cannot patch an old teller application. It places the system on an isolated network segment and monitors it closely. Which control type is this?",
 "Compensating control",
 ["Preventive control|Isolation does not stop every attack on the application.","Corrective control|Nothing is being fixed after an incident.","Directive control|No policy is being issued."],
 "A compensating control gives similar protection when the normal control, here patching, is not possible.")
S(C,"1.2","A user's session to an internal app is re-checked every time they request a more sensitive record, even though they logged in minutes ago. Which security concept does this reflect?",
 "Zero trust, where each request is verified",
 ["Perimeter trust, where logging in once is enough|The scenario re-checks instead of trusting the login.","Security through obscurity|Nothing is being hidden.","Non-repudiation of the login event|The goal is access decisions, not proof of action."],
 "Zero trust verifies each request instead of trusting a single initial sign-in.")
S(C,"1.2","A company logs who opened each patient file and when, so that no employee can later deny the access. Which concept does this logging MOST directly support?",
 "Accounting and non-repudiation",
 ["Authentication of the employee at login|Logging records actions, not identity proof.","Availability of the patient system|Logs do not keep the system running.","Confidentiality of the file contents|Logging does not hide data."],
 "Audit records tie actions to identities, supporting accountability and non-repudiation.")
S(C,"1.3","A company wants to prove that a downloaded installer was published by the vendor and was not changed in transit. Which solution BEST provides both assurances?",
 "A digital signature verified with the vendor's public key",
 ["A hash published on the same download page|An attacker who alters the file can alter the hash too.","Symmetric encryption of the download|This gives secrecy, not proof of the publisher.","Compression of the installer|Compression does nothing for integrity or origin."],
 "Signatures prove origin and integrity because only the vendor holds the private key.")
S(C,"1.3","A web server must keep stored customer passwords safe even if the database is stolen. Which approach is MOST appropriate?",
 "Salted hashing with a slow password algorithm",
 ["Reversible encryption using one key on the same server|A stolen server could expose the key and every password.","Storing passwords in plain text behind a firewall|A stolen database would reveal them.","Base64 encoding the passwords|Encoding is not protection."],
 "Salted, slow hashing makes stolen password data very costly to crack and cannot be reversed.")
S(C,"1.2","A release is blocked until two managers approve the change, a rollback plan is written, and the change is tested in staging. Which practice is this?",
 "Change management with approval and testing",
 ["Incident response containment|No incident is under way.","Configuration drift monitoring|Monitoring is not the gate described.","Penetration testing|Nobody is attacking the system."],
 "Change management controls risk through approval, testing and a way back.")
# ---- Threats
S(T,"2.2","An employee finds a USB drive in the car park labelled Payroll 2026 and plugs it into a work PC. Which threat vector is MOST likely being used?",
 "Removable media left as bait",
 ["A supply chain compromise of the PC vendor|Nothing suggests the vendor was breached.","A watering hole attack on a website|No website is involved.","A denial of service against the network|The drive does not flood anything."],
 "Dropping infected drives where staff will find them is a classic removable media vector.")
S(T,"2.2","Attackers breach a small accounting-software vendor and push a malicious update that reaches hundreds of its customers. Which attack type is this?",
 "A supply chain attack",
 ["A watering hole attack|Customers were not lured to a site.","A brute force attack|No passwords were guessed.","A business email compromise|No email impersonation is described."],
 "Compromising a trusted supplier to reach its customers is a supply chain attack.")
S(T,"2.3","Researchers discover that a web application accepts a link in which a hidden form posts a bank transfer using the victim's already logged-in session. Which weakness is this?",
 "Cross-site request forgery",
 ["SQL injection|No database query is altered.","Buffer overflow|No memory is overwritten.","Directory traversal|No file path is manipulated."],
 "CSRF tricks a logged-in user's browser into sending an unwanted request.")
S(T,"2.3","A web form returns a database error after a visitor types a single quote, and a tester then retrieves the full customer table. Which vulnerability is present?",
 "SQL injection",
 ["Cross-site scripting|The attack ran database commands, not browser scripts.","Race condition|Timing is not involved.","Memory leak|Resources are not being exhausted."],
 "Unsanitised input inserted into queries lets attackers run their own SQL.")
S(T,"2.4","A server's CPU is high overnight, an unknown process connects to an external address every 60 seconds, and there is no matching business activity. What does this MOST likely indicate?",
 "Malware beaconing to a command-and-control server",
 ["A failed disk drive|Disk faults do not call outside addresses.","Normal nightly backup traffic|The pattern has no business reason.","A misconfigured screensaver|It would not create outbound connections."],
 "Regular outbound calls from an unknown process suggest command-and-control beaconing.")
S(T,"2.4","Logs show one failed login each against hundreds of different accounts, all using the same common password, from a single source. What is this attack?",
 "Password spraying",
 ["Brute force against one account|Many accounts are tried, not one.","Credential stuffing with a leaked list|One common password is used, not paired leaked credentials.","A pass-the-hash attack|No hashes are being replayed."],
 "Spraying tries one common password against many accounts to avoid lockouts.")
S(T,"2.4","Staff receive an email that appears to come from the CEO, urging an urgent gift-card purchase, but the sender's domain is one letter off. Which attack is this?",
 "Business email compromise",
 ["Vishing|The channel is email, not voice.","Smishing|The channel is email, not text message.","Pharming|DNS is not being poisoned."],
 "Impersonating executives through spoofed or look-alike addresses is business email compromise.")
S(T,"2.5","Researchers find that many servers run an old operating system that the vendor no longer supports and cannot be patched. What is the BEST mitigation if replacement is delayed?",
 "Isolate them on a segment and restrict access to the minimum",
 ["Keep them where they are and hope nothing happens|This accepts the full risk.","Disable the logs to reduce noise|Less visibility raises risk.","Give every user administrator rights|This increases exposure."],
 "Segmentation and least privilege reduce exposure of systems that cannot be patched.")
S(T,"2.5","A company wants to limit the damage if an attacker steals a developer's laptop. Which control is MOST effective?",
 "Full-disk encryption with a pre-boot password",
 ["Disabling the screensaver|This leaves the data exposed.","Writing the password on a note inside the laptop bag|It helps the thief.","Uninstalling the antivirus|This reduces protection."],
 "Full-disk encryption keeps data unreadable on a lost or stolen device.")
# ---- Architecture
S(A,"3.1","A company moves its servers to a cloud provider that manages the hardware and hypervisor but leaves the guest operating systems to the customer. Which service model is this?",
 "Infrastructure as a service",
 ["Software as a service|The customer manages no operating system there.","Platform as a service|The provider manages the operating system there.","Function as a service|The customer supplies only code."],
 "In IaaS the customer manages the guest operating system and above.")
S(A,"3.2","A team wants to make sure a compromised web server cannot connect directly to the internal database network. Which design BEST achieves this?",
 "A screened subnet with strict firewall rules inward",
 ["Put both servers in the same flat network|This allows direct access.","Use a shared administrator account|This adds risk, not isolation.","Turn off the firewall to simplify routing|This removes the barrier."],
 "A screened subnet separates exposed servers from internal resources.")
S(A,"3.2","Employees at remote sites need access to internal apps without exposing them to the internet. Which solution is MOST appropriate?",
 "A site-to-site or remote-access VPN with multi-factor authentication",
 ["Port forwarding each application to the internet|This exposes them.","A shared password on a public web page|Anyone could use it.","Disabling authentication for speed|This removes protection."],
 "VPNs with strong authentication provide private access across an untrusted network.")
S(A,"3.2","A company wants to stop unknown devices from joining its wired network ports in meeting rooms. Which control is BEST?",
 "802.1X port-based network access control",
 ["A louder alarm in the meeting rooms|This does not control network access.","A longer Wi-Fi password|The ports are wired.","Disabling the DHCP server|Static addresses would still work."],
 "802.1X authenticates devices before allowing them onto a switch port.")
S(A,"3.3","A company must share production customer data with a testing team but hide real card numbers. Which technique BEST keeps the data useful for testing?",
 "Data masking or tokenisation",
 ["Hashing all fields with no key|Hashing may break formats and testing.","Giving the testers full production access|This exposes real card numbers.","Encrypting the database with no access for anyone|The testers could not use it."],
 "Masking and tokenisation preserve format and usefulness while hiding sensitive values.")
S(A,"3.3","A law firm needs to ensure that files sent by email can be read only by the intended recipient, even if the mail server is breached. Which approach is BEST?",
 "End-to-end encryption of the message or attachment",
 ["Transport encryption between servers only|The server could still read the message.","A disclaimer in the email footer|This does not protect data.","Sending the files from a personal account|This avoids controls."],
 "End-to-end encryption keeps content unreadable to servers in the middle.")
S(A,"3.4","A hospital needs its patient system back within one hour of a failure and can lose at most five minutes of data. Which design BEST meets this?",
 "A hot site with near-continuous replication",
 ["Weekly tape backups stored off-site|Recovery would take far longer.","A cold site with no equipment|It cannot restore within an hour.","Daily snapshots on the same server|A failure could take the snapshots too."],
 "Low recovery time and data-loss targets need standby systems and frequent replication.")
S(A,"3.4","A company stores backups on a network share that is reachable with the same domain account used by administrators. Which change BEST protects backups from ransomware?",
 "Keep an immutable or offline copy that production accounts cannot change",
 ["Give the backup share its own dedicated administrator password with no limits|A stolen account could still delete the data.","Back up less often to avoid overwriting|Fewer backups mean more data loss.","Move the share to the same server as production|This makes it easier to encrypt."],
 "Backups the attacker cannot alter or reach survive an attack on production.")
# ---- Operations
S(O,"4.1","A security team applies the same locked-down configuration to every new server before it goes live, and checks drift against it monthly. What is this practice called?",
 "Using a secure baseline",
 ["Penetration testing|Nobody is attacking the servers.","Threat hunting|Nobody is searching for intruders.","Data masking|No data is being hidden."],
 "A secure baseline is a standard hardened configuration used for deployment and comparison.")
S(O,"4.1","A new server shows unused services and default accounts after installation. Which action should come FIRST in hardening it?",
 "Disable unneeded services and change or remove default accounts",
 ["Add more users to the administrators group|This increases exposure.","Open all ports for testing|This increases exposure.","Turn off automatic updates|This reduces protection."],
 "Hardening removes unnecessary functions and default credentials to shrink the attack surface.")
S(O,"4.3","A vulnerability scan lists thousands of findings. Which method BEST helps decide what to fix first?",
 "Rank by severity, exploitability and asset value",
 ["Fix them in alphabetical order|Order of names does not reflect risk.","Fix only those that are easiest|Easy fixes may be unimportant.","Ignore any finding on an internal server|Internal systems can be attacked too."],
 "Risk-based prioritisation weighs severity, exploit likelihood and business impact.")
S(O,"4.3","A scanner flags a high-severity issue on a server, but the vendor's advisory shows the vulnerable feature is not installed. How should the finding be treated?",
 "A false positive to document and tune out",
 ["A true positive requiring an immediate rebuild|The vulnerable code is not present.","A false negative that proves the scanner works|A false negative is a missed problem.","An accepted risk by default|Nothing is being accepted; it is not a risk."],
 "A reported issue that does not exist on the system is a false positive.")
S(O,"4.4","A SIEM raises dozens of low-value alerts every hour and analysts have started ignoring them. Which action BEST improves detection?",
 "Tune the rules and add context so alerts reflect real risk",
 ["Disable alerting entirely|Real threats would go unseen.","Add more rules with the same logic|This adds more noise.","Ask staff to check every alert manually forever|This does not solve alert fatigue."],
 "Tuning and enrichment reduce false positives and keep analysts focused.")
S(O,"4.5","Employees visit risky websites during work and the company wants to block malicious categories and scan downloads centrally. Which control fits BEST?",
 "A secure web gateway or web filter",
 ["A database firewall|It protects database traffic, not browsing.","A wireless site survey|This maps coverage.","A load balancer|This distributes traffic."],
 "Web gateways filter categories and inspect downloads for threats.")
S(O,"4.6","A new employee needs access to only three applications for their role. Which approach BEST follows least privilege?",
 "Grant a role with just those three applications",
 ["Copy all permissions from a senior colleague|This gives far more than needed.","Make the user a domain administrator|This is excessive.","Share a manager's login|Sharing accounts removes accountability."],
 "Least privilege grants only the access required for the job.")
S(O,"4.6","Contractors must prove who they are with something they know and something they have. Which pair satisfies this?",
 "A password and a hardware token code",
 ["A password and a security question|Both are things the user knows.","A PIN and a password|Both are things the user knows.","A fingerprint and a facial scan|Both are things the user is."],
 "Multi-factor needs factors from different categories, such as knowledge and possession.")
S(O,"4.7","A team creates user accounts, assigns licences and removes access by running scripts triggered from the HR system. Which benefit is MOST direct?",
 "Faster, more consistent onboarding and offboarding",
 ["Higher raw network speed|Automation does not change bandwidth.","Removal of the need for any policy|Policies are still required.","Elimination of all human error|Scripts can still contain mistakes."],
 "Automation applies the same steps every time and reduces delay and mistakes in account changes.")
S(O,"4.8","Analysts confirm that a workstation is communicating with a known malicious server. Which incident response step should come NEXT?",
 "Contain the host by isolating it from the network",
 ["Reimage it before taking any evidence|Evidence would be lost.","Send a post-incident report to the board|This comes later.","Wait for the user to report problems|The threat is already confirmed."],
 "After detection and analysis, containment limits spread before eradication.")
S(O,"4.8","After eradicating malware from several servers, the team meets to review what happened and how to improve. Which phase is this?",
 "Lessons learned",
 ["Preparation|Preparation happens before incidents.","Detection|The incident has already been found.","Containment|The threat has been removed."],
 "Reviewing the response to improve future handling is the lessons-learned phase.")
# ---- Governance
S(G,"5.1","A new regulation requires a company to document how long it keeps customer records. Which document should define this?",
 "A data retention policy",
 ["A network diagram|It shows connections, not retention.","An acceptable use policy|It governs how assets are used.","A disaster recovery plan|It covers recovery, not retention."],
 "Retention policies define how long different records must be kept and when they are destroyed.")
S(G,"5.2","A risk team has no loss history. It rates each risk high, medium or low on a heat map and presents the ranking to executives. Which analysis type is this?",
 "Qualitative risk analysis",
 ["Quantitative risk analysis|No dollar values or probabilities are calculated.","Business impact analysis|No recovery times are being set.","Penetration testing|Nothing is being attacked."],
 "Qualitative analysis ranks risks with descriptive ratings rather than calculated values.")
S(G,"5.2","Management reviews a risk that would cost little if it occurred and would cost far more to control than to absorb. It formally records the decision to take no action and to review it yearly. Which response is this?",
 "Acceptance",
 ["Mitigation|No control is being added.","Transfer|Nothing is shifted to another party.","Avoidance|The activity continues."],
 "Documented acceptance is appropriate when a control costs more than the expected loss.")
S(G,"5.3","Before signing a contract with a cloud vendor, the security team asks for its audit report and breach history. Which activity is this?",
 "Third-party risk assessment",
 ["Penetration testing of the vendor|No testing is being done.","Incident response|No incident exists.","Data sanitisation|No data is being destroyed."],
 "Due diligence on vendors reviews their controls and track record before a contract.")
S(G,"5.4","A company handles card payments and must show it follows the industry card standard. Which is the MOST direct evidence?",
 "A compliance assessment against that standard",
 ["A marketing brochure about security|This is not evidence.","A list of employee birthdays|It is unrelated.","A single firewall log from last week|It does not demonstrate compliance."],
 "Compliance is shown through assessments against the standard's requirements.")
S(G,"5.5","An internal auditor finds that terminated employees kept access for months. Which action is the BEST response?",
 "Report the finding, assign an owner and track remediation",
 ["Ignore it because nobody misused the access|The risk still exists.","Delete the audit report|This hides the problem.","Blame the HR department publicly|This does not fix the process."],
 "Audit findings need owners and tracked fixes so the control improves.")
S(G,"5.6","Many employees click a simulated phishing email in the first test, but only a few do after a quarter of short training. Which conclusion is MOST reasonable?",
 "The awareness training is reducing risky behaviour",
 ["Training has no effect on behaviour|The click rate fell.","The phishing filter was removed|Nothing suggests this.","Employees are now ignoring email completely|The data shows fewer clicks, not no reading."],
 "A falling click rate after training is evidence that awareness is working.")
