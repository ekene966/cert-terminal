"""Security+ scenarios aimed at the objectives with the fewest scenario items (round 5). Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"
# 2.1 threat actors and motivations
S(T,"2.1","A disgruntled system administrator who is about to be fired creates a hidden account and schedules a script to delete backups on his last day. Which threat actor and attribute fit BEST?",
 "A malicious insider with internal access",["An unskilled outsider using a downloaded tool|The actor already has privileged access.","A nation-state using zero-day exploits|No sophisticated external campaign is described.","A competitor hiring an outside contractor|The actor is an employee acting on a grievance."],
 "Insiders already hold access and can act on personal motives.")
S(T,"2.1","A group defaces a company's website and leaks its customer list to protest its environmental record. Which motivation fits BEST?",
 "Hacktivism driven by a political or social cause",["Financial gain through ransom|No payment demand is described.","Espionage for a rival country|The goal is public protest.","Curiosity about the network|The action targets a cause."],
 "Protest-driven attacks that publicise a message are hacktivism.")
S(T,"2.1","A staff member plugs in a personal USB drive to finish work at home and unknowingly brings malware into the network. How is this threat BEST classified?",
 "An unintentional insider threat",["A malicious insider seeking revenge|There was no malicious intent.","An advanced persistent threat|It was an accident.","A competitor's espionage|No competitor is involved."],
 "Well-meaning mistakes by staff are unintentional insider threats.")
S(T,"2.1","A teenager finds a vulnerability scanner online and uses it against local businesses' websites, causing minor defacements for fun. Which attacker type fits BEST?",
 "An unskilled attacker using tools",["An organised crime group|There is no profit motive.","A nation-state operator|There is no strategic goal.","A malicious insider|The attacker is external."],
 "Low-skill attackers run existing tools without deep understanding.")
# 3.1 models and architecture
S(A,"3.1","A company moves its e-commerce platform to a cloud provider that gives it virtual machines, storage and networks to configure, but not the underlying hardware. Which responsibility stays with the company?",
 "Patching the guest operating systems and its applications",["Maintaining the data centre power supply|The provider handles facilities.","Replacing failed physical disks|The provider handles hardware.","Securing the hypervisor firmware|The provider manages the platform."],
 "In IaaS the customer secures what runs on the virtual machines.")
S(A,"3.1","A company wants one set of security tools to inspect and filter traffic to all its cloud applications, regardless of which provider hosts them. Which technology BEST fits?",
 "A cloud access security broker",["A basic network hub|It does not inspect cloud traffic.","An unmanaged switch|It does not inspect cloud traffic.","A printer server|It is unrelated."],
 "CASBs enforce policy between users and cloud services.")
S(A,"3.1","A software team ships updates to hundreds of small services through automated scripts that create servers from templates. Which concept BEST describes this approach?",
 "Infrastructure as code",["Shadow IT|It means unapproved tools.","Air gapping|It means physical isolation.","Hot site replication|It is a recovery method."],
 "Templates and scripts provision infrastructure consistently.")
S(A,"3.1","A plant uses sensors that send data to a small device near the machines, which processes it before sending summaries to the cloud. Which architecture is this?",
 "Edge computing",["Mainframe batch processing|It is not near the machines.","A hot site|It is a recovery site.","A honeynet|It is a decoy network."],
 "Edge devices process data close to where it is produced.")
# 3.3 data protection
S(A,"3.3","A hospital wants data to stay protected even if a laptop with patient files is stolen while powered off. Which control is BEST?",
 "Full-disk encryption",["A screen lock after five minutes|It protects only a running session.","A bigger hard drive|It does not protect data.","A password on the BIOS clock|It is not data protection."],
 "Disk encryption protects data at rest.")
S(A,"3.3","A payment company must show that only the last four card digits appear on staff screens while the real numbers stay available to the payment system. Which technique is BEST?",
 "Masking the displayed digits",["Hashing the card number for display|Hashes are not readable.","Compressing the number|It does not hide digits.","Deleting the card number after use|The system still needs it."],
 "Masking hides parts of a value for display while preserving the original.")
S(A,"3.3","A company labels documents as public, internal or confidential and restricts sharing for each level. What is this practice called?",
 "Data classification",["Data sovereignty|It concerns legal location.","Data sanitisation|It concerns destroying data.","Data tokenisation|It concerns substitution."],
 "Classification sets handling rules by sensitivity.")
S(A,"3.3","Regulations require that customer data about residents of one country be stored only inside that country. Which concept does this describe?",
 "Data sovereignty",["Data masking|It hides values.","Data obfuscation|It disguises content.","Data minimisation|It limits what is collected."],
 "Sovereignty ties data to the laws of the location where it is stored.")
# 5.1 policies
S(G,"5.1","A company wants a clear document that tells staff what they may and may not do with company laptops and email, and what happens if they break the rules. Which policy is this?",
 "An acceptable use policy",["A business continuity plan|It covers recovery.","A change management policy|It covers approvals.","A data retention schedule|It covers record keeping."],
 "AUPs define permitted and prohibited use.")
S(G,"5.1","A company requires every change to production to be requested, reviewed and approved before it is made. Which governance document defines this?",
 "A change management policy",["An acceptable use policy|It covers user behaviour.","A password policy|It covers credentials.","A clean desk policy|It covers physical workspace."],
 "Change policies define approval and records for changes.")
S(G,"5.1","A new regulation requires the company to appoint someone responsible for deciding how customer data is used and protected. Which role is described?",
 "Data controller or data owner",["Data processor who only stores data on request|The processor follows instructions.","Network administrator|It manages infrastructure.","Help desk technician|It handles support."],
 "Controllers or owners decide the purposes and means of data use.")
# 5.3 third-party risk
S(G,"5.3","Before connecting a vendor's system to its network, a company asks the vendor to complete a detailed questionnaire about its controls. Which activity is this?",
 "A vendor assessment",["Penetration testing the vendor|No testing is described.","Incident response|No incident exists.","Business impact analysis|It addresses the company's own processes."],
 "Questionnaires are a common way to assess supplier controls.")
S(G,"5.3","A company wants a contract that sets agreed uptime, response times and penalties for a cloud provider. Which document defines these terms?",
 "A service level agreement",["A non-disclosure agreement|It protects confidential information.","A memorandum of understanding|It is non-binding.","A statement of work|It describes tasks and deliverables."],
 "SLAs define measurable service commitments and remedies.")
S(G,"5.3","Two companies agree to share confidential product plans during talks but do not yet have a business deal. Which document BEST protects the information?",
 "A non-disclosure agreement",["A service level agreement|It defines service targets.","A business partners agreement|It is for an existing partnership.","A rules of engagement document|It governs testing."],
 "NDAs legally restrict disclosure of shared confidential information.")
# 5.4 compliance
S(G,"5.4","A company discovers that it holds personal data it no longer needs for any business purpose. Which principle suggests it should delete it?",
 "Data minimisation",["Data replication|It copies data.","Data sovereignty|It concerns location.","Data masking|It hides values."],
 "Collect and keep only what is necessary.")
S(G,"5.4","A company is asked by a regulator to show evidence that it follows its security controls. Which activity would BEST produce this evidence?",
 "An internal or external audit with documented results",["A verbal statement from the CEO|It is not evidence.","A marketing flyer|It is not evidence.","An employee survey about lunch|It is unrelated."],
 "Audits produce documented evidence of compliance.")
# 4.2 asset management
S(O,"4.2","A company retires a server that stored customer data. Which step must be completed and documented before it is sold?",
 "Sanitise the media and keep a record of the disposal",["Delete the user folders only|Data can be recovered.","Reinstall the operating system|Data remains on the disk.","Remove the asset tag|It does not protect data."],
 "Disposal requires verified sanitisation and records.")
S(O,"4.2","A company wants staff to be accountable for laptops they borrow. Which control BEST supports this?",
 "Assigning each device to a named owner in the inventory",["Keeping devices unlabelled|Nobody is accountable.","Allowing anyone to take any laptop|There is no accountability.","Removing the inventory to save time|It removes tracking."],
 "Assignment records give accountability for assets.")
S(O,"4.2","A company's laptops are not tracked and several are lost without notice. Which technology would help locate and wipe a lost device remotely?",
 "Mobile device management",["A network hub|It does not manage devices.","A print server|It manages printing.","A proxy server|It filters web traffic."],
 "MDM can locate, lock and wipe managed devices.")
# 4.6 IAM
S(O,"4.6","A company wants users to prove who they are with a fingerprint and a PIN. Which authentication factors are used?",
 "Something you are and something you know",["Something you have and something you know|No token or card is used.","Something you are and somewhere you are|No location is used.","Something you know twice|A fingerprint is not knowledge."],
 "Biometrics are inherence; a PIN is knowledge.")
S(O,"4.6","A company wants new hires to receive access automatically based on their job role when they are added to the HR system. Which concept is this?",
 "Role-based access control with automated provisioning",["Discretionary access control by the user|Access is not assigned by role.","Mandatory access control by labels|Labels are not described.","Rule-based access by time of day|Time is not the criterion."],
 "Roles tie permissions to job functions for consistent provisioning.")
S(O,"4.6","A company wants administrators to request elevated rights only when needed and have that access expire. Which approach is BEST?",
 "Privileged access management with just-in-time elevation",["Permanent administrator accounts for all staff|Excess standing access.","A shared admin password in a spreadsheet|It is insecure.","Disabling all administrator tasks|It would stop work."],
 "Just-in-time elevation limits the time privileged access exists.")
# 1.2 concepts
S(C,"1.2","A company logs every administrator action and stores logs where administrators cannot alter them. Which security principle does this MOST support?",
 "Accountability and non-repudiation",["Availability of services|Logs do not keep systems running.","Confidentiality of the logs|It concerns secrecy, not proof.","Elasticity of the network|It concerns scaling."],
 "Protected logs prove who did what.")
S(C,"1.2","A company uses a gap analysis to compare its current controls with the controls required by a standard. What is the purpose of this activity?",
 "To identify missing or weak controls to be improved",["To prove that all controls are perfect|It looks for gaps.","To replace the standard|It compares to the standard.","To eliminate the need for audits|It supports audits."],
 "Gap analysis shows where controls fall short.")
S(C,"1.2","A company wants to be able to prove that a message was sent by a specific person and cannot later be denied. Which concept does this describe?",
 "Non-repudiation",["Availability|It means access to systems.","Obfuscation|It means disguising data.","Redundancy|It means duplicating systems."],
 "Non-repudiation prevents someone denying their action.")
