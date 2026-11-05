"""Security+ round 10: remaining topics (controls, zero trust, vectors, data, asset disposal, monitoring, IR exercises, risk register, contracts). Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"
S(C,"1.1","A company installs bollards in front of its data centre entrance to stop a vehicle from ramming the doors. Which control category and type BEST describe this?",
 "A physical preventive control",["A technical detective control|Bollards do not detect events.","A managerial directive control|It is not a policy.","An operational corrective control|It does not repair damage."],
 "Bollards physically stop vehicles, so they prevent the event.")
S(C,"1.1","After a breach, a company restores systems from backup and patches the exploited flaw. Which control type do these actions represent?",
 "Corrective controls",["Preventive controls|They aim to stop events beforehand.","Deterrent controls|They discourage attackers.","Detective controls|They identify events."],
 "Corrective controls limit damage and restore normal operation after an event.")
S(C,"1.1","A company requires security awareness training every year and publishes a security policy. Which control category do these BEST belong to?",
 "Managerial and operational controls",["Physical controls only|They are not physical.","Technical controls only|They are not technology.","Compensating controls only|They do not replace another control."],
 "Policies are managerial and training is carried out as an operational practice.")
S(C,"1.2","A company applies Zero Trust and requires every access request to be evaluated using identity, device health and location. Which component makes the decision?",
 "The policy decision point",["The data plane switch|It forwards traffic.","The backup server|It stores copies.","The print server|It is unrelated."],
 "The policy engine and administrator decide access, and an enforcement point applies it.")
S(C,"1.2","A company wants an enforcement point that sits in front of each application and allows or blocks requests based on the decision of the policy engine. Which component is this?",
 "The policy enforcement point",["The certificate authority|It issues certificates.","The load balancer for storage|It balances traffic.","The audit committee|It is a governance body."],
 "Enforcement points apply the access decision.")
S(C,"1.2","A company moves its server room door from a key lock to a badge reader that logs entries. Which security benefit does the change ADD?",
 "Accountability through an access record",["Higher application speed|It is unrelated.","Smaller backup size|It is unrelated.","Fewer network packets|It is unrelated."],
 "Badge logs tie entries to individuals.")
S(T,"2.2","A company sets up Wi-Fi with a well-known default administrator password on its access points. Which attack surface does this create?",
 "Default credentials on exposed devices",["A buffer overflow in the web server|The issue is credentials.","A watering hole attack|No website is involved.","A SQL injection in the portal|The issue is credentials."],
 "Unchanged defaults are easy targets for attackers.")
S(T,"2.2","An attacker sends text messages with a link that installs malware on mobile phones. Which vector is used?",
 "Message-based phishing (smishing)",["A removable media drop|No device is dropped.","A supply chain compromise|No vendor is breached.","A wireless evil twin|No fake network is used."],
 "Text messages are a message-based attack vector.")
S(T,"2.2","A company's contractor plugs an infected laptop into a conference room port and spreads malware. Which vector is used?",
 "A wired network connection by a trusted third party",["A drive-by download|No website is visited.","An email attachment|No email is used.","A wireless deauthentication attack|No wireless is used."],
 "Third-party devices on the internal network are a common vector.")
S(T,"2.5","A company finds many servers still run with default settings. Which mitigation BEST reduces risk quickly and consistently?",
 "Apply a hardened configuration baseline using automation",["Ask each administrator to fix servers when free|It is inconsistent.","Leave defaults but add a warning banner|It does not harden.","Disable monitoring to reduce noise|It reduces visibility."],
 "Baselines with automation harden servers consistently.")
S(T,"2.5","An outdated service cannot be patched for six months. Which action BEST reduces exposure until then?",
 "Restrict network access to it and monitor it",["Leave it open to the whole network|It increases exposure.","Disable logging for it|It reduces visibility.","Give all users administrator rights|It increases risk."],
 "Compensating controls such as restriction and monitoring limit exposure.")
S(A,"3.3","A company classifies information as public, internal, confidential and restricted. Which data type is source code for a flagship product MOST likely to be?",
 "Confidential or trade secret data",["Public data|It is not meant to be disclosed.","Open data|It is not shared freely.","Regulated personal data only|It is not necessarily personal."],
 "Proprietary code is valuable and protected as confidential or trade secret.")
S(A,"3.3","Data is encrypted while stored in a database and again as it moves between the application and the database. Which two data states does this protect?",
 "Data at rest and data in transit",["Data in use and data at rest only|It is also protected in transit.","Data in transit and data in use only|It is also protected at rest.","Data in use only|It is not the only state."],
 "Storage encryption protects at rest; TLS protects in transit.")
S(A,"3.3","An application must process encrypted data in memory without exposing it to the host operating system. Which technology helps protect data in use?",
 "Confidential computing (a TEE)",["Full-disk encryption alone|It protects data at rest.","A bigger firewall|It filters traffic.","Compressing memory|It does not protect data."],
 "Trusted execution environments protect data while it is processed.")
S(O,"4.2","A company needs to destroy hard drives that held top-secret data and wants assurance the data cannot be recovered. Which method is BEST?",
 "Physical destruction by shredding with a certificate",["Deleting the files|Data can be recovered.","A quick format|Data can be recovered.","Reinstalling the operating system|Data remains."],
 "Destruction with a record gives strongest assurance.")
S(O,"4.2","A company retires laptops that will be reused internally. Which method is MOST appropriate for sanitising their drives before reissue?",
 "A secure wipe or cryptographic erase",["Physical destruction|It prevents reuse.","Deleting the user profile|Data can be recovered.","Moving files to the recycle bin|Data remains."],
 "Secure wipe allows reuse while removing data.")
S(O,"4.4","A network team wants visibility into who is talking to whom and how much traffic flows between hosts, without capturing full packets. Which data source is BEST?",
 "NetFlow or similar flow records",["A full packet capture of every link|It is heavy.","The printer's log|It is unrelated.","Windows desktop wallpaper settings|They are unrelated."],
 "Flow records summarise conversations and volumes.")
S(O,"4.4","A monitoring tool sends an alert when CPU use on a server stays above 90 percent for ten minutes. Which type of monitoring is this?",
 "Threshold alerting on metrics",["Penetration testing|It attacks systems.","Data masking|It hides values.","Digital forensics|It examines evidence."],
 "Thresholds trigger alerts when metrics exceed limits.")
S(O,"4.8","A company runs a tabletop exercise where managers talk through a ransomware scenario using the incident response plan. What is the main purpose?",
 "To test decisions and find plan gaps",["To restore data from backups|It is a recovery task.","To patch all servers|It is a maintenance task.","To scan the network for threats|It is a detection task."],
 "Tabletops validate the plan and roles in a safe setting.")
S(O,"4.8","After an incident, the team wants to understand why the attack succeeded. Which activity does this describe?",
 "Root cause analysis",["Containment|It limits spread.","Eradication|It removes malware.","Notification|It informs parties."],
 "Root cause analysis finds the underlying reasons for an incident.")
S(O,"4.8","Which document defines who does what, how to escalate, and which steps to follow during an incident?",
 "An incident response plan",["A network diagram|It shows topology.","A backup schedule|It shows timing.","A software licence|It grants usage."],
 "The incident response plan documents roles, escalation and procedures.")
S(G,"5.2","A company maintains a document listing identified risks, their owners, ratings and planned treatments. What is this called?",
 "A risk register",["A change log|It records changes.","A network map|It shows topology.","An asset tag list|It lists assets."],
 "Risk registers track risks and responses.")
S(G,"5.2","A board agrees that it will tolerate small financial losses from fraud but not any loss of customer data. Which concept is this?",
 "Risk appetite and tolerance",["Risk avoidance|It means ending an activity.","Risk transfer|It means shifting the loss.","Residual risk only|It is what remains."],
 "Appetite and tolerance state how much risk the organisation accepts.")
S(G,"5.2","After applying a control, some risk remains. What is this remaining risk called?",
 "Residual risk",["Inherent risk|It exists before controls.","Transferred risk|It is moved elsewhere.","Avoided risk|It is eliminated."],
 "Residual risk is what remains after controls.")
S(G,"5.3","A company wants a contract that describes the overall terms with a vendor, under which specific projects will be agreed later. Which document is this?",
 "A master service agreement",["A statement of work|It describes one project.","A non-disclosure agreement|It protects confidentiality.","A bill of materials|It lists components."],
 "An MSA sets general terms, while SOWs cover specific work.")
S(G,"5.3","A company wants a document describing the exact tasks, deliverables and timeline for one project with a vendor. Which document is this?",
 "A statement of work",["A master service agreement|It sets general terms.","A business partners agreement|It governs a partnership.","A memorandum of agreement only|It is general."],
 "An SOW describes specific work and deliverables.")
S(G,"5.3","A vendor agrees to notify the company of a data breach within 24 hours. In which contract document would this requirement MOST appropriately appear?",
 "The contract or data processing terms",["The vendor's marketing brochure|It is not binding.","A press release|It is not a contract term.","An email signature|It is not a contract term."],
 "Binding obligations belong in contract terms.")
S(G,"5.5","A company hires an external firm to attempt to break into its network to find weaknesses. Which activity is this?",
 "A penetration test",["A tabletop exercise|It is a discussion.","A business impact analysis|It assesses impact.","An access review|It reviews permissions."],
 "Penetration tests simulate attacks to find weaknesses.")
S(G,"5.5","A company asks staff to test whether employees would hand over credentials to a caller. Which activity is this?",
 "A social engineering assessment",["A vulnerability scan|It scans systems.","A disaster recovery test|It tests recovery.","A patch audit|It reviews patches."],
 "Social engineering tests measure human susceptibility.")
X(C,"1.1","Which TWO are examples of technical controls? Select TWO.",
 ["A host firewall","Full-disk encryption"],["A security awareness policy|It is managerial.","A security guard at the gate|It is physical.","A background check for new hires|It is managerial."],
 "Firewalls and encryption are implemented in technology.")
X(O,"4.8","Which TWO activities belong in the preparation phase of incident response? Select TWO.",
 ["Write and approve the incident response plan","Train the response team and run exercises"],["Isolate an infected host|It is containment.","Restore from backup|It is recovery.","Remove malware|It is eradication."],
 "Preparation establishes plans, tools and training before incidents.")
X(G,"5.2","Which TWO are valid inputs when assessing the likelihood of a risk? Select TWO.",
 ["Threat intelligence about active attackers","Past incidents and known vulnerabilities"],["The colour of the office walls|It is irrelevant.","The number of coffee machines|It is irrelevant.","Employee shoe sizes|It is irrelevant."],
 "Likelihood draws on threat intelligence, history and vulnerabilities.")
