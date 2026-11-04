"""CISSP round 6: long scenarios (manager's risk viewpoint). Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
R="CS-Risk";A="CS-Asset";H="CS-Arch";N="CS-Net";I="CS-IAM";X="CS-Assess";O="CS-Ops";D="CS-SDLC"
S(R,"1.9","A company's critical payment application depends on a single vendor. The vendor warns it may be acquired and support could end. The security manager must advise the executive team. Which recommendation is BEST?",
 "Assess the dependency risk and plan alternatives or escrow arrangements",["Ignore it until support actually ends|The risk should be managed now.","Remove all security controls to cut costs|It increases risk.","Ask the vendor to guarantee in a phone call|It is not binding."],
 "Supplier concentration is a business risk managed through planning and contract measures.")
S(R,"1.3","A newly appointed CISO finds that policies exist but nobody is accountable for enforcing them. Incidents repeat because control owners are unclear. What should the CISO do FIRST?",
 "Define roles and accountability, with owners for each control",["Write more policies to replace the old ones|Ownership is the gap.","Buy additional tools for monitoring|Tools do not fix accountability.","Ask auditors to enforce the policies|Auditors are independent."],
 "Governance depends on clear ownership and accountability.")
S(A,"2.6","A company stores health data in a cloud service used across several regions. Regulators require that only authorised staff see identifiable patient data, and analysts need statistics. Which approach BEST meets both needs?",
 "De-identify or pseudonymise data for analysis and restrict access to identifiers",["Give analysts full access to identified records|It violates the requirement.","Remove all patient data from the cloud|It prevents analysis.","Share the data publicly after removing the names only|Re-identification may be possible."],
 "De-identification supports analytics while protecting identity.")
S(H,"3.5","A company discovers that its application accepts connections from clients that use weak, deprecated encryption settings. Some old partners still depend on them. What should the security manager do?",
 "Phase out weak settings with partner notice",["Leave the weak settings permanently|The risk persists.","Disable them tonight without notice|It could break business.","Hide the weakness from auditors|It is unethical."],
 "Risk-based phasing balances security and business impact.")
S(N,"4.2","A company's wireless network authenticates staff with a shared passphrase that has been the same for five years and was shared with former contractors. Which improvement is BEST?",
 "Use enterprise authentication such as 802.1X with individual credentials",["Change the passphrase once and share it again|The same problem will return.","Hide the network name|It is not authentication.","Reduce signal strength|It does not fix credentials."],
 "Individual credentials allow revocation and accountability.")
S(I,"5.2","A company wants to authenticate service accounts used by automated jobs. Currently passwords are stored in scripts. Which change is BEST?",
 "Use a secrets management system with automatic rotation",["Move the passwords into a comment at the top|They remain exposed.","Share one password across all jobs|It increases blast radius.","Disable authentication for internal jobs|It removes control."],
 "Secrets should be centrally stored, controlled and rotated.")
S(I,"5.4","A company's finance system lets any manager approve any payment. An auditor wants controls that reflect each manager's authority limits. Which approach is BEST?",
 "Role-based or attribute-based rules limiting approval amounts by role",["Allow every manager to approve unlimited amounts|It ignores limits.","Remove approval steps for speed|It removes control.","Use a shared approver account|It removes accountability."],
 "Authorisation rules should match delegated authority.")
S(X,"6.4","A vulnerability assessment shows hundreds of findings. Executives ask for a one-page summary that helps them decide where to invest. Which content is BEST?",
 "Top risks by business impact with recommended actions and costs",["The raw scanner output|It is not decision ready.","A list of all CVE identifiers|It lacks context.","A statement that everything is critical|It does not prioritise."],
 "Executives need prioritised risk, not raw data.")
S(O,"7.4","A data centre administrator needs to retrieve production data from a failed disk and the vendor engineer asks to take the disk offsite. The disk holds regulated data. What should the manager require?",
 "Verified data protection such as encryption and a non-disclosure and disposal agreement",["Let the engineer take it with no conditions|Data would be exposed.","Throw the disk in a normal bin|It is unsafe.","Wipe it with a single pass of zeros without records|Evidence of sanitisation is missing."],
 "Third-party handling of media needs controls and documented assurance.")
S(O,"7.7","A company runs an intrusion detection system that generates many alerts, but analysts cannot tell real attacks from normal activity. Which action is BEST?",
 "Establish baselines and tune detection rules with context",["Disable the system|Attacks would go unnoticed.","Add more sensors without changing rules|It adds noise.","Ignore alerts during business hours|Attacks can occur then."],
 "Tuning against normal behaviour reduces false alerts.")
S(O,"7.12","A company tests its disaster recovery plan with a full failover and finds a critical application takes six hours to restore, but the business impact analysis allows two. What should management do?",
 "Record the gap, correct the plan and retest until the objective is met",["Declare the plan successful because it worked eventually|It missed the objective.","Change the business objective to six hours without review|Objectives come from the business.","Delete the test results|It hides the gap."],
 "Tests must be measured against recovery objectives.")
S(D,"8.2","A development team uses a public code repository and accidentally commits a cloud access key. Which action should the security manager require FIRST?",
 "Revoke and rotate the key, then review access logs",["Delete the commit and assume no one saw it|Copies may exist.","Make the repository private and continue|The key remains valid.","Wait to see if anyone abuses it|It could already be abused."],
 "Exposed secrets must be treated as compromised.")
