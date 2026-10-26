from qlib import Q
G="Governance"
# ---------- 5.1 GRC artifacts ----------
Q(G,"5.1","Which document sets mandatory minimum requirements, such as a required password length, that support a policy?",
 "Standard",[("Guideline","A guideline is recommended but not mandatory."),("Playbook","A playbook gives response steps for a scenario."),("Charter","A charter authorises a team or project.")],
 "Standards define specific mandatory requirements; guidelines are advisory.")
Q(G,"5.1","Which document describes the step-by-step actions to complete a task, such as onboarding a new user account?",
 "Procedure",[("Policy","A policy states high-level intent."),("Standard","A standard states requirements, not steps."),("Risk register","A register tracks identified risks.")],
 "Procedures detail how to carry out a task consistently.")
Q(G,"5.1","Which document is advisory and offers recommended practices without being mandatory?",
 "Guideline",[("Policy","Policies are mandatory."),("Standard","Standards are mandatory."),("Regulation","Regulations are legally binding.")],
 "Guidelines suggest good practice and leave room for judgement.")
Q(G,"5.1","An employee must sign an acceptable use policy at onboarding. Why?",
 "To confirm they accept the rules for company systems",[("To grant them administrator access to systems","Signing a policy does not grant privileges."),("To encrypt their laptop","Signing does not encrypt."),("To replace the need for awareness training","Training is still needed.")],
 "Signed acknowledgement supports enforcement and accountability.")
Q(G,"5.1","Which artifact documents what must happen to data at the end of its useful life, including how long it is kept?",
 "Data retention and disposal policy",[("Business impact analysis","A BIA assesses disruption impact."),("Incident response plan","That is for handling incidents."),("Network diagram","That shows topology.")],
 "Retention policy sets storage periods and disposal methods, driven by legal and business needs.")
Q(G,"5.1","Which body of rules would a company follow when handling payment card data?",
 "PCI DSS",[("HIPAA","HIPAA covers protected health information in the United States."),("FERPA","FERPA covers student education records."),("SOX","Sarbanes-Oxley covers financial reporting.")],
 "PCI DSS is the industry standard for protecting cardholder data.")
# ---------- 5.2 Risk management ----------
Q(G,"5.2","An organisation decides to stop offering a risky online service entirely. Which risk treatment is this?",
 "Avoidance",[("Mitigation","Mitigation reduces the risk but continues the activity."),("Transference","Transference shifts the cost to another party."),("Acceptance","Acceptance proceeds with the risk as is.")],
 "Avoidance removes the activity that creates the risk.")
Q(G,"5.2","Management knowingly continues using an unpatched legacy system because the cost to replace it is too high and documents the decision. Which treatment is this?",
 "Risk acceptance",[("Risk avoidance","The activity is continued."),("Risk transference","No third party takes on the impact."),("Risk mitigation","No controls are added in the scenario.")],
 "Acceptance is a formal, documented decision to live with a risk within appetite.")
Q(G,"5.2","What does risk appetite describe?",
 "How much risk an organisation will pursue",[("The cost of a single security incident","That is impact or SLE."),("The number of incidents expected per year","That is ARO."),("The list of all known vulnerabilities","That is an inventory.")],
 "Appetite guides decisions on whether a risk is acceptable.")
Q(G,"5.2","After applying controls, the risk that remains is called:",
 "Residual risk",[("Inherent risk","Inherent risk exists before controls."),("Total risk","That is not the usual term for what remains."),("Transferred risk","That is the portion moved to another party.")],
 "Residual risk is what is left after treatment and must be compared to appetite.")
Q(G,"5.2","Which formula gives the annualised loss expectancy?",
 "Single loss expectancy multiplied by annualised rate of occurrence",[("Annualised rate of occurrence divided by single loss expectancy","That is not the formula."),("Asset value plus exposure factor","That does not give annual expectancy."),("Recovery time objective multiplied by recovery point objective","These are recovery metrics.")],
 "ALE = SLE x ARO, where SLE = asset value x exposure factor.")
Q(G,"5.2","An asset is worth $200,000 and an event would destroy 25% of it. What is the single loss expectancy?",
 "$50,000",[("$25,000","This applies 25% to $100,000."),("$100,000","This uses a 50% exposure factor."),("$200,000","This assumes total loss.")],
 "SLE = asset value x exposure factor = 200,000 x 0.25 = 50,000.")
Q(G,"5.2","A flood is expected once every four years. What is the annualised rate of occurrence (ARO)?",
 "0.25",[("4","That is the number of years between events."),("0.4","That is not 1/4."),("25","That is not 1/4.")],
 "ARO = 1 divided by the number of years between events = 0.25.")
Q(G,"5.2","Which tool records identified risks, their owners, ratings and treatment plans?",
 "Risk register",[("Asset inventory","That lists assets."),("Change log","That lists changes."),("Access control list","That lists permissions.")],
 "A risk register is the central record used to track and review risks over time.")
Q(G,"5.2","Which analysis type uses numerical values such as dollars and probabilities to estimate risk?",
 "Quantitative",[("Qualitative","Qualitative uses ratings such as high, medium and low."),("Heuristic","That relies on rules of thumb."),("Gap","That compares current state to target state.")],
 "Quantitative analysis supports cost-benefit comparisons of controls.")
Q(G,"5.2","A business impact analysis (BIA) is primarily used to identify:",
 "Critical functions and the effect of their disruption",[("Which employees need training","That is awareness planning."),("Which firewall rules are unused","That is a rule review."),("Which vendors have the best prices","That is procurement.")],
 "BIA determines priorities and recovery objectives such as RTO and RPO.")
# ---------- 5.3 Third-party risk ----------
Q(G,"5.3","Before sharing customer data with a new cloud vendor, which step best assesses the vendor's security?",
 "Review its audit reports and security questionnaire responses",[("Check how many followers it has on social media","That says nothing about security."),("Sign the contract and review controls later","That accepts risk before assessing it."),("Assume large companies are always secure","Size does not guarantee security.")],
 "Due diligence uses reports such as SOC 2, questionnaires and, where allowed, assessments.")
Q(G,"5.3","Which agreement defines the measurable service levels a vendor must meet, such as uptime?",
 "Service level agreement",[("Non-disclosure agreement","An NDA protects confidential information."),("Memorandum of understanding","An MOU states intent without detailed terms."),("Master service agreement","An MSA sets general terms; the SLA sets measurable levels.")],
 "SLAs specify performance targets and often remedies for missing them.")
Q(G,"5.3","Which document prevents a vendor from disclosing confidential information it learns during a project?",
 "Non-disclosure agreement",[("Service level agreement","That sets performance targets."),("Business partners agreement","That governs a partnership's business terms."),("Statement of work","That defines tasks and deliverables.")],
 "An NDA creates a legal duty of confidentiality.")
Q(G,"5.3","Why should the security team continue to monitor a vendor after onboarding?",
 "The vendor's security posture and risk can change over time",[("Contracts never need review","Contracts and risk change."),("Vendors cannot be breached once approved","Approved vendors can still be breached."),("Monitoring replaces the need for an SLA","Monitoring complements the SLA.")],
 "Ongoing monitoring catches new risks such as breaches or ownership changes.")
Q(G,"5.3","Before a penetration test begins, what document defines what may be tested, when and how?",
 "Rules of engagement",[("Acceptable use policy","That governs normal user behaviour."),("Disaster recovery plan","That covers restoring systems."),("Risk register","That tracks risks.")],
 "Rules of engagement set scope, timing, methods and escalation contacts.")
Q(G,"5.3","A vendor supplies software that contains an open-source library with a known critical flaw. Which control would have helped customers discover this?",
 "A software bill of materials",[("A guest Wi-Fi password","That does not list components."),("A data retention schedule","That does not list components."),("A visitor log","That does not list components.")],
 "An SBOM lists components so owners can match them to known vulnerabilities.")
# ---------- 5.4 Compliance ----------
Q(G,"5.4","Which regulation protects personal data of individuals in the European Union?",
 "GDPR",[("HIPAA","HIPAA covers US health information."),("SOX","SOX covers financial reporting controls."),("GLBA","GLBA covers US financial institutions' customer data.")],
 "The General Data Protection Regulation sets rules for processing personal data and breach notification.")
Q(G,"5.4","Which US law governs the privacy and security of protected health information?",
 "HIPAA",[("GDPR","GDPR is an EU regulation."),("PCI DSS","PCI DSS covers payment cards."),("FISMA","FISMA covers US federal information systems.")],
 "HIPAA sets safeguards for health information held by covered entities and their associates.")
Q(G,"5.4","What is a likely consequence of non-compliance with a data protection law?",
 "Fines, sanctions and reputational damage",[("Lower insurance premiums","Non-compliance usually raises risk."),("Automatic certification","Certification requires evidence of compliance."),("Reduced audit scope","Non-compliance usually increases scrutiny.")],
 "Penalties can include fines, legal action and loss of business.")
Q(G,"5.4","Which practice helps show regulators that an organisation follows required controls?",
 "Keeping evidence and documentation of controls and testing",[("Deleting audit records after each audit","That destroys proof."),("Sharing documentation publicly","That may expose sensitive information."),("Relying on verbal assurances","That is not verifiable.")],
 "Evidence supports attestations and audits.")
Q(G,"5.4","A person asks a company to delete the personal data it holds about them. Which privacy concept does this relate to?",
 "Right to erasure",[("Data sovereignty","That concerns jurisdiction over data."),("Key escrow","That concerns key recovery."),("Data masking","That concerns obscuring values.")],
 "Under GDPR, individuals can request erasure in certain circumstances.")
Q(G,"5.4","Which role is typically responsible for overseeing an organisation's data protection compliance in regulated environments?",
 "Data protection officer",[("Help desk technician","This is an operational role."),("Network engineer","This is a technical role."),("Penetration tester","This is an assessment role.")],
 "Many privacy laws require a designated officer for oversight and regulator contact.")
# ---------- 5.5 Audit and assessment ----------
Q(G,"5.5","Which type of assessment is performed by staff within the organisation?",
 "Internal audit",[("External audit","External audits are done by outside parties."),("Regulatory examination","Regulators are external."),("Third-party certification","This uses an outside certifying body.")],
 "Internal audits check controls before outside reviewers do.")
Q(G,"5.5","A penetration tester is given no information about the target environment. Which test type is this?",
 "Unknown environment (black box)",[("Known environment (white box)","White box gives full information."),("Partially known environment (grey box)","Grey box gives limited information."),("Tabletop exercise","That is a discussion exercise.")],
 "Unknown-environment tests simulate an outsider with no prior knowledge.")
Q(G,"5.5","Which test type gives the tester full details such as architecture diagrams and source code?",
 "Known environment (white box)",[("Unknown environment (black box)","Black box gives no information."),("Passive reconnaissance","This is information gathering without touching the target."),("Red team exercise","This describes the attacker role, not the information level.")],
 "White-box tests allow deeper assessment because the tester has full knowledge.")
Q(G,"5.5","Which framework provides a catalogue of adversary tactics and techniques based on real-world observations?",
 "MITRE ATT&CK",[("ISO 27001","This is an information security management standard."),("COBIT","This is an IT governance framework."),("ITIL","This is an IT service management framework.")],
 "ATT&CK is used for threat modelling, detection engineering and exercises.",ref="https://attack.mitre.org/")
Q(G,"5.5","Which framework organises cybersecurity activities into the functions Identify, Protect, Detect, Respond and Recover?",
 "NIST Cybersecurity Framework",[("PCI DSS","That is a payment card standard."),("MITRE ATT&CK","That catalogues adversary techniques."),("OWASP Top 10","That lists web application risks.")],
 "The NIST CSF structures programme activities; version 2.0 adds a Govern function.",ref="https://www.nist.gov/cyberframework")
Q(G,"5.5","Which report type gives assurance about a service provider's controls over a period of time and is often requested from vendors?",
 "SOC 2 Type II",[("SOC 2 Type I","Type I covers design at a point in time."),("A vulnerability scan report","This lists technical findings, not control assurance."),("A network diagram","This shows topology.")],
 "Type II reports test operating effectiveness over a period.")
# ---------- 5.6 Awareness ----------
Q(G,"5.6","Which metric best shows whether phishing awareness training is working?",
 "A falling click rate on simulated phishing emails",[("The number of slides in the training","This does not show behaviour change."),("The length of the training video","This does not show behaviour change."),("The number of staff who attended","Attendance does not show effectiveness.")],
 "Behavioural metrics such as click and report rates indicate effectiveness.")
Q(G,"5.6","Which topic should security awareness training for all staff include?",
 "Recognising phishing and reporting suspicious messages",[("Configuring firewall rule sets","This is for network engineers."),("Writing kernel drivers","This is for developers."),("Tuning SIEM correlation rules","This is for analysts.")],
 "General awareness focuses on behaviours every employee needs.")
Q(G,"5.6","Training that new employees receive when they join, covering policies and expected behaviour, is called:",
 "Onboarding training",[("Recurring refresher training","That repeats periodically."),("Role-based training","That is tailored to a job function."),("Phishing simulation","That tests staff with fake attacks.")],
 "Onboarding sets expectations from the start; refreshers reinforce them.")
Q(G,"5.6","Why is role-based security training useful?",
 "Different jobs face different risks and skills",[("It replaces the need for written policies","Policies are still required."),("It removes the need for any security testing","Testing is still required."),("It applies only to executives","It applies to many roles.")],
 "Developers, administrators and finance staff need tailored content.")
