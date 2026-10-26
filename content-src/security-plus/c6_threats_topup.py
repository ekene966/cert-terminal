from qlib import Q
T="Threats"
Q(T,"2.1","A security team ranks open findings by how probable exploitation is and how severe the damage would be. Which two factors are being combined?",
 "Likelihood and impact",[("Cost and schedule","These are project factors."),("Uptime and latency","These are performance metrics."),("Entropy and salt","These relate to hashing.")],
 "Risk is commonly reasoned about as likelihood combined with impact.")
Q(T,"2.1","What does a CVE identifier represent?",
 "A public ID for a specific disclosed vulnerability",[("A tool that scans networks","This is not what it names."),("A scoring of exploit severity","That is CVSS."),("A type of encryption key","This is unrelated.")],
 "CVE gives each known vulnerability a standard reference.")
Q(T,"2.2","An employee with legitimate access copies customer data after being passed over for promotion. Which threat actor is this?",
 "Insider threat",[("Hacktivist","Hacktivists act for political causes."),("Nation-state","Nation-states act for government goals."),("Script kiddie","Script kiddies use others' tools without insight.")],
 "Insiders already have access and may act from grievance or gain.")
Q(T,"2.2","A group defaces a company's website to protest its policies. What is the most likely motivation?",
 "Ideology or political protest",[("Financial gain","Defacement rarely pays."),("Espionage","Spies avoid attention."),("Service disruption for ransom","Defacement is not extortion.")],
 "Hacktivists are driven by ideology.")
Q(T,"2.3","Employees find USB drives in the car park. Plugging one in could infect a machine. Which threat vector is this?",
 "Removable media",[("Supply chain","This relates to vendors."),("Voice call","This is a different vector."),("Wireless","This is a different vector.")],
 "Dropped media relies on curiosity to get code onto a system.")
Q(T,"2.3","A compromised software update from a trusted vendor spreads malware to its customers. Which vector is this?",
 "Supply chain",[("Removable media","This uses physical devices."),("Direct access","This needs physical presence."),("Email attachment","This uses messages.")],
 "Attackers abuse trust in vendors and their updates.")
Q(T,"2.3","A phone call asks an employee to read out a one-time code. Which vector is this?",
 "Voice call (vishing)",[("Image-based","This hides code in images."),("Default credentials","This uses unchanged passwords."),("Open service port","This is a network vector.")],
 "Vishing uses voice calls for social engineering.")
