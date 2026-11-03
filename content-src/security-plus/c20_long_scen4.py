"""Security+ long scenarios (round 4). Multi-sentence, one BEST answer. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"
S(C,"1.3","A company runs a public website and wants visitors to be sure they are talking to the real company and not a fake copy. The site already encrypts traffic. Which control proves the site's identity?",
 "A certificate issued by a trusted certificate authority",["A longer symmetric key for the session|Key length does not prove identity.","A hash of the home page shown in the footer|An attacker can copy it.","A stronger password for the web server|It does not prove identity to visitors."],
 "Certificates signed by a trusted CA let browsers verify the server's identity.")
S(C,"1.3","An attacker copies a bank's HTTPS login page and obtains a certificate for a look-alike domain. Users who type the address correctly still reach the real site. Which attack does the certificate NOT help the attacker with?",
 "Impersonating the real domain name",["Encrypting the traffic to the fake site|The fake site can use TLS.","Making the browser show a padlock on the fake domain|A valid certificate gives a padlock.","Hiding the fake site from simple filters|Encryption hides content from filters."],
 "A certificate covers only the domain it was issued for, so the real domain cannot be impersonated.")
S(C,"1.1","A company installs cameras at its entrances, adds a security policy and trains staff to challenge strangers. Which control categories do these three measures BEST represent?",
 "Technical, managerial and operational",["Corrective, compensating and directive|These are types, not the categories described.","Physical, preventive and detective|Two of these are types, not categories.","Deterrent, detective and recovery|These are types, not the categories described."],
 "Cameras are technical, policy is managerial and training is operational.")
S(T,"2.1","A group with large funding and long-term goals quietly maintains access to a defence contractor's network for months to copy designs. Which actor and motivation fit BEST?",
 "A nation-state seeking espionage",["A hacktivist seeking publicity|Publicity would not require staying hidden.","A script kiddie seeking fun|The operation shows funding and patience.","An insider seeking revenge|The actor is external."],
 "Persistent, well-funded access for stealing designs matches a nation-state.")
S(T,"2.3","A hospital's legacy imaging server runs an obsolete OS. The vendor no longer provides patches and the system cannot be replaced for two years. Which vulnerability category does this represent?",
 "End-of-life software with no vendor support",["A zero-day with no public details|The flaws are known, not hidden.","A misconfiguration of the firewall|The software itself is the issue.","A weak password policy|Passwords are not the issue."],
 "Unsupported software cannot receive fixes, so known flaws persist.")
S(T,"2.2","An employee receives a call from someone claiming to be from IT who says the account will be locked unless the employee reads out a code just sent by text. Which attack is this?",
 "Vishing aimed at stealing an MFA code",["Smishing using a link in a text|The attack is a phone call.","Tailgating into the building|It is not a physical entry.","Typosquatting a website|No fake website is described."],
 "A voice call that tricks a user into revealing an MFA code is vishing.")
S(T,"2.4","A user reports that their mouse moves by itself and files are opening. The IT team finds an unfamiliar remote administration tool running as a service. What should the team do FIRST?",
 "Isolate the machine and preserve evidence before cleaning it",["Delete the tool and return the PC at once|Evidence and the entry route would be lost.","Ask the user to restart the machine and see|The attacker may remain.","Wait to see what the attacker does next|Damage may continue."],
 "Containment and evidence preservation come before eradication.")
S(T,"2.4","An analyst sees thousands of small outbound DNS queries with long random-looking subdomains from one server to a single external domain. Which activity does this MOST likely indicate?",
 "Data exfiltration through DNS tunnelling",["A normal software update check|Updates do not use random long labels.","A failed DHCP lease renewal|DHCP does not use DNS this way.","A printer searching for drivers|It would not send this volume."],
 "Encoded data inside DNS names is a common exfiltration technique.")
S(T,"2.5","A company wants to reduce the damage if attackers steal employee credentials through phishing. It already uses passwords. Which mitigation is MOST effective?",
 "Require phishing-resistant multi-factor authentication",["Make passwords longer and change them monthly|Stolen passwords still work.","Block all email attachments permanently|It does not stop credential theft.","Disable the company's website|It is not a mitigation."],
 "A second factor that cannot be phished stops stolen passwords from granting access.")
S(A,"3.1","A company wants to run an application whose developers it does not trust fully. The application should be unable to affect the host if it is compromised. Which approach is BEST?",
 "Run it in an isolated container or sandbox with limited rights",["Run it as an administrator for compatibility|It increases risk.","Run it on the domain controller for speed|It places it in a critical system.","Disable all logging to reduce overhead|It removes visibility."],
 "Isolation contains a compromised application.")
S(A,"3.2","An organisation wants to inspect traffic between its internal servers for malware, but the servers are on the same subnet and traffic never crosses a firewall. Which design change BEST helps?",
 "Segment the servers behind a firewall",["Add more switches to the same subnet|Traffic still does not cross a firewall.","Use a longer cable between the servers|It does not inspect traffic.","Place all servers on the guest network|It reduces security."],
 "Segmentation forces traffic through inspection points.")
S(A,"3.3","A company stores sensitive documents in a cloud storage service and wants to ensure that the provider cannot read them even if its staff are compromised. Which approach is BEST?",
 "Encrypt the data before upload with keys the company holds",["Use the provider's default encryption only|The provider holds the keys.","Share the bucket link with a long random name|It is not encryption.","Compress the files before upload|Compression does not protect them."],
 "Client-side encryption with customer-held keys prevents provider access.")
S(A,"3.3","A bank wants to prevent employees from emailing customer card numbers outside the company, without blocking all email. Which control is BEST?",
 "Data loss prevention rules that detect and block card numbers",["Block the email server completely|It stops all work.","Ask employees to promise not to send them|It is not a control.","Encrypt the inbox with a shared password|It does not stop sending."],
 "DLP inspects content and enforces policy on sensitive patterns.")
S(A,"3.4","A company's critical application must recover from a regional outage within four hours, and losing more than 15 minutes of data is unacceptable. Which statement describes these requirements?",
 "RTO is four hours and RPO is 15 minutes",["RTO is 15 minutes and RPO is four hours|The two values are reversed.","Both RTO and RPO are four hours|The data-loss limit is 15 minutes.","Both RTO and RPO are 15 minutes|The recovery time limit is four hours."],
 "RTO is how long recovery may take; RPO is how much data may be lost.")
S(O,"4.1","A company deploys hundreds of laptops and wants every one to have the same security settings, with drift detected automatically. Which approach is BEST?",
 "A secure baseline enforced by configuration management",["Let each user set their own configuration|Settings would vary widely.","A printed checklist given to each user|Compliance would be uncertain.","A weekly email asking users to check settings|Drift would go undetected."],
 "Baselines enforced by tooling give consistency and detect drift.")
S(O,"4.2","A company cannot say how many laptops it owns or who has them, and some were lost without being noticed. Which practice would BEST address this?",
 "Maintain an asset inventory with assignment and tracking",["Buy more laptops to cover losses|It does not fix tracking.","Disable asset tags to save time|It removes tracking.","Rely on employees to report losses|It is unreliable."],
 "You cannot protect what you cannot see; inventories show what exists and who has it.")
S(O,"4.4","A security team wants to know whether a suspicious file hash seen on one workstation appears elsewhere, and which hosts have run it. Which tool is MOST useful?",
 "Endpoint detection and response with threat hunting",["A spreadsheet of employee names|It holds no telemetry.","The company's printer logs|They are unrelated.","A static brochure from the vendor|It is not telemetry."],
 "EDR provides endpoint telemetry to search for indicators across hosts.")
S(O,"4.5","A company wants all inbound email checked for spoofed senders using records published in DNS, with reporting on failures. Which combination is BEST?",
 "SPF, DKIM and DMARC",["WEP and WPA|They are wireless security protocols.","TFTP and SNMP|They are not email authentication.","FTP and Telnet|They are insecure protocols."],
 "SPF, DKIM and DMARC authenticate senders and report on failures.")
S(O,"4.6","An organisation wants a single place to define who can access which application and to review that access regularly, replacing local accounts on each system. Which solution fits BEST?",
 "Centralised identity and access management",["Separate local accounts on every system|Management is fragmented.","A shared spreadsheet of passwords|It is insecure.","Open access for all internal users|It lacks control."],
 "Central IAM supports consistent provisioning, review and removal.")
S(O,"4.7","A team spends hours each day disabling accounts of employees who have left. Auditors found some accounts still active. Which change would BEST improve both speed and accuracy?",
 "Automate deprovisioning from the HR system",["Ask managers to email IT when they remember|It is inconsistent.","Disable accounts once a year|Access lingers too long.","Give every leaver one more month of access|Risk increases."],
 "Automation tied to HR events removes delay and human error.")
S(O,"4.8","After a phishing campaign, several users report clicking a link but cannot say if they entered their password. Which action should the incident team take FIRST?",
 "Reset the affected credentials and review sign-in logs",["Wait to see if accounts are used|Damage may already be happening.","Send an apology email and close the case|The risk remains.","Block all email for a week|It is disproportionate."],
 "Assume credentials may be exposed, reset them and look for misuse.")
S(O,"4.8","During a forensic investigation, an analyst must collect evidence from a running computer. Which item is MOST volatile and should be captured FIRST?",
 "The contents of memory",["The hard drive image|It is more stable than memory.","Archived backup tapes|They are stable.","Printed logs in a cabinet|They are stable."],
 "Order of volatility starts with memory and running state.")
S(G,"5.1","A company has a policy that employees must not install unapproved software. Staff keep doing it because they need tools quickly. What is the BEST way to improve compliance?",
 "Offer an approved software catalogue and a fast request process",["Fine every employee who installs software|It does not solve the need.","Remove the policy so nobody breaks it|Risk would rise.","Install monitoring and say nothing|It is not transparent or effective."],
 "Policies work when approved alternatives meet users' real needs.")
S(G,"5.2","A team lists a risk of server failure with a 20 percent yearly likelihood and a 50,000 dollar impact. A mirrored server costs 4,000 dollars a year. Which conclusion is MOST reasonable?",
 "The control costs less than the 10,000 dollar expected loss, so it is justified",["The control costs more than the loss, so reject it|The expected loss is 10,000.","The risk should be ignored because it is below 100 percent|It still has a cost.","The server should be removed from service|It is needed."],
 "ALE is 10,000 a year, which exceeds the 4,000 control cost.")
S(G,"5.3","A company outsources payroll and learns that the provider suffered a breach affecting the company's staff data. Which clause in the contract would have BEST helped the company respond?",
 "Breach notice terms and audit rights",["A discount for early payment|It is unrelated to response.","A longer contract term|It does not help response.","A free logo design|It is unrelated."],
 "Notification and audit rights help manage third-party incidents.")
S(G,"5.4","A company sells to customers in several countries and must follow different privacy laws. Which approach BEST helps keep compliance manageable?",
 "Map data flows and apply a baseline meeting the strictest requirements",["Ignore laws outside the home country|Violations could occur.","Collect no data and shut down the business|It is disproportionate.","Ask customers to read every law themselves|It is not a control."],
 "A baseline built to the strictest rules simplifies multi-jurisdiction compliance.")
S(G,"5.5","An external audit finds that backup restores were never tested. Management argues the backup jobs show success every night. What should the auditor say?",
 "Success messages do not prove recoverability, so restores must be tested",["Nightly success messages prove backups are fine|They do not prove restores work.","Testing is unnecessary for cloud backups|Restores can still fail.","Backups should be deleted to save space|Recovery would be impossible."],
 "Only a restore test proves backups can actually be recovered.")
S(G,"5.6","A company wants new employees to report suspected phishing quickly and without fear. Which measure BEST supports this?",
 "A simple report button and a no-blame culture",["Public shaming of anyone who clicks|It discourages reporting.","A requirement to investigate alone|It delays response.","Removing all email from new staff|It is disproportionate."],
 "Easy reporting and no blame increase the rate of reports.")
S(T,"2.3","A web application lets users upload files, and an attacker uploads a script that runs on the server when requested. Which is the BEST preventive control?",
 "Validate file type and content, and store uploads outside the web root",["Increase the upload size limit|It does not stop scripts.","Rename uploaded files in uppercase|Scripts can still execute.","Show a warning to users before uploading|It does not stop an attacker."],
 "Validation and non-executable storage stop uploaded scripts from running.")
S(A,"3.2","A manufacturer wants to connect an old industrial controller to the corporate network for monitoring. The controller cannot run security software. Which design is BEST?",
 "Place it in an isolated zone behind a firewall",["Connect it directly to the main office network|It exposes it to attack.","Expose it to the internet for vendor access|It is highly risky.","Share the administrator password with all staff|It is insecure."],
 "Isolate and tightly control devices that cannot defend themselves.")
S(O,"4.3","A scan finds the same critical vulnerability on 400 servers. Patching all at once could disrupt production. Which approach is BEST?",
 "Patch in phases, starting with the most exposed and critical servers",["Skip patching until the next major upgrade|Exposure continues.","Patch all servers at once during peak hours|Outages could result.","Patch only the least important servers first|The riskiest remain exposed."],
 "Phased, risk-ranked patching balances security and availability.")
