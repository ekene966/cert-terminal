"""Security+ long scenarios (round 2): multi-sentence situations, several plausible answers, one BEST. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"
S(O,"4.8","At 02:10 the SIEM alerts that a finance workstation is sending large encrypted uploads to an unfamiliar cloud storage site. The user is on leave and the account is still signed in. The analyst has confirmed the alert is genuine. What should the analyst do FIRST?",
 "Isolate the workstation from the network and preserve its state",["Wipe and reimage it to remove the threat quickly|Evidence of the intrusion would be destroyed.","Ask the user to change the password when they return|The exfiltration continues in the meantime.","Block the cloud site and close the ticket|The compromised host and its cause remain."],
 "Containment comes first after confirmation, and preserving state keeps evidence for the investigation.")
S(O,"4.8","A web server was breached through an unpatched application. The team has isolated it and removed the malware. Management wants service restored today. Which step must be completed BEFORE returning it to production?",
 "Rebuild or verify the server, patch the flaw and confirm no persistence remains",["Reconnect it and watch the logs for a day|The same flaw could be exploited again.","Restore it from the infected server's latest backup|The backup may contain the compromise.","Change the server's hostname so attackers lose it|Attackers will find it by address."],
 "Recovery requires removing the cause and proving the system is clean before it is trusted again.")
S(T,"2.4","A user reports that a bank website looks right but the browser shows a certificate warning on the login page. Other staff on the same Wi-Fi report the same warning only for banking sites. Which explanation is MOST likely?",
 "An on-path attacker is intercepting traffic on the network",["The bank forgot to renew its certificate on all its sites|Only one network sees the warning.","The users' browsers need a different font|Fonts do not trigger certificate warnings.","The bank's DNS provider has lost the zone|Browsers would not reach any page."],
 "A warning seen only on one network for specific sites points to interception such as a rogue access point.")
S(T,"2.4","An administrator sees dozens of failed logins for one account, followed by one success from the same address, then a new mailbox forwarding rule to an outside address. Which sequence of events does this MOST likely show?",
 "A brute-force compromise followed by data collection",["A legitimate user forgetting a password and setting a rule|The forwarding rule to an outside address is hostile.","A denial-of-service attack on the mail server|Service was not degraded.","A routine software update on the mailbox|Updates do not change forwarding rules."],
 "Repeated failures then success, then an external forwarding rule, is a typical account takeover pattern.")
S(T,"2.2","A company's new office has an unlocked meeting-room network socket that connects to the corporate LAN. A visitor plugs in a small device that later gives a remote attacker access. Which control would have BEST prevented this?",
 "Port-based network access control with authentication",["A stronger password policy for staff|The device never used a staff password.","A longer retention period for logs|Logs do not prevent the connection.","An annual security awareness course|Training does not secure an open port."],
 "Authenticating devices before granting access blocks rogue hardware on open ports.")
S(A,"3.2","A hospital must let doctors view patient records from personal tablets while keeping patient data off the devices. The solution must also work if the tablet is lost. Which approach BEST meets this?",
 "Virtual desktop access with no local storage and multi-factor sign-in",["Allow doctors to copy records to the tablet for offline use|Data would be stored on the lost device.","Email the records to a personal account for viewing|Data would leave the hospital's control.","Give each doctor a shared account for convenience|Shared accounts remove accountability."],
 "Remote desktops keep the data in the data centre and the device only displays it.")
S(A,"3.3","A software company stores customer card data and wants developers to test with realistic data without ever seeing real numbers. The testing must still check card-format validation. Which control BEST fits?",
 "Tokenisation or format-preserving masking of the card numbers",["Encrypt the entire database and share the key with testers|Testers could decrypt the real numbers.","Use random text strings in the card field|Format validation would fail.","Remove the card field and skip those tests|Required tests would be skipped."],
 "Tokens and format-preserving masks keep structure without exposing real values.")
S(A,"3.4","A manufacturer's plant control system cannot be taken offline for more than five minutes a year. The primary server fails once a quarter on average. Which design change BEST meets the availability requirement?",
 "A redundant failover pair with automatic switchover",["A single larger server with more RAM|It remains a single point of failure.","A weekly backup stored on tape|Restoring would take hours.","A longer maintenance window each quarter|It increases downtime."],
 "High availability needs redundancy with automatic failover to avoid long outages.")
S(O,"4.3","A scan reports a critical vulnerability on a server that stores customer data. The patch needs a restart, and the business refuses downtime until the next quarter. Which action BEST manages the risk until then?",
 "Isolate it and add a virtual patch with monitoring",["Accept the risk silently and do nothing|The risk is high and should be mitigated.","Take the server offline permanently now|The business needs the service.","Delete the vulnerability from the report|This hides the problem."],
 "When patching must wait, compensating controls reduce exposure and the risk is documented.")
S(O,"4.4","A security team has hundreds of alerts per day from many tools, and analysts miss real incidents. Management wants fewer manual steps for common tasks like blocking an address or disabling an account. Which approach BEST helps?",
 "Automate routine responses with SOAR playbooks",["Hire an analyst for every tool|It does not scale and keeps the manual work.","Turn off low severity alerts permanently|Real incidents may be hidden.","Print the alerts and review them weekly|Detection becomes slow."],
 "SOAR playbooks automate repeatable steps so analysts can focus on real incidents.")
S(O,"4.6","A company's employees use cloud applications from home and the office. The security team wants to grant access based on user, device health and location instead of network position. Which approach is this?",
 "Zero trust with conditional access",["A larger perimeter firewall|It still trusts the network location.","A shared VPN password|It does not check device health.","Port forwarding to each app|It exposes the applications."],
 "Conditional access evaluates identity and context on every request.")
S(G,"5.2","A retailer's risk assessment finds that a data breach could cost 2 million dollars, with a likelihood of once in ten years. A control that fully prevents it costs 500,000 dollars a year. Which conclusion is MOST reasonable?",
 "The control costs more than the expected loss, so a cheaper option should be considered",["Buy the control because any control is worth it|Cost should be weighed against loss.","Ignore the risk because it is rare|A severe loss still needs a response.","Transfer all liability by changing the company name|This does not transfer risk."],
 "ALE is 200,000 a year, less than the 500,000 control cost, so a different treatment may be better.")
S(G,"5.3","A company wants to use a small vendor for payroll processing. The vendor has no independent audit report, and the contract contains no security requirements. Which action should the company take FIRST?",
 "Assess the vendor's controls and add security and breach-notification terms",["Sign the contract to keep the project on schedule|The risk would be unmanaged.","Ask the vendor to promise it is secure in an email|A promise is not evidence.","Choose the vendor with the cheapest price|Price is not a control."],
 "Third-party risk needs due diligence and contractual protections before onboarding.")
S(G,"5.4","A company in the EU collects customer data and a customer asks for all personal data to be deleted. Backups contain some of that data. What should the privacy officer do?",
 "Handle the request lawfully and document the backups",["Refuse because backups cannot be changed|Rights requests must be handled lawfully.","Delete only the customer's email address|Required data may remain.","Ignore the request until the customer calls again|Legal deadlines apply."],
 "Privacy law requires timely handling of erasure requests, with documented treatment of backups.")
S(G,"5.5","An internal audit finds that three administrators share one privileged account, so actions cannot be attributed to a person. Management says it is convenient. What should the auditor recommend?",
 "Assign individual accounts and log privileged activity",["Keep the shared account but change its password yearly|Attribution is still impossible.","Give all staff the same privileges for fairness|This increases risk.","Remove logging so nobody is blamed|This removes accountability."],
 "Individual accounts with logging provide accountability for privileged actions.")
S(C,"1.2","A new employee needs access to a payroll system. The company policy requires that no single person can both create a payment and approve it. Which security concept does this policy BEST reflect?",
 "Separation of duties",["Least privilege only|It limits access but not dual control.","Defence in depth|It layers controls.","Non-repudiation|It proves who acted."],
 "Splitting create and approve prevents one person committing fraud alone.")
S(C,"1.3","A company must send signed contracts to a partner and prove later that the partner received an unaltered copy. Which combination of controls BEST provides both integrity and proof of origin?",
 "A hash of the document signed with the sender's private key",["Encrypting the document with a shared symmetric key|It does not prove origin.","Compressing the document before sending|It gives neither property.","Sending the document and its hash by the same email|The hash could be replaced."],
 "A digital signature protects integrity and proves origin.")
