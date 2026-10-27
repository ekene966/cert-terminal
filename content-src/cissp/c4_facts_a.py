from qlib import Q,Facts
from topics import stems
def T(dom,obj,txt,fwd,back):
    fwd,back=stems(obj)
    pairs=[tuple(x.strip() for x in l.split("|",1)) for l in txt.strip().split("\n") if "|" in l]
    Facts(dom,obj,pairs,fwd,back,why="{a}: {b}.")
R="CS-Risk";A="CS-Asset"
F1="In the CISSP domains, what is '{a}'?"
T(R,"1.1","""ISC2 Code of Ethics canon 1|Protect society, the common good and infrastructure
ISC2 Code of Ethics canon 2|Act honorably, honestly, justly, responsibly and legally
ISC2 Code of Ethics canon 3|Provide diligent and competent service to principals
ISC2 Code of Ethics canon 4|Advance and protect the profession
Order of canons|Society first, then duty, principals, then profession
Organizational code of ethics|Sets conduct expected of employees
Computer Ethics Institute|Published the Ten Commandments of Computer Ethics
Internet Architecture Board RFC 1087|Treats unethical internet access as unacceptable
Conflict of ethics|Higher canon prevails over a lower canon
Whistleblowing|Reporting wrongdoing within the organization
Conflict of interest|Personal interest competing with professional duty
Due care for ethics|Acting responsibly under accepted standards
Reporting ethics violations|Required of members under the ISC2 process
Professional competence|Accepting only work one is qualified to perform""",F1,"Which ethics item is described as: {b}?")
T(R,"1.2","""Confidentiality|Prevents unauthorized disclosure
Integrity|Prevents unauthorized modification
Availability|Ensures timely access for authorized users
Authenticity|Assurance that data or a sender is genuine
Nonrepudiation|Prevents denying an action was taken
Authentication|Proving a claimed identity
Authorization|Granting rights after identity is proven
Accountability|Tracing actions to individuals
Privacy|Control over personal information
Safety|Protection of human life from system failure
Least privilege|Minimum access needed to do a job
Defense in depth|Layers of overlapping controls
Separation of duties|Splitting critical tasks among people
Need to know|Access limited to information required for a task
Fail secure|System defaults to a locked state on failure
Fail open|System defaults to an accessible state on failure
Zero trust|Never trust, always verify every request
Security through obscurity|Relying on secrecy of design alone
Open design|Security should not rely on secret design
Complete mediation|Every access is checked every time
Economy of mechanism|Keep the design simple and small
Psychological acceptability|Controls must be usable by people
Secure by default|Safe settings out of the box
Privacy by design|Building privacy in from the start
Assurance|Confidence that controls work as intended""",F1,"Which security concept is described as: {b}?")
T(R,"1.3","""Governance|Direction and oversight of security by leadership
Management|Carrying out governance decisions day to day
Strategic plan|Long-term, about five years
Tactical plan|Mid-term, about one year
Operational plan|Short-term, detailed daily work
Top-down approach|Management initiates and supports the program
Bottom-up approach|IT staff start security without management sponsorship
Security steering committee|Cross-department group guiding security
Due diligence|Investigating risks before acting
Due care|Acting prudently to protect assets
Prudent person rule|Acting as a reasonable person would
Security policy|High-level management statement of intent
Standard|Mandatory specific requirement
Procedure|Step-by-step instructions
Guideline|Recommended, non-mandatory advice
Baseline|Minimum security configuration level
COBIT|Framework for IT governance and management
ITIL|Framework for IT service management
COSO|Framework for internal control and enterprise risk
ISO 27001|Standard for an information security management system
ISO 27002|Code of practice for security controls
NIST CSF|Framework with identify, protect, detect, respond and recover
SABSA|Business-driven security architecture framework
TOGAF|Enterprise architecture framework
Organizational culture|Shared values shaping security behavior""",F1,"Which governance item is described as: {b}?")
T(R,"1.4","""GDPR|EU regulation protecting personal data
HIPAA|US law protecting health information
SOX|US law on financial reporting and controls
GLBA|US law for financial institution privacy
FISMA|US law for federal information security
PCI DSS|Industry standard for cardholder data
COPPA|US law protecting children's online data
FERPA|US law protecting student records
CCPA|California consumer privacy law
Computer Fraud and Abuse Act|US law criminalizing unauthorized computer access
Electronic Communications Privacy Act|US law governing interception of communications
Digital Millennium Copyright Act|US law on copyright circumvention
Patent|Protects an invention for a fixed term
Copyright|Protects original expression
Trademark|Protects brand identifiers
Trade secret|Protected by keeping the information confidential
Data sovereignty|Data is subject to the laws of where it is stored
Transborder data flow|Movement of data across country borders
Data controller|Decides why and how personal data is processed
Data processor|Processes personal data for a controller
Data subject|Person the personal data relates to
Safe harbor|Legal provision that reduces liability if conditions are met
Breach notification|Obligation to inform affected parties
Export controls|Restrictions on exporting sensitive technology
Wassenaar Arrangement|Controls exports of dual-use technology and cryptography""",F1,"Which legal or compliance item is described as: {b}?")
T(R,"1.5","""Administrative investigation|Internal inquiry into policy violations
Criminal investigation|Seeks proof beyond a reasonable doubt
Civil investigation|Uses preponderance of the evidence
Regulatory investigation|Conducted by a government agency
Beyond a reasonable doubt|Standard of proof in criminal cases
Preponderance of the evidence|More likely than not
Chain of custody|Documented control and handling of evidence
Digital forensics|Preserving and analyzing digital evidence
Order of volatility|Collect most volatile evidence first
Evidence integrity|Shown by hashing the collected copy
Legal hold|Preservation order when litigation is expected
eDiscovery|Producing electronic records for legal cases
Search warrant|Court authority to search and seize
Enticement|Making a crime easier but legal for someone already intending it
Entrapment|Inducing someone to commit a crime they would not have
Honeypot|Decoy system used to observe attackers
Hearsay evidence|Secondhand statement, generally inadmissible
Best evidence rule|Original document preferred over a copy
Real evidence|Physical objects
Documentary evidence|Written records such as logs
Testimonial evidence|Statements from witnesses
Write blocker|Prevents changes to a drive being imaged
Forensic image|Bit-for-bit copy of media
Admissible evidence|Relevant, reliable and legally obtained""",F1,"Which investigation concept is described as: {b}?")
T(R,"1.6","""Policy|Management's high-level directive
Regulatory policy|Required by law or regulation
Advisory policy|Strongly recommended behavior
Informative policy|Provides information with no enforcement
Acceptable use policy|Defines allowed use of resources
Standards|Mandatory technical requirements
Baselines|Minimum configurations
Guidelines|Optional recommendations
Procedures|Detailed task steps
Policy lifecycle|Develop, approve, publish, review and retire
Policy exception|Formally approved deviation
Data classification policy|Defines handling by sensitivity
Remote work policy|Sets rules for off-site access
BYOD policy|Rules for personally owned devices
Clean desk policy|Sensitive materials secured when away
Retention policy|How long records are kept
Password policy|Sets credential requirements
Incident response policy|Defines authority and roles for incidents
Sanctions|Consequences for policy violations
Policy review|Periodic update to remain current""",F1,"Which policy item is described as: {b}?")
T(R,"1.7","""Business continuity plan|Keeps essential functions running during disruption
Business impact analysis|Identifies critical functions and impact of loss
Maximum tolerable downtime|Longest outage before survival is threatened
Recovery time objective|Target time to restore a function
Recovery point objective|Maximum acceptable data loss measured in time
Work recovery time|Time to verify and resume after restoration
Mean time to repair|Average time to fix a failure
Mean time between failures|Average time a system operates between failures
Critical business function|Process essential to the mission
Single point of failure|Component whose loss stops a service
BCP project scope|Defines what the plan covers
Senior management support|Required to launch the BCP effort
Vulnerability assessment in BIA|Pairs asset value with likely threats
Continuity of operations|Keeps essential government functions running
Recovery priority|Order in which functions are restored
Quantitative impact|Measured in money
Qualitative impact|Measured in reputation or morale
Dependency mapping|Shows what each function relies on
Plan maintenance|Keeps the plan current as the business changes
BCP training|Ensures staff know their roles""",F1,"Which continuity item is described as: {b}?")
T(R,"1.8","""Background check|Verifies history before hire
Employment agreement|Sets terms including confidentiality
Nondisclosure agreement|Prohibits sharing confidential information
Job rotation|Moves staff among roles to detect fraud
Mandatory vacation|Forced leave that exposes irregularities
Separation of duties in HR|No one person controls a whole process
Dual control|Two people must act together
Collusion|Two or more people cooperating to defeat a control
Onboarding|Orienting new hires on security duties
Offboarding|Revoking access on termination
Exit interview|Reminds leavers of continuing obligations
Termination procedure|Disable accounts and retrieve assets
Third-party personnel|Contractors held to security requirements
Noncompete agreement|Restricts working for competitors
Security clearance|Formal approval to access classified data
Principle of least privilege in HR|Access matches role only
Privilege creep|Accumulated unneeded access over time
Employee monitoring|Allowed with notice and policy
Acceptable use acknowledgment|Signed understanding of rules
Position sensitivity|Determines screening depth""",F1,"Which personnel security item is described as: {b}?")
T(R,"1.9","""Risk as a measure|Likelihood and impact of a threat exploiting a weakness
Threat|Potential cause of harm
Vulnerability|Weakness that could be exploited
Asset|Anything of value to protect
Exposure|Being open to loss from a threat
Countermeasure|Control that reduces risk
Safeguard|Protective control applied beforehand
Residual risk|Risk remaining after controls
Inherent risk|Risk before controls
Total risk|Threats times vulnerabilities times asset value
Risk acceptance|Choosing to live with a risk
Risk mitigation|Reducing likelihood or impact
Risk transfer|Shifting loss to another party such as insurance
Risk avoidance|Eliminating the activity creating the risk
Risk deterrence|Discouraging threats through consequences
Asset value|Starting point in quantitative analysis
Exposure factor|Percentage of an asset lost in one event
Single loss expectancy|Asset value times exposure factor
Annualized rate of occurrence|Expected events per year
Annualized loss expectancy|SLE times ARO
Cost-benefit analysis|Compare control cost with ALE reduction
Qualitative analysis|Ranks risks by opinion and scale
Delphi technique|Anonymous consensus gathering
Risk register|Document tracking identified risks
Risk appetite|Amount of risk the organization will take
Risk tolerance|Acceptable variation around appetite
Key risk indicator|Metric signaling rising risk
Risk assessment|Identifying and evaluating risks
Control types|Preventive, detective, corrective and others
Compensating control|Alternative when a required control is impractical
Preventive control|Stops an event
Detective control|Identifies an event
Corrective control|Repairs after an event
Deterrent control|Discourages a violation
Recovery control|Restores normal operations
Directive control|Instructs expected behavior
Technical control|Implemented in hardware or software
Administrative control|Policies and procedures
Physical control|Locks, fences and guards""",F1,"Which risk management item is described as: {b}?")
T(R,"1.10","""STRIDE|Threat categories developed at Microsoft
Spoofing|Pretending to be someone else
Tampering|Unauthorized modification
Repudiation|Denying an action occurred
Information disclosure|Exposure of data
Denial of service|Making a resource unavailable
Elevation of privilege|Gaining rights beyond those allowed
DREAD|Rating model for threat severity
PASTA|Risk-centric seven-stage threat model
VAST|Scalable threat modeling for agile and DevOps
Trike|Threat model focused on acceptable risk
Attack tree|Diagram of ways to achieve an attacker goal
Data flow diagram|Shows data movement and trust boundaries
Trust boundary|Where privilege levels change
Attack surface|Sum of exposed entry points
Threat actor|Individual or group that may attack
Decomposition|Breaking a system into parts for analysis
Threat intelligence|Evidence-based information about threats
MITRE ATT&CK|Knowledge base of attacker tactics
Kill chain|Stages of an intrusion from recon to objectives
Diagramming|First step of many threat models
Mitigation|Action to counter an identified threat
Threat modeling timing|Best done early in design
Social engineering threat|Manipulating people to bypass controls""",F1,"Which threat modeling item is described as: {b}?")
T(R,"1.11","""Supply chain risk management|Managing risk from suppliers and vendors
Third-party risk|Exposure from external providers
Vendor assessment|Evaluating a supplier's security posture
Service level agreement|Contract promising service performance
Right to audit|Contract clause allowing inspection
Software bill of materials|Inventory of software components
Counterfeit hardware|Fake parts that may be unsafe
Trusted foundry|Source of verified chips
Minimum security requirements|Baseline required of suppliers
Provenance|Verified origin of components
Tampering in transit|Modification during shipping
Fourth party|Supplier of your supplier
Memorandum of understanding|Non-binding statement of intent
Interconnection security agreement|Defines security for linked systems
Escrow|Holding source code with a neutral party
Offshoring risk|Legal and control differences abroad
Vendor lock-in|Difficulty of switching suppliers
Continuous monitoring of vendors|Ongoing review of supplier risk
Exit strategy|Plan to leave a supplier safely
Supplier diversity|Reduces dependence on one source""",F1,"Which supply chain item is described as: {b}?")
T(R,"1.12","""Awareness|Short-term reminder of security expectations
Training|Teaching specific skills for a role
Education|Deep long-term knowledge for professionals
Phishing simulation|Test of employee susceptibility
Security champion|Staff member promoting security in a team
Gamification|Using game elements to improve engagement
Role-based training|Content tailored to job function
New hire training|Initial security orientation
Refresher training|Periodic repetition of key content
Training metrics|Measure program effectiveness
Posters and newsletters|Common awareness reinforcement tools
Social engineering training|Teaches recognizing manipulation
Executive training|Addresses whaling and decision-making
Developer training|Teaches secure coding
Reporting culture|Staff report incidents without fear
Program evaluation|Compare behavior before and after training
Management support|Key to program success
Annual training|Typical minimum frequency""",F1,"Which awareness program item is described as: {b}?")
T(A,"2.1","""Data classification|Labeling data by sensitivity
Top Secret|Highest US government classification
Secret|Disclosure could cause serious damage
Confidential|Disclosure could cause damage
Unclassified|Not sensitive enough to classify
Public|Safe for general release
Private|Company personal data
Sensitive|Needs protection from disclosure
Proprietary|Owned and valuable to the organization
Data owner|Accountable for classifying data
Data custodian|Implements protections day to day
Data steward|Ensures quality and use rules
Data user|Accesses data under rules
Asset inventory|List of assets and owners
Asset classification|Determined by value and sensitivity
Declassification|Lowering the classification level
Marking|Visible label of a classification
Criticality|Importance to the mission
Personally identifiable information|Identifies a specific individual
Protected health information|Health data tied to a person
Cardholder data|Payment card account information
Intellectual property|Creations of the mind with value
Asset valuation|Determining worth of an asset
Information asset|Data of value to the business
Tangible asset|Physical item such as a server
Intangible asset|Reputation or software""",F1,"Which classification item is described as: {b}?")
T(A,"2.2","""Handling requirements|Rules for each classification level
Data marking|Labels applied to media and documents
Secure storage|Locked or encrypted holding of media
Media transport|Moving media with controls and logging
Data in use|Data being processed in memory
Data at rest|Data stored on media
Data in transit|Data moving across a network
Clean desk|Sensitive items stored out of sight
Media labeling|Marks sensitivity on physical media
Encryption of backups|Protects off-site copies
Access logs|Record who handled assets
Courier|Transport with chain of custody
Multiparty handling|Needs oversight by more than one person
Printed output control|Retrieval and shredding rules
Mobile device handling|Encryption and remote wipe""",F1,"Which handling item is described as: {b}?")
T(A,"2.3","""Asset provisioning|Securely issuing assets for use
Asset ownership|Assigned at provisioning
Asset inventory update|Recorded when an asset is issued
Secure configuration|Hardened before deployment
Configuration baseline|Approved starting setup
Cloud provisioning|Creating resources through a provider
Shadow IT|Technology used without approval
Information ownership|Named accountable person for data
Account provisioning|Creating access for new users
Bring your own device|Personally owned device used for work
Mobile device management|Central control of mobile endpoints
Tagging of assets|Labels linking asset to owner
Software licensing|Lawful use of purchased software
Hardware lifecycle|Acquire, use, maintain and retire
Service ownership|Responsibility for a business service""",F1,"Which provisioning item is described as: {b}?")
T(A,"2.4","""Data lifecycle|Create, store, use, share, archive and destroy
Data creation|Origin of data
Data storage|Placing data on media
Data use|Processing for business tasks
Data sharing|Providing data to others
Data archival|Long-term storage of rarely used data
Data destruction|Final removal from existence
Data remanence|Residual data after deletion
Overwriting|Writing new patterns over old data
Degaussing|Erasing magnetic media with a strong field
Crypto-shredding|Destroying keys to make data unreadable
Physical destruction|Shredding or pulverizing media
Purging|Removal that resists lab recovery
Clearing|Removal resistant to simple recovery
Sanitization|Making data irretrievable
Data minimization|Collect only what is needed
Data retention|Keeping data for a required period
Data maintenance|Keeping data accurate and available
Data discovery|Finding where sensitive data resides
Data loss prevention|Detects and blocks unauthorized data exfiltration
Data mapping|Documenting where data flows
Data states|At rest, in transit, in use
Solid state drive sanitization|Requires crypto erase or destruction
Secure erase|Built-in drive command to erase""",F1,"Which data lifecycle item is described as: {b}?")
T(A,"2.5","""Retention schedule|Lists how long each record is kept
Legal hold in retention|Suspends deletion for litigation
Records management|Controlling records from creation to disposal
Archival media|Long-lived storage for old data
Media rotation|Replacing media before wear causes failure
Media degradation|Loss of data over time
Format obsolescence|Old formats become unreadable
End of life|Asset no longer supported
Disposal certificate|Proof of destruction
Statutory retention|Period required by law
Minimum retention|Shortest allowed holding time
Maximum retention|Longest permitted holding time
Backup retention|How long backups are kept
Email retention|Period for keeping messages
Business need retention|Period based on operational value""",F1,"Which retention item is described as: {b}?")
T(A,"2.6","""Scoping|Selecting which controls apply to data
Tailoring|Adjusting controls to fit circumstances
Baseline selection|Choosing a starting control set
Data loss prevention control|Monitors and blocks data leaving
Digital rights management|Controls use of content after distribution
Cloud access security broker|Enforces policy between users and cloud
Tokenization|Replaces data with a nonsensitive substitute
Masking|Hides part of the data
Anonymization|Removes identifiers irreversibly
Pseudonymization|Replaces identifiers with aliases
Data encryption at rest|Protects stored data
TLS for data in transit|Protects network traffic
NIST SP 800-53|Catalog of security and privacy controls
NIST SP 800-37|Risk management framework guide
Compliance requirement|Obligation set by law or contract
Control mapping|Aligning controls to multiple requirements
Database encryption|Protects structured data
File integrity monitoring|Detects unauthorized change
Differential privacy|Adds noise to protect individuals in datasets
Format-preserving encryption|Keeps the original data format
Data sovereignty control|Keep data in required regions""",F1,"Which data control item is described as: {b}?")
