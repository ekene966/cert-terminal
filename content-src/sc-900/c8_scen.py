"""SC-900 scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
C="SC9-Concepts";E="SC9-Entra";S1="SC9-Sec";P="SC9-Comp"
S(C,"1.1","A company wants every access request verified, assumes breach, and grants only the access needed. Which model is this?",
 "Zero Trust",["Perimeter-only security|It trusts the inside network.","Defence through obscurity|It relies on secrecy.","Open access by default|It lacks control."],
 "Zero Trust verifies explicitly and uses least privilege.")
S(C,"1.2","A company wants users to prove identity with a password and a code from an authenticator app. What is this called?",
 "Multi-factor authentication",["Single sign-on|It reduces sign-ins.","Encryption at rest|It protects stored data.","Role-based access|It assigns permissions."],
 "MFA requires more than one factor.")
S(E,"2.1","Users want to sign in once and access many apps without re-entering credentials. Which capability is this?",
 "Single sign-on",["Conditional access|It applies access rules.","Identity protection|It detects risk.","Privileged identity management|It controls elevated roles."],
 "SSO lets one authentication cover many apps.")
S(E,"2.2","A company wants to block sign-ins from unmanaged devices outside approved countries. Which feature fits BEST?",
 "Conditional Access",["Azure DDoS Protection|It defends against floods.","Azure Firewall|It filters network traffic.","Microsoft Purview|It governs data."],
 "Conditional Access applies policies to sign-in conditions.")
S(E,"2.3","Admins should have elevated roles only when needed, for limited time, with approval. Which feature is this?",
 "Privileged Identity Management",["Self-service password reset|It resets passwords.","Single sign-on|It reduces sign-ins.","Access packages for guests|They grant access to resources."],
 "PIM provides just-in-time privileged access.")
S(S1,"3.1","A company wants a cloud-native tool to collect security alerts and investigate incidents across its environment. Which is BEST?",
 "Microsoft Sentinel",["Azure Policy|It enforces rules.","Azure Backup|It protects data.","Microsoft Intune|It manages devices."],
 "Sentinel is a cloud-native SIEM and SOAR.")
S(S1,"3.2","A company wants endpoint protection and detection with automated investigation on laptops. Which service fits BEST?",
 "Microsoft Defender for Endpoint",["Microsoft Purview|It governs data.","Azure Bastion|It provides secure remote access.","Azure Cost Management|It tracks spend."],
 "Defender for Endpoint detects and responds to endpoint threats.")
S(S1,"3.3","A team wants a score and recommendations to improve its security posture across cloud workloads. Which tool is BEST?",
 "Microsoft Defender for Cloud",["Azure Service Health|It shows incidents.","Azure Advisor cost tab|It focuses on cost.","Microsoft Intune|It manages devices."],
 "Defender for Cloud provides secure score and recommendations.")
S(P,"4.1","A legal team wants to search and hold content across mailboxes for an investigation. Which Microsoft solution fits BEST?",
 "Microsoft Purview eDiscovery",["Microsoft Sentinel|It handles security alerts.","Azure Firewall|It filters traffic.","Microsoft Entra Connect|It syncs identities."],
 "Purview eDiscovery finds and preserves content.")
S(P,"4.2","A company wants to classify and label documents so sensitive ones are encrypted. Which capability supports this?",
 "Sensitivity labels",["Resource locks|They block deletion.","Network security groups|They filter traffic.","Azure Monitor alerts|They notify."],
 "Sensitivity labels classify and protect content.")
