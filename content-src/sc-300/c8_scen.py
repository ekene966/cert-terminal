"""SC-300 scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
I="SC3-Ident";A="SC3-Auth";W="SC3-Work";G="SC3-Gov"
S(I,"1.1","A company with on-premises Active Directory wants the same users to sign in to cloud apps with the same credentials. Which solution fits BEST?",
 "Microsoft Entra Connect with password hash sync",["Manual account creation in the cloud|It is error-prone.","Shared accounts for everyone|They lack accountability.","A separate password for every app|It is poor usability."],
 "Entra Connect synchronises on-premises identities.")
S(I,"1.2","External partners need access to a SharePoint site using their own organisation's credentials. Which approach is BEST?",
 "Invite them as B2B guest users",["Create internal accounts with shared passwords|They lack accountability.","Open the site to anonymous users|It exposes content.","Give them the admin password|It is insecure."],
 "B2B guests use their own identity.")
S(A,"2.1","A user keeps getting prompted for MFA from a trusted office network. The company wants fewer prompts without lowering protection. Which feature helps?",
 "A Conditional Access policy using named locations",["Disabling MFA for the tenant|It lowers protection.","Sharing one admin account|It lacks accountability.","Removing passwords|It is not a safe step."],
 "Conditional Access can adapt prompts to trusted locations.")
S(A,"2.2","A security team wants sign-ins automatically blocked or forced to reset when risk is high. Which feature is BEST?",
 "Entra ID Protection risk-based policies",["Self-service password reset only|It does not assess risk.","Resource locks|They block deletion.","Azure Policy|It enforces resource rules."],
 "ID Protection uses risk signals to act on sign-ins.")
S(A,"2.3","Users should be able to reset their own passwords without calling the help desk. Which feature should be enabled?",
 "Self-service password reset",["Privileged Identity Management|It handles elevated roles.","Access reviews|They recertify access.","Conditional Access named locations|They define networks."],
 "SSPR lets users reset passwords themselves.")
S(W,"3.1","An application must authenticate users and call Microsoft Graph with limited permissions. What should be registered?",
 "An app registration with minimal permissions",["A shared admin account for the app|It is insecure and lacks accountability.","A storage account key placed in code|It is not an identity for users.","A virtual machine extension|It does not authenticate users."],
 "App registrations define the app's identity and permissions.")
S(W,"3.2","A service must authenticate to Azure resources without secrets in code. Which option is BEST?",
 "A managed identity",["A client secret in source control|It can leak.","A user's password|It is insecure.","A shared storage key|It is broad."],
 "Managed identities remove stored secrets.")
S(G,"4.1","A manager wants quarterly confirmation that group members still need their access. Which feature is BEST?",
 "Access reviews",["Self-service password reset|It resets passwords.","Conditional Access|It applies conditions.","Identity protection|It detects risk."],
 "Access reviews recertify access periodically.")
S(G,"4.2","New hires should automatically receive a bundle of apps and groups with approval, expiring after a period. Which feature is BEST?",
 "Entitlement management access packages",["Manual group changes|They are inconsistent.","Shared mailboxes|They are not for access.","Static security groups only|They have no workflow."],
 "Access packages automate requests, approval and expiry.")
S(G,"4.3","Admin roles should be assigned only when needed and require approval and justification. Which feature is BEST?",
 "Privileged Identity Management",["Permanent Global Administrator assignments|They are always active.","Shared admin accounts|They lack accountability.","Guest user invitations|They are for external users."],
 "PIM provides just-in-time elevation with approval.")
