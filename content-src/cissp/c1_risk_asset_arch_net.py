from qlib import Q
def q(d,o,t,c,w,why):
    Q(d,o,t,c,[(x,"This is not the best answer here.") if isinstance(x,str) else x for x in w],why)
R="CS-Risk";A="CS-Asset";X="CS-Arch";N="CS-Net"
# ---- Domain 1
Q(R,"1.1","Which ISC2 Code of Ethics canon is listed first and takes priority when canons conflict?",
 "Protect society, the common good, necessary public trust and the infrastructure",[("Act honorably, honestly, justly, responsibly and legally","This is the second canon."),("Provide diligent and competent service to principals","This is the third canon."),("Advance and protect the profession","This is the fourth canon.")],
 "The canons are applied in order, so the public good comes before duty to employers.")
Q(R,"1.2","Which security principle ensures information is not disclosed to unauthorised parties?",
 "Confidentiality",[("Integrity","This protects against unauthorised change."),("Availability","This ensures timely access."),("Non-repudiation","This prevents denial of an action.")],
 "Confidentiality is the C in the CIA triad.")
Q(R,"1.2","A hash is stored with each file and rechecked weekly. Which property is being verified?",
 "Integrity",[("Confidentiality","Hashing does not hide content."),("Availability","Hashing does not keep systems running."),("Authority","This is not a CIA property.")],
 "A changed hash shows the data was modified.")
Q(R,"1.2","Which principle requires that no single person can complete a critical task alone?",
 "Separation of duties",[("Least privilege","This limits access rights."),("Need to know","This limits information access."),("Job rotation","This moves staff between roles.")],
 "Splitting a task across people reduces fraud risk.")
Q(R,"1.2","Users are given only the access needed to do their jobs. Which principle is this?",
 "Least privilege",[("Defence in depth","This layers controls."),("Fail secure","This sets the failure state."),("Open design","This avoids secrecy of design.")],
 "Least privilege limits the damage from errors and misuse.")
Q(R,"1.2","Which term describes a log entry or signature that ties an action to a specific user so they cannot credibly deny it?",
 "Non-repudiation",[("Accountability","This is the broader duty to answer for actions."),("Authorisation","This grants permissions."),("Obfuscation","This hides meaning.")],
 "Digital signatures and audit trails support non-repudiation.")
Q(R,"1.3","Who is ultimately accountable for security in an organisation?",
 "Senior management",[("The security analyst","Analysts carry out tasks."),("The IT help desk","This is an operational team."),("The external auditor","Auditors assess; they do not own security.")],
 "Accountability cannot be delegated away, although tasks can be.")
Q(R,"1.3","Which document type is mandatory and states high-level management intent?",
 "Policy",[("Guideline","This is a recommendation."),("Procedure","This gives step-by-step detail."),("Baseline","This sets a minimum configuration.")],
 "Policies are mandatory and are backed by standards and procedures.")
Q(R,"1.3","Which governance framework is focused on aligning IT with business goals and is widely used for IT governance?",
 "COBIT",[("PCI DSS","This protects payment card data."),("ITIL","This focuses on service management."),("OWASP Top 10","This lists web risks.")],
 "COBIT is an ISACA governance and management framework.")
Q(R,"1.4","Which law is the main US privacy and security rule for protected health information?",
 "HIPAA",[("SOX","This covers financial reporting."),("GLBA","This covers financial institutions."),("FERPA","This covers education records.")],
 "HIPAA applies to covered entities and their business associates.")
Q(R,"1.4","Which regulation gives people in the EU rights over their personal data and allows large fines?",
 "GDPR",[("CCPA","This is a California law."),("PIPEDA","This is a Canadian law."),("SOX","This covers financial reporting.")],
 "GDPR applies to organisations handling EU residents' data.")
Q(R,"1.4","A company must satisfy PCI DSS. What does this standard protect?",
 "Payment card account data",[("Patient medical records","This is HIPAA."),("Classified government data","This is not PCI."),("Source code","This is not PCI.")],
 "PCI DSS is an industry standard, not a law.")
Q(R,"1.4","Which type of law governs disputes between private parties and is decided on the balance of probabilities?",
 "Civil law",[("Criminal law","This needs proof beyond reasonable doubt."),("Administrative law","This governs agencies."),("Regulatory law only","This is not the burden of proof.")],
 "Civil cases use a lower burden of proof than criminal cases.")
Q(R,"1.4","Which intellectual property type protects a secret formula for as long as it stays secret?",
 "Trade secret",[("Patent","This expires and requires disclosure."),("Trademark","This protects brand identifiers."),("Copyright","This protects expression, not ideas.")],
 "Trade secrets need reasonable protective measures.")
Q(R,"1.4","Which IP protection requires public disclosure of the invention in exchange for a limited exclusive right?",
 "Patent",[("Trade secret","This relies on secrecy."),("Trademark","This protects brand identifiers."),("Copyright","This protects creative works.")],
 "Patents publish the invention and expire after a fixed term.")
Q(R,"1.4","Under GDPR, who decides why and how personal data is processed?",
 "The data controller",[("The data processor","This acts on the controller's behalf."),("The data subject","This is the individual."),("The supervisory authority","This enforces the rules.")],
 "Controllers determine purposes; processors follow instructions.")
Q(R,"1.4","Moving personal data across national borders is most directly a concern of which issue?",
 "Transborder data flow restrictions",[("Cipher block chaining","This is an encryption mode."),("Journaling","This is a file system feature."),("Hot site readiness","This is a recovery concept.")],
 "Many laws limit transfers unless safeguards are in place.")
Q(R,"1.5","What is the first priority when an investigator arrives at a possible computer crime scene?",
 "Secure the scene to preserve evidence",[("Power off all machines","This can destroy volatile evidence."),("Image every disk at once","Scene control comes first."),("Interview the suspect","This comes later.")],
 "Preserving the scene protects evidence integrity.")
Q(R,"1.5","Which concept documents who handled evidence, when, and what was done to it?",
 "Chain of custody",[("Order of volatility","This ranks what to collect first."),("Due care","This is a duty of prudence."),("Least privilege","This limits access.")],
 "A broken chain of custody can make evidence inadmissible.")
Q(R,"1.5","Which evidence should be collected first under the order of volatility?",
 "CPU registers and cache",[("Hard disk contents","Disks are less volatile."),("Archived backups","These are the least volatile."),("Printed logs","These are not volatile.")],
 "Collect the most volatile data first, as it disappears fastest.")
Q(R,"1.5","Which standard of proof is required to convict in a criminal case?",
 "Beyond a reasonable doubt",[("Preponderance of the evidence","This is the civil standard."),("Probable cause","This supports a search or arrest."),("Reasonable suspicion","This is a lower threshold.")],
 "Criminal cases use the highest burden of proof.")
Q(R,"1.5","An analyst works on a bit-for-bit copy rather than the original disk. Why?",
 "To keep the original evidence unaltered",[("To speed up the analysis","Speed is not the main reason."),("To avoid hashing the data","Hashes are still taken."),("To bypass legal rules","This is not the purpose.")],
 "Forensic work uses a verified copy and a write blocker.")
Q(R,"1.6","Which document contains mandatory, specific technical requirements that support a policy?",
 "Standard",[("Guideline","This is optional advice."),("Policy","This is high level."),("Charter","This authorises a project or team.")],
 "Standards are mandatory and more specific than policies.")
Q(R,"1.6","Which document gives optional recommendations that staff can adapt?",
 "Guideline",[("Policy","This is mandatory."),("Standard","This is mandatory."),("Procedure","This gives mandatory steps.")],
 "Guidelines are discretionary best practices.")
Q(R,"1.7","What does a business impact analysis (BIA) primarily identify?",
 "Critical processes and outage impact",[("The best encryption algorithm","This is unrelated."),("The firewall rule set","This is unrelated."),("The staffing budget","This is not its aim.")],
 "A BIA drives RTO, RPO and recovery priorities.")
Q(R,"1.7","What is the maximum tolerable downtime (MTD) concept?",
 "Longest outage the business can survive",[("The time to restore one server","This is closer to RTO."),("The age of the oldest backup","This is closer to RPO."),("The time to detect an attack","This is not MTD.")],
 "RTO must be shorter than MTD.")
Q(R,"1.7","Which metric states how much data loss, measured in time, is acceptable?",
 "RPO",[("RTO","This is time to restore."),("MTTR","This is mean repair time."),("MTBF","This is mean time between failures.")],
 "The recovery point objective sets the backup frequency need.")
Q(R,"1.8","Which pre-employment control confirms a candidate's history and claims?",
 "Background screening",[("Exit interview","This happens at departure."),("Job rotation","This applies to current staff."),("Acceptable use signoff","This follows hiring.")],
 "Screening should match the sensitivity of the role.")
Q(R,"1.8","A non-disclosure agreement is mainly used to do what?",
 "Bind people to keep information secret",[("Encrypt data at rest","This is a technical control."),("Verify identity","This is authentication."),("Create backups","This is unrelated.")],
 "NDAs are commonly signed at hire and with third parties.")
Q(R,"1.8","Why is mandatory vacation used as a control?",
 "To expose fraud while staff are away",[("To reduce payroll cost","This is not the aim."),("To give staff more access","This is the opposite."),("To meet encryption rules","This is unrelated.")],
 "Another person covers the role and may spot irregularities.")
Q(R,"1.8","What should happen to a leaving employee's access?",
 "It should be revoked promptly at termination",[("It should remain for 30 days","This leaves risk open."),("It should be reduced next quarter","This is too slow."),("It should be passed to a peer","Access must not be shared.")],
 "Timely deprovisioning limits insider risk.")
Q(R,"1.9","What is the formula for quantitative single loss expectancy (SLE)?",
 "Asset value × exposure factor",[("ARO × ALE","This is not the SLE formula."),("Threat × vulnerability","This is conceptual."),("ALE ÷ ARO","This is not the SLE formula.")],
 "SLE × ARO gives ALE.")
Q(R,"1.9","An asset worth $100,000 has an exposure factor of 40% and an annualised rate of occurrence of 0.5. What is the ALE?",
 "$20,000",[("$40,000","This is the SLE."),("$50,000","This ignores exposure factor."),("$200,000","This is miscalculated.")],
 "SLE = 100,000 × 0.4 = 40,000; ALE = 40,000 × 0.5 = 20,000.")
Q(R,"1.9","A firm buys cyber insurance to cover a possible breach. Which risk treatment is this?",
 "Transfer",[("Avoid","This stops the activity."),("Mitigate","This reduces likelihood or impact."),("Accept","This takes no action.")],
 "Insurance moves the financial impact to a third party.")
Q(R,"1.9","The risk remaining after controls are applied is called what?",
 "Residual risk",[("Inherent risk","This exists before controls."),("Total risk","This exists before controls."),("Accepted threat","This is not the standard term.")],
 "Management must accept residual risk formally.")
Q(R,"1.9","Which risk treatment stops the risky activity altogether?",
 "Avoidance",[("Transfer","This moves the impact."),("Mitigation","This reduces risk."),("Acceptance","This tolerates risk.")],
 "Discontinuing the activity removes the risk.")
Q(R,"1.9","Which approach ranks risks as high, medium or low using judgement rather than numbers?",
 "Qualitative analysis",[("Quantitative analysis","This uses numeric values."),("Monte Carlo only","This is a numeric method."),("Penetration testing","This is a test, not an analysis type.")],
 "Qualitative methods are faster but more subjective.")
Q(R,"1.9","Which control category is a security camera that records after an event?",
 "Detective",[("Preventive","This stops events."),("Corrective","This fixes damage."),("Deterrent","This discourages events.")],
 "A recording camera helps detect and investigate; a visible one also deters.")
Q(R,"1.9","What is the purpose of a compensating control?",
 "Stand in when the main control is not feasible",[("Replace all other controls","This is not its use."),("Remove the need for policy","This is not its use."),("Eliminate residual risk","Risk always remains.")],
 "It must give equal or better protection than the control it replaces.")
Q(R,"1.10","Which threat modelling method categorises threats as spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege?",
 "STRIDE",[("DREAD","This rates threat severity."),("PASTA","This is a seven-stage risk-centric process."),("VAST","This is a scalable approach.")],
 "STRIDE is a Microsoft model for classifying threats.")
Q(R,"1.10","Which model scores threats on damage, reproducibility, exploitability, affected users and discoverability?",
 "DREAD",[("STRIDE","This categorises threats."),("OCTAVE","This is an organisational risk method."),("TRIKE","This is an audit-centric method.")],
 "DREAD produces a risk rating per threat.")
Q(R,"1.10","In a data flow diagram used for threat modelling, what does a trust boundary mark?",
 "Where the level of trust or privilege changes",[("The edge of the network cable","This is not the meaning."),("The backup location","This is not the meaning."),("The project scope","This is not the meaning.")],
 "Threats often concentrate where data crosses trust boundaries.")
Q(R,"1.11","Which control reviews a supplier's security before a contract is signed?",
 "Third-party due diligence",[("Job rotation","This applies to employees."),("Load balancing","This is a technical control."),("Data masking","This protects data.")],
 "Assess suppliers before onboarding and monitor them afterwards.")
Q(R,"1.11","Which document defines measurable service levels such as uptime between a provider and a customer?",
 "Service level agreement",[("Non-disclosure agreement","This covers confidentiality."),("Acceptable use policy","This governs behaviour."),("Memorandum of understanding","This is less formal and less binding.")],
 "SLAs set expectations and often include penalties.")
Q(R,"1.11","A software component is found to contain malicious code inserted by an upstream supplier. Which risk is this?",
 "Supply chain compromise",[("Insider fraud","This is by an employee."),("Shadow IT","This is unapproved use."),("Phishing","This targets people by message.")],
 "SBOMs help identify affected components.")
Q(R,"1.12","Which activity best reduces successful phishing?",
 "Awareness training with phishing drills",[("Longer password expiry","This does not stop phishing."),("A faster network","This is unrelated."),("More log storage","This is unrelated.")],
 "Awareness training reduces human error.")
Q(R,"1.12","Which describes security awareness compared with training?",
 "Awareness shifts attitudes; training builds skills",[("Awareness is for IT staff only","It is for everyone."),("Training is optional for all roles","It is role-based."),("They are the same activity","They differ in purpose.")],
 "Awareness, training and education form a learning continuum.")
# ---- Domain 2
Q(A,"2.1","Who is responsible for deciding the classification of a data set?",
 "The data owner",[("The data custodian","Custodians apply the protection."),("The system administrator","Admins implement controls."),("The end user","Users follow the handling rules.")],
 "Owners classify and custodians protect.")
Q(A,"2.1","Which US government classification level is the lowest of the three national security levels?",
 "Confidential",[("Secret","This is higher."),("Top Secret","This is the highest."),("Sensitive but unclassified","This is not a national security level.")],
 "The order is Confidential, Secret, Top Secret.")
Q(A,"2.1","Which principle states that a person must have a business reason to see specific information, beyond clearance?",
 "Need to know",[("Least privilege","This limits rights."),("Separation of duties","This splits tasks."),("Dual control","This needs two people.")],
 "Clearance alone does not grant access to every item.")
Q(A,"2.2","Which role runs daily backups and applies controls set by the data owner?",
 "Data custodian",[("Data owner","Owners set the rules."),("Data subject","This is the person the data concerns."),("Data controller","This is a privacy-law role.")],
 "Custodians implement and maintain protection.")
Q(A,"2.2","What should happen to sensitive data on removable media before it is reused?",
 "It should be sanitised using an approved method",[("It should be renamed","This does not remove data."),("It should be compressed","This does not remove data."),("It should be deleted normally","Normal deletion leaves data recoverable.")],
 "Sanitisation prevents data remanence.")
Q(A,"2.3","Which is the most reliable way to dispose of a damaged hard drive holding highly sensitive data?",
 "Physical destruction",[("Quick format","Data can be recovered."),("Deleting files","Data can be recovered."),("Defragmentation","This does not erase data.")],
 "Destruction is used when media cannot be wiped reliably.")
Q(A,"2.3","What is data remanence?",
 "Data left behind after deletion",[("Data in transit","This is a data state."),("Data masking","This is a protection technique."),("Data classification","This is a labelling process.")],
 "Proper sanitisation addresses remanence.")
Q(A,"2.3","Degaussing is effective against which type of media?",
 "Magnetic media",[("Solid-state drives","Flash storage is not magnetic."),("Optical discs","These are not magnetic."),("Paper","This is not magnetic.")],
 "Degaussing disrupts magnetic fields on tapes and hard disks.")
Q(A,"2.4","Which data state describes information being processed in memory?",
 "Data in use",[("Data at rest","This is stored data."),("Data in transit","This is moving data."),("Data in archive","This is stored data.")],
 "Confidential computing aims to protect data in use.")
Q(A,"2.4","Which stage of the data lifecycle follows use and sharing in most models?",
 "Archival",[("Creation","This is first."),("Classification","This follows creation."),("Collection","This is early.")],
 "A common order: create, store, use, share, archive, destroy.")
Q(A,"2.5","What drives how long records must be kept?",
 "Legal and business requirements",[("Available storage space","Space is secondary."),("Backup tool defaults","Defaults are not the driver."),("Staff preference","This is not a valid driver.")],
 "A retention policy sets the periods.")
Q(A,"2.5","What is a legal hold?",
 "Deletion is paused for litigation",[("A backup schedule","This is not the meaning."),("A password lock","This is not the meaning."),("A software licence limit","This is not the meaning.")],
 "Relevant data must be preserved until the hold ends.")
Q(A,"2.6","Which technique replaces sensitive data with a random token and keeps the mapping in a secure vault?",
 "Tokenisation",[("Hashing","This is one way and not reversible by a vault."),("Steganography","This hides data in other media."),("Compression","This reduces size.")],
 "Tokenisation is common for card numbers.")
Q(A,"2.6","Which control helps prevent sensitive files leaving through email or uploads?",
 "Data loss prevention",[("Load balancing","This distributes traffic."),("Port mirroring","This copies traffic."),("Network address translation","This translates addresses.")],
 "DLP inspects content and enforces policy.")
Q(A,"2.6","Which approach protects data at rest on a laptop if the device is stolen?",
 "Full disk encryption",[("Screen lock only","The disk can be removed."),("A VPN","This protects data in transit."),("Port security","This is a switch feature.")],
 "Encryption keeps data unreadable without the key.")
Q(A,"2.6","Replacing real values with realistic fake ones in a test database is called what?",
 "Data masking",[("Data carving","This is a forensic recovery technique."),("Data mining","This analyses data."),("Data sharding","This splits databases.")],
 "Masking keeps test data useful without exposing real data.")
Q(A,"2.6","Which standard is a US government encryption standard based on the Rijndael algorithm?",
 "AES",[("DES","This is older and weak."),("RC4","This is a stream cipher."),("Blowfish","This is a different cipher.")],
 "AES supports 128, 192 and 256-bit keys.")
# ---- Domain 3
Q(X,"3.1","Which design principle says that a system should still be secure if its design is public?",
 "Open design",[("Security through obscurity","This is the opposite."),("Fail open","This is a failure mode."),("Implicit trust","This is the opposite.")],
 "Security should depend on keys, not secret design (Kerckhoffs).")
Q(X,"3.1","What does 'fail secure' mean?",
 "On failure the system defaults to a protected state",[("The system keeps all doors unlocked","This is fail open."),("The system restarts at once","This is not the meaning."),("The system hides the error","This is not the meaning.")],
 "A failed firewall should block traffic rather than allow it.")
Q(X,"3.1","Layering several different controls so one failure does not expose the asset is called what?",
 "Defence in depth",[("Least privilege","This limits rights."),("Zero trust","This is a trust model."),("Single point of control","This is the opposite.")],
 "Layers combine physical, technical and administrative controls.")
Q(X,"3.1","Which principle assumes no implicit trust based on network location?",
 "Zero trust",[("Perimeter defence","This relies on location."),("Security by obscurity","This hides design."),("Trust but verify only at login","This is not the model.")],
 "Zero trust verifies each request explicitly.")
Q(X,"3.1","Which principle keeps designs simple to reduce mistakes and attack surface?",
 "Economy of mechanism",[("Complete mediation","This checks every access."),("Psychological acceptability","This addresses usability."),("Separation of privilege","This needs multiple conditions.")],
 "Simple mechanisms are easier to verify.")
Q(X,"3.2","Which model focuses on confidentiality and uses 'no read up, no write down'?",
 "Bell-LaPadula",[("Biba","This focuses on integrity."),("Clark-Wilson","This enforces well-formed transactions."),("Brewer-Nash","This prevents conflicts of interest.")],
 "Bell-LaPadula protects confidentiality in multilevel systems.")
Q(X,"3.2","Which model uses 'no read down, no write up' to protect integrity?",
 "Biba",[("Bell-LaPadula","This protects confidentiality."),("Graham-Denning","This defines subject and object rights."),("Take-Grant","This models rights transfer.")],
 "Biba prevents lower integrity data from corrupting higher levels.")
Q(X,"3.2","Which model, also called the Chinese Wall, prevents conflicts of interest?",
 "Brewer-Nash",[("Biba","This is an integrity model."),("Clark-Wilson","This uses access triples."),("Bell-LaPadula","This is a confidentiality model.")],
 "Access changes dynamically based on prior access.")
Q(X,"3.2","Which model uses subject, program and object, called an access triple?",
 "Clark-Wilson",[("Biba","This uses integrity levels."),("Brewer-Nash","This uses conflict classes."),("Lattice","This uses ordered levels.")],
 "Clark-Wilson enforces well-formed transactions and separation of duties.")
Q(X,"3.3","In evaluation criteria, what does assurance describe?",
 "Confidence that controls work as intended",[("The cost of the product","This is not assurance."),("The speed of the system","This is not assurance."),("The number of users","This is not assurance.")],
 "Common Criteria uses EAL levels to express assurance.")
Q(X,"3.3","Which international standard evaluates product security using Evaluation Assurance Levels?",
 "Common Criteria",[("PCI DSS","This protects card data."),("ISO 22301","This covers continuity."),("NIST 800-61","This covers incident handling.")],
 "Common Criteria is ISO/IEC 15408.")
Q(X,"3.4","What does a Trusted Platform Module (TPM) provide?",
 "Hardware key storage and integrity checks",[("Faster network throughput","This is unrelated."),("Wireless coverage","This is unrelated."),("Print services","This is unrelated.")],
 "TPMs support disk encryption and measured boot.")
Q(X,"3.4","Which feature isolates processes so one cannot access another's memory?",
 "Memory protection",[("Port mirroring","This copies traffic."),("Load balancing","This distributes traffic."),("Journaling","This is a file system feature.")],
 "OS memory protection stops cross-process access.")
Q(X,"3.4","What is the role of a hypervisor?",
 "Create and manage virtual machines",[("Encrypt email","This is unrelated."),("Assign IP addresses","This is DHCP."),("Filter web traffic","This is a proxy.")],
 "Type 1 runs on hardware; type 2 runs on a host OS.")
Q(X,"3.5","A VM escape attack aims to do what?",
 "Break out of a guest to the host",[("Steal a Wi-Fi key","This is unrelated."),("Cause a mail loop","This is unrelated."),("Reset a password","This is unrelated.")],
 "It breaks isolation between guest and host.")
Q(X,"3.5","What is a covert channel?",
 "A hidden path that breaks policy",[("An encrypted VPN tunnel","This is authorised."),("A backup link","This is authorised."),("A management VLAN","This is authorised.")],
 "Timing and storage channels are examples.")
Q(X,"3.5","SCADA and industrial control systems are often hard to patch. Which control best reduces their exposure?",
 "Segmentation from the corporate network",[("Public internet exposure","This increases risk."),("Shared admin passwords","This increases risk."),("Disabling all logging","This reduces visibility.")],
 "Segmentation limits an attacker's reach to critical processes.")
Q(X,"3.5","Which weakness lets an attacker infer sensitive data by analysing aggregated, less sensitive records?",
 "Inference",[("Aggregation of keys","This is not the term."),("Buffer overflow","This is a memory error."),("Cross-site scripting","This is a web attack.")],
 "Database views and controls limit inference.")
Q(X,"3.6","Which type of encryption uses the same key to encrypt and decrypt?",
 "Symmetric",[("Asymmetric","This uses a key pair."),("Hash-based","Hashes are not reversible."),("Elliptic curve only","This is an asymmetric method.")],
 "Symmetric ciphers are fast and need secure key exchange.")
Q(X,"3.6","What does a digital signature primarily provide?",
 "Integrity and non-repudiation",[("Confidentiality only","Signing does not encrypt content."),("Availability","This is unrelated."),("Anonymity","This is the opposite.")],
 "The sender signs a hash with a private key.")
Q(X,"3.6","To send a confidential message to Alice using public key cryptography, which key do you use to encrypt?",
 "Alice's public key",[("Alice's private key","Only Alice holds it."),("Your private key","This would be signing."),("Your public key","Alice cannot decrypt this.")],
 "Only Alice's private key can decrypt it.")
Q(X,"3.6","Which algorithm is used for key exchange over an insecure channel without sending the key?",
 "Diffie-Hellman",[("AES","This is symmetric encryption."),("SHA-256","This is a hash."),("HMAC","This is a message authentication code.")],
 "Diffie-Hellman lets parties derive a shared secret.")
Q(X,"3.6","Which is a property of a good cryptographic hash function?",
 "It is one-way and collision resistant",[("It is reversible with the key","Hashes have no key to reverse."),("It outputs variable length","Output is fixed length."),("It needs a public key","This is not required.")],
 "Hashes verify integrity.")
Q(X,"3.6","What does a Certificate Authority do in a PKI?",
 "Issues and signs digital certificates",[("Stores user passwords","This is not its role."),("Routes packets","This is not its role."),("Scans for malware","This is not its role.")],
 "The CA vouches for the binding of a key to an identity.")
Q(X,"3.6","What is used to check whether a certificate has been revoked before its expiry?",
 "A certificate revocation list or OCSP",[("A DNS A record","This is unrelated."),("A VLAN tag","This is unrelated."),("A MAC address","This is unrelated.")],
 "CRL and OCSP provide revocation status.")
Q(X,"3.6","Which key length is the minimum commonly considered strong for AES?",
 "128 bits",[("56 bits","This is DES."),("64 bits","This is too short."),("40 bits","This is too short.")],
 "AES-128 is considered strong; 256 gives extra margin.")
Q(X,"3.6","What is the purpose of a salt in password hashing?",
 "Make equal passwords hash differently",[("Encrypt the hash","Salts are not encryption."),("Speed up hashing","Salts do not speed it."),("Shorten the hash","Salts do not shorten it.")],
 "Unique salts force per-password cracking.")
Q(X,"3.6","Which mode of operation is considered insecure for most uses because identical plaintext blocks give identical ciphertext?",
 "ECB",[("GCM","This is an authenticated mode."),("CBC","This chains blocks."),("CTR","This uses a counter.")],
 "ECB leaks patterns.")
Q(X,"3.7","A birthday attack targets which weakness?",
 "Hash collisions",[("Weak passwords","This is brute force."),("Open ports","This is unrelated."),("Unpatched software","This is unrelated.")],
 "Collisions become likely sooner than expected.")
Q(X,"3.7","In which attack does the attacker know both plaintext and its ciphertext and tries to find the key?",
 "Known-plaintext attack",[("Ciphertext-only attack","The attacker lacks plaintext."),("Replay attack","This reuses captured messages."),("Man-in-the-middle","This intercepts traffic.")],
 "Known-plaintext attacks use matched pairs.")
Q(X,"3.7","Which attack captures valid data and sends it again later to gain access?",
 "Replay attack",[("Birthday attack","This targets collisions."),("Side-channel attack","This uses physical leakage."),("Dictionary attack","This guesses passwords.")],
 "Nonces and timestamps defeat replays.")
Q(X,"3.8","Which fire suppression agent is most suitable for a data centre because it does not damage equipment?",
 "Clean agent gas",[("Water sprinkler only","This can damage equipment."),("Foam","This can damage equipment."),("Dry powder","This leaves residue.")],
 "Pre-action water or clean agents are common in server rooms.")
Q(X,"3.8","What does a Class C fire involve?",
 "Electrical equipment",[("Ordinary combustibles","This is Class A."),("Flammable liquids","This is Class B."),("Metals","This is Class D.")],
 "Use non-conductive agents on electrical fires.")
Q(X,"3.9","What is the purpose of a mantrap?",
 "Admit one person at a time",[("Cool the server room","This is unrelated."),("Record network traffic","This is unrelated."),("Filter spam","This is unrelated.")],
 "It prevents tailgating.")
Q(X,"3.9","Which humidity condition is most likely to cause static discharge near equipment?",
 "Low humidity",[("High humidity","This risks corrosion."),("Variable pressure","This is not the main cause."),("High altitude only","This is not the main cause.")],
 "Maintain humidity around 40–60%.")
Q(X,"3.9","Which power problem is a brief complete loss of power?",
 "Fault",[("Sag","This is a short low voltage."),("Surge","This is a high voltage spike."),("Brownout","This is prolonged low voltage.")],
 "A blackout is prolonged; a fault is momentary.")
# ---- Domain 4
Q(N,"4.1","A device forwards packets using IP addresses. At which OSI layer does it operate?",
 "Layer 3",[("Layer 2","This uses MAC addresses."),("Layer 4","This handles transport."),("Layer 7","This is application.")],
 "Routers use IP addresses at the network layer.")
Q(N,"4.1","Which OSI layer is responsible for end-to-end delivery and includes TCP?",
 "Transport",[("Network","This handles addressing and routing."),("Session","This manages dialogs."),("Data link","This handles frames.")],
 "TCP and UDP operate at the transport layer.")
Q(N,"4.1","Which protocol uses a three-way handshake?",
 "TCP",[("UDP","This is connectionless."),("ICMP","This is a control protocol."),("ARP","This resolves addresses.")],
 "SYN, SYN-ACK, ACK sets up a TCP connection.")
Q(N,"4.1","IPv6 addresses are how many bits long?",
 "128",[("32","This is IPv4."),("64","This is half the length."),("256","This is too long.")],
 "IPv6 was designed to remove address exhaustion.")
Q(N,"4.1","Which network design splits a network into zones to limit attacker movement?",
 "Segmentation",[("Aggregation","This combines links."),("Convergence","This combines traffic types."),("Mirroring","This copies traffic.")],
 "Segmentation reduces blast radius.")
Q(N,"4.2","Which device inspects traffic and blocks it by rule, typically at Layer 3 and 4?",
 "Packet-filtering firewall",[("Hub","This repeats signals."),("Repeater","This repeats signals."),("Modem","This modulates signals.")],
 "Stateful firewalls also track connection state.")
Q(N,"4.2","Which system can actively block detected attacks inline?",
 "IPS",[("IDS","This only alerts."),("SIEM","This correlates logs."),("Honeypot","This lures attackers.")],
 "An IPS sits inline and can drop traffic.")
Q(N,"4.2","A network segment hosting public-facing servers, separated from the internal network, is called what?",
 "DMZ",[("VLAN trunk","This carries many VLANs."),("Intranet","This is internal."),("Extranet","This is for partners.")],
 "A DMZ limits exposure of internal systems.")
Q(N,"4.2","Which IEEE standard provides port-based network access control?",
 "802.1X",[("802.3","This is Ethernet."),("802.11","This is Wi-Fi."),("802.1Q","This is VLAN tagging.")],
 "802.1X authenticates devices before granting access.")
Q(N,"4.2","What does NAC do?",
 "Checks device identity and posture",[("Increases bandwidth","This is unrelated."),("Translates addresses","This is NAT."),("Compresses packets","This is unrelated.")],
 "NAC can quarantine non-compliant devices.")
Q(N,"4.2","Which wireless protocol is considered obsolete and easily broken?",
 "WEP",[("WPA3","This is current."),("WPA2","This is widely used."),("802.1X EAP","This is an authentication method.")],
 "WEP uses RC4 with weak IV handling.")
Q(N,"4.2","What does a WAF protect?",
 "Web apps from attacks like SQL injection",[("Email servers only","This is not its aim."),("Wireless clients","This is not its aim."),("Printers","This is not its aim.")],
 "A web application firewall inspects HTTP traffic.")
Q(N,"4.2","What is the main benefit of a reverse proxy?",
 "Shields servers, balances load",[("Encrypts disks","This is unrelated."),("Assigns IP addresses","This is DHCP."),("Manages passwords","This is unrelated.")],
 "It sits in front of servers and handles client requests.")
Q(N,"4.3","Which protocol suite provides network-layer encryption and authentication?",
 "IPsec",[("SNMP","This is management."),("FTP","This is file transfer."),("SMTP","This is mail.")],
 "IPsec uses AH and ESP.")
Q(N,"4.3","Which protocol secures web traffic between browser and server?",
 "TLS",[("Telnet","This is clear text."),("TFTP","This is unauthenticated."),("RIP","This is routing.")],
 "HTTPS is HTTP over TLS.")
Q(N,"4.3","Which is a secure replacement for Telnet?",
 "SSH",[("FTP","This is clear text."),("HTTP","This is clear text."),("SNMPv1","This is clear text.")],
 "SSH encrypts remote sessions.")
Q(N,"4.3","Which DNS security extension signs records to prevent forged answers?",
 "DNSSEC",[("DHCP snooping","This protects DHCP."),("ARP inspection","This protects ARP."),("Port security","This limits MACs.")],
 "DNSSEC provides origin authentication and integrity of DNS data.")
Q(N,"4.3","Which attack inserts false DNS data into a resolver's cache?",
 "DNS cache poisoning",[("SYN flood","This exhausts connection state."),("Smurf","This amplifies ICMP."),("Teardrop","This sends fragmented packets.")],
 "DNSSEC mitigates it.")
Q(N,"4.3","What does SD-WAN primarily do?",
 "Centrally steer WAN traffic across links",[("Encrypt disks","This is unrelated."),("Scan for malware","This is unrelated."),("Assign VLANs only","This is too narrow.")],
 "It uses policies to choose the best path.")
Q(N,"4.3","Which email security protocol standards help prevent domain spoofing by publishing sender policy in DNS?",
 "SPF, DKIM and DMARC",[("SNMP, NTP and DHCP","These are not email security."),("PPTP, L2TP and GRE","These are tunnelling protocols."),("RIP, OSPF and BGP","These are routing protocols.")],
 "Together they validate senders and tell receivers what to do.")
Q(N,"4.3","Which attack floods a target with SYN packets without completing handshakes?",
 "SYN flood",[("Ping of death","This uses oversized pings."),("Smurf","This uses broadcast ICMP."),("Replay","This reuses messages.")],
 "SYN cookies help mitigate it.")
Q(N,"4.3","Which VPN protocol is now considered insecure and should be avoided?",
 "PPTP",[("IPsec/IKEv2","This is current."),("WireGuard","This is current."),("OpenVPN","This is current.")],
 "PPTP uses weak MS-CHAP and MPPE.")
