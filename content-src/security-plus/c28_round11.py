"""Security+ round 11: the thinnest objectives by long-scenario count (awareness, compliance, assets, third parties, automation, GRC artifacts, AI threats, recovery, IAM, audit, vulnerability management, data protection, actors, IR, investigation). Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"

# ---- 5.6 Security awareness
S(G,"5.6","A phishing simulation shows that 30 percent of the finance team clicked a fake invoice link. The security manager wants the approach MOST likely to lower that rate over the coming months. Which is BEST?",
 "Short, role-specific training soon after the failure, repeated regularly",["One long annual video for the whole company|Infrequent generic training fades quickly.","Disciplinary action for every click|Punishment discourages reporting and teaches little.","Blocking all external email for finance|Disproportionate and not a training measure."],
 "Awareness works best when it is frequent, targeted at the role and delivered close to the mistake.")
S(G,"5.6","A new accounts-payable clerk receives an urgent call from someone claiming to be the CFO and demanding a wire transfer today. The company wants the clerk to act correctly. Which awareness measure BEST supports that?",
 "A clear procedure to verify such requests out of band and report them",["A rule to always follow executive requests quickly|Obeying without checking enables fraud.","A ban on answering the phone|Impractical and it does not teach verification.","A longer password length policy|It does not address social engineering."],
 "Staff need a simple, known way to verify unusual requests through another channel and to report them.")
S(G,"5.6","The security team wants to know whether its awareness program changes behaviour, not just attendance. Which measurement is MOST useful?",
 "Report and click rates on simulated phishing over time",["The percentage of staff who finished the course|Completion shows attendance, not behaviour.","The number of slides in the course|It says nothing about outcomes.","The count of firewall rules deployed|It is unrelated to staff behaviour."],
 "Behavioural metrics such as how many users report or click show whether training works.")
S(G,"5.6","An employee notices a colleague copying a large number of customer records to a personal USB drive late in the evening. According to good awareness practice, what should the employee do FIRST?",
 "Report it through the defined security reporting channel",["Confront the colleague privately|It may tip them off and spoil any investigation.","Delete the files from the drive|It could destroy evidence.","Ignore it unless the data leaves the building|Suspicious behaviour should be reported promptly."],
 "Staff should report suspicious activity and leave investigation to the people authorized to do it.")
# ---- 5.4 Compliance
S(G,"5.4","A retailer that stores and processes payment card data is told by its acquiring bank that it must prove compliance with a security standard every year. Which standard MOST likely applies?",
 "PCI DSS",["HIPAA|It covers protected health information.","SOX|It covers financial reporting controls at public companies.","FERPA|It covers student education records."],
 "PCI DSS is the industry standard for organizations that handle payment card data.")
S(G,"5.4","A customer in Europe asks a company to erase all personal data it holds about them, and the company must reply within a legal deadline. Which regulation MOST likely gives the customer this right?",
 "GDPR",["PCI DSS|It is an industry standard for card data, not a privacy right to erasure.","SOX|It deals with financial reporting.","HIPAA|It applies to US health information."],
 "The GDPR gives individuals rights over their personal data, including erasure in many cases.")
S(G,"5.4","A company discovers that customer records are stored in a data centre in a country whose law restricts the transfer of personal data across its borders. Which concept BEST describes the compliance concern?",
 "Data sovereignty",["Data masking|It hides values but does not decide where data may live.","Data retention|It concerns how long data is kept.","Tokenization|It replaces values with tokens and is not about location law."],
 "Data sovereignty means data is subject to the laws of the country where it is stored.")
S(G,"5.4","After a confirmed breach of personal data, a company must tell the regulator and the affected individuals within a legal timeframe. Which obligation is the company meeting?",
 "Breach notification requirements",["Data minimisation|It means collecting only what is needed.","Right to data portability|It lets people move data, not report breaches.","Change management|It controls how changes are approved."],
 "Many laws require organizations to notify regulators and affected people after a breach.")
# ---- 4.2 Asset management
S(O,"4.2","A company retires 200 laptops that held customer data and plans to donate them. Which action BEST ensures the data cannot be recovered?",
 "A verified secure wipe or cryptographic erase, then record it",["Delete the user folders and empty the recycle bin|The data remains recoverable.","Run a quick format only|A quick format leaves data on the disk.","Remove the asset tags before donating|It does nothing to the data."],
 "Sanitisation must make data unrecoverable and be documented before devices leave your control.")
S(O,"4.2","Auditors find that the company cannot say which servers exist or who owns them. Which practice would BEST fix this?",
 "Keep an asset inventory with a named owner for each asset",["Buy additional servers for redundancy|It does not address visibility.","Switch off the network scanners|It reduces visibility further.","Publish a new acceptable use policy only|It does not track assets."],
 "You cannot protect what you do not know about, so an inventory with owners is the foundation.")
S(O,"4.2","A failed hard drive from a decommissioned server held highly sensitive data and cannot be wiped. Which method BEST handles its disposal?",
 "Physical destruction with a certificate of destruction",["Return it to the vendor without sanitising|The data could be exposed.","Store it in an unlocked cabinet|It stays accessible to anyone.","Recycle it with general electronic waste|The data is still recoverable."],
 "When media cannot be wiped, destroy it physically and keep evidence that you did.")
S(O,"4.2","A company records each device from purchase through assignment, location changes and final disposal. Which process is this?",
 "Asset lifecycle management",["Change management|It approves modifications to systems.","Penetration testing|It tests defences by simulating attacks.","Data tokenization|It substitutes sensitive values."],
 "Tracking assets through their whole lifecycle keeps ownership and disposal accountable.")
# ---- 5.3 Third-party risk
S(G,"5.3","A company plans to give a new cloud vendor access to customer data. Before signing the contract, which activity BEST reduces third-party risk?",
 "Perform vendor due diligence, including a security assessment",["Sign the standard contract without review|Risks would go unchecked.","Share the data first and assess later|Exposure happens before any check.","Rely on the vendor marketing materials|They are not independent evidence."],
 "Due diligence and assessment before onboarding find weaknesses while you still have leverage.")
S(G,"5.3","A contract states that a vendor must keep a service available 99.9 percent of the time and defines penalties when it does not. Which document is this?",
 "A service level agreement",["A non-disclosure agreement|It protects confidential information.","A memorandum of understanding|It states intent and is usually not binding.","An acceptable use policy|It sets rules for users."],
 "An SLA defines measurable service levels and the consequences of missing them.")
S(G,"5.3","A vendor suffers a breach that exposes the company's data. Which contract term would MOST help the company respond quickly?",
 "A breach notification deadline clause",["A logo usage clause|It does not help response.","A payment schedule clause|It concerns billing.","An office hours clause|It has no bearing on incidents."],
 "Requiring prompt notification lets the company start its own response and legal duties on time.")
S(G,"5.3","A company wants the contractual ability to inspect a supplier's security controls on a regular basis. Which clause provides this?",
 "A right to audit clause",["An indemnification clause|It covers compensation for losses.","A non-compete clause|It limits competing business.","A force majeure clause|It excuses failure after extraordinary events."],
 "A right to audit clause lets the customer verify the supplier's controls.")
S(G,"5.3","A software supplier's update server is compromised and customers receive a malicious update signed with the real certificate. Which risk does this BEST illustrate?",
 "Supply chain compromise",["A watering hole attack|It targets sites a group visits.","A distributed denial of service|It floods a service.","An on-path attack|It intercepts traffic in transit."],
 "Trusted vendors can become the delivery route, so supplier security affects your own.")
# ---- 4.6 Automation and orchestration
S(O,"4.6","A SOC wants to disable a user account and isolate the endpoint automatically when a high-confidence credential theft alert fires. Which approach BEST enables this?",
 "A SOAR playbook",["A weekly manual review|It is too slow for a live alert.","A printed runbook only|It still depends on a person acting in time.","A vulnerability scan|It finds weaknesses, not respond to alerts."],
 "Security orchestration, automation and response runs defined steps across tools in seconds.")
S(O,"4.6","Developers deploy servers and networks from version-controlled templates so every environment is built the same way. Which concept is this?",
 "Infrastructure as code",["Shadow IT|It is unapproved technology use.","An air gap|It isolates a network physically.","Tokenization|It replaces sensitive values."],
 "Infrastructure as code makes builds repeatable, reviewable and auditable.")
S(O,"4.6","A team automates account provisioning and deprovisioning when employees join or leave. What is the MOST important security benefit?",
 "Faster, consistent removal of access, reducing orphaned accounts",["It removes the need for access reviews|Reviews are still required.","It guarantees no insider threats|Insiders can still misuse access.","It removes the need for MFA|Authentication still matters."],
 "Automation closes the gap that leaves accounts active after people leave.")
S(O,"4.6","An automation script contains the administrator password in plain text and is stored in a shared repository. What is the BEST fix?",
 "Keep the secret in a secrets manager and fetch it at run time",["Rename the variable in the script|The password is still exposed.","Make the repository private but leave the password in code|It remains in plain text and in history.","Compress the script file|Compression does not protect secrets."],
 "Secrets belong in a managed store with access control, not in code.")
S(O,"4.6","A new automated rule blocks traffic from addresses on a threat feed and begins blocking legitimate partner systems. Which risk of automation does this show?",
 "False positives disrupting business operations",["A false negative missing a real attack|Here legitimate traffic was blocked.","Higher licence costs|It is not what happened.","Slower log collection|It is unrelated to blocking."],
 "Automation acts at speed, so bad input or rules can cause outages unless it is tested and monitored.")
# ---- 5.1 GRC artifacts
S(G,"5.1","A security team has a document that mandates full disk encryption on laptops. Another document lists the exact steps to turn it on for each laptop model. Which document gives the step-by-step instructions?",
 "A procedure",["A policy|It states high-level management intent.","A standard|It sets specific mandatory requirements, not steps.","A guideline|It offers optional advice."],
 "Procedures are the detailed steps that carry out policies and standards.")
S(G,"5.1","A document recommends, but does not require, that teams use a password manager. Which type of document is this?",
 "A guideline",["A policy|It would be mandatory.","A standard|It would set mandatory requirements.","A procedure|It would give steps."],
 "Guidelines are recommendations; policies, standards and procedures are mandatory in their own way.")
S(G,"5.1","An organization needs a document that describes who to contact and what to do, in order, when a ransomware event occurs. Which artifact is this?",
 "An incident response plan",["An acceptable use policy|It defines permitted use of systems.","A data classification policy|It labels data sensitivity.","A change management policy|It controls how changes are made."],
 "The incident response plan defines roles, contacts and steps for handling incidents.")
S(G,"5.1","Executives want a high-level statement that mandates information security and assigns responsibility. Which document BEST meets this need?",
 "An information security policy",["A procedure|It is too detailed.","A guideline|It is optional advice.","A runbook|It gives operational steps."],
 "A policy states management intent and authority; other documents implement it.")
# ---- 2.6 AI threats
S(T,"2.6","A spam filter is retrained regularly on user-reported messages. An attacker submits thousands of spam messages labelled as legitimate so that the retrained model lets their spam through. Which attack is this?",
 "Data poisoning",["Model inversion|It tries to recover training data from a model.","Prompt injection|It manipulates inputs at inference time.","A denial of service|It exhausts resources rather than skewing training."],
 "Poisoning corrupts the training data so the model learns the wrong behaviour.")
S(T,"2.6","A support chatbot connected to an internal knowledge base summarises a web page. A hidden instruction on that page makes it reveal private internal notes. Which attack is this?",
 "Indirect prompt injection",["SQL injection|It targets database queries.","Cross-site scripting|It runs script in a browser.","Data poisoning|It happens at the training stage."],
 "Instructions hidden in content the model reads can hijack its behaviour.")
S(T,"2.6","Employees paste confidential source code into a public AI chatbot to get debugging help. Which risk BEST describes this?",
 "Data leakage to a third-party AI service",["Model poisoning|It concerns training data integrity.","Hardware tampering|It involves physical modification.","A buffer overflow|It is a memory flaw in software."],
 "Anything pasted into an external AI service may be stored or used outside your control.")
S(T,"2.6","A company approves vendor payments using an AI model's output without review, and the model invents a vendor that does not exist. Which control BEST reduces this risk?",
 "Human review of the model output",["Give the model more permissions|It would increase impact.","Disable logging of the model|It removes the ability to investigate.","Retrain it once a year|It does not stop invented output."],
 "AI output should be validated and sensitive decisions need human oversight.")
# ---- 3.4 Resilience and recovery
S(A,"3.4","A hospital needs a recovery site that can take over within minutes using current data after a disaster. Which site type is BEST?",
 "A hot site",["A cold site|It is empty space and takes days to bring up.","A warm site|It is partly equipped and takes hours.","An offsite tape vault|It stores data but does not run services."],
 "A hot site is fully equipped and kept current for a near-immediate switchover.")
S(A,"3.4","A backup strategy copies everything that has changed since the last FULL backup each night. Which backup type is this?",
 "Differential backup",["Incremental backup|It copies changes since the last backup of any kind.","Full backup|It copies all data each time.","Mirror backup|It keeps a live copy without versions."],
 "Differential backups grow each day but need only the full backup plus the latest differential to restore.")
S(A,"3.4","A business can tolerate losing at most four hours of data after a failure. Which backup schedule BEST meets this recovery point objective?",
 "Backups at least every four hours",["Daily backups|Up to 24 hours of data could be lost.","Weekly backups|Up to a week of data could be lost.","Monthly backups|Far too infrequent for this target."],
 "The recovery point objective sets how much data loss is acceptable, which drives backup frequency.")
S(A,"3.4","A company wants to test its disaster recovery plan by having the team walk through the steps in a meeting without touching production systems. Which test is this?",
 "A tabletop exercise",["A full failover test|It actually switches systems to the recovery site.","A parallel processing test|It runs the recovery site alongside production.","A penetration test|It simulates attacks on defences."],
 "Tabletop exercises discuss the plan step by step with no operational impact.")
S(A,"3.4","A company keeps three copies of its data on two different media types, with one copy stored offsite. Which backup rule is this?",
 "The 3-2-1 rule",["The 1-2-3 rule|It is not a recognised backup rule.","The 2-1-0 rule|It is not the usual name for this practice.","The 5-4-3 rule|It is a networking design guideline."],
 "3-2-1 means three copies, two media types and one offsite copy.")
# ---- 4.5 IAM
S(O,"4.5","A company wants employees to sign in once and reach many cloud applications without separate passwords for each. Which approach BEST provides this?",
 "Single sign-on using federation such as SAML or OIDC",["Reusing one password in every app|It spreads one weak point.","Shared accounts for each application|They destroy accountability.","Local accounts in every application|They require separate credentials."],
 "Federated SSO lets a trusted identity provider authenticate users to many services.")
S(O,"4.5","An employee changes departments and keeps access from the old role, slowly gathering excess permissions. Which practice BEST prevents this?",
 "Regular access reviews with least privilege",["Granting broad roles by default|It increases excess access.","Disabling audit logging|It hides the problem.","Sharing one administrator account|It removes accountability."],
 "Reviewing access and enforcing least privilege removes permissions that are no longer needed.")
S(O,"4.5","A user receives repeated MFA push prompts at night and eventually approves one by mistake, letting an attacker in. Which attack is this?",
 "MFA fatigue (push bombing)",["Pass-the-hash|It reuses captured password hashes.","A rainbow table attack|It cracks hashes offline.","Credential stuffing|It tries leaked credentials against services."],
 "Attackers flood the user with prompts hoping for an approval out of annoyance.")
S(O,"4.5","A company needs access decisions to depend on attributes such as department, device state and time of day. Which access control model BEST fits?",
 "Attribute-based access control",["Discretionary access control|The owner of the resource decides.","Mandatory access control|Labels and clearances decide.","Role-based access control|Job role alone decides."],
 "ABAC evaluates attributes of the user, resource and context to make a decision.")
S(O,"4.5","A contractor will work on a project for three months. Which practice BEST ensures the contractor's access does not linger afterwards?",
 "A time-bound account with automatic expiry",["A permanent account with a note to remove it later|It relies on someone remembering.","A shared account with the project team|It destroys accountability.","A copy of an employee's credentials|It breaks accountability and policy."],
 "Time-bound access removes itself without relying on manual clean-up.")
# ---- 5.5 Audit and assessment
S(G,"5.5","A company hires a firm to test its network. The firm is given network diagrams and a set of credentials in advance. Which type of penetration test is this?",
 "A known-environment test",["An unknown-environment test|The testers would receive no information.","A passive reconnaissance exercise|It would not involve active testing.","A tabletop exercise|It is a discussion, not a technical test."],
 "Known-environment (white box) testing gives testers full information to test in depth.")
S(G,"5.5","A company wants an independent assessment of its controls against a recognised framework to share with customers. Which is BEST?",
 "An external audit or attestation report",["A self-assessment only|It is not independent.","An internal vulnerability scan|It is not an independent attestation.","A tabletop exercise|It rehearses response and does not attest to controls."],
 "Customers place more trust in an independent auditor's report than in a self-assessment.")
S(G,"5.5","Before a penetration test begins, which document defines the scope and the actions testers are allowed to take?",
 "The rules of engagement",["A business impact analysis|It studies the effect of outages.","A service level agreement|It defines service levels.","An acceptable use policy|It sets user behaviour rules."],
 "Rules of engagement set scope, limits and authorization for testing.")
S(G,"5.5","After a penetration test, which part of the report is MOST useful for management to decide what to fix first?",
 "Findings ranked by risk with remediation recommendations",["A list of tools the testers used|It does not guide priorities.","The testers' travel expenses|It is not relevant to risk.","A copy of the scope email|It does not describe findings."],
 "Risk-ranked findings with clear recommendations drive remediation priorities.")
# ---- 4.3 Vulnerability management
S(O,"4.3","A scan reports a critical flaw on an internal server that hosts nothing sensitive and a medium flaw on an internet-facing payment server. Which approach BEST guides patch priority?",
 "Risk-based prioritisation using exposure, exploitability and asset value",["Use the CVSS score alone|It ignores exposure and asset value.","Patch in alphabetical order of hostnames|It has nothing to do with risk.","Patch whatever the vendor announces first|It ignores your environment."],
 "Context such as exposure and asset value should adjust the raw severity score.")
S(O,"4.3","A scan flags a vulnerability, but manual checks show the installed version is not affected. What is this result?",
 "A false positive",["A false negative|That means a real flaw was missed.","A true positive|The flaw is not actually present.","A zero-day|That is an unpatched, unknown flaw."],
 "A false positive reports a problem that does not exist.")
S(O,"4.3","A legacy device cannot be patched. Which action BEST documents and manages the resulting risk?",
 "A documented risk exception and owner",["Ignore the finding|The risk stays unmanaged.","Remove it from the scan scope|It hides the risk.","Mark the scan as a false positive|It is a real finding."],
 "Accepted risk should be documented, owned, controlled and reviewed.")
S(O,"4.3","A team wants the MOST accurate view of missing patches on its servers. Which scan type BEST provides this?",
 "A credentialed scan",["A non-credentialed scan|It sees only what is visible from outside.","A passive packet capture|It does not inspect patch levels.","A port scan only|It lists open ports, not patches."],
 "Logging in with credentials lets the scanner inspect installed software and patches directly.")
# ---- 3.3 Data protection
S(A,"3.3","A support portal must show agents only the last four digits of a card number while the full number stays stored securely. Which technique does this?",
 "Masking",["Hashing|It is irreversible and used to verify values.","Salting|It adds random data to hashes.","Compression|It shrinks data and does not hide it."],
 "Masking hides part of a value for display while the original remains protected elsewhere.")
S(A,"3.3","A payment processor replaces card numbers with random values and keeps the mapping in a tightly secured vault. Which technique is this?",
 "Tokenization",["Obfuscation|It makes data hard to read but is not a vaulted substitution.","Steganography|It hides data inside other files.","Salting|It protects hashes from precomputed attacks."],
 "Tokenization substitutes sensitive data with tokens that are meaningless without the vault.")
S(A,"3.3","A laptop holding sensitive files is stolen from a car. Which control BEST protects the data at rest?",
 "Full-disk encryption",["A host firewall|It filters network traffic.","Antivirus software|It detects malware.","A screen lock|It can be bypassed by removing the disk."],
 "Full-disk encryption keeps data unreadable without the key even if the disk is removed.")
S(A,"3.3","A data loss prevention gateway blocks outgoing emails that contain card numbers. Which data state does it PRIMARILY protect?",
 "Data in transit",["Data at rest|It protects stored data.","Data in use|It protects data being processed.","Data at the archive stage|It is not a data state."],
 "Mail gateway DLP inspects data as it moves across the network.")
# ---- 2.1 Threat and vulnerability characteristics
S(T,"2.1","A SOC subscribes to a feed that lists malicious IP addresses and file hashes shared by industry peers. Which type of resource is this?",
 "Threat intelligence indicators of compromise",["A vulnerability scan report|It describes weaknesses in your systems.","A penetration test report|It describes test findings.","A business impact analysis|It describes the effect of outages."],
 "Indicator feeds share observable signs of attacks so defenders can detect them.")
S(T,"2.1","An analyst must judge which vulnerability is MOST likely to be exploited soon. Which factor is MOST relevant?",
 "A working public exploit exists and the system is exposed",["The vulnerability was found on a Monday|The day has no bearing.","The name of the software vendor is long|It is irrelevant.","The report has many pages|It says nothing about likelihood."],
 "Available exploit code plus exposure raises the likelihood of exploitation.")
S(T,"2.1","A security analyst reads public news, social media and code repositories to learn about a target organization before any contact. Which type of intelligence gathering is this?",
 "Open-source intelligence",["Human intelligence|It involves contact with people.","Signals intelligence|It involves intercepting communications.","Network scanning|It sends traffic to the target."],
 "OSINT uses publicly available sources and does not touch the target.")
# ---- 2.2 Threat actors
S(T,"2.2","A group defaces a company's website with political slogans to protest its business practices. Which actor and motivation BEST fit?",
 "A hacktivist with an ideological motivation",["A nation-state seeking espionage|It would act covertly for intelligence.","Organised crime seeking profit|It would seek money.","An insider seeking revenge|The group is external."],
 "Hacktivists attack for political or social causes.")
S(T,"2.2","A well-funded team keeps quiet long-term access to a defence contractor and steals design documents over several years. Which actor is MOST likely?",
 "A nation-state advanced persistent threat",["A script kiddie|They lack resources for long campaigns.","A hacktivist|They seek publicity, not quiet access.","An opportunistic criminal|They seek quick profit."],
 "Long-term stealthy campaigns against strategic targets point to state-sponsored actors.")
S(T,"2.2","An administrator who was passed over for promotion deletes a set of production databases before leaving. Which actor is this?",
 "A malicious insider",["A nation-state|There is no sign of state sponsorship.","An unskilled attacker|The person has legitimate access.","A hacktivist|There is no political cause."],
 "Insiders with access and a grievance can do great damage.")
S(T,"2.2","A low-skill individual uses a downloaded tool to deface several websites for bragging rights. Which actor BEST describes this person?",
 "An unskilled attacker",["A nation-state|The activity is not strategic.","An organised criminal group|There is no profit motive.","A malicious insider|The person has no internal access."],
 "Unskilled attackers rely on ready-made tools and seek recognition.")
# ---- 4.7 Incident response
S(O,"4.7","An analyst confirms that ransomware is spreading across file servers. According to the incident response process, which action should come FIRST?",
 "Contain by isolating affected systems from the network",["Restore everything from backup immediately|It could reinfect the systems while the threat is still active.","Wipe all servers|It destroys evidence.","Write the lessons learned report|It is the final phase."],
 "Containment limits the spread before eradication and recovery.")
S(O,"4.7","After an incident is closed, the team meets to review what worked, what failed and what to change. Which phase is this?",
 "Lessons learned",["Preparation|It happens before incidents.","Detection|It finds incidents.","Eradication|It removes the cause."],
 "The lessons learned review improves the plan and controls for next time.")
S(O,"4.7","During a night-time incident nobody knew whom to call or who could approve taking a server offline, because no contact list or escalation path existed. Which incident response phase would have prevented this confusion?",
 "Preparation",["Containment|It limits an active incident and presupposes the team is ready.","Eradication|It removes the cause after containment.","Recovery|It restores service after the threat is gone."],
 "Preparation builds the plan, contacts and authority before an incident occurs.")
S(O,"4.7","An analyst sees a user account logging in from two countries within ten minutes. Which step BEST fits the analysis phase?",
 "Correlate logs to confirm a compromise",["Reimage every laptop in the company|It is excessive and premature.","Close the incident without review|It skips analysis.","Delete the logs to save space|It destroys evidence."],
 "Analysis confirms whether an alert is a real incident and how big it is.")
# ---- 4.8 Investigation data
S(O,"4.8","An investigator needs to show that a disk image has not changed since it was collected. Which action BEST provides this?",
 "Hash at collection, compare later",["Rename the image file|It proves nothing about content.","Compress the image|It does not show integrity.","Copy it to a shared drive|It increases exposure."],
 "Matching hash values show the data is unchanged.")
S(O,"4.8","On a running compromised server, which data should be captured FIRST according to the order of volatility?",
 "Memory contents",["The hard disk image|It is less volatile than memory.","Archived backups|They are the least volatile.","Printed reports|They are not volatile."],
 "The most volatile evidence disappears first, so it is collected first.")
S(O,"4.8","An investigator wants to know which user account authenticated to a Windows server and when. Which log source is MOST useful?",
 "The operating system security logs",["A web server access log for the intranet|It records web requests.","The DNS query log|It records name lookups.","The firewall NAT table|It records address translations."],
 "Authentication events are recorded in the system's security log.")
# ---- choose TWO / THREE
X(G,"5.6","Which TWO practices BEST reduce a company's phishing risk through awareness? Select TWO.",
 ["Simulated phishing campaigns with feedback","A simple way for staff to report suspicious email"],
 ["Hiding phishing results from staff|Feedback is what changes behaviour.","Turning off email filtering|It removes a control.","Requiring weekly password changes only|It does not address phishing."],
 "Practice with feedback and an easy reporting route turn awareness into action.")
X(G,"5.3","A company is onboarding a vendor that will process customer data. Which TWO contract provisions BEST reduce the company's risk? Select TWO.",
 ["A right to audit clause","A breach notification clause with a defined timeframe"],
 ["A clause letting the vendor change controls without notice|It removes oversight.","A requirement to display the company logo|It is irrelevant to risk.","A clause removing the service level agreement|It removes accountability."],
 "Audit rights and fast breach notice let the company verify controls and respond quickly.")
X(O,"4.6","Which TWO are genuine benefits of automating routine security response? Select TWO.",
 ["Faster and more consistent handling of routine alerts","Fewer manual errors in repetitive tasks"],
 ["It removes the need for any human oversight|People still review and tune automation.","It guarantees zero false positives|Rules can still misfire.","It removes the need for logging|Logs are still needed."],
 "Automation speeds and standardises routine work but still needs oversight.")
X(A,"3.4","A system must be restored within one hour after a failure. Which TWO measures BEST help meet that target? Select TWO.",
 ["A hot standby site with replicated data","Automated failover that is tested regularly"],
 ["Weekly tape backups stored offsite|Restores would take far too long.","A cold site with no equipment|Setup would take days.","An annual review of the policy|It does not restore service."],
 "Standby capacity and tested automation are what deliver short recovery times.")
X(O,"4.5","Which TWO controls BEST reduce the risk of orphaned accounts? Select TWO.",
 ["Automated deprovisioning tied to HR terminations","Periodic access recertification reviews"],
 ["Shared administrator passwords|They remove accountability.","A longer password expiry period|It does not remove accounts.","Disabling audit logs|It hides the problem."],
 "Tying accounts to HR events and reviewing access regularly keeps accounts current.")
X(O,"4.8","Which TWO actions BEST preserve forensic evidence from a seized laptop? Select TWO.",
 ["Create a forensic image and verify it with a hash","Document a chain of custody for every handoff"],
 ["Boot the laptop and browse files to look around|It alters the evidence.","Delete temporary files first to reduce clutter|It destroys evidence.","Give the original drive to the whole team to analyse|It breaks custody and risks changes."],
 "Imaging with a verified hash and a documented chain of custody keep evidence admissible.")
X(T,"2.6","Which TWO controls BEST reduce the risk of employees leaking confidential data to public AI tools? Select TWO.",
 ["An acceptable use rule that forbids confidential data in public AI tools","Data loss prevention controls or an approved enterprise AI service with data protections"],
 ["Allow unrestricted use because AI services are safe|The data leaves your control.","Turn off MFA for AI accounts|It weakens authentication.","Disable audit logs for AI use|It removes visibility."],
 "Policy plus technical controls or approved tools keep sensitive data inside protected boundaries.")
X(O,"4.3","Which TWO factors BEST help prioritise which vulnerability to patch first? Select TWO.",
 ["Whether the system is exposed to the internet","Whether a working exploit is known to exist"],
 ["Only the CVSS base score|It ignores context.","How long ago the scanner was purchased|It is irrelevant to risk.","The number of users who logged in last week|It does not describe exposure or exploitability."],
 "Exposure and exploit availability change the real risk of a flaw.")
