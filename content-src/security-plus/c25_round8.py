"""Security+ round 8: AI-related threats (2.6) and the objectives with the fewest applied items. Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"
# ---- 2.6 AI-related threats
X(T,"2.6","A company is deploying an AI assistant connected to internal documents. Select TWO controls that BEST reduce prompt injection and data leakage risk.",
 ["Filter and validate inputs and outputs with guardrails","Limit the assistant's access to only the data the user may see"],["Give the assistant administrator access to all systems|It increases impact.","Disable logging of prompts|It removes visibility.","Allow unrestricted plugins from the internet|It increases attack surface."],
 "Guardrails and least-privilege data access limit what injected instructions can do.")
X(T,"2.6","Which TWO are examples of attacks specifically against machine learning models? Select TWO.",
 ["Data poisoning of the training set","Model inversion to recover training data"],["Port scanning a web server|It is a network attack.","ARP spoofing on a switch|It is a network attack.","Tailgating into a data centre|It is a physical attack."],
 "Poisoning corrupts training data and inversion extracts sensitive data from a model.")
X(T,"2.6","A company wants to govern employee use of public AI tools. Select TWO measures that fit an acceptable use approach.",
 ["Prohibit pasting confidential data into unapproved tools","Provide an approved internal AI service with logging"],["Allow any AI tool with no rules|It lacks control.","Remove the security team from AI decisions|It lacks oversight.","Ask employees to stop using computers|It is disproportionate."],
 "Clear rules and approved alternatives reduce shadow AI risk.")
S(T,"2.6","An analyst uses an AI tool that gives a confident answer citing a security standard that does not exist. Which AI-related risk is this?",
 "Hallucination of false information",["Model inversion of training data|It extracts data, not invented content.","Denial of service on the model host|Availability is not affected.","Prompt injection by a third party|No hidden instruction is described."],
 "Hallucinations are plausible but false outputs, so results must be verified.")
S(T,"2.6","A company's fraud model starts missing a pattern after an attacker slowly submitted many crafted records into the data it retrains on. Which attack is this?",
 "Data poisoning",["Prompt injection|It targets inputs at run time.","Model theft|It copies the model.","Evasion by obfuscation only|It does not corrupt training."],
 "Corrupting retraining data degrades model behaviour.")
S(T,"2.6","A video call appears to show the CFO asking for an urgent wire transfer, but the voice and face are synthetic. Which threat is this?",
 "A deepfake used for social engineering",["A man-in-the-middle certificate swap|No certificates are involved.","A SQL injection against the bank|No database attack is described.","A ransomware infection|No encryption of files occurs."],
 "Synthetic audio and video impersonate trusted people.")
S(T,"2.6","A company's developers copy proprietary source code into a public AI chatbot to debug it. What is the BEST way to reduce this risk while keeping the benefit?",
 "Provide an approved AI tool under contract that does not train on company data",["Ban all developers from debugging|It stops work.","Ask them to remove the comments only|The code remains exposed.","Let them use any free tool if they delete the chat|Deletion may not remove data."],
 "Approved tools with data protections reduce leakage risk.")
S(T,"2.6","A third-party pre-trained model downloaded from a public hub contains hidden code that runs when loaded. Which risk does this illustrate?",
 "Supply chain risk in AI components",["A hardware fault|There is no hardware issue.","An insider mistake|The cause is an external component.","A DNS misconfiguration|DNS is not involved."],
 "Untrusted models can carry malicious payloads like any third-party software.")
S(T,"2.6","A hiring model is found to rank applicants from one region lower because of skewed historical data. Which governance step is MOST appropriate?",
 "Test for bias, document it and retrain",["Hide the model results from audit|It avoids accountability.","Increase the model's temperature|It does not fix bias.","Disable human review|It removes oversight."],
 "AI governance needs testing for bias and corrective action.")
# ---- other low-coverage objectives
S(O,"4.5","A company wants to prevent users from accessing malicious websites regardless of location, with filtering applied in the cloud. Which solution fits BEST?",
 "A cloud-delivered secure web gateway",["An on-premises hub|It does not filter.","A local host file on each laptop|It is not scalable.","A longer password policy|It does not filter sites."],
 "Cloud proxies apply web policy to users wherever they are.")
S(O,"4.5","A company wants to see and control which unsanctioned cloud apps employees are using. Which tool is BEST?",
 "A cloud access security broker",["A basic switch|It does not see cloud use.","A network cable tester|It tests cabling.","A UPS system|It provides power."],
 "CASBs discover and control cloud application use.")
S(O,"4.5","A company wants email scanning that detects malicious links by opening them in a safe environment before delivery. Which feature is this?",
 "Sandbox analysis of links and files",["Reply-all protection|It does not analyse links.","Out-of-office replies|It does not analyse links.","Mailbox size limits|It does not analyse links."],
 "Detonation in a sandbox reveals malicious behaviour.")
S(A,"3.1","A company wants to run an application close to users to reduce latency and keep sensitive processing local, sending only summaries to the cloud. Which architecture fits?",
 "Edge computing",["A single central mainframe|It is not close to users.","A cold site|It is a recovery site.","A honeypot|It is a decoy."],
 "Edge processing keeps data and computing near the source.")
S(A,"3.1","A company wants to isolate untrusted workloads so that a compromise in one cannot reach others on the same host. Which technology BEST fits?",
 "Containers or virtual machines with isolation",["A shared administrator account|It increases risk.","A flat network with no controls|It allows movement.","A single process running everything|It has no isolation."],
 "Isolation limits the blast radius of a compromised workload.")
S(G,"5.1","A company requires every new third-party application to be reviewed for security before purchase. Which policy supports this?",
 "A procurement or third-party risk policy",["A clean desk policy|It covers physical workspaces.","An acceptable use policy|It covers user behaviour.","A password policy|It covers credentials."],
 "Procurement policies embed security review in buying decisions.")
S(G,"5.1","A new standard requires the company to define roles for data ownership, custodianship and stewardship. Which type of document sets this?",
 "A data governance policy",["A network diagram|It shows topology.","A backup schedule|It shows timing.","A firewall rule list|It lists rules."],
 "Governance policies assign data roles and responsibilities.")
S(G,"5.5","An auditor asks how the company knows that its firewall rules are still needed. The team has no review process. Which control addresses this?",
 "A periodic firewall rule review with owners and records",["Adding more rules to be safe|It increases complexity.","Deleting all rules on a schedule|It breaks services.","Leaving rules unchanged for years|It accumulates risk."],
 "Regular reviews remove stale rules and document justification.")
S(G,"5.5","A company wants independent confirmation that its security controls meet a standard before a customer contract is signed. Which activity provides this?",
 "An external audit or assessment",["A self-review by the system owner|It is not independent.","A marketing review of the brochure|It is not security evidence.","An employee survey|It is not evidence of controls."],
 "Independent assessments provide assurance to third parties.")
S(A,"3.3","A company wants to protect an API that returns customer data so that only authorised clients can call it and each call is traceable. Which approach is BEST?",
 "Token-based authentication with logging and rate limits",["An open endpoint with a long URL|Obscurity is not protection.","A shared key in the mobile app code|It can be extracted.","Basic authentication over HTTP|It is not encrypted."],
 "Tokens, logs and limits control and track API use.")
S(A,"3.3","Sensitive data must be removed from log files before they are shared with a contractor, while keeping them useful for troubleshooting. Which technique is BEST?",
 "Masking or redacting sensitive fields",["Compressing the log files|It does not hide data.","Renaming the files|It does not hide data.","Emailing them to the contractor's personal address|It increases exposure."],
 "Redaction removes sensitive values while preserving structure.")
S(O,"4.3","A team learns about a vulnerability in widely used software and is unsure which of its systems run it. Which capability would help MOST?",
 "An accurate asset and software inventory",["A bigger monitor in the SOC|It does not show software.","A longer password rotation|It is unrelated.","More security awareness posters|They do not identify systems."],
 "You must know where affected software runs before patching.")
S(A,"3.4","A company wants to restore a corrupted database to the state it had at 10:42 a.m. yesterday. Which capability is needed?",
 "Point-in-time recovery with continuous logs and backups",["A weekly full backup only|It cannot reach that moment.","A mirror copy of the corrupted database|It copies the corruption.","A new server with no data|There is no data to restore."],
 "Transaction logs allow restoring to a specific moment.")
S(O,"4.6","A company wants to give a contractor access that automatically ends in 30 days and requires approval from a manager. Which feature supports this?",
 "Time-bound access with an approval workflow",["A permanent guest account|It never ends.","A shared team password|It lacks accountability.","Direct database access for everyone|It is excessive."],
 "Time limits and approvals enforce temporary access.")
S(T,"2.1","A group of former employees of a company use their inside knowledge to steal customer data for a rival. Which actor type fits BEST?",
 "Insider threat motivated by financial or competitive gain",["A hacktivist with a political cause|No cause is described.","A nation-state seeking intelligence|The goal is business advantage.","An unskilled attacker using tools|They have inside knowledge."],
 "Insiders with knowledge may be motivated by competitive advantage.")
S(C,"1.2","A company places decoy systems that look valuable but are monitored to detect and study attackers. Which technology is this?",
 "A honeypot",["A load balancer|It distributes traffic.","A VPN concentrator|It terminates VPN tunnels.","A syslog server|It stores logs."],
 "Honeypots attract attackers so activity can be observed.")
