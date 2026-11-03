"""CISSP long scenarios (round 3). Multi-sentence, one BEST answer from a manager's risk viewpoint. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
R="CS-Risk";A="CS-Asset";H="CS-Arch";N="CS-Net";I="CS-IAM";X="CS-Assess";O="CS-Ops";D="CS-SDLC"
S(R,"1.2","A new data analytics team can see customer records it does not need, because access was granted by copying a senior analyst's permissions. Auditors object. Which principle should the security manager apply to fix the root cause?",
 "Least privilege, granting only the access each role needs",["Defence in depth with more firewalls|It does not limit excess access.","Security through obscurity of the file names|Hidden names are not controls.","Open design so everyone can inspect access|It does not limit access."],
 "Least privilege removes access beyond the job's needs.")
S(R,"1.3","The board wants security metrics that show whether the programme supports business goals, not a list of blocked attacks. Which approach is BEST?",
 "Align metrics with business objectives and risk appetite",["Report only the number of firewall rules|It is a technical count.","Report the budget as a percentage of revenue|It is not outcome based.","Report vulnerabilities found by each tool|It lacks business context."],
 "Governance metrics show progress against objectives and tolerance.")
S(R,"1.5","HR suspects an employee of misusing company data to start a competing business. No crime has been proven. Which type of investigation should the company start?",
 "An administrative investigation under company policy",["A criminal investigation by law enforcement|No crime is established.","A civil lawsuit for damages|It is premature.","A regulatory investigation by the auditor|No regulator is involved."],
 "Policy violations start as administrative matters and may escalate.")
S(R,"1.8","A company is hiring a database administrator who will access payroll data. The recruiter wants to skip checks to fill the role before a deadline. What should the security manager require?",
 "Background screening proportional to the role's access",["No checks because the candidate is highly recommended|Recommendation is not verification.","Checks only after the first year of work|The risk exists from day one.","Checks for the receptionist role instead|They do not match the access risk."],
 "Screening depth follows the sensitivity of the role.")
S(R,"1.10","A development team is designing a payment app and wants a structured way to identify threats from the attacker's viewpoint during design. Which technique is BEST?",
 "Threat modelling such as STRIDE",["Vulnerability scanning the finished product|It happens too late.","Penetration testing the production site|It happens too late.","A password complexity audit|It is not a design method."],
 "Threat modelling finds design threats before code exists.")
S(R,"1.11","A company's critical software is built by a supplier that uses a subcontractor in another country. The company has no visibility into the subcontractor. What should the security manager do?",
 "Require supplier flow-down of security terms and audit rights",["Trust the supplier without contract terms|Visibility would stay absent.","Ban all subcontractors in every contract|It may be impractical.","Ask the subcontractor to sign a non-binding note|It has no authority."],
 "Supply chain risk is managed through contractual flow-down and assurance.")
S(R,"1.12","A phishing exercise shows that staff in one department click the most links. Management wants to cut the click rate. Which response is BEST?",
 "Provide targeted training and follow-up measurement",["Fire the staff who clicked|It discourages reporting.","Publish the names of those who clicked|It harms morale.","Stop the exercises to avoid embarrassment|Learning would stop."],
 "Awareness programmes should be supportive, targeted and measured.")
S(A,"2.1","A research firm stores patent drafts, staff lists and public brochures in one shared drive with the same controls. An incident exposes the patent drafts. What would have BEST prevented this?",
 "Classify the data and apply controls per classification",["Move everything to a bigger drive|It does not add protection.","Encrypt only the brochures|It protects the least sensitive data.","Rename the folders more clearly|It does not add controls."],
 "Classification drives proportionate protection.")
S(A,"2.2","A company's staff regularly take paper reports home. The reports contain confidential customer data and some were lost on a train. What control is MOST appropriate?",
 "Handling rules with marking, secure transport and a clean desk policy",["Allow staff to decide how to protect them|It is inconsistent.","Print on coloured paper so reports are noticed|It adds no protection.","Shred nothing so records are kept|Disposal rules are needed."],
 "Handling requirements must cover marking, transport and storage.")
S(A,"2.5","A retailer keeps all customer transaction data indefinitely 'just in case'. A privacy regulator warns about holding data longer than necessary. What should the company implement?",
 "A retention schedule with secure disposal at expiry",["Keep everything forever with stronger passwords|Retention still exceeds need.","Delete everything immediately|Legal retention rules may apply.","Move data to a cheaper server|It does not reduce retention."],
 "Retention should match legal and business need.")
S(H,"3.3","A bank needs to choose controls for a new system. The risk assessment shows high confidentiality needs and moderate availability needs. Which approach is BEST?",
 "Select controls based on the system's security requirements",["Choose the cheapest controls available|Cost alone ignores requirements.","Copy the controls used by another firm|They may not fit.","Use the same controls for every system|It ignores differing needs."],
 "Controls should match the system's required levels.")
S(H,"3.5","A hospital's medical device runs an old, unpatchable operating system. It must stay in service for three years. What is the BEST approach?",
 "Isolate it on a dedicated segment with strict firewall rules",["Connect it to the guest Wi-Fi for convenience|It increases exposure.","Remove all security monitoring|It reduces visibility.","Allow all staff to use it as a normal PC|It increases risk."],
 "Compensating controls such as segmentation reduce exposure of legacy devices.")
S(H,"3.9","A data centre is being designed in a region with frequent flooding. Which decision BEST reduces the risk?",
 "Choose a higher-elevation site and place critical equipment above flood level",["Buy more insurance without changing the site|It does not reduce the physical risk.","Install the servers in the basement for security|Flooding would destroy them.","Rely on staff to carry equipment during a flood|It is unrealistic."],
 "Site selection and layout reduce environmental risk at the source.")
S(N,"4.3","A company allows remote workers to connect to its network over the internet. Management wants confidentiality and integrity of that traffic and strong user authentication. Which solution is BEST?",
 "An IPsec or TLS VPN with multi-factor authentication",["An open Wi-Fi hotspot with a shared password|It lacks protection.","Unencrypted remote desktop over the internet|Traffic is exposed.","Email the files back and forth|It is insecure."],
 "VPNs protect traffic, and MFA strengthens authentication.")
S(I,"5.1","A company's server room uses a keypad with a shared four-digit code that has never changed. A recent theft is suspected. Which improvement is BEST?",
 "Individual badges or credentials with access logs",["Change the code once and tell everyone|Sharing remains.","Use a longer shared code|Sharing remains.","Remove the keypad and leave the door open|It removes control."],
 "Individual credentials provide accountability and revocation.")
S(I,"5.6","A company wants to authenticate staff to a web application using their existing corporate accounts across several systems with one sign-on. Which protocol family is MOST suitable?",
 "SAML or OpenID Connect federation",["Telnet with stored passwords|It is insecure.","TFTP|It is a file transfer protocol.","SNMP v1|It is a management protocol."],
 "SAML and OIDC provide standards-based single sign-on.")
S(X,"6.3","An auditor needs data to show that security patches are applied on time. Which source is MOST reliable?",
 "Patch system reports tied to the inventory",["A manager's verbal assurance|It is not evidence.","An email saying patches are done|It is not evidence.","Last year's audit report|It is out of date."],
 "Reliable evidence is system generated and tied to inventory.")
S(O,"7.2","A security team wants to detect misuse of privileged accounts. Which logging approach is BEST?",
 "Centralised, protected logs with alerts for privileged actions",["Logs kept only on each server|Attackers could alter them.","Logging disabled to save disk space|It removes visibility.","Logs reviewed once every year|Detection would be too late."],
 "Central, protected logging with alerting supports timely detection.")
S(O,"7.8","A company discovers that its vulnerability scans are never followed up because teams argue about ownership. What is the BEST fix?",
 "Define owners and service levels for remediation by severity",["Run the scans less often|The problem remains unaddressed.","Remove critical findings from the reports|It hides the risk.","Let each team decide whether to patch|It is inconsistent."],
 "Clear ownership and deadlines make vulnerability management effective.")
S(O,"7.5","An insider with legitimate access to the code repository begins downloading far more data than usual at night. Which control would BEST detect this?",
 "User behaviour analytics with data loss prevention alerts",["A stronger password policy|The insider is already authenticated.","A bigger monitor for the analyst|It does not detect anything.","A longer password change interval|It does not detect anything."],
 "Behavioural baselines reveal unusual access by valid users.")
S(D,"8.3","A development team claims its code is secure because the unit tests pass. A security reviewer disagrees. Which statement is MOST accurate?",
 "Functional tests do not prove security, so security testing is also needed",["Unit tests prove the absence of vulnerabilities|They test function, not security.","Security testing is only needed after release|Problems are found too late.","Security is the penetration tester's concern only|Everyone shares it."],
 "Passing functional tests says nothing about vulnerabilities.")
