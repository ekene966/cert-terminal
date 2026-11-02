"""CISSP scenario questions: pick the BEST answer from a manager's point of view. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
R="CS-Risk";A="CS-Asset";H="CS-Arch";N="CS-Net";I="CS-IAM";X="CS-Assess";O="CS-Ops";D="CS-SDLC"
S(R,"1.1","A security manager discovers a serious flaw in a business-critical system just before a major product launch. What should the manager do FIRST?",
 "Assess the risk and report it to senior management for a decision",["Delay the launch without telling anyone|Business decisions belong to management.","Ignore it until after the launch|Known serious risk must be escalated.","Fix it quietly without testing|Untested changes add risk."],
 "Security supports business decisions by informing management about risk.")
S(R,"1.9","A project's risk assessment shows a loss of 100,000 dollars with a 10 percent yearly likelihood. A control costs 15,000 dollars a year and removes the risk. What should management conclude?",
 "It costs more than the 10,000 dollar loss, so it is not cost-effective",["Buy it, because any control is justified|Cost must be weighed against loss.","Reject it because risk cannot be quantified|The risk was quantified.","Transfer all risk by ignoring it|Ignoring is not transfer."],
 "ALE is 10,000, which is less than the control's yearly cost.")
S(R,"1.4","An employee at a company in another country is asked to hand over customer data to a local authority. What should the company do first?",
 "Consult legal counsel on the applicable laws before responding",["Hand over everything immediately|This could violate other laws.","Refuse without consulting anyone|This may breach legal duties.","Delete the data before the request is processed|Destroying data may be illegal."],
 "Legal review determines what is required or permitted.")
S(R,"1.12","A key vendor will not allow the company to audit its controls. What is the BEST way to handle this risk?",
 "Obtain a SOC 2 report and add terms to the contract",["Accept the vendor's verbal assurance|This provides no evidence.","Cancel the relationship at once|This may be unnecessary.","Audit the vendor without permission|This is unauthorised."],
 "Independent reports and contract terms provide assurance when direct audits are refused.")
S(A,"2.2","A company wants to decide who is accountable for protecting a customer database. Who is the BEST choice?",
 "The data owner, usually a senior business manager",["The system administrator who runs the server|Custodians carry out controls.","The vendor that sold the software|The vendor is not accountable for the company's data.","The newest security analyst|Accountability sits with a senior owner."],
 "Data owners are accountable; custodians implement protections.")
S(A,"2.4","A company is retiring a server that stored regulated data on SSDs. Which method of sanitisation is MOST reliable?",
 "Physical destruction or cryptographic erasure verified by a record",["Deleting the files and formatting once|Data can be recovered.","Degaussing the drive|Degaussing does not work on solid-state media.","Reinstalling the operating system|Old data remains."],
 "SSD data needs crypto-erase or destruction because degaussing does not work.")
S(H,"3.1","A developer wants a design where a failure of one security control does not expose the entire system. Which principle applies?",
 "Defense in depth with layered controls",["Security through obscurity|Secrecy is not a control.","Single point of trust|This increases risk.","Open design with no controls|Open design still needs controls."],
 "Layered controls prevent one failure from causing a breach.")
S(H,"3.5","A company needs to protect data moving between a branch office and headquarters across the internet. Which solution is MOST appropriate?",
 "An IPsec site-to-site VPN",["An unencrypted leased connection over the public internet|This leaves data readable.","A shared password in the router|This does not encrypt traffic.","MAC address filtering|This is for local access control."],
 "IPsec VPNs encrypt traffic between sites.")
S(H,"3.6","A company wants to allow remote staff to use cloud applications securely without trusting the home network. Which approach is BEST?",
 "Zero Trust with strong authentication, device checks and least privilege",["Trust any request from a known IP address|IP addresses can be spoofed.","Open all ports for staff|This increases exposure.","Use only a shared company password|Shared passwords are weak."],
 "Zero Trust verifies each request regardless of location.")
S(N,"4.1","A network design places a database used by a public web site in the same segment as the web servers. What is the main concern?",
 "A web compromise reaches the database; segment them",["The servers will run slower|Performance is not the main concern.","Backups will be unavailable|Backups are unrelated.","The firewall will stop logging|Logging is not affected."],
 "Segmentation limits what a compromised host can reach.")
S(N,"4.3","A user sends sensitive data over a public Wi-Fi hotspot. Which control BEST protects confidentiality?",
 "A VPN or TLS encryption for all traffic",["Hiding the SSID|This does not protect traffic.","MAC filtering on the hotspot|This does not encrypt data.","A longer user name|This has no effect."],
 "Encryption protects data on untrusted networks.")
S(I,"5.2","A company wants employees to authenticate once and access many applications. What is the MOST important security consideration?",
 "Protect the identity provider and require MFA",["Use the same password everywhere|This increases risk.","Remove logging to improve speed|Logging is needed for accountability.","Allow shared accounts|Shared accounts remove accountability."],
 "SSO concentrates risk in the identity provider, which must be strongly protected.")
S(I,"5.4","A manager asks that a new employee get the same access as a long-serving colleague to save time. What is the BEST response?",
 "Grant access based on the new employee's role and need to know",["Copy all access from the colleague|This may include unneeded rights.","Give administrator access to avoid requests|This violates least privilege.","Deny all access until a year passes|This blocks the business."],
 "Access should follow role and need to know.")
S(I,"5.6","A review finds many accounts of former contractors still active. Which process failed?",
 "Deprovisioning and access review",["Backup scheduling|This is unrelated.","Patch management|This is unrelated.","Encryption key rotation|This is unrelated."],
 "Terminated users must be removed promptly and verified in reviews.")
S(X,"6.1","An auditor must test whether a control operates correctly over a year. Which approach is BEST?",
 "Sample transactions across the period and review evidence",["Test it once on the last day|This misses earlier failures.","Ask the control owner if it works|This is not evidence.","Skip testing because the policy exists|A policy is not proof of operation."],
 "Evidence across the period supports an opinion on operating effectiveness.")
S(X,"6.4","A penetration test is planned for production systems. What must be obtained FIRST?",
 "Written authorisation and agreed scope and rules of engagement",["A list of all employee passwords|This is not required.","Permission verbally from a technician|This is not formal authority.","A fast tool to run immediately|Authorisation comes first."],
 "Testing without written authorisation can be illegal.")
S(O,"7.2","During an incident, a responder wants to preserve evidence for possible legal action. What is the BEST action?",
 "Make a forensic image, keep a chain of custody and work on the copy",["Reboot the server to clear the problem|This destroys volatile data.","Delete suspicious files immediately|This destroys evidence.","Share the original drive with everyone|This breaks custody."],
 "Preserving integrity of evidence requires imaging and documented handling.")
S(O,"7.11","After a major outage, management asks how to resume critical processes in order. Which document defines this?",
 "A business continuity plan built on a BIA",["An acceptable use policy|This governs user behaviour.","A code of ethics|This sets conduct standards.","A software licence|This is a legal agreement."],
 "The BCP and BIA define priorities and recovery order.")
S(O,"7.9","A change is approved and deployed to production, and it breaks an application. What control would have BEST prevented the outage?",
 "Testing in a staging environment and a documented rollback plan",["Making the change at night without approval|This removes oversight.","Deploying to all systems at once|This increases blast radius.","Skipping documentation|This reduces traceability."],
 "Testing and rollback reduce the risk of change.")
S(D,"8.2","A development team finds that most vulnerabilities come from insecure coding. Which action is the MOST effective long-term?",
 "Train developers and add code review and testing",["Add more firewalls at the perimeter|Firewalls do not fix code defects.","Hire more testers only at the end|This is late and costly.","Disable error logging|This hides problems."],
 "Building security in early prevents flaws more cheaply than fixing them late.")
S(D,"8.4","A company acquires a software component from a third party. What should it do BEFORE adding it to production?",
 "Assess it for vulnerabilities, licensing and supplier security",["Install it immediately because it is popular|Popularity does not equal safety.","Rely on the vendor's advertising|This is not assurance.","Remove it from inventory to avoid tracking|Untracked components are risky."],
 "Third-party code must be reviewed for risk before use.")
