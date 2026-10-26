from qlib import Q
R="CS-Risk";X="CS-Arch"
Q(R,"1.2","Which five pillars are named in the current CISSP outline for information security?",
 "Confidentiality, integrity, availability, authenticity, nonrepudiation",[("Prevention, detection, response, recovery, review","These are activities, not pillars."),("Identify, protect, detect, respond, recover","These are NIST CSF functions."),("People, process, technology, policy, audit","These are not the five pillars.")],
 "The outline adds authenticity and nonrepudiation to the classic CIA triad.")
Q(R,"1.2","Which pillar means being able to show that data or a user is genuine?",
 "Authenticity",[("Availability","This is timely access."),("Confidentiality","This prevents disclosure."),("Integrity","This prevents unauthorised change.")],
 "Authenticity is assurance that data, sources and users are genuine.")
Q(R,"1.3","What is the difference between due care and due diligence?",
 "Due diligence investigates risk; due care acts on it",[("They are the same thing","They are distinct duties."),("Due care is only for lawyers","It applies to all organisations."),("Due diligence applies only after a breach","It is done before and during.")],
 "Due diligence is researching and understanding risks; due care is taking reasonable action to address them.")
Q(R,"1.12","Which approach uses points, badges or competitions to keep staff engaged in security training?",
 "Gamification",[("Segmentation","This is a network design method."),("Tokenisation","This protects data values."),("Hardening","This secures configurations.")],
 "Gamification and security champions are named techniques for raising awareness.")
Q(R,"1.12","What is a security champion?",
 "A staff member advocating security locally",[("A vendor's sales engineer","This is not the role."),("An external auditor","This is not the role."),("A firewall feature","This is not a person.")],
 "Champions act as local advocates between the security team and their department.")
Q(X,"3.1","Which design principle means a system ships with the most secure settings turned on?",
 "Secure defaults",[("Open design","This is about not relying on secrecy."),("Economy of mechanism","This is about simplicity."),("Fail open","This is a failure mode.")],
 "Users should have to opt in to less secure options.")
Q(X,"3.1","Which principle builds privacy protections into a system from the start rather than adding them later?",
 "Privacy by design",[("Defence in depth","This layers controls."),("Least privilege","This limits access rights."),("Separation of duties","This splits tasks.")],
 "Privacy by design treats privacy as a default requirement.")
Q(X,"3.1","What does Secure Access Service Edge (SASE) combine?",
 "WAN networking plus cloud-delivered security",[("Disk encryption with backups","This is not SASE."),("Badge readers with cameras","This is physical security."),("Patching with change control","This is not SASE.")],
 "SASE delivers networking and security functions together from the cloud.")
Q(X,"3.10","Which phase of the system lifecycle gathers stakeholder needs and defines what the system must do?",
 "Requirements analysis",[("Retirement and disposal","This is the end of life."),("Transition and deployment","This puts the system into use."),("Operations and maintenance","This keeps it running.")],
 "Security requirements should be captured at this stage, early.")
Q(X,"3.10","Which lifecycle activity checks that the system was built correctly and meets its requirements?",
 "Verification and validation",[("Architectural design","This plans the structure."),("Retirement","This is the end of life."),("Stakeholder analysis","This gathers needs.")],
 "Verification asks if it was built right; validation asks if it is the right thing.")
Q(X,"3.10","What should happen to data and storage media at the retirement stage of a system's lifecycle?",
 "Data is sanitised; assets are disposed of",[("Everything is left in place","This leaves data exposed."),("Only the logo is removed","This does not protect data."),("Backups are published","This is wrong.")],
 "Retirement must prevent data remanence and keep an auditable record.")
Q(X,"3.10","Which lifecycle phase covers keeping the system patched, monitored and supported after release?",
 "Operations and maintenance",[("Requirements analysis","This happens first."),("Architectural design","This happens early."),("Integration","This combines components before release.")],
 "Sustainment includes patching, monitoring and support.")
