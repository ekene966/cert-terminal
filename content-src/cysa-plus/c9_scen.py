"""CySA+ scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
O="CY-Ops";V="CY-Vuln";I="CY-IR";R="CY-Rep"
S(O,"1.1","Analysts see a service account logging in interactively at 3 a.m. from a workstation that never used it. Which action is BEST FIRST?",
 "Investigate the logins and the source host for compromise",["Ignore it because it is a service account|It is suspicious.","Delete the account immediately without review|It may destroy evidence.","Reset the workstation's wallpaper|It is unrelated."],
 "Unusual use of a service account suggests credential misuse.")
S(O,"1.2","A hunter wants to search for attacker behaviour not yet covered by alerts. Which activity is this?",
 "Threat hunting",["Patch management|It applies updates.","Change control|It approves changes.","Backup testing|It validates restores."],
 "Hunting proactively looks for hidden threats.")
S(O,"1.3","A SIEM generates thousands of alerts. Which action BEST reduces noise while keeping detection?",
 "Tune detection rules and add context",["Disable all alerts|It removes detection.","Add more identical rules|It increases noise.","Ignore alerts from servers|It leaves gaps."],
 "Tuning improves signal quality.")
S(V,"2.1","A scan lists a critical vulnerability on an internet-facing server with a public exploit. How should it be prioritised?",
 "Highest priority, given exposure and exploit availability",["Lowest priority because it is a scan result|It ignores risk.","Fix only when convenient|The exposure is high.","Document and wait for next year|The risk is immediate."],
 "Exposure and exploit availability raise priority.")
S(V,"2.2","A vulnerability cannot be patched because it would break a critical legacy system. What is the BEST interim action?",
 "Compensating controls such as isolation",["Ignore it|The risk remains.","Expose the system to the internet|It increases risk.","Remove logging|It reduces visibility."],
 "Compensating controls reduce risk when patching is blocked.")
S(V,"2.3","A scanner flags a vulnerability that the analyst finds is not present on the host. How is this classified?",
 "False positive",["True positive|The issue is real.","False negative|It is a missed issue.","True negative|No finding was reported."],
 "A flagged issue that does not exist is a false positive.")
S(I,"3.1","Ransomware is spreading across file servers. Which action should come FIRST?",
 "Isolate affected systems to contain the spread",["Pay the ransom|It does not guarantee recovery.","Restore backups to infected hosts|It may reinfect.","Write a final report|It is later."],
 "Containment limits damage.")
S(I,"3.2","Analysts must preserve volatile evidence from a compromised server. Which item is MOST volatile and should be collected first?",
 "Memory contents",["Archived backups|They are stable.","Printed logs|They are stable.","Disk images from last year|They are stable."],
 "Order of volatility puts memory first.")
S(I,"3.3","After an incident, which activity produces the MOST value for preventing recurrence?",
 "A lessons-learned review with tracked actions",["Deleting the incident record|It loses learning.","Assigning blame to one person|It does not fix process.","Closing the ticket silently|It captures nothing."],
 "Post-incident reviews drive improvements.")
S(R,"4.1","A report for executives should explain a breach's business impact. Which content is MOST appropriate?",
 "A short summary of impact and actions",["Raw packet captures|They are too technical.","Full log dumps|They are too detailed.","A list of IP addresses only|It lacks context."],
 "Executives need impact and decisions, not raw data.")
S(R,"4.2","Which metric BEST shows how quickly a team notices an incident?",
 "Mean time to detect",["Number of firewall rules|It does not measure speed.","Total employees|It does not measure speed.","Server uptime percentage|It is availability."],
 "MTTD measures detection speed.")
