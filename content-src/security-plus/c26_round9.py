"""Security+ round 9: long scenarios on the objectives with the lowest applied share. Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"
S(G,"5.1","A company is rolling out a policy that bans personal cloud storage for work files. Employees complain it slows them down, and shadow IT is growing. The CISO must choose the BEST way to improve compliance. What should the CISO do?",
 "Provide an approved, easy-to-use storage service and explain the policy",["Add a harsher penalty to the policy|It does not meet the need behind the behaviour.","Block every website the company does not own|It is disruptive and unmaintainable.","Remove the policy to avoid conflict|It leaves the risk unmanaged."],
 "Policies work best when approved alternatives meet legitimate needs.")
S(G,"5.1","An auditor finds that three policies conflict about how long customer data may be kept. Teams follow whichever they read first. What is the BEST fix?",
 "Consolidate into one owned policy with a defined review cycle",["Add a fourth policy to cover the gap|It adds more conflict.","Tell teams to use their own judgement|It is inconsistent.","Delete all policies and rely on training|There is no authoritative rule."],
 "A single authoritative policy with an owner avoids conflicting guidance.")
S(O,"4.5","A company has branch offices that each run their own firewalls with different rules, and some branches allow outdated protocols. Management wants consistent policy and visibility. Which approach BEST fits?",
 "Centralised firewall management with a common rule baseline",["Let each branch manager set rules independently|It is inconsistent.","Remove firewalls at small branches|It removes protection.","Use one shared admin account at every branch|It lacks accountability."],
 "Central management with baselines gives consistency and visibility.")
S(O,"4.5","A company wants users to reach internal web apps from home without a full VPN, using device checks and per-app access. Which solution BEST fits?",
 "Zero trust network access with per-application policies",["Open the apps directly to the internet|It exposes them.","A shared VPN password for all staff|It lacks per-user control.","Allow only office networks|It does not support remote staff."],
 "ZTNA grants access per application after verifying user and device.")
S(O,"4.5","An analyst notices that outbound traffic to uncommon countries is not logged anywhere because the firewall logs are only stored locally and overwritten weekly. Which change would BEST improve detection and investigation?",
 "Send logs to a central store with longer retention",["Reduce the logging level to save disk|It reduces visibility.","Turn off logging on the firewall|It removes data.","Back up the logs to a USB stick monthly|It is slow and not searchable."],
 "Central, retained logs support detection and forensics.")
S(A,"3.1","A company must run workloads that process regulated data. It wants cloud scale but dedicated hardware and tight control. Which model BEST fits?",
 "A private or dedicated cloud environment",["A shared public cloud with default settings|It offers less control.","An unmanaged personal laptop|It is not suitable.","A community drive with open access|It is not secure."],
 "Dedicated environments give more isolation and control.")
S(A,"3.1","A developer team wants to deploy code without managing servers or operating systems, paying per execution. Which cloud service model fits BEST?",
 "Function as a service (serverless)",["Infrastructure as a service|The customer manages the OS.","A private data centre|It needs hardware.","Software as a service|It is a finished application."],
 "Serverless runs code on demand with no server management.")
S(A,"3.1","A company discovers that data in a cloud storage service was exposed because a bucket was set to public. Which control would BEST detect and prevent this in future?",
 "Cloud security posture management with policy checks",["A longer password policy|It is not related.","More frequent room cleaning|It is not related.","Replacing the cloud provider every year|It does not fix configuration."],
 "CSPM finds and can block risky cloud configurations.")
S(A,"3.4","A company's primary site fails. It needs critical systems running within one hour at another location using replicated data, and accepts a higher cost. Which option is BEST?",
 "A hot site with near-real-time replication",["A cold site with empty racks|Recovery would take days.","A warm site restored from last month's tapes|It is too slow.","Ordering new servers after the incident|It is too slow."],
 "Hot sites are ready to run quickly with current data.")
S(A,"3.4","A bank requires that a failure of one component should not interrupt service. Which design principle does this describe?",
 "Redundancy to remove single points of failure",["Obscurity to hide components|It does not provide availability.","Non-repudiation of logs|It does not provide availability.","Data masking|It does not provide availability."],
 "Redundant components keep services running when one fails.")
S(A,"3.4","A company stores backups on a disk in the same room as the servers. A fire destroys both. Which backup practice would have BEST prevented the loss?",
 "An off-site copy, as in 3-2-1",["Using a faster disk|Speed does not prevent loss.","Encrypting the backup disk|It does not protect against fire.","Backing up less often|It increases data loss."],
 "Off-site copies protect against site-wide disasters.")
S(O,"4.6","A company wants a user to prove who they are using a phone prompt after entering a password. An attacker keeps sending prompts until the user taps Approve out of annoyance. Which attack is this?",
 "MFA fatigue (push bombing)",["Password spraying|It guesses passwords.","Tailgating|It is physical.","Typosquatting|It uses fake domains."],
 "Repeated prompts try to trick users into approving.")
S(O,"4.6","To stop MFA fatigue attacks, which change would help MOST?",
 "Use number matching or FIDO keys",["Send more push prompts|It makes fatigue worse.","Remove the password requirement|It weakens security.","Let users disable MFA|It weakens security."],
 "Number matching and phishing-resistant methods block blind approval.")
S(O,"4.6","A company has a former employee whose account still shows logins from a new country after they left. Which process failure and fix MOST likely apply?",
 "Deprovisioning failed, so tie account removal to HR exits",["The firewall is too strict, so loosen it|It is unrelated.","The password is too long, so shorten it|It is unrelated.","The VPN is too fast, so slow it|It is unrelated."],
 "Accounts must be disabled automatically when staff leave.")
S(G,"5.5","An external auditor asks for evidence that vulnerability scans are run quarterly and that critical findings are fixed within 30 days. Which evidence is MOST convincing?",
 "Dated scan reports and a ticket history showing remediation",["A statement from the manager that it is done|It is not evidence.","A screenshot of the scanner's logo|It is not evidence.","An invoice for the scanner licence|It does not show operation."],
 "Auditors rely on records that show the control operated.")
S(G,"5.5","An internal audit finds that three controls were never tested during the year. The risk team says nothing went wrong, so testing is unnecessary. What should the auditor recommend?",
 "Test the controls, because lack of incidents does not prove effectiveness",["Skip testing because there were no incidents|It gives false assurance.","Remove the controls from the register|It hides the gap.","Test only the controls that failed|Untested controls are unknown."],
 "Absence of incidents is not evidence that controls work.")
S(O,"4.3","A company applies patches to servers but never rescans afterwards. Later, an attacker exploits a flaw the team believed was fixed. Which step was MISSING?",
 "Validation scanning to confirm remediation",["More frequent password changes|They are unrelated.","A larger firewall|It does not confirm fixes.","A new logo for the report|It is unrelated."],
 "Rescans confirm that fixes were applied successfully.")
S(O,"4.3","A scan reports 5,000 findings. The team has capacity to fix 200 this month. Which approach is BEST?",
 "Rank by exploitability and asset value",["Fix findings alphabetically|It ignores risk.","Fix the lowest severity first|Risk remains.","Close all findings as accepted|It hides the risk."],
 "Risk-based prioritisation focuses effort where it reduces risk most.")
S(C,"1.2","A company runs a change window where an engineer applies an emergency fix at night without approval. The change breaks a payment system. Which principle was ignored?",
 "Change management and rollback",["Non-repudiation|It concerns proof of action.","Data masking|It hides values.","Obfuscation|It hides code."],
 "Change control reduces the risk of unplanned outages.")
S(O,"4.7","A company wants to automatically isolate a workstation when its EDR detects ransomware behaviour, without waiting for an analyst. Which approach BEST achieves this?",
 "An automated response playbook tied to the EDR alert",["A weekly manual review of alerts|It is too slow.","An email to the user asking them to unplug it|It depends on the user.","A larger SIEM storage quota|It does not respond."],
 "Automation contains threats faster than manual steps.")
S(O,"4.7","A team writes a script that disables accounts for staff flagged by HR as terminated. Before running it in production, what should they do FIRST?",
 "Test it in a non-production environment with safe data",["Run it on production during peak time|A bug could lock out staff.","Give it domain admin rights with no logging|It increases risk.","Skip testing because it is a small script|Errors can have large impact."],
 "Automation must be tested to avoid unintended outages.")
S(G,"5.4","A company handles personal data of EU residents. A customer asks what data is held about them and requests a copy. Which compliance right is this?",
 "The right of access",["The right of obscurity|It is not a right.","The right of denial|It is not a right.","The right of encryption|It is not a right."],
 "Data subjects can ask for a copy of their personal data.")
S(G,"5.6","A security team wants to measure whether awareness training changes behaviour. Which metric is MOST useful?",
 "The rate of simulated phishing clicks and reports over time",["The number of slides in the training|It does not measure behaviour.","The length of the training video|It does not measure behaviour.","The number of employees in the company|It does not measure behaviour."],
 "Behavioural metrics show whether training works.")
S(G,"5.6","A new employee clicks a real phishing link on their first day and tells nobody for two days. Which programme gap is MOST likely?",
 "Employees do not know how or are afraid to report incidents",["The firewall is too fast|It is unrelated.","The email server has too much space|It is unrelated.","The company has too few printers|It is unrelated."],
 "Clear reporting channels and a no-blame culture speed response.")
X(O,"4.6","A company wants to improve account security for administrators. Select TWO measures that BEST help.",
 ["Require MFA for administrative sign-in","Use separate privileged accounts from everyday accounts"],["Share one admin account among the team|It lacks accountability.","Disable audit logs for admin actions|It removes visibility.","Allow admins to reuse their personal password|It is risky."],
 "MFA and separate privileged accounts reduce credential risk.")
X(A,"3.4","A company wants strong data resilience. Select TWO practices that BEST support it.",
 ["Keep an offline or immutable backup copy","Test restoring from backups regularly"],["Store all backups on the production server|They are lost with it.","Never test restores to avoid disruption|Untested backups may fail.","Delete old backups every day|There would be no history."],
 "Isolated copies and regular restore tests make backups dependable.")
X(G,"5.5","An audit committee asks how the company demonstrates that policies are followed. Select TWO activities that provide evidence.",
 ["Periodic compliance assessments","Management review of control test results"],["A poster on the wall|It is not evidence.","A verbal promise from staff|It is not evidence.","A company newsletter|It is not evidence."],
 "Assessments and reviewed test results show that policy is followed.")
