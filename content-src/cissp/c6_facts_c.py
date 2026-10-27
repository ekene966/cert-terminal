from qlib import Q,Facts
from topics import stems
def T(dom,obj,txt):
    fwd,back=stems(obj)
    pairs=[tuple(x.strip() for x in l.split("|",1)) for l in txt.strip().split("\n") if "|" in l]
    Facts(dom,obj,pairs,fwd,back,why="{a}: {b}.")
I="CS-IAM";S="CS-Assess"
T(I,"5.1","""Subject|Entity requesting access
Object|Resource being accessed
Access control list|Permissions attached to an object
Capability list|Permissions attached to a subject
Physical access badge|Controls entry to facilities
Logical access|Technical permission to systems and data
Single sign-on|One login for many systems
Reduced sign-on|Fewer logins but not one
Directory service|Central store of identities
LDAP|Protocol to query directories
Active Directory|Microsoft directory service
Account lockout|Blocks logins after repeated failures
Session timeout|Ends idle sessions
Device identity|Credentials proving a device is trusted
Service account|Non-human identity for applications
Privileged access management|Controls and records administrator use
Just-in-time access|Temporary elevated rights
Access review|Periodic check that rights are still needed
Entitlement|Specific permission granted
Unified identity|One identity across systems""")
T(I,"5.2","""Type 1 authentication|Something you know
Type 2 authentication|Something you have
Type 3 authentication|Something you are
Multifactor authentication|Two or more different factor types
Password|Knowledge factor
Passphrase|Long memorable password
PIN|Short numeric knowledge secret
Smart card|Possession factor with chip
Hardware token|Generates one-time codes
Time-based one-time password|Code that changes every thirty seconds
Fingerprint|Biometric trait
Iris scan|Biometric of the eye pattern
Retina scan|Biometric of blood vessel pattern
Facial recognition|Biometric of face geometry
Voice recognition|Biometric of speech
False rejection rate|Valid users wrongly denied
False acceptance rate|Impostors wrongly accepted
Crossover error rate|Point where FAR equals FRR
Behavioral biometrics|Typing or movement patterns
Passwordless|Authentication without passwords
FIDO2|Standard for phishing-resistant keys
Passkey|Credential based on public key cryptography
Device authentication|Proves a device identity with certificates
Mutual authentication|Both parties prove identity
Password manager|Stores unique credentials securely
Salted hash|Protects stored passwords
Password length|Biggest factor in strength
Context-aware authentication|Considers location and device
Challenge-response|Answering a fresh random challenge
Knowledge-based question|Weak security question""")
T(I,"5.3","""Federation|Trust between identity domains
Identity provider|Authenticates users and issues assertions
Service provider|Relies on assertions to grant access
SAML|XML standard for federated assertions
OAuth 2.0|Framework for delegated authorization
OpenID Connect|Identity layer on top of OAuth
Assertion|Statement about an authenticated user
Access token|Credential granting limited access
Refresh token|Obtains new access tokens
JSON Web Token|Compact signed token format
Single logout|Ends sessions across federated sites
Trust relationship|Agreement allowing cross-domain use
Cross-domain identity|Identity usable in several organizations
Just-in-time provisioning|Account created at first login
SCIM|Standard for provisioning accounts
Kerberos realm|Domain of Kerberos trust
Social login|Using a consumer identity provider
Identity as a service|Cloud-delivered identity management
B2B federation|Partners accept each other's identities
Claim|Attribute in a token""")
T(I,"5.4","""Discretionary access|Owners grant permissions
Mandatory access|Labels enforced by system
Role-based|Permissions by role
Attribute-based|Permissions by evaluated attributes
Rule-based|Permissions by fixed rules
Constrained interface|Menus limit what a user can do
Content-dependent control|Access depends on data content
Context-dependent control|Access depends on circumstances
Kerberos ticket granting|Issues tickets for services
Ticket granting ticket|Proves authentication to the KDC
Key distribution center|Kerberos authentication and ticket service
Policy decision point|Evaluates access requests
Policy enforcement point|Applies the decision
Policy administration point|Creates and manages policies
XACML|Language for access policy
Least privilege authorization|Rights limited to need
Separation of duties authorization|Splits sensitive permissions
Time-of-day restrictions|Limit access to hours
Access control matrix authorization|Maps subjects to rights
Permission inheritance|Child objects take parent rights
Privilege escalation|Gaining higher rights than granted
Authorization creep|Accumulating rights over time
Dynamic authorization|Real-time permission decisions
Break-glass access|Emergency use of privileged account""")
T(I,"5.5","""Provisioning|Creating accounts and rights
Deprovisioning|Removing access when no longer needed
Joiner mover leaver|Process for hires, transfers and exits
Identity proofing|Verifying a person's real identity
Registration|Enrolling a new identity
Account review|Checking accounts for validity
Orphan account|Account with no owner
Dormant account|Account unused for a long time
Privilege review|Audit of elevated rights
Role change|Adjust rights when job changes
Onboarding access|Initial rights from approved request
Approval workflow|Managers authorize access requests
Self-service password reset|Users recover credentials safely
Identity governance|Policy and oversight of access
Role mining|Discovering roles from existing access
Service account lifecycle|Manage credentials of non-human accounts
Automation of provisioning|Reduces delay and errors
Termination access removal|Immediate for hostile exits
Credential management|Issuing, rotating and revoking credentials
Account recertification|Owners confirm access still needed""")
T(I,"5.6","""Kerberos authentication|Ticket-based mutual authentication
RADIUS authentication|UDP-based network access protocol
TACACS+ authentication|TCP-based AAA protocol
LDAP bind|Authenticates against a directory
SAML sign-on|Browser-based federated login
NTLM|Legacy Windows challenge-response
Certificate-based authentication|Uses X.509 credentials
Biometric system enrollment|Capturing the template
Biometric template|Stored mathematical representation
Tokens synchronous|Time or counter based codes
Tokens asynchronous|Challenge-response codes
Authentication server|Validates credentials
Single point of failure authentication|Mitigate with redundancy
Adaptive authentication|Raises requirements with risk
Push notification approval|Mobile prompt as second factor
SMS codes|Weak factor due to interception
Brute force protection|Throttling and lockout
Password spraying|Trying few passwords across many accounts
Credential stuffing|Reusing leaked credentials
Pass the ticket|Reusing Kerberos tickets
Golden ticket|Forged Kerberos ticket granting ticket
Silver ticket|Forged service ticket
Session hijacking|Stealing an active session token
Authentication logs|Evidence of login activity""")
T(S,"6.1","""Internal audit|Performed by the organization's own staff
External audit|Performed by independent party
Third-party audit|Performed for outside assurance
Assessment strategy|Plan of what, how and how often to test
Test scope|Defines systems included
Rules of engagement|Boundaries for a test
Risk-based testing|Prioritize by risk
Continuous assessment|Ongoing rather than periodic
SOC 1|Report on controls over financial reporting
SOC 2|Report on trust service criteria
SOC 3|Public summary report
Type I report|Design at a point in time
Type II report|Operating effectiveness over a period
Audit charter|Defines audit authority
Audit independence|Auditors free from conflicts
Assessment objective|What the test must prove
Control framework|Basis for audit criteria
Compliance audit|Checks adherence to requirements
Pre-engagement|Agree on scope and permissions
Audit universe|All auditable areas""")
T(S,"6.2","""Vulnerability scan|Automated detection of known weaknesses
Penetration test|Authorized attempt to exploit weaknesses
Black box test|Tester has no knowledge of the system
White box test|Tester has full knowledge
Gray box test|Tester has partial knowledge
Red team|Simulates a real adversary
Blue team|Defends and detects
Purple team|Red and blue collaborating
Credentialed scan|Scan using logins for deeper results
Uncredentialed scan|Scan from outside perspective
Static analysis|Examines code without running it
Dynamic analysis|Tests running software
Fuzzing|Sends malformed input to find crashes
Interactive application testing|Instruments app during tests
Code review|Manual or tool inspection of source
Misuse case testing|Examines abuse of features
Synthetic transactions|Scripted actions to test performance
Real user monitoring|Observes actual users
Interface testing|Checks interactions between components
Breach and attack simulation|Automated attacker emulation
Social engineering test|Assesses staff susceptibility
Wireless assessment|Tests Wi-Fi security
Network discovery|Finds hosts and services
Port scanning|Finds open ports
Banner grabbing|Identifies service versions
Test coverage|Share of code or functions exercised
Regression testing|Confirms changes did not break existing function
Negative testing|Supplies invalid input
Penetration test phases|Planning, discovery, attack and reporting
CVSS|Scoring system for vulnerability severity""")
T(S,"6.3","""Key performance indicator|Measures how well a process works
Key risk indicator|Measures exposure to risk
Account management data|Evidence of access reviews
Backup verification data|Proof restores succeed
Training completion data|Evidence of awareness delivery
Disaster recovery test data|Results of recovery exercises
Management review|Leadership examines program results
Log collection|Gather records for analysis
Security metrics|Measurable security results
Data sampling|Examine part of a population
Evidence retention|Keep audit artifacts
Dashboards|Visual presentation of data
Automated collection|Reduces manual effort and error
Incident metrics|Detection and response times
Vulnerability metrics|Counts and ages of findings
Process documentation|Records how tasks are done
Ticket data|Change and incident history
Baseline comparison|Compare current state to approved baseline
Trend analysis|Looks at change over time
Completeness of data|Needed for reliable conclusions""")
T(S,"6.4","""Executive summary|Short non-technical overview for leaders
Technical findings|Detailed details for engineers
Risk rating|Priority assigned to a finding
Remediation recommendation|Suggested fix
Report distribution|Limited to those with need to know
False positive|Reported issue that is not real
False negative|Real issue not detected
Root cause analysis|Finding underlying reason for a failure
Exception handling|Document accepted deviations
Management response|Leadership's reply to findings
Retest|Verify that fixes work
Evidence|Supports each finding
Severity|Impact of a finding
Compliance gap|Difference from required controls
Report classification|Reports labeled by sensitivity
Action plan|Assigned tasks with deadlines
Residual risk reporting|Risk remaining after fixes
Trend report|Compares multiple assessments
Peer review|Colleague checks the work
Reporting to the board|Concise risk-focused briefing""")
T(S,"6.5","""Audit planning|Define scope, criteria and schedule
Audit fieldwork|Collecting and examining evidence
Audit report|Documents findings and opinions
Audit follow-up|Checks that findings are fixed
ISO 19011|Guidance for auditing management systems
Auditor independence|Required for credible results
Segregated audit duties|Auditors do not operate the controls
Audit trail|Chronological record supporting audits
Compliance audit scope|Based on applicable requirements
Audit evidence types|Documents, observations and interviews
Interview|Source of audit evidence from people
Observation|Auditor watches a process
Inspection|Auditor examines records
Reperformance|Auditor repeats a control
Internal audit committee|Oversees internal audit
Qualified opinion|Auditor notes exceptions
Unqualified opinion|Clean result
Third-party attestation|Independent assurance statement
Regulatory audit|Performed by a government body
Certification audit|Assesses against a standard for certification""")
