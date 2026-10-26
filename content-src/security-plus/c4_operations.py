from qlib import Q
O="Operations"
# ---------- 4.1 Mitigating controls and solutions ----------
Q(O,"4.1","A new server is built from a documented, approved configuration with unnecessary services removed. What is this practice?",
 "Applying a secure baseline and hardening",[("Penetration testing the server","A pen test assesses a system rather than configuring it."),("Applying a data retention schedule","Retention schedules control how long data is kept."),("Performing a business impact analysis","A BIA assesses the effect of disruption on the business.")],
 "A baseline defines the secure starting configuration, and hardening removes unneeded functionality.")
Q(O,"4.1","Which solution runs untrusted files in an isolated environment to observe their behaviour before allowing them?",
 "Sandboxing",[("Load balancing","Load balancers distribute requests across servers."),("Data masking","Masking hides sensitive values for display or test use."),("Port mirroring","Mirroring copies traffic to a monitoring port.")],
 "Sandboxes contain suspicious code so analysts can see what it does without risking production systems.")
Q(O,"4.1","Which endpoint control records process and file activity and can isolate a compromised host for response?",
 "Endpoint detection and response",[("A spam filter","Spam filters screen email."),("A load balancer","Load balancers spread traffic."),("A password manager","Password managers store credentials.")],
 "EDR provides telemetry, detection and remote response actions on endpoints.")
Q(O,"4.1","Which technology checks a device's patch level and antivirus status before allowing it onto the network?",
 "Network access control",[("DNS filtering","DNS filtering blocks domains."),("A web application firewall","A WAF filters HTTP traffic to web apps."),("A VPN concentrator","A VPN concentrator terminates tunnels.")],
 "NAC enforces health and identity checks, quarantining non-compliant devices.")
Q(O,"4.1","An organisation permits only approved applications to run on workstations and blocks everything else. What is this control?",
 "Application allow listing",[("Application deny listing","A deny list blocks listed items and allows the rest."),("Sandboxing","Sandboxing isolates code."),("Content filtering","Content filtering blocks categories of web content.")],
 "Allow listing is default deny for software and strongly limits malware execution.")
Q(O,"4.1","Which tool centrally enforces security settings such as screen locks and encryption on employees' smartphones?",
 "Mobile device management",[("Security information and event management","A SIEM correlates logs."),("Data loss prevention","DLP detects data leakage."),("Public key infrastructure","PKI issues and manages certificates.")],
 "MDM enrols devices and enforces policy, including remote wipe.")
Q(O,"4.1","A network device inspects traffic and alerts on suspicious patterns but does not block them. Which device is this?",
 "Intrusion detection system",[("Intrusion prevention system","An IPS can block traffic inline."),("Web proxy","A proxy mediates web requests."),("Next-generation firewall","An NGFW typically both filters and inspects inline.")],
 "An IDS monitors and alerts; an IPS sits inline and can take action.")
Q(O,"4.1","A decoy system with fake data is deployed to attract attackers and study their methods. What is it?",
 "Honeypot",[("Jump server","A jump server provides controlled admin access."),("Proxy server","A proxy relays requests."),("Backup server","A backup server stores recovery copies.")],
 "Deception technologies such as honeypots, honeyfiles and honeytokens signal malicious activity when touched.")
Q(O,"4.1","Which email security control verifies that a message really came from an authorised mail server for the sender's domain?",
 "SPF",[("DKIM","DKIM signs messages cryptographically; it is related but works by signature rather than server list."),("S/MIME","S/MIME encrypts and signs individual messages for users."),("TLS","TLS encrypts the SMTP connection.")],
 "Sender Policy Framework publishes a list of servers allowed to send for a domain. DKIM and DMARC complement it.")
Q(O,"4.1","Which DNS-based policy tells receivers what to do with email that fails SPF and DKIM checks?",
 "DMARC",[("SPF","SPF lists allowed senders only."),("DNSSEC","DNSSEC signs DNS records."),("DoH","DoH encrypts DNS queries.")],
 "DMARC lets domain owners set policy (none, quarantine, reject) and receive reports.")
Q(O,"4.1","A web filter blocks access to gambling and malware-hosting websites for all staff. Which control is this?",
 "Content filtering",[("Port security","Port security restricts MAC addresses per switch port."),("Network address translation","NAT rewrites addresses."),("Disk encryption","Disk encryption protects stored data.")],
 "Content or URL filtering enforces acceptable use and blocks harmful categories.")
Q(O,"4.1","Which control prevents Office documents downloaded from the internet from running macros?",
 "A group policy that blocks macros in files from the internet",[("A larger mailbox size limit for all users","Mailbox size does not control macro execution."),("A longer minimum password length policy","Password length does not control macro execution."),("A wider DHCP address scope for the office","DHCP does not control macro execution.")],
 "Group policy can block macros from untrusted sources, which closes a common malware delivery path.")
Q(O,"4.1","Restricting which users and systems can talk to a database server using firewall rules is an example of:",
 "Access control and segmentation",[("Data masking","Masking changes how data is displayed."),("Key escrow","Escrow stores keys with a third party."),("Obfuscation","Obfuscation hides meaning without enforcing access.")],
 "Network access rules limit exposure and lateral movement to only required flows.")
Q(O,"4.1","A host-based firewall on each laptop blocks unsolicited inbound connections even on public Wi-Fi. What is the benefit?",
 "Protection that travels with the device",[("It replaces antivirus software","Firewalls and antivirus do different jobs."),("It encrypts all stored files","Firewalls do not encrypt files."),("It removes the need for patching","Patching is still required.")],
 "Host firewalls enforce policy regardless of the network the device is on.")
# ---------- 4.2 Asset management ----------
Q(O,"4.2","Which practice helps ensure that all hardware and software in an environment is known and tracked?",
 "Maintaining an asset inventory",[("Increasing password length","That is an authentication control."),("Enabling more services","That expands the attack surface."),("Disabling backups","That reduces resilience.")],
 "You cannot protect or patch assets you do not know about, so inventories are foundational.")
Q(O,"4.2","When a laptop reaches end of life, which action best protects the data on it before disposal?",
 "Sanitise or destroy the storage according to policy",[("Delete files using the recycle bin","Deleted files can often be recovered."),("Remove the asset sticker only","That does not protect data."),("Reset the desktop wallpaper","That does not remove data.")],
 "Cryptographic erase, secure wipe or physical destruction prevents data recovery; keep a record of it.")
Q(O,"4.2","Assigning an owner to each asset in the inventory helps with:",
 "Accountability for its protection and lifecycle decisions",[("Faster internet speeds","Ownership does not change throughput."),("Automatic patching without testing","Ownership does not automate patching."),("Eliminating all vulnerabilities","Ownership does not remove vulnerabilities.")],
 "Ownership defines who approves access, classification and retirement.")
Q(O,"4.2","Which lifecycle stage includes buying hardware and verifying it comes from a trusted supplier?",
 "Acquisition and procurement",[("Disposal","Disposal comes at the end."),("Monitoring","Monitoring occurs while in use."),("Decommissioning review","That is part of retirement.")],
 "Procurement checks supply chain trust, such as vendor reputation and tamper evidence.")
Q(O,"4.2","Why is unmanaged or unknown equipment on the network a risk?",
 "It may be unpatched and invisible to monitoring tools",[("It always improves performance","There is no such guarantee."),("It cannot connect to anything","Unmanaged devices often connect freely."),("It is automatically encrypted","Nothing ensures encryption.")],
 "Rogue or shadow devices bypass controls and give attackers easy footholds.")
# ---------- 4.3 Vulnerability management ----------
Q(O,"4.3","Which scan type uses valid login credentials to inspect installed software and configuration on a host?",
 "Credentialed scan",[("Non-credentialed scan","That sees only what an outside attacker can see."),("Passive scan","That listens to traffic without sending probes."),("Port scan only","That finds open ports, not installed software.")],
 "Credentialed scans produce more accurate and detailed results with fewer false positives.")
Q(O,"4.3","A scanner reports a vulnerability that, after investigation, does not exist on the system. What is this called?",
 "False positive",[("False negative","That is a real problem the tool failed to report."),("True positive","That is a real issue correctly reported."),("Zero-day","That is an unknown vulnerability.")],
 "A false positive is a reported issue that is not actually present.")
Q(O,"4.3","A real vulnerability exists but the scanner fails to detect it. What is this?",
 "False negative",[("False positive","That reports a non-existent issue."),("True negative","That correctly finds nothing when nothing exists."),("Risk acceptance","That is a treatment decision.")],
 "False negatives give false assurance, so combine scanning methods.")
Q(O,"4.3","Which activity attempts to exploit discovered weaknesses to demonstrate real impact, with the owner's permission?",
 "Penetration testing",[("Vulnerability scanning","Scanning identifies weaknesses without exploiting them."),("Patch management","That applies fixes."),("Log aggregation","That collects logs.")],
 "A pen test goes beyond identification by exploiting weaknesses within an agreed scope.")
Q(O,"4.3","Which technique analyses source code for weaknesses without running the application?",
 "Static application security testing",[("DNS filtering","DNS filtering blocks domains and does not analyse code."),("RAID configuration","RAID provides storage redundancy."),("Hot site testing","Hot site tests check recovery facilities.")],
 "SAST examines source code or binaries at rest; dynamic testing examines the running application.")
Q(O,"4.4","Which tool collects logs from many sources and correlates events to raise alerts?",
 "SIEM",[("DLP","Data loss prevention watches for sensitive data leaving."),("NAC","NAC controls device admission."),("WAF","A WAF filters web traffic.")],
 "A SIEM aggregates, normalises and correlates security data for detection and investigation.")
Q(O,"4.4","Analysts receive hundreds of low-value alerts every day and miss real incidents. Which action addresses this?",
 "Alert tuning to reduce noise and adjust thresholds",[("Disabling the monitoring tool","This removes detection."),("Deleting all logs nightly","This removes evidence."),("Adding more unrelated rules","This increases noise.")],
 "Tuning removes false positives so analysts can focus on meaningful signals.")
Q(O,"4.4","Which protocol is commonly used to forward log messages from network devices to a central server?",
 "Syslog",[("SMTP","That sends email."),("DHCP","That assigns IP addresses."),("NTP","That synchronises time.")],
 "Syslog is a standard for transporting log messages.")
Q(O,"4.4","Copying all traffic from a switch port to an IDS sensor for analysis is known as:",
 "Port mirroring",[("Port security","That limits which MAC addresses may use a port."),("Link aggregation","That bundles links for bandwidth."),("Spanning tree","That prevents Layer 2 loops.")],
 "SPAN or mirroring provides a copy of traffic for passive monitoring.")
Q(O,"4.4","Which protocol allows a network management system to query and monitor device status, such as CPU use and interface counters?",
 "SNMP",[("SMTP","That transfers email."),("LDAP","That queries directories."),("IMAP","That reads mailboxes.")],
 "SNMPv3 adds authentication and encryption; earlier versions use weak community strings.")
Q(O,"4.5","Which access control model assigns permissions based on a person's job function?",
 "Role-based access control",[("Discretionary access control","The owner decides access."),("Mandatory access control","Labels and clearance decide access."),("Rule-based access control","Rules such as time of day decide access.")],
 "RBAC groups permissions into roles that are assigned to users, which simplifies administration.")
Q(O,"4.5","In which model does the data owner decide who may access a resource?",
 "Discretionary access control",[("Mandatory access control","A central authority sets labels."),("Role-based access control","Roles drive permissions."),("Attribute-based access control","Policies evaluate attributes.")],
 "DAC lets owners grant permissions, as with typical file sharing.")
Q(O,"4.5","A military system labels data Secret and only allows users with matching clearance to read it, regardless of owner preference. Which model is this?",
 "Mandatory access control",[("Discretionary access control","Owners would decide in DAC."),("Role-based access control","Roles are not the key factor here."),("Rule-based access control","Rules such as time are not the key factor here.")],
 "MAC enforces central policy using classification labels and clearances.")
Q(O,"4.5","Access is granted only if a user is in the finance department, on a managed device and connecting during work hours. Which model uses such conditions?",
 "Attribute-based access control",[("Discretionary access control","Owners decide in DAC."),("Mandatory access control","MAC uses labels and clearance."),("Access control list only","An ACL lists permitted subjects, not complex attributes.")],
 "ABAC evaluates attributes of user, resource and environment against policy.")
Q(O,"4.5","Which factor type is a fingerprint scan?",
 "Something you are",[("Something you know","Knowledge factors are passwords or PINs."),("Something you have","Possession factors are tokens or phones."),("Somewhere you are","Location factors use position or network.")],
 "Biometrics are inherence factors.")
Q(O,"4.5","Which MFA method is most resistant to phishing?",
 "A FIDO2 hardware security key",[("SMS one-time codes","Codes can be intercepted or phished."),("Email-based codes","Codes can be phished."),("Security questions","Answers can be guessed or researched.")],
 "FIDO2/WebAuthn binds authentication to the legitimate site, defeating many phishing attempts.")
Q(O,"4.5","Which standard is commonly used to exchange authentication and authorisation data between an identity provider and a service provider using XML?",
 "SAML",[("Kerberos","Kerberos uses tickets within a realm."),("RADIUS","RADIUS provides network access AAA."),("LDAP","LDAP queries directories.")],
 "SAML enables federated single sign-on across organisations.")
Q(O,"4.5","Which protocol is widely used for authorisation of API access by issuing access tokens?",
 "OAuth 2.0",[("SAML","SAML is XML-based for SSO."),("TACACS+","That is used for device administration."),("NTLM","NTLM is a legacy Windows authentication protocol.")],
 "OAuth 2.0 delegates limited access; OpenID Connect adds identity on top.")
Q(O,"4.5","Which protocol is typically used for centralised AAA of administrator access to network devices and separates authentication, authorisation and accounting?",
 "TACACS+",[("RADIUS","RADIUS combines authentication and authorisation and is often used for network access."),("LDAP","LDAP is a directory access protocol."),("SNMP","SNMP is for monitoring.")],
 "TACACS+ encrypts the whole payload and allows per-command authorisation.")
Q(O,"4.5","Which password practice does current guidance recommend over forcing frequent arbitrary changes?",
 "Longer passphrases checked against known breached passwords",[("Short complex passwords changed weekly","Frequent changes encourage weak patterns."),("Reusing one password everywhere","Reuse enables credential stuffing."),("Writing passwords on the monitor","Visible passwords are easily stolen.")],
 "Length and blocking compromised passwords matter more than composition rules, as in NIST SP 800-63B.",ref="https://pages.nist.gov/800-63-3/sp800-63b.html")
Q(O,"4.5","A privileged access management solution that grants administrator rights only for a limited time and records the session is providing:",
 "Just-in-time access with auditing",[("Standing privileges for all admins","JIT removes standing privilege."),("Anonymous access","Sessions are attributable."),("Key escrow","That stores recovery keys.")],
 "Just-in-time elevation reduces exposure and supports accountability.")
Q(O,"4.5","Which identity proofing step verifies that a person is who they claim to be before an account is created?",
 "Checking government-issued ID against the applicant",[("Sending the person a welcome email","This does not verify identity."),("Assigning a default password","This does not verify identity."),("Adding them to a group","This grants access, not proof.")],
 "Identity proofing establishes real-world identity before credentials are issued.")
# ---------- 4.6 Automation and orchestration ----------
Q(O,"4.6","Which is a benefit of automating routine security tasks such as disabling accounts of departed employees?",
 "Faster, more consistent execution with fewer human errors",[("It removes the need for any policy","Policy is still required."),("It guarantees no attacks","It cannot guarantee that."),("It eliminates the need to monitor","Monitoring is still needed.")],
 "Automation improves speed and consistency but needs testing and oversight.")
Q(O,"4.6","What is a risk of poorly designed automation?",
 "A faulty script could disable many accounts or services at once",[("Slower response than manual work in all cases","Automation is usually faster."),("Higher cost of paper","That is irrelevant."),("Lower log volume","That is not a risk.")],
 "Automation amplifies mistakes, so use testing, approvals and rollback options.")
Q(O,"4.6","Which tool category lets teams build playbooks that automatically respond to alerts across multiple security products?",
 "SOAR",[("NAC","NAC admits devices."),("PKI","PKI manages certificates."),("RAID","RAID provides disk redundancy.")],
 "SOAR integrates tools and automates repeatable response steps.")
Q(O,"4.6","Integrating security tests into a CI/CD pipeline so every code commit is scanned is an example of:",
 "Automation in the development lifecycle",[("Manual change control only","The scenario is automated."),("Physical security","No physical controls are involved."),("Data retention","No retention policy is described.")],
 "Pipeline checks catch issues early and consistently.")
Q(O,"4.6","Which is an appropriate use of a human approval step inside an automated workflow?",
 "Before a destructive action such as isolating a production server",[("For every harmless log write","This adds needless delay."),("Never, because automation must be fully autonomous","Some actions need oversight."),("Only after the incident ends","Approval is needed before the action.")],
 "Humans in the loop reduce the risk of damaging automated responses.")
# ---------- 4.7 Incident response ----------
Q(O,"4.7","Which incident response step involves removing malware and closing the vulnerability that was exploited?",
 "Eradication",[("Containment","Containment limits spread."),("Identification","Identification confirms an incident."),("Preparation","Preparation occurs before incidents.")],
 "Eradication removes the cause of the incident from the environment.")
Q(O,"4.7","Which document defines roles, communication and steps to follow when an incident occurs?",
 "Incident response plan",[("Business impact analysis","A BIA assesses effects of disruption."),("Acceptable use policy","That governs user behaviour."),("Network diagram","That depicts topology.")],
 "The IR plan is the written playbook prepared in advance.")
Q(O,"4.7","Which team practice tests incident response procedures by walking through a scenario in a discussion setting?",
 "Tabletop exercise",[("Penetration test","That attacks systems under rules of engagement."),("Vulnerability scan","That finds flaws."),("Backup verification","That tests restores.")],
 "Tabletops are low-cost ways to find gaps in plans and roles.")
Q(O,"4.7","Why must incident responders follow the order of volatility when collecting evidence?",
 "More volatile data, such as RAM, can be lost first",[("Hard drives lose data faster than memory","Memory is more volatile than disks."),("Order does not matter","Order matters for preserving evidence."),("Paper records are the most volatile","Paper is less volatile."),],
 "Capture CPU cache and memory before disk, then logs and archival media.")
Q(O,"4.7","Which term describes the documented record of who handled evidence, and when?",
 "Chain of custody",[("Order of volatility","That ranks how quickly data disappears."),("Legal hold","That preserves records for litigation."),("Data retention","That sets how long data is kept.")],
 "Chain of custody shows evidence was not tampered with and is admissible.")
Q(O,"4.7","A company must inform regulators and affected customers within a set period after a breach. Which phase includes this?",
 "Notification and reporting",[("Preparation","That is before incidents."),("Eradication","That removes the cause."),("Baseline creation","That defines normal configuration.")],
 "Many laws and contracts set breach notification deadlines.")
Q(O,"4.8","Which log source would show which user opened a particular file on a Windows server?",
 "Operating system security (audit) logs",[("Printer logs","They record print jobs."),("HVAC logs","They record environmental systems."),("DNS cache","It stores name lookups.")],
 "OS audit logs record object access when auditing is enabled.")
Q(O,"4.8","Which log would best reveal which websites a user visited through a corporate proxy?",
 "Proxy logs",[("Firewall NAT table only","It would not show URLs."),("Database logs","They show queries."),("Badge reader logs","They show physical entry.")],
 "Proxy and web filter logs record URLs and categories.")
Q(O,"4.8","Which log type records changes such as who added a user to a privileged group?",
 "Audit or authentication logs",[("Application performance counters","They show performance."),("Print spooler cache","It stores jobs."),("Screen saver history","It has no security value here.")],
 "Account and group changes are recorded in directory and OS audit logs.")
