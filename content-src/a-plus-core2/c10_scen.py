"""A+ Core 2 scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
O="A2-OS";E="A2-Sec";W="A2-SW";P="A2-Ops"
S(O,"1.1","A Windows user wants to see which program is using the most memory right now. Which tool is BEST?",
 "Task Manager",["Disk Management|It manages volumes.","Device Manager|It manages drivers.","Event Viewer|It shows logs."],
 "Task Manager lists running processes and their resource use.")
S(O,"1.5","A technician must reset a forgotten local account password without losing files on a home PC. Which approach is BEST?",
 "Reset it using another administrator account",["Reinstall Windows to clear the account|User files could be lost.","Delete the user profile and start again|The user's files would be lost.","Format the drive and restore later|All files would be lost first."],
 "Resetting the password preserves the profile and data.")
S(E,"2.2","A user receives a text that links to a fake bank page asking for a password. Which attack is this?",
 "Smishing",["Vishing|It uses voice calls.","Shoulder surfing|It involves watching.","Tailgating|It involves physical entry."],
 "Phishing by text message is smishing.")
S(E,"2.3","A company wants a laptop's stored data protected if it is stolen. Which feature is BEST?",
 "Full-disk encryption such as BitLocker",["A desktop wallpaper policy|It does not protect data.","A longer screen timeout|It leaves data exposed.","Disabling updates|It increases risk."],
 "Encryption makes stored data unreadable without the key.")
S(E,"2.5","A pop-up says a PC is infected and urges the user to call a number. The user has not installed anything. What should the technician do FIRST?",
 "Disconnect the PC and run a trusted full scan",["Call the number on the pop-up|It is probably a scam.","Pay for the offered software|It is probably fraud.","Ignore it and keep working|The system may be compromised."],
 "Contain the system first, then scan and remediate.")
S(E,"2.9","An employee's phone is lost with company email on it. What should the company do FIRST?",
 "Remotely wipe or lock the device through mobile device management",["Wait to see if it is found|Data remains at risk.","Email the employee's password to the manager|This weakens security.","Ask the employee to buy a new case|It is unrelated."],
 "Remote wipe protects company data on a lost device.")
S(W,"3.1","A user's browser keeps redirecting searches to an unknown site and has new toolbars. What is the MOST likely cause?",
 "A browser hijacker or unwanted extension",["A failing monitor|Displays do not redirect.","A dead CMOS battery|It affects the clock.","A full printer queue|It is unrelated."],
 "Unwanted toolbars and redirects indicate adware or a hijacker.")
S(P,"4.2","A change to a server must be done during business hours with possible downtime. Which document should be approved BEFORE the work?",
 "An approved change request",["A purchase order|It does not authorise technical changes.","A user manual|It does not authorise work.","A status report|It reports progress, not approval."],
 "Change management needs approval and a way back.")
S(P,"4.3","A technician deleted files that a user needed. Which backup rule gives the BEST chance of restoring them?",
 "Keep regular backups with at least one copy offsite",["Keep the only copy on the same disk|A disk failure loses it.","Back up once a year|Recent files would be lost.","Never test restores|Backups may fail."],
 "Frequent backups with an offsite copy support recovery.")
S(P,"4.6","A technician is rude to a customer who reports a printer problem, and the customer complains. Which professional behaviour is MOST important?",
 "Stay calm, listen and avoid being defensive",["Interrupt to show expertise|It irritates the customer.","Blame the customer's habits|It worsens the situation.","Leave the site without notes|The issue is unresolved."],
 "Professional communication reduces conflict and builds trust.")
