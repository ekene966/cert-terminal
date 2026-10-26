from qlib import Q
C="Concepts"
# ---------- 1.1 Security concepts and controls ----------
Q(C,"1.1","Which part of the CIA triad is primarily protected by using full-disk encryption on a stolen laptop?",
 "Confidentiality",[("Integrity","Integrity is about detecting or preventing unauthorised change; encryption at rest mainly stops reading."),("Availability","Encryption does not keep the data accessible; it can even reduce access if keys are lost."),("Non-repudiation","Non-repudiation is about proving who did something, usually through signatures and logs.")],
 "Full-disk encryption keeps data unreadable without the key, which protects confidentiality if the device is lost or stolen.")
Q(C,"1.1","A web server is hit by a flood of requests and legitimate users cannot reach it. Which CIA property is mainly affected?",
 "Availability",[("Confidentiality","No data was disclosed in the scenario."),("Integrity","No data was changed in the scenario."),("Authentication","Authentication is about proving identity and is not a CIA property.")],
 "A denial of service attack targets availability: authorised users cannot access the service.")
Q(C,"1.1","A file integrity monitoring tool alerts when a system binary's hash no longer matches the baseline. Which control type is this?",
 "Detective",[("Preventive","It does not stop the change from happening; it reports it afterwards."),("Deterrent","It does not discourage anyone in advance."),("Directive","Directive controls are instructions such as policies.")],
 "Detective controls identify that something has happened. File integrity monitoring detects unauthorised change after the fact.")
Q(C,"1.1","Which control category does a written acceptable use policy most directly belong to?",
 "Managerial",[("Technical","Technical controls are implemented in systems, such as firewalls or encryption."),("Physical","Physical controls are tangible, such as locks and fences."),("Operational","Operational controls are carried out by people in daily work, such as guards or awareness activities.")],
 "Managerial (administrative) controls are policies, standards and oversight that direct how security is managed. A written policy is a managerial control, and its control type is directive.")
Q(C,"1.1","A company installs a fence and badge readers around a data centre. Which category of control is this?",
 "Physical",[("Technical","Badge readers have technology, but the control category is about protecting physical access to the site."),("Managerial","Managerial controls are policies and governance."),("Compensating","Compensating describes a control type used when a primary control cannot be applied.")],
 "Fences, locks and badge readers restrict physical access, so they are physical controls (preventive in type).")
Q(C,"1.1","A security team cannot patch a legacy system, so it places the system behind an additional firewall and monitors it closely. What control type does the firewall and monitoring represent?",
 "Compensating",[("Corrective","Corrective controls repair damage after an event."),("Deterrent","Deterrent controls discourage attackers rather than substitute for a missing control."),("Detective","Monitoring is detective, but the combination here replaces the missing patch, which is compensating.")],
 "Compensating controls provide equivalent protection when the primary control (patching) cannot be used.")
Q(C,"1.1","After a ransomware incident, the team restores affected servers from clean backups. Which control type is the restoration?",
 "Corrective",[("Preventive","Restoration happens after the event and does not stop it."),("Deterrent","Restoring backups does not discourage attackers."),("Directive","Directive controls are instructions, not actions.")],
 "Corrective controls reduce the impact of an event and restore normal operation, as restoring from backup does.")
Q(C,"1.1","A user logs in with a password and then approves a push notification on their phone. Which two factor types are used?",
 "Something you know and something you have",[("Something you know and something you are","No biometric is used in this scenario."),("Something you have and something you are","No biometric is used in this scenario."),("Something you are and somewhere you are","No biometric or location check is described.")],
 "A password is something you know; a phone approval relies on something you have.")
Q(C,"1.1","Which statement best describes non-repudiation?",
 "A sender cannot credibly deny having performed an action such as signing a message",[("A message is always encrypted in transit","Encryption is confidentiality, not non-repudiation."),("Users are limited to the least access required","That is least privilege."),("Systems continue to run after a hardware failure","That describes resilience or availability.")],
 "Non-repudiation provides proof of origin or action, commonly through digital signatures and audit logs.")
Q(C,"1.1","An administrator grants a help-desk employee only the permissions needed to reset passwords. Which principle does this apply?",
 "Least privilege",[("Separation of duties","Separation of duties splits a critical task between people."),("Defense in depth","Defense in depth layers multiple controls."),("Implicit trust","Implicit trust is the opposite of a Zero Trust approach.")],
 "Least privilege gives users only the access necessary for their role.")
Q(C,"1.1","Requiring one employee to create a vendor record and a different employee to approve payment to that vendor is an example of which principle?",
 "Separation of duties",[("Least privilege","Least privilege limits the scope of one role's rights rather than splitting a process."),("Job rotation","Job rotation moves staff between roles over time."),("Mandatory vacation","Mandatory vacation forces time away so irregularities can surface.")],
 "Separation of duties prevents a single person from completing a sensitive process alone, reducing fraud risk.")
Q(C,"1.1","Placing a WAF, a network firewall, endpoint protection and user training in the same environment is best described as:",
 "Defense in depth",[("Security through obscurity","Obscurity relies on secrecy of design, not layered controls."),("Single point of failure","The layered approach is meant to avoid that."),("Gap analysis","A gap analysis compares current state to a target state.")],
 "Defense in depth layers multiple controls so that failure of one does not expose the whole environment.")
Q(C,"1.1","In a Zero Trust architecture, which component evaluates each access request against policy and decides whether to allow it?",
 "Policy decision point",[("Certificate revocation list","A CRL lists revoked certificates; it does not evaluate requests."),("Honeypot","A honeypot is a decoy system."),("Hot site","A hot site is a recovery facility.")],
 "The control plane includes a policy engine and decision point that evaluate requests; a policy enforcement point then allows or blocks the traffic.")
Q(C,"1.1","A team compares its current security controls with a framework's requirements to find what is missing. What is this activity called?",
 "Gap analysis",[("Penetration test","A pen test actively tries to exploit weaknesses."),("Tabletop exercise","A tabletop exercise walks through a scenario discussion."),("Root cause analysis","Root cause analysis identifies why an incident happened.")],
 "A gap analysis compares the current state with a desired state or standard to identify shortfalls.")
Q(C,"1.1","Which statement about authentication, authorization and accounting is correct?",
 "Authentication verifies identity, authorization defines allowed actions, accounting records activity",[("Authorization verifies identity, authentication records activity","Authentication verifies identity; accounting records activity."),("Accounting defines allowed actions, authorization verifies identity","Accounting does not grant permissions."),("Authentication records activity, accounting defines allowed actions","The roles are reversed.")],
 "AAA: authenticate who you are, authorize what you may do, account for what you did.")
Q(C,"1.1","A guard posts visible signs saying 'Video surveillance in use'. The primary purpose of the sign is to act as which control type?",
 "Deterrent",[("Corrective","The sign does not repair anything."),("Detective","The cameras detect; the sign discourages."),("Compensating","The sign is not standing in for a missing control.")],
 "Visible warnings discourage wrongdoing before it occurs, which makes them deterrent controls.")
Q(C,"1.1","An access control vestibule (mantrap) is mainly intended to prevent which physical attack?",
 "Tailgating",[("Shoulder surfing","Shoulder surfing is observing someone's screen or keypad."),("Dumpster diving","Dumpster diving is searching discarded material."),("Evil twin","An evil twin is a rogue wireless access point.")],
 "A vestibule lets only one person pass at a time, which stops tailgating (piggybacking) behind an authorised user.")
Q(C,"1.1","Which is an example of a technical preventive control?",
 "A host firewall blocking inbound traffic",[("A security guard patrolling the lobby","That is a physical or operational control, and also partly detective."),("An incident response plan","That is a managerial or directive control."),("A system log reviewed weekly","Reviewing logs is detective.")],
 "A firewall rule that blocks traffic is implemented in technology and stops the event before it occurs.")
# ---------- 1.2 Change management ----------
Q(C,"1.2","Before a major firewall rule change, a team documents who approves it, what could break and how to undo it. Which part of the process is the plan to undo it?",
 "Backout plan",[("Impact analysis","Impact analysis predicts effects of the change."),("Maintenance window","A maintenance window is the scheduled time for the change."),("Stakeholder approval","Approval confirms authorisation to proceed.")],
 "A backout plan describes how to revert to the previous state if the change fails.")
Q(C,"1.2","Which group typically reviews and approves significant proposed changes in a formal change management process?",
 "Change advisory board",[("Security operations centre","The SOC monitors and responds to events."),("Red team","The red team simulates attackers."),("Internal audit committee","Auditors assess controls and do not usually approve changes.")],
 "A change advisory board (CAB) reviews risk, impact and schedule and approves or rejects changes.")
Q(C,"1.2","Why should a change be tested in a non-production environment first?",
 "To find problems before they affect users and services",[("To avoid writing documentation","Documentation is still required."),("To bypass approvals","Testing does not replace approval."),("To remove the need for a backout plan","A backout plan is still needed.")],
 "Testing reveals defects, compatibility problems and security effects before the change reaches production.")
Q(C,"1.2","A change requires restarting a critical service. When should it normally be performed?",
 "During an approved maintenance window",[("During peak business hours so everyone can watch","Peak hours maximise disruption."),("Whenever the engineer is free","Unscheduled changes bypass planning."),("Only after an outage occurs","Planned changes should not wait for an outage.")],
 "A maintenance window schedules disruptive work when its impact on the business is lowest.")
Q(C,"1.2","After a change, an administrator updates network diagrams and configuration records. Why is this important for security?",
 "Accurate documentation supports troubleshooting, audits and incident response",[("It removes the need to monitor the system","Monitoring is still needed."),("It makes the change reversible without a plan","Documentation helps but a backout plan is still needed."),("It eliminates all vulnerabilities","Documentation does not remove vulnerabilities.")],
 "Up-to-date records let teams understand the environment during audits, incidents and future changes.")
Q(C,"1.2","A team adds the hash of a known-malicious file to an endpoint deny list. What is the direct technical effect?",
 "Endpoints will block that file from running",[("Every unknown file will be allowed to run without checks","A deny list blocks listed items; it does not grant blanket permission."),("The malicious file's hash will be rewritten to a safe value","Deny lists do not alter files or their hashes."),("The endpoints will be encrypted","Deny lists do not encrypt anything.")],
 "A deny (block) list stops listed items from executing; it is a technical effect that should be tested for false positives before wide rollout.")
Q(C,"1.2","Which is a common risk of making an untested change directly in production?",
 "Unexpected downtime or new vulnerabilities",[("Guaranteed faster performance","There is no such guarantee."),("Automatic documentation","Documentation is not automatic."),("Elimination of the need for rollback","Risk of rollback need increases.")],
 "Untested changes can break dependencies, cause outages or open security gaps.")
Q(C,"1.2","Keeping configuration files and scripts in a version control system helps a team primarily by:",
 "A history of changes that allows earlier versions to be restored",[("Blocking malware from entering the network","Version control does not stop malware."),("Encrypting data in transit","Encryption is separate from version control."),("Removing the need for peer review","Version control supports review but does not replace it.")],
 "Version control keeps a history of changes with authorship and makes rollbacks possible.")
Q(C,"1.2","Which statement describes 'fail-forward' in change management?",
 "Fixing the problem in place and continuing rather than reverting to the old state",[("Always restoring the previous version immediately","That is a rollback or backout."),("Skipping testing to save time","Fail-forward is not a testing shortcut."),("Delaying the change until next year","That is a postponement.")],
 "Fail-forward means resolving issues in the new state instead of reverting, used when rollback is impractical.")
# ---------- 1.3 Cryptography ----------
Q(C,"1.3","Which type of encryption uses the same key to encrypt and decrypt data?",
 "Symmetric",[("Asymmetric","Asymmetric uses a public and private key pair."),("Hashing","Hashing is one-way and does not decrypt."),("Steganography","Steganography hides data inside other data.")],
 "Symmetric encryption, such as AES, uses a shared secret key and is fast for bulk data.")
Q(C,"1.3","Alice wants to send Bob a message that only Bob can read, using public key cryptography. Which key does she use to encrypt it?",
 "Bob's public key",[("Bob's private key","Only Bob should hold his private key."),("Alice's private key","That would be used for signing, not for confidentiality to Bob."),("Alice's public key","Alice's own public key would let Alice, not Bob, decrypt.")],
 "Encrypting with the recipient's public key means only the matching private key can decrypt.")
Q(C,"1.3","To create a digital signature on a document, the sender uses:",
 "The sender's private key",[("The recipient's private key","The sender never has the recipient's private key."),("The sender's public key","The public key is used to verify, not sign."),("A shared symmetric key","Symmetric keys cannot prove origin to third parties.")],
 "Signing with the sender's private key lets anyone with the public key verify authenticity and integrity.")
Q(C,"1.3","What is the purpose of adding a salt before hashing passwords?",
 "To make equal passwords hash differently, defeating rainbow tables",[("To make the hash reversible by authorised staff","Hashes are meant to be one-way."),("To speed up login checks for large user bases","Salting does not speed up verification."),("To encrypt the password for transport","Salting is not transport encryption.")],
 "A unique random salt per password stops rainbow tables and prevents identical passwords from sharing a hash.")
Q(C,"1.3","Which algorithm is a symmetric block cipher widely used for encrypting data at rest?",
 "AES",[("RSA","RSA is an asymmetric algorithm."),("SHA-256","SHA-256 is a hash function."),("Diffie-Hellman","Diffie-Hellman is a key exchange method.")],
 "AES is the standard symmetric block cipher, commonly used with 128 or 256-bit keys.")
Q(C,"1.3","Which of these is a hashing algorithm?",
 "SHA-256",[("AES-256","AES is encryption."),("RSA-2048","RSA is public key encryption."),("ECDH","ECDH is key exchange.")],
 "SHA-256 produces a fixed-size digest and is a one-way function.")
Q(C,"1.3","A certificate authority issues a certificate after receiving what from the requester?",
 "A certificate signing request",[("A certificate revocation list","A CRL is published by the CA, not provided by the requester."),("A private key","Private keys should never be sent to the CA."),("An OCSP response","The CA or responder provides OCSP responses.")],
 "A CSR contains the public key and identity details; the CA signs it to create the certificate.")
Q(C,"1.3","What is the purpose of a root certificate in a PKI?",
 "It is the trust anchor that other certificates chain up to",[("It stores user passwords","PKI root certificates do not store passwords."),("It encrypts all network traffic directly","Certificates are used to establish trust and keys, not to encrypt all traffic directly."),("It lists every revoked certificate","That is a CRL.")],
 "Clients trust a root CA's certificate and therefore trust certificates it (or its intermediates) signed.")
Q(C,"1.3","A single certificate that secures *.example.com and any one-level subdomain is called a:",
 "Wildcard certificate",[("Self-signed certificate","Self-signed means signed by its own key."),("Code-signing certificate","Code-signing is for verifying software publishers."),("Extended validation certificate","EV describes validation level, not subdomain coverage.")],
 "Wildcard certificates cover a domain and its direct subdomains with one certificate.")
Q(C,"1.3","Which key exchange concept lets two parties derive a shared secret over an untrusted network?",
 "Diffie-Hellman",[("Salting","Salting is for hashes."),("Tokenization","Tokenization replaces data with surrogates."),("Steganography","Steganography hides data.")],
 "Diffie-Hellman (and its elliptic curve form) lets two parties agree on a shared secret without sending it.")
Q(C,"1.3","Storing a copy of encryption keys with a trusted third party so data can be recovered is called:",
 "Key escrow",[("Key stretching","Key stretching strengthens weak passwords."),("Key rotation","Rotation replaces keys on a schedule."),("Key exchange","Exchange establishes shared keys between parties.")],
 "Key escrow keeps a recoverable copy of keys, useful when an employee leaves or loses a key.")
Q(C,"1.3","A user checks whether a downloaded file's SHA-256 hash matches the one on the vendor's site. A match proves:",
 "It was not altered, if the published hash is trusted",[("The file is free of malware","A matching hash only proves it matches what was hashed, not that it is safe."),("The file is encrypted","Hashing does not encrypt."),("The vendor's server is secure","A hash match says nothing about server security.")],
 "A match shows integrity relative to the published value; trust in that value matters.")
Q(C,"1.3","Which statement about longer encryption keys is generally true?",
 "They increase resistance to brute-force attacks",[("They make encryption faster","Longer keys usually cost more computation."),("They remove the need for key management","Keys still have to be protected."),("They convert symmetric into asymmetric encryption","Key length does not change the type.")],
 "A larger key space makes exhaustive search impractical.")
Q(C,"1.3","What does the Online Certificate Status Protocol (OCSP) stapling feature do?",
 "The server supplies a recent signed status response with its certificate",[("It encrypts the certificate","Stapling does not encrypt."),("It generates a new private key for the client","Stapling does not create client keys."),("It replaces the certificate authority","The CA is still needed.")],
 "With stapling, the web server attaches a CA-signed OCSP response so clients need not query the responder.")
Q(C,"1.3","Which technique hides a message inside another file, such as an image?",
 "Steganography",[("Tokenization","Tokenization substitutes values."),("Hashing","Hashing creates a digest."),("Obfuscation of code","Code obfuscation makes code hard to read, not hide a message in an image.")],
 "Steganography conceals the existence of data within a carrier file.")
Q(C,"1.3","TLS protects data in transit between a browser and a web server by providing:",
 "Encryption, integrity and server authentication",[("Only availability","TLS does not primarily provide availability."),("Anonymity from the server","TLS does not hide who you are from the server."),("Protection from all malware","TLS does not stop malware.")],
 "TLS negotiates keys, encrypts traffic, detects tampering and authenticates the server through certificates.")
