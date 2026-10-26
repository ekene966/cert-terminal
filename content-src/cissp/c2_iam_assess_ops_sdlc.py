from qlib import Q
I="CS-IAM";T="CS-Assess";O="CS-Ops";D="CS-SDLC"
def B(d,o,t,c,ws,why):
    Q(d,o,t,c,ws,why)
# ---- Domain 5
B(I,"5.1","Which factor type is a hardware token code?",
 "Something you have",[("Something you know","This is a password or PIN."),("Something you are","This is a biometric."),("Somewhere you are","This is location.")],
 "Tokens and smart cards are possession factors.")
B(I,"5.1","Requiring a password and a fingerprint is an example of what?",
 "Multifactor authentication",[("Single sign-on","This reuses one login."),("Federation","This links identity domains."),("Two passwords","Both must be different factor types.")],
 "MFA combines different factor categories.")
B(I,"5.1","Which biometric error occurs when an authorised user is rejected?",
 "False rejection",[("False acceptance","An impostor is accepted."),("Crossover error","This is where rates meet."),("Enrolment failure","This occurs at registration.")],
 "FRR is also called a Type I error.")
B(I,"5.1","What is the crossover error rate (CER)?",
 "Where false accept and reject rates match",[("The lowest false reject rate","This is not CER."),("The highest false accept rate","This is not CER."),("The enrolment time","This is not CER.")],
 "A lower CER means a more accurate biometric system.")
B(I,"5.1","Which control prevents tailgating into a secure area?",
 "A mantrap or turnstile",[("A longer password","This is logical."),("A VPN","This is a network control."),("A hash","This is a cryptographic function.")],
 "Physical entry controls enforce one person per authentication.")
B(I,"5.2","Which attack tries many passwords against one account?",
 "Brute force",[("Password spraying","This tries few passwords on many accounts."),("Rainbow table","This uses precomputed hashes."),("Pass the hash","This reuses a captured hash.")],
 "Account lockout slows brute force.")
B(I,"5.2","Which attack tries one common password against many accounts?",
 "Password spraying",[("Brute force","This focuses on one account."),("Phishing","This tricks users."),("Keylogging","This records keystrokes.")],
 "Spraying avoids lockout thresholds.")
B(I,"5.2","What does a rainbow table attack use?",
 "Precomputed hash values",[("Social engineering","This is not the method."),("Packet captures only","This is not the method."),("Physical access","This is not the method.")],
 "Salting defeats rainbow tables.")
B(I,"5.2","Which is the best storage for user passwords?",
 "A salted hash using a slow algorithm",[("Plain text","This is exposed."),("Reversible encryption","The key can be stolen."),("A fast unsalted hash","This is easily cracked.")],
 "bcrypt, scrypt and Argon2 are designed to be slow.")
B(I,"5.2","Which process verifies that a person is who they claim to be?",
 "Authentication",[("Identification","This is the claim of identity."),("Authorisation","This grants rights."),("Accounting","This logs actions.")],
 "Identification claims; authentication proves.")
B(I,"5.3","Which standard exchanges authentication and authorisation data using XML assertions?",
 "SAML",[("OAuth","This delegates authorisation."),("Kerberos","This uses tickets."),("LDAP","This is a directory protocol.")],
 "SAML is common for enterprise web single sign-on.")
B(I,"5.3","Which protocol layer on top of OAuth 2.0 adds authentication?",
 "OpenID Connect",[("SAML","This is separate from OAuth."),("RADIUS","This is a network access protocol."),("TACACS+","This is a device access protocol.")],
 "OIDC returns an ID token about the user.")
B(I,"5.3","OAuth 2.0 is primarily used for what?",
 "Delegated authorisation to resources",[("Disk encryption","This is unrelated."),("Packet filtering","This is unrelated."),("Hashing passwords","This is unrelated.")],
 "It lets an app act with limited access without the password.")
B(I,"5.3","In federated identity, who provides the authentication assertion?",
 "The identity provider",[("The service provider","This consumes the assertion."),("The firewall","This is not the role."),("The certificate store","This is not the role.")],
 "The IdP authenticates; the SP trusts it.")
B(I,"5.4","Which access control model lets the owner decide who can access a resource?",
 "Discretionary access control",[("Mandatory access control","The system enforces labels."),("Role-based access control","Roles decide access."),("Rule-based access control","Rules decide access.")],
 "DAC is common in file systems.")
B(I,"5.4","Which model enforces access using security labels set by the system?",
 "Mandatory access control",[("Discretionary access control","Owners decide."),("Role-based access control","Roles decide."),("Attribute-based access control","Attributes decide.")],
 "MAC is used where strict classification applies.")
B(I,"5.4","Access assigned by job function is which model?",
 "Role-based access control",[("Discretionary access control","Owners decide."),("Mandatory access control","Labels decide."),("Identity-based only","This is not a standard model.")],
 "RBAC maps permissions to roles.")
B(I,"5.4","Which model evaluates attributes such as department, time and location?",
 "Attribute-based access control",[("Role-based access control","This uses roles."),("Mandatory access control","This uses labels."),("Discretionary access control","This uses owners.")],
 "ABAC supports fine-grained, dynamic policies.")
B(I,"5.4","Which protocol uses tickets issued by a key distribution centre?",
 "Kerberos",[("RADIUS","This uses a shared secret with servers."),("SAML","This uses assertions."),("LDAP","This is a directory.")],
 "Kerberos relies on time synchronisation.")
B(I,"5.4","A Kerberos authentication failure is most likely caused by what?",
 "Clock skew between client and server",[("Too many VLANs","This is unrelated."),("A full routing table","This is unrelated."),("A low MTU","This is unrelated.")],
 "Tickets are time sensitive; a skew of over five minutes can break authentication.")
B(I,"5.5","What is privilege creep?",
 "A user gathering excess access over time",[("A server running slowly","This is unrelated."),("A virus spreading","This is unrelated."),("A weak cipher","This is unrelated.")],
 "Regular access reviews catch it.")
B(I,"5.5","Which process periodically confirms users still need their access?",
 "Access recertification",[("Hardening","This secures configurations."),("Patching","This updates software."),("Baselining","This records a reference.")],
 "Managers recertify entitlements on a schedule.")
B(I,"5.5","What is the purpose of just-in-time privileged access?",
 "Grant elevated rights only for the time needed",[("Give admin rights permanently","This is the opposite."),("Disable logging","This is the opposite."),("Share admin accounts","This is poor practice.")],
 "It reduces standing privilege.")
B(I,"5.6","Which protocol is commonly used to query a directory service?",
 "LDAP",[("SMTP","This is mail."),("NTP","This is time."),("SNMP","This is management.")],
 "LDAP queries directories such as Active Directory.")
B(I,"5.6","Which AAA protocol encrypts the entire payload and separates authentication from authorisation?",
 "TACACS+",[("RADIUS","This encrypts only the password."),("LDAP","This is a directory protocol."),("Kerberos","This uses tickets.")],
 "TACACS+ is often used for device administration.")
B(I,"5.6","Which approach lets users sign in once to reach many systems?",
 "Single sign-on",[("Multifactor authentication","This adds factors."),("Password rotation","This changes passwords."),("Job rotation","This moves staff.")],
 "SSO improves usability but concentrates risk.")
# ---- Domain 6
B(T,"6.1","Which test simulates an attack, with the tester knowing nothing about the target?",
 "Black box test",[("White box test","The tester has full knowledge."),("Gray box test","The tester has partial knowledge."),("Static analysis","This reviews code.")],
 "Black box testing mirrors an external attacker.")
B(T,"6.1","What must be obtained before starting a penetration test?",
 "Written authorisation and scope",[("A root password","This is not required."),("Network diagrams only","These are optional."),("Public press approval","This is not required.")],
 "Rules of engagement protect both parties.")
B(T,"6.2","Which activity identifies known weaknesses without exploiting them?",
 "Vulnerability scanning",[("Penetration testing","This attempts exploitation."),("Red teaming","This simulates a real adversary."),("Incident response","This handles events.")],
 "Scanners find issues; pen tests prove exploitability.")
B(T,"6.2","Which review analyses source code without running it?",
 "Static analysis",[("Dynamic analysis","This runs the software."),("Fuzzing","This sends malformed input."),("Load testing","This tests capacity.")],
 "SAST finds flaws early.")
B(T,"6.2","Which technique feeds random or malformed input to find crashes and flaws?",
 "Fuzzing",[("Static analysis","This does not run the code."),("Code signing","This proves origin."),("Hashing","This verifies integrity.")],
 "Fuzzers reveal unhandled input conditions.")
B(T,"6.2","Which test checks that a change did not break existing functions?",
 "Regression testing",[("Penetration testing","This tests security."),("Load testing","This tests capacity."),("Acceptance testing","This validates requirements.")],
 "Regression tests run after changes.")
B(T,"6.2","Which team role defends in an exercise where attackers and defenders are separate?",
 "Blue team",[("Red team","This attacks."),("White team","This referees."),("Purple team","This combines both.")],
 "Blue teams detect and respond.")
B(T,"6.3","What does a key performance indicator in security show?",
 "Process performance against targets",[("The full source code","This is unrelated."),("Staff salaries","This is unrelated."),("The encryption key","This is unrelated.")],
 "KPIs and KRIs support management decisions.")
B(T,"6.3","Which activity checks that backups can actually be restored?",
 "Restore testing",[("Hash comparison only","This does not prove restoration."),("Log rotation","This is unrelated."),("Port scanning","This is unrelated.")],
 "An untested backup is an unproven backup.")
B(T,"6.4","Who should receive a penetration test report with technical detail?",
 "Technical staff and management",[("The public","Reports are confidential."),("Competitors","Reports are confidential."),("No one","They must be acted on.")],
 "Reports are tailored for each audience.")
B(T,"6.5","What distinguishes an internal audit from an external audit?",
 "It is carried out by the organisation's own staff",[("It is always legally required","This is not so."),("It cannot find faults","It can."),("It uses no standards","It uses standards.")],
 "External audits offer more independence.")
B(T,"6.5","Which report type covers controls over a service provider's systems and is restricted in distribution?",
 "SOC 2 Type II",[("SOC 3","This is a general-use summary."),("PCI scan","This is a different test."),("ISO guide","This is not a report.")],
 "Type II assesses design and operating effectiveness over time.")
B(T,"6.5","What does a SOC 2 Type I report assess?",
 "Control design at a point in time",[("Control operation over several months","This is Type II."),("Financial statements","This is not SOC 2."),("Network speed","This is not SOC 2.")],
 "Type I checks the design only.")
# ---- Domain 7
B(O,"7.1","What is the main purpose of a SIEM?",
 "Correlate logs to detect events",[("Encrypt disks","This is unrelated."),("Assign addresses","This is DHCP."),("Block spam","This is a mail filter.")],
 "A SIEM centralises logs and alerts.")
B(O,"7.2","Why should logs be sent to a separate, protected server?",
 "To stop attackers editing the evidence",[("To speed up the network","This is unrelated."),("To lower licence costs","This is unrelated."),("To avoid backups","This is unrelated.")],
 "Central logging preserves integrity.")
B(O,"7.2","Which time protocol must be consistent for log correlation?",
 "NTP",[("SNMP","This is for monitoring."),("SMTP","This is for mail."),("FTP","This is for file transfer.")],
 "Synchronised time aligns events across systems.")
B(O,"7.3","What is a configuration baseline?",
 "An approved reference configuration",[("A list of attackers","This is not the meaning."),("A vulnerability report","This is not the meaning."),("A backup tape","This is not the meaning.")],
 "Deviations are compared against the baseline.")
B(O,"7.3","Which practice builds systems from a known, repeatable image?",
 "Standardised build",[("Manual setup","This causes drift."),("Ad hoc changes","This causes drift."),("Shared accounts","This is poor practice.")],
 "Automation reduces drift.")
B(O,"7.4","Which principle restricts the time an administrator holds sensitive rights and logs their use?",
 "Privileged access management",[("Port mirroring","This copies traffic."),("Content filtering","This blocks content."),("Data masking","This hides values.")],
 "PAM vaults, rotates and records privileged credentials.")
B(O,"7.4","Two people must act together to perform a sensitive task. What is this?",
 "Dual control",[("Job rotation","This swaps roles."),("Least privilege","This limits rights."),("Mandatory vacation","This exposes fraud.")],
 "Split knowledge and dual control reduce abuse.")
B(O,"7.4","Rotating staff between positions helps to do what?",
 "Detect fraud and reduce dependency",[("Increase privilege","This is not the aim."),("Remove audits","This is not the aim."),("Slow work","This is not the aim.")],
 "Job rotation is a detective and administrative control.")
B(O,"7.5","Which RAID level mirrors data across two disks?",
 "RAID 1",[("RAID 0","This stripes without redundancy."),("RAID 5","This stripes with parity."),("RAID 6","This uses double parity.")],
 "RAID 1 duplicates every write.")
B(O,"7.5","Which backup type copies only data changed since the last full backup?",
 "Differential",[("Incremental","This copies changes since the last backup of any type."),("Full","This copies everything."),("Mirror","This keeps an exact copy.")],
 "Restore needs the full plus the latest differential.")
B(O,"7.5","Which backup type copies data changed since the last backup of any type?",
 "Incremental",[("Differential","This references the last full."),("Full","This copies everything."),("Snapshot only","This is not a backup type.")],
 "Restore needs the full plus every incremental.")
B(O,"7.6","What is the first step of the standard incident response lifecycle after preparation?",
 "Detection and analysis",[("Eradication","This comes later."),("Lessons learned","This is last."),("Recovery","This comes later.")],
 "NIST: preparation, detection and analysis, containment, eradication, recovery, post-incident.")
B(O,"7.6","Isolating an infected host from the network is part of which phase?",
 "Containment",[("Preparation","This is before an incident."),("Lessons learned","This is afterwards."),("Detection","This identifies the event.")],
 "Containment limits spread.")
B(O,"7.6","Which activity occurs after an incident to improve future response?",
 "Lessons learned review",[("Evidence destruction","This is improper."),("Disabling logs","This is improper."),("Ignoring root cause","This is poor practice.")],
 "A post-incident review feeds back into the plan.")
B(O,"7.7","Which tool can be run on endpoints to detect and respond to threats?",
 "EDR",[("DHCP","This assigns addresses."),("NTP","This syncs time."),("RAID","This is storage redundancy.")],
 "EDR collects telemetry and enables response actions.")
B(O,"7.7","What is a honeypot used for?",
 "Lure attackers to study them",[("Encrypt data","This is unrelated."),("Store backups","This is unrelated."),("Assign roles","This is unrelated.")],
 "Honeypots expose attacker tactics.")
B(O,"7.7","Which control compares file hashes to detect unauthorised changes?",
 "File integrity monitoring",[("Load balancing","This distributes traffic."),("Port knocking","This hides services."),("Tokenisation","This replaces data.")],
 "FIM alerts on changes to critical files.")
B(O,"7.8","Which score commonly rates the severity of a vulnerability?",
 "CVSS",[("EAL","This rates assurance."),("ALE","This is annual loss."),("MTTR","This is repair time.")],
 "CVSS ranges from 0.0 to 10.0.")
B(O,"7.8","What is a zero-day vulnerability?",
 "A flaw with no vendor fix yet available",[("A flaw fixed last year","This is a known flaw."),("A flaw in old hardware only","This is not the definition."),("A flaw with a public patch","A patch exists then.")],
 "Defenders have had zero days to respond.")
B(O,"7.8","Why test patches before wide deployment?",
 "To catch problems that disrupt service",[("To avoid patching","This is not the aim."),("To delay all fixes","This is not the aim."),("To remove logging","This is not the aim.")],
 "Patching should be tested, staged and rolled back if needed.")
B(O,"7.9","Which body reviews and approves changes to production?",
 "Change advisory board",[("Help desk","This logs tickets."),("Backup team","This runs backups."),("Audit committee","This oversees audit.")],
 "Formal change control reduces outages.")
B(O,"7.9","Why must every change have a rollback plan?",
 "To restore service if the change fails",[("To avoid approvals","This is wrong."),("To hide changes","This is wrong."),("To skip testing","This is wrong.")],
 "Rollback limits the impact of failed changes.")
B(O,"7.10","Which recovery site has hardware and data ready and can take over almost at once?",
 "Hot site",[("Cold site","This has space only."),("Warm site","This needs data restored."),("Mobile site","This is a movable unit.")],
 "Hot sites cost the most.")
B(O,"7.10","Which recovery site offers only space, power and cooling?",
 "Cold site",[("Hot site","This is fully ready."),("Warm site","This has equipment."),("Mirror site","This duplicates systems.")],
 "Cold sites are cheapest but slowest.")
B(O,"7.10","Which clustering approach shares load across active nodes for availability?",
 "Active-active",[("Active-passive","One node stands by."),("Cold standby","Nothing is running."),("Single server","This has no redundancy.")],
 "Active-active uses all nodes in service.")
B(O,"7.11","What is the main aim of a disaster recovery plan?",
 "Restore IT services after a disruption",[("Increase profit","This is not its aim."),("Replace the security policy","This is not its aim."),("Train auditors","This is not its aim.")],
 "DR focuses on technology recovery; BCP is broader.")
B(O,"7.12","Which DR test walks through the plan in a meeting without using systems?",
 "Tabletop exercise",[("Full interruption test","This stops production."),("Parallel test","This runs alternate systems."),("Simulation with failover","This activates systems.")],
 "Tabletops are low risk and low cost.")
B(O,"7.12","Which DR test carries the highest risk to production?",
 "Full interruption",[("Checklist review","This is low risk."),("Tabletop","This is low risk."),("Walkthrough","This is low risk.")],
 "It shuts down the primary site.")
B(O,"7.13","What is the broader scope compared with a DR plan?",
 "Business continuity plan",[("Incident plan","This is narrower."),("Backup schedule","This is narrower."),("Patch plan","This is narrower.")],
 "BCP covers people, process and facilities as well as IT.")
B(O,"7.14","Which lighting and fencing approach discourages intruders?",
 "Environmental design (CPTED)",[("Network segmentation","This is logical."),("Data masking","This hides values."),("Hashing","This verifies integrity.")],
 "CPTED uses design to deter crime.")
B(O,"7.14","Which fence height generally deters casual intruders and slows determined ones?",
 "Eight feet with barbed wire",[("Three feet","This is a casual deterrent."),("Six feet","This is a casual deterrent."),("Four feet","This is a casual deterrent.")],
 "Taller fencing with top guards slows determined intruders.")
B(O,"7.15","Which is the highest priority in any emergency?",
 "Human safety",[("Server recovery","This follows safety."),("Evidence capture","This follows safety."),("Public statements","This follows safety.")],
 "People are always protected first.")
B(O,"7.15","What is a duress code or alarm used for?",
 "Silently signal a person is under threat",[("Reset a password","This is not the use."),("Log a visitor","This is not the use."),("Lock a screen","This is not the use.")],
 "Duress signals alert security without alerting an attacker.")
# ---- Domain 8
B(D,"8.1","Which SDLC approach uses short iterations and continuous feedback?",
 "Agile",[("Waterfall","This is sequential."),("Big bang","This is a single release."),("Spiral only","This is risk-driven.")],
 "Security must be built into each sprint.")
B(D,"8.1","Which approach integrates security throughout development and operations?",
 "DevSecOps",[("Waterfall","This is sequential."),("Shadow IT","This is unapproved use."),("Sandboxing","This isolates code.")],
 "DevSecOps automates security in pipelines.")
B(D,"8.1","At what SDLC phase should security requirements be defined?",
 "Requirements phase",[("After release","This is too late."),("During disposal","This is too late."),("Only at testing","This is too late.")],
 "Early security work is cheaper than late fixes.")
B(D,"8.1","Which maturity model rates how well an organisation's processes are managed and improved?",
 "CMMI",[("STRIDE","This is threat modelling."),("CVSS","This scores vulnerabilities."),("TLS","This secures traffic.")],
 "CMMI levels run from initial to optimising.")
B(D,"8.2","What is the purpose of version control?",
 "Track and manage changes to code",[("Encrypt code","This is not its purpose."),("Compile code","This is not its purpose."),("Scan ports","This is not its purpose.")],
 "It supports review, rollback and accountability.")
B(D,"8.2","Which practice scans dependencies for known vulnerable components?",
 "Software composition analysis",[("Fuzz testing","This sends malformed input."),("Load testing","This tests capacity."),("Penetration testing","This simulates attack.")],
 "SCA identifies vulnerable open source libraries.")
B(D,"8.2","What is an SBOM?",
 "A list of a product's components",[("A backup schedule","This is not its meaning."),("A firewall ruleset","This is not its meaning."),("An audit report","This is not its meaning.")],
 "Software bills of materials aid supply chain visibility.")
B(D,"8.2","Which security principle applies to a CI/CD pipeline's service accounts?",
 "Least privilege",[("Shared credentials","This is poor practice."),("Permanent admin","This is poor practice."),("Open access","This is poor practice.")],
 "Pipelines are high-value attack targets.")
B(D,"8.3","Which testing runs against a running application from outside?",
 "Dynamic application security testing",[("Static analysis","This inspects source."),("Code review","This reads code."),("Unit testing","This tests units.")],
 "DAST finds runtime and configuration flaws.")
B(D,"8.3","What does a code review aim to do?",
 "Find defects and flaws before release",[("Increase code size","This is not the aim."),("Replace testing","This is not the aim."),("Hide bugs","This is not the aim.")],
 "Peer review improves quality and security.")
B(D,"8.4","What should be assessed before adopting commercial software?",
 "Its security and the vendor's practices",[("Only its colour scheme","This is irrelevant."),("Only the price","This is not enough."),("Only its popularity","This is not enough.")],
 "Acquired software can introduce risk.")
B(D,"8.4","What is software escrow used for?",
 "Keep source code if the vendor fails",[("Encrypt licences","This is not its purpose."),("Run tests","This is not its purpose."),("Hide code","This is not its purpose.")],
 "A third party holds the code for release on trigger events.")
B(D,"8.5","Which flaw lets attackers inject SQL through unsanitised input?",
 "SQL injection",[("Cross-site scripting","This injects scripts."),("Buffer overflow","This overruns memory."),("CSRF","This forges requests.")],
 "Use parameterised queries to prevent it.")
B(D,"8.5","What is the best defence against SQL injection?",
 "Parameterised queries",[("Longer passwords","This does not help."),("More logging","This does not prevent it."),("Faster servers","This does not help.")],
 "Prepared statements separate code from data.")
B(D,"8.5","Which attack runs attacker script in a victim's browser through a vulnerable site?",
 "Cross-site scripting",[("SQL injection","This targets databases."),("Directory traversal","This reads files."),("Race condition","This is a timing flaw.")],
 "Output encoding and CSP reduce XSS.")
B(D,"8.5","Which attack tricks a logged-in user's browser into sending an unwanted request?",
 "Cross-site request forgery",[("Cross-site scripting","This injects script."),("SQL injection","This targets databases."),("Session fixation","This forces a session ID.")],
 "Anti-CSRF tokens defend against it.")
B(D,"8.5","Which flaw occurs when a program writes beyond a buffer's boundary?",
 "Buffer overflow",[("Race condition","This is a timing issue."),("Memory leak","This wastes memory."),("Deadlock","This stalls processes.")],
 "Bounds checking prevents it.")
B(D,"8.5","What is a time-of-check to time-of-use (TOCTOU) flaw?",
 "A race between a check and its use",[("A weak cipher","This is not the meaning."),("A bad password","This is not the meaning."),("A DNS error","This is not the meaning.")],
 "State can change between the check and the action.")
B(D,"8.5","Which input handling approach is most secure?",
 "Validate against an allow list",[("Block known bad inputs only","Deny lists are incomplete."),("Trust client-side checks","These can be bypassed."),("Accept all and log","This permits attacks.")],
 "Allow lists define what is acceptable.")
B(D,"8.5","Where should input validation be enforced?",
 "On the server side",[("In the browser only","This can be bypassed."),("In comments","This does nothing."),("In the logs","This does nothing.")],
 "Client checks are for usability only.")
B(D,"8.5","Which API weakness lets users access other users' objects by changing an ID?",
 "Broken object level authorisation",[("Weak hashing","This is unrelated."),("Clickjacking","This tricks clicks."),("Directory listing","This reveals files.")],
 "Every request must check the caller's rights.")
B(D,"8.5","Why should error messages shown to users avoid technical detail?",
 "They can help attackers",[("They slow the site","This is not the reason."),("They cost money","This is not the reason."),("They break logging","This is not the reason.")],
 "Log details internally and show generic messages.")
