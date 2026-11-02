"""Scenario questions, domain 5 (objectives 5.1-5.6)."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[(w[0],w[1]),(w[2],w[3]),(w[4],w[5])],why,**kw)
G="Governance"
# ---- 5.1
S(G,"5.1","A new policy says all laptops must use full-disk encryption. IT now needs step-by-step instructions on how to turn it on. Which document type provides this?",
 "Procedure",
 ["Standard","A standard sets required settings, not the step-by-step method.",
  "Guideline","A guideline is optional advice.",
  "Charter","A charter defines a group's authority and purpose."],
 "Procedures give detailed steps to carry out a policy or standard.")
S(G,"5.1","A company wants one document that defines how employees may use email, internet access and company devices, and that staff must sign. Which policy is this?",
 "Acceptable use policy",
 ["Business continuity plan","A BCP covers keeping operations running after disruption.",
  "Data retention schedule","Retention schedules say how long data is kept.",
  "Change management policy","This covers how changes are approved."],
 "An acceptable use policy defines permitted and forbidden use of organisational resources.")
S(G,"5.1","A recommended password manager is suggested to staff, but its use is not required. Which type of document describes optional best-practice advice?",
 "Guideline",
 ["Policy","A policy states mandatory rules.",
  "Standard","A standard mandates specific requirements.",
  "Procedure","A procedure gives required steps."],
 "Guidelines recommend good practice without making it mandatory.")
# ---- 5.2
S(G,"5.2","A server worth 40,000 dollars has a 25 percent chance of being compromised in a year, and a compromise would destroy its full value. What is the annualised loss expectancy?",
 "10,000 dollars",
 ["40,000 dollars","This is only the asset value (single loss expectancy).",
  "25,000 dollars","This confuses the percentage with a dollar figure.",
  "160,000 dollars","The figure multiplies instead of using the 25 percent rate."],
 "ALE equals SLE times ARO: 40,000 multiplied by 0.25 equals 10,000.")
S(G,"5.2","A company decides not to launch a risky new service because the potential harm outweighs the benefit. Which risk response is this?",
 "Avoidance",
 ["Acceptance","Acceptance means proceeding with the risk.",
  "Transference","Transference shifts the risk to another party.",
  "Mitigation","Mitigation reduces the risk while still doing the activity."],
 "Avoiding an activity removes the risk by not doing it.")
S(G,"5.2","A manager wants a prioritised view of which business processes would hurt the company most if disrupted and how quickly they must return. Which analysis provides this?",
 "Business impact analysis",
 ["Vulnerability scan","A scan lists technical flaws, not business priorities.",
  "Penetration test","A pen test attempts to exploit systems.",
  "Tabletop exercise","An exercise rehearses a response."],
 "A BIA identifies critical processes and the effect and recovery needs of disruption.")
# ---- 5.3
S(G,"5.3","Before signing a contract with a cloud vendor that will hold customer data, the security team wants evidence of the vendor's controls. What should it request first?",
 "An independent SOC 2 report and a completed questionnaire",
 ["The vendor's marketing brochure and sales deck","Marketing material is not evidence of controls.",
  "A list of the vendor's office locations","Addresses say nothing about security.",
  "The vendor's staff social media accounts","This is irrelevant to the vendor's controls."],
 "Due diligence uses independent assurance and structured questionnaires to assess vendor risk.")
S(G,"5.3","A contract states that a supplier must restore service within four hours and be fined if it does not. Which agreement defines such measurable commitments?",
 "Service level agreement",
 ["Non-disclosure agreement","An NDA protects confidential information.",
  "Memorandum of understanding","An MOU states intentions and is usually non-binding.",
  "Statement of work","An SOW defines scope and deliverables."],
 "An SLA sets measurable service levels and consequences when they are missed.")
S(G,"5.3","A vendor finishes its work and the contract ends. Which action best protects the company's data?",
 "Revoke the vendor's access and obtain confirmation of data return or destruction",
 ["Leave the access in place in case of future work","Unused access is an unnecessary risk.",
  "Ask the vendor to keep the data for backup","Third parties should not retain data without need.",
  "Share the vendor's credentials with staff","Shared credentials damage accountability."],
 "Offboarding removes access and retrieves or destroys data at contract end.")
# ---- 5.4
S(G,"5.4","A retailer stores personal data of European residents and a customer asks for all data to be deleted. Which regulation gives the customer that right?",
 "GDPR",
 ["HIPAA","HIPAA covers US health information.",
  "SOX","SOX concerns financial reporting at public companies.",
  "GLBA","GLBA covers financial customer data in the US."],
 "GDPR includes the right to erasure for individuals' personal data.")
S(G,"5.4","A company that processes credit card payments must follow a contractual security standard from the card brands. Which standard applies?",
 "PCI DSS",
 ["ISO 27001","This is a general information security management standard.",
  "NIST CSF","This is a voluntary risk framework.",
  "FERPA","FERPA covers US student education records."],
 "PCI DSS is the payment card industry data security standard.")
S(G,"5.4","After a breach exposes customer data, the company discovers that the law requires notifying regulators within a set number of hours. Which area does this relate to?",
 "Regulatory breach notification requirements",
 ["Change management","Change management controls how changes are approved.",
  "Asset disposal","This covers retiring equipment.",
  "Penetration testing scope","Scope defines test boundaries."],
 "Many laws set deadlines for reporting breaches, so response plans must include them.")
# ---- 5.5
S(G,"5.5","A company hires testers and gives them network diagrams and credentials so they can find as many flaws as possible in a limited time. Which type of test is this?",
 "Known environment penetration test",
 ["Unknown environment penetration test","Unknown environment means testers get no prior information.",
  "Red team with no rules of engagement","Rules of engagement are always required.",
  "Passive reconnaissance only","This test actively probes systems."],
 "A known environment test gives testers information to improve depth and efficiency.")
S(G,"5.5","Before a penetration test begins, the customer and tester sign a document that lists the systems in scope, allowed techniques and testing hours. What is this document called?",
 "Rules of engagement",
 ["Statement of work for the final report","An SOW covers deliverables and not test limits alone.",
  "Business impact analysis","A BIA assesses business processes.",
  "Service level agreement","An SLA sets service targets."],
 "Rules of engagement define scope, methods and limits so testing is authorised and safe.")
S(G,"5.5","An external auditor reviews the company's controls against a recognised framework and issues a formal opinion. Which kind of review is this?",
 "External audit",
 ["Internal self-assessment","The reviewer is independent, not internal staff.",
  "Red team exercise","A red team simulates attackers.",
  "Vulnerability scan","A scan is a technical check."],
 "External audits provide independent assurance for regulators, customers and partners.")
# ---- 5.6
S(G,"5.6","A company sends fake phishing emails to staff each month and measures who clicks. Which part of an awareness programme is this?",
 "Phishing simulation to measure and improve user behaviour",
 ["Penetration test of the mail server","A pen test targets technical flaws.",
  "Disaster recovery drill","This tests restoring systems.",
  "Compliance audit of email retention","This checks retention rules."],
 "Simulations test awareness and give targeted training to those who fail.")
S(G,"5.6","An employee notices a stranger following them through a secured door without a badge. What should awareness training say the employee does?",
 "Politely challenge the person or report it to security",
 ["Hold the door to be courteous","Tailgating gives an unauthorised person entry.",
  "Ignore it, since reception will notice","Staff share responsibility for physical security.",
  "Ask the person for their password","Passwords should never be requested or shared."],
 "Reporting or challenging tailgating is a core physical security awareness behaviour.")
S(G,"5.6","A staff member reports a suspicious email even though they are not sure it is malicious, and the security team thanks them. What culture is the company trying to create?",
 "A reporting culture without blame",
 ["A punishment culture for mistakes","Punishing mistakes discourages reporting.",
  "A silent culture where IT handles everything","This discourages staff participation.",
  "A competitive culture rewarding blame","Blame discourages open reporting."],
 "Blameless reporting encourages early detection of threats.")
