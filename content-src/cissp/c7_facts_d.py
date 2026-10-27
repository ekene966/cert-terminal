from qlib import Q,Facts
from topics import stems
def T(dom,obj,txt):
    fwd,back=stems(obj)
    pairs=[tuple(x.strip() for x in l.split("|",1)) for l in txt.strip().split("\n") if "|" in l]
    Facts(dom,obj,pairs,fwd,back,why="{a}: {b}.")
O="CS-Ops";D="CS-SDLC"
T(O,"7.1","""Evidence collection|Gathering data for an inquiry
Evidence preservation|Keep original state intact
Forensic imaging|Sector-by-sector duplication of a drive
Hash verification|Shows evidence is unchanged
Live acquisition|Capturing volatile data from a running system
Memory forensics|Analyzing RAM contents
Network forensics|Analyzing captured traffic
Forensic report|Documents methods and findings
Expert witness|Explains technical findings in court
Incident vs investigation|Investigation seeks cause and responsibility
Legal counsel involvement|Protects privilege during inquiry
Law enforcement referral|Decision made by management and legal
Search authority|Policy or warrant permits examination
Documentation of actions|Every step recorded
Secure evidence storage|Locked with access log""")
T(O,"7.2","""Security information and event management|Correlates logs from many sources
Syslog|Standard protocol for log forwarding
Log aggregation|Collecting logs centrally
Log retention|Keeping logs for required time
Log integrity|Protected with hashing and write-once storage
Network flow data|Records of who talked to whom
NetFlow|Cisco flow export technology
User and entity behavior analytics|Detects anomalies in behavior
Baseline of normal|Reference to spot deviations
Clipping level|Threshold before an event is flagged
Egress monitoring|Watching outbound traffic
Data loss prevention monitoring|Detects sensitive data leaving
Continuous monitoring|Ongoing awareness of security state
Threat hunting|Proactively searching for hidden attackers
Threat intelligence feed|Stream of indicators of compromise
Alert fatigue|Too many alerts reduce attention
Time synchronization|Needed to correlate logs
Audit log review|Examining records for misuse
Security orchestration automation and response|Automates response playbooks
Indicator of compromise|Evidence that a breach occurred
Sampling|Reviewing part of the log data
Packet capture|Recording raw network traffic
Honeynet|Network of decoys
Log tampering|Attackers alter or delete logs""")
T(O,"7.3","""Baseline configuration|Approved secure starting point
Configuration item|Component under change control
Configuration management database|Records items and relationships
Provisioning automation|Builds systems consistently
Infrastructure as code|Define infrastructure in versioned files
Golden image|Hardened template used for deployment
Drift|Departure from the approved baseline
Hardening|Removing unneeded services and settings
Version control for configs|History and rollback of changes
Configuration audit|Verify systems match baselines
Immutable infrastructure|Replace rather than modify systems
Desired state configuration|Tools enforce declared settings
Secrets management|Store credentials outside code
Build pipeline|Automated process producing releases
Inventory discovery|Finds assets to track""")
T(O,"7.4","""Need to know operations|Access limited to what the role requires
Least privilege operations|Minimum permissions for duties
Separation of duties operations|Prevents single-person fraud
Privileged account management|Tightly control admin accounts
Job rotation operations|Rotate staff to detect irregularities
Service level agreements|Define expected service performance
Dual control operations|Two people required together
Split knowledge|No one knows the whole secret
Information lifecycle operations|Handle data from creation to disposal
Two-person integrity|Two authorized people present
Monitor privileged functions|Review actions by administrators
Trusted recovery|Return to a secure state after failure
Security operations center|Team monitoring and responding 24/7
Operational security|Protecting information about operations
Accountability in operations|Actions traced to individuals""")
T(O,"7.5","""Media management|Control of storage media
Hardware inventory|List of physical devices
Software asset management|Track licenses and installs
Backup types full|Copies all selected data
Backup types incremental|Copies changes since the last backup
Backup types differential|Copies changes since the last full backup
Offsite storage|Protects against site loss
Immutable backup|Cannot be changed or deleted
3-2-1 rule|Three copies, two media, one offsite
Redundant array of independent disks|Combines disks for speed or resilience
RAID 0|Striping without redundancy
RAID 1|Mirroring
RAID 5|Striping with distributed parity
RAID 6|Striping with double parity
RAID 10|Mirrored stripes
Backup testing|Verifies restores work
Cloud storage protection|Encrypt and control access
Virtual machine snapshots|Point-in-time state of a VM
Resource protection of media|Locked storage and labeling
Hot site|Fully equipped, near-immediate recovery
Warm site|Partly equipped, hours to days
Cold site|Space only, longest recovery
Mutual aid agreement|Two organizations share facilities
Cloud recovery|Recovery in provider infrastructure""")
T(O,"7.6","""Incident response plan|Documented process for handling incidents
Preparation phase|Build policy, team and tools
Detection phase|Identify and analyze possible incidents
Triage|Prioritize incidents by impact
Containment|Limit the spread of an incident
Eradication|Remove the cause
Recovery phase|Restore systems to normal
Lessons learned|Review after the incident
Computer security incident response team|Group handling incidents
Chain of command|Defines who decides
Communication plan|Who is told and when
Isolation|Disconnect affected systems
Root cause|Underlying reason for an incident
Post-incident review|Improve processes after an event
Playbook|Step-by-step response for a scenario
Tabletop exercise|Discussion-based incident drill
Breach notification obligations|Inform regulators and affected people
Evidence handling in incidents|Preserve before cleaning
Event|Observable occurrence
Incident as a term|Event that harms or threatens security
Ransomware response|Isolate, assess backups and notify
Insider threat response|Coordinate with HR and legal
DDoS response|Engage upstream filtering
Forensic readiness|Prepared to capture useful evidence""")
T(O,"7.7","""Firewall operations|Maintain rules and review logs
Intrusion prevention operations|Tune signatures to reduce false positives
Anti-malware|Detects and removes malicious code
Allowlisting|Only approved software may run
Blocklisting|Known bad items are denied
Sandbox detonation|Runs suspicious files in isolation
Honeypots and honeynets|Lure attackers for study
Egress filtering|Blocks outbound unauthorized traffic
Endpoint protection platform|Preventive suite on devices
Network behavior analysis|Detects traffic anomalies
Artificial intelligence detection|Machine learning to spot threats
Deception technology|Fake assets that reveal intruders
Zero-day|Unknown vulnerability with no patch
Application control|Limits executable programs
Email filtering|Blocks spam and phishing
DNS filtering|Blocks malicious domains
Web filtering|Restricts access to risky sites
Threat feed integration|Update rules from intelligence
Heuristic detection|Identifies suspicious behavior
Signature-based detection|Matches known patterns""")
T(O,"7.8","""Vulnerability management|Find, rank and fix weaknesses
Patch management|Test and deploy updates
Patch Tuesday|Monthly Microsoft update release
Emergency patch|Out-of-cycle urgent fix
Patch testing|Verify before wide deployment
Rollback plan|Way to undo a failed patch
Vulnerability scanner|Automated weakness finder
Common Vulnerabilities and Exposures|Public list of vulnerability identifiers
National Vulnerability Database|NIST repository of CVE data
Risk-based prioritization|Fix highest risk first
Compensating controls for unpatched|Mitigate when patching is not possible
End-of-life software|No longer receives patches
Virtual patching|Blocks exploits at the network or WAF
Mean time to remediate|Average time to fix findings
Exception process|Approved delay with documented risk
Asset inventory for patching|Needed to know what to update
Exploit availability|Raises urgency of a fix
Third-party library patching|Update dependencies
Firmware updates|Patch device low-level software
Bug bounty|Rewards for reported vulnerabilities""")
T(O,"7.9","""Change request|Formal proposal of a modification
Change advisory board|Group approving changes
Impact analysis|Assess effects of a change
Rollback|Revert to prior state
Emergency change|Expedited process for urgent issues
Standard change|Pre-approved low-risk change
Change window|Scheduled time for implementing changes
Change documentation|Record of what changed and why
Post-implementation review|Check the change met goals
Testing before change|Validate in non-production
Version control in change|Track versions of artifacts
Unauthorized change|Violates the process
Change freeze|Period with no changes allowed
Release management|Coordinates software releases
Segregation of environments|Separate development, test and production
Approval workflow for change|Documented sign-off
Communication of change|Inform affected users
Back-out plan|Steps to undo
Security review of change|Assess risk introduced
Configuration status accounting|Track the state of items""")
T(O,"7.10","""Recovery site strategy|Choose where operations resume
Hot site recovery|Immediate or near-immediate failover
Warm site recovery|Equipment ready, data needs restoration
Cold site recovery|Empty facility requiring setup
Redundant site|Mirror that runs in parallel
Reciprocal agreement|Two organizations back each other up
Backup strategy|Defines what, when and where
Electronic vaulting|Bulk transfer of backups offsite
Remote journaling|Transfer of transaction logs
Database shadowing|Real-time copy to a remote site
Cluster|Group of systems that failover
High availability|Minimizes downtime
Load balancing recovery|Spreads work over healthy nodes
Cloud disaster recovery|Failover to cloud infrastructure
Data replication|Copies data to another location
Synchronous replication|Writes to both sites before acknowledging
Asynchronous replication|Writes to remote later
Recovery priority list|Order of restoring systems
Spare equipment|Hardware kept for replacement
Service bureau|Third party providing processing capacity""")
T(O,"7.11","""Disaster recovery plan|Restores IT after a disaster
Activation criteria|Conditions that trigger the plan
Disaster recovery team|People assigned recovery roles
Damage assessment|Evaluating extent of loss
Notification tree|Contact list for responders
Restoration order|Critical systems first
Return to normal operations|Moving back from alternate site
Salvage|Recover usable assets after a disaster
Communication during recovery|Updates to staff and customers
Emergency operations center|Command location during crisis
Plan distribution|Copies stored offsite
Recovery procedures|Detailed technical steps
Vendor contacts|Needed for rapid replacement
Insurance claims|Documented to recover cost
Plan maintenance for DR|Updated with system changes
Vital records|Documents essential after a disaster
Alternate processing facility|Place to run workloads
Primary site restoration|Last step of recovery
After action report|Summary of response performance
Declaration of disaster|Management decision to invoke the plan""")
T(O,"7.12","""Read-through test|Team reads the plan for errors
Walkthrough test|Group steps through scenarios on paper
Tabletop test|Discussion of response to a scenario
Simulation test|Role-play with a realistic event
Parallel test|Alternate site runs while primary stays live
Full interruption test|Primary stopped and alternate takes over
Test objectives|Define success in advance
Test scope for DR|What systems are included
Test results documentation|Record gaps and fixes
Test frequency|At least annually
Restore test|Recovering data from backups
Failover test|Switching to a redundant system
Lessons learned DR|Improve plan after tests
Communication test|Verifies notification tree works
Test safety|Avoid harming production""")
T(O,"7.13","""Business continuity exercise|Practice of continuity procedures
Crisis management team|Senior group directing response
Crisis communication|Messages during emergencies
Alternate work location|Place staff work during disruption
Remote work continuity|Staff continue from home
Business continuity training|Staff learn recovery roles
Plan exercise scenario|Realistic event used in the exercise
Exercise evaluation|Measures performance against goals
Continuity plan update|Incorporate lessons
Succession planning|Defines who takes over key roles
Critical supplier plans|Ensure vendors can continue
Manual workarounds|Procedures without IT
Pandemic planning|Continuity for health emergencies
Occupant emergency plan|Protects people in the building
Continuity budget|Funding for continuity readiness""")
T(O,"7.14","""Perimeter security|Fences, gates and lighting
Security zones|Areas with different protection levels
Access badges|Credentials for entry
Visitor management|Escorts and logs for guests
Security cameras|Provide monitoring and recorded evidence
Guard force|Humans providing deterrence and response
Alarm systems|Alert to intrusion or hazard
Key management|Control of keys and combinations
Locks and bolts|Delay and deter entry
Lighting standard|Illuminates areas for visibility
Equipment protection|Cable locks and cages
Mantrap operations|Prevents tailgating
Data center operations|Environmental and access control
Secure disposal of equipment|Sanitize before release
Physical penetration test|Tests physical controls""")
T(O,"7.15","""Duress code|Signal that someone is coerced
Travel safety|Guidance for staff in risky regions
Emergency management|Preparing for and handling crises
Evacuation drill|Practice of leaving a building
Personnel safety training|Teach staff how to stay safe
Workplace violence prevention|Policies and reporting channels
Safe room|Place to shelter during threats
Kidnap and ransom planning|Executive protection preparation
Shelter in place|Remain inside during outdoor hazard
Fire warden|Staff member guiding evacuation
First aid readiness|Trained responders and supplies
Remote worker safety|Security awareness at home
Duty of care|Employer obligation to protect staff
Awareness of surroundings|Basic safety habit
Mustering point|Place where evacuees gather""")
T(D,"8.1","""Waterfall model|Linear sequential phases
Agile methodology|Short cycles delivering working increments
Scrum|Agile framework with sprints
Spiral model|Iterative with risk analysis each loop
DevOps|Development and operations working together
DevSecOps|Security integrated in the pipeline
Shift left|Test security earlier
Continuous integration|Frequent merging with automated builds
Continuous delivery|Always releasable software
Software Assurance Maturity Model|OWASP framework for software security programs
BSIMM|Measures real software security initiatives
Capability Maturity Model Integration|Process improvement levels
Security requirements|Defined early in development
Threat modeling in SDLC|Identify design threats
Secure design review|Check architecture for flaws
Code review in SDLC|Inspect source for defects
Release gates|Security checks before release
Rapid application development|Prototype-driven approach
Prototyping|Builds early versions for feedback
Integrated product team|Cross-functional development group""")
T(D,"8.2","""Source code repository|Stores versioned code
Branch protection|Rules preventing unsafe merges
Secret scanning|Finds credentials in code
Dependency management|Tracks third-party libraries
Software composition analysis|Finds vulnerable components
Code signing|Proves origin and integrity of code
Application programming interface security|Authentication and rate limits for APIs
Continuous integration pipeline security|Protect build servers
Container image scanning|Checks images for vulnerabilities
Infrastructure as code scanning|Finds misconfigurations before deployment
Integrated development environment|Developer tool with plugins
Low-code platform|Visual application builder
Software configuration management|Control of code versions
Artifact repository|Stores build outputs
Secure development environment|Isolated and access-controlled workspace
Open source risk|Unmaintained or vulnerable components
Software supply chain attack|Compromise via a dependency or build tool
Software bill of materials ecosystem|Lists components for tracking
Static application security testing|Scans source code
Dynamic application security testing|Scans running application""")
T(D,"8.3","""Penetration testing of software|Simulated attack on the application
Code coverage|Share of code exercised by tests
Unit test|Tests a single function
Integration test|Tests interfaces between modules
System test|Tests the complete application
Acceptance test|User confirms requirements are met
Fuzz testing software|Random input to cause failures
Peer code review|Developers inspect each other's work
Security regression test|Ensure fixes remain effective
Bug tracking|Records and manages defects
Metrics for software security|Defect density and fix times
Risk analysis for software|Assess exploit likelihood and impact
Mutation testing|Introduces faults to test the suite
Test data protection|Use masked data
Software audit|Independent review of software controls
Runtime application self-protection|Defends from within the application
Interactive testing|Combines static and dynamic ideas
Abuse case|Describes attacker use of features
Vulnerability disclosure|Process for external reports
Rework cost|Defects cost more later in the lifecycle""")
T(D,"8.4","""Commercial off-the-shelf|Ready-made software from a vendor
Open source software|Source available under a license
Software escrow|Neutral holding of source for continuity
Vendor security review|Questionnaire and evidence from the vendor
Third-party code assessment|Test code you did not write
Acceptance criteria|Conditions software must meet
Service level for software|Support and patch commitments
Software license compliance|Legal use of components
Cloud service evaluation|Assess provider controls
SOC report review|Evaluate vendor assurance
Integration risk|New software may open attack paths
Data handling by vendor|Where data goes and who sees it
Updates and patches from vendor|Timeliness of fixes
Exit plan for software|How to migrate away
Contractual security terms|Obligations written in agreements
Shadow software|Unapproved applications in use
Pre-deployment testing of acquired software|Validate before production
Outsourced development|Third party writes code for you
Proprietary software|Closed source owned by a company
Freeware|Free to use but often restricted""")
T(D,"8.5","""Input validation|Check all external input
Output encoding|Prevents injection into rendered content
Parameterized queries|Prevent SQL injection
Error handling|Avoid exposing internal details
Least privilege in code|Run with minimal rights
Buffer overflow|Writing beyond allocated memory
Memory-safe language|Prevents common memory errors
OWASP Top Ten|List of critical web application risks
Secure coding standards|Rules developers follow
CERT secure coding|Language-specific coding guidelines
Session management|Secure tokens and expiry
Cross-site request forgery|Tricks a browser into unwanted requests
Cross-site scripting prevention|Encode output and validate input
Insecure deserialization|Untrusted data rebuilds objects
Cryptography in code|Use vetted libraries only
Hardcoded credentials|Secrets embedded in source
Logging in applications|Record events without sensitive data
Code obfuscation|Makes reverse engineering harder
Defensive programming|Assume inputs and callers may be hostile
Static analysis in coding|Finds defects as code is written
API rate limiting|Prevents abuse
Authentication in applications|Do not roll your own
Race condition prevention|Locks and atomic operations
Training developers|Teaches secure coding practice""")
