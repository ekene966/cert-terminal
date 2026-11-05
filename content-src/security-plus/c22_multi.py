"""Security+ multi-select (choose TWO/THREE; exact match). Original. Wrong options are 'text|reason'."""
from qlib import M
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
C="Concepts";T="Threats";A="Architecture";O="Operations";G="Governance"
X(C,"1.1","A company wants to reduce the chance that stolen passwords can be used to sign in. Select TWO controls that BEST help.",
 ["Multi-factor authentication","Conditional access that challenges unfamiliar devices or locations"],["A longer screen saver timeout|It does not affect sign-in with stolen credentials.","A faster password reset email|It does not stop misuse of stolen passwords.","A larger monitor for administrators|It does not affect authentication."],
 "A second factor and context checks stop a stolen password being enough to sign in.")
X(T,"2.2","Which TWO of the following are common attack vectors for introducing malware into a corporate network? Select TWO.",
 ["A phishing email with a malicious attachment","An infected USB drive left in a car park"],["A signed software update from a verified vendor|It is a trusted channel.","A scheduled backup job to an approved server|It is normal activity.","A change request approved by the change board|It is a governance process."],
 "Email attachments and removable media are classic delivery vectors.")
X(T,"2.4","A SIEM shows an account with these events. Select TWO indicators that BEST suggest the account is compromised.",
 ["Logins from two countries within minutes","A new mailbox rule forwarding mail to an external address"],["A single successful login during business hours|It is normal.","A password change requested by the user|It is normal.","A scheduled report downloaded each Monday|It is routine."],
 "Impossible travel and unexpected forwarding rules are typical compromise indicators.")
X(A,"3.3","A company stores customer records in the cloud. Select TWO controls that BEST protect the data at rest.",
 ["Encrypt the storage with keys the company controls","Restrict access with least-privilege permissions"],["Use a longer name for the storage account|It does not protect data.","Enable public read access for convenience|It exposes the data.","Disable logging to save storage|It removes visibility."],
 "Encryption protects data at rest and least privilege limits who can read it.")
X(O,"4.8","A user's workstation is confirmed to have ransomware. Select TWO actions that should be taken EARLY in the response.",
 ["Isolate the workstation from the network","Preserve evidence such as memory and logs"],["Wipe and reimage it immediately|Evidence would be lost.","Pay the ransom to speed recovery|It is not an early response step and funds crime.","Send a company-wide holiday greeting|It is unrelated."],
 "Containment limits spread and preserving evidence supports the investigation.")
X(G,"5.3","A company is about to sign a contract with a new cloud vendor that will hold customer data. Select TWO actions that BEST manage third-party risk.",
 ["Review the vendor's independent audit report","Include breach notification and audit rights in the contract"],["Ask the vendor to promise it is secure in an email|A promise is not evidence.","Choose the vendor with the lowest price only|Price does not measure security.","Skip review because the vendor is well known|Reputation is not assurance."],
 "Due diligence and contract terms are the main third-party controls.")
X(O,"4.1","A company wants to harden new Linux servers before deployment. Select THREE actions that follow common hardening practice.",
 ["Disable unused services","Remove or change default accounts","Apply the latest security patches"],["Open all ports for troubleshooting|It increases exposure.","Give every user administrator rights|It breaks least privilege.","Turn off logging to improve speed|It removes visibility."],
 "Hardening reduces attack surface by removing, restricting and updating.")
X(C,"1.3","A company needs to send a contract and prove who sent it and that it was not changed. Select TWO cryptographic mechanisms that provide this.",
 ["A digital signature","A cryptographic hash of the document"],["Symmetric encryption with a shared key|It does not prove who sent it.","Compression of the document|It provides neither property.","Base64 encoding|It is not protection."],
 "Hashes detect change and signatures bind the hash to the sender.")
