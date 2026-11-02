"""Fill thin CySA+ objectives 3.3 and 4.2. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
I="CY-IR";R="CY-Rep"
S(I,"3.3","A team has a plan, a trained responder list and tested contact sheets before any incident. Which phase is this?",
 "Preparation",["Containment|After detection.","Eradication|After containment.","Recovery|After eradication."],
 "Preparation sets people, process and tools in advance.")
S(I,"3.3","After an incident, the team meets to review what worked and what failed. Which activity is this?",
 "Lessons learned",["Preparation|Before incidents.","Detection|Finding events.","Containment|Limiting spread."],
 "Post-incident reviews improve plans.")
S(I,"3.3","Which post-incident output should drive concrete improvements?",
 "Action items with owners and dates",["A sealed report with no review|No action.","A list of names to blame|Not constructive.","A press release only|Not improvement."],
 "Findings need owners and deadlines.")
S(I,"3.3","Which preparation activity best tests an incident response plan without risking production?",
 "A tabletop exercise",["A live attack on production|Risky.","Deleting old logs|Not a test.","Disabling alerts|Counterproductive."],
 "Tabletops rehearse decisions safely.")
S(I,"3.3","Which item belongs in the post-incident evidence package?",
 "A timeline of events and actions taken",["A list of employee birthdays|Irrelevant.","The marketing calendar|Irrelevant.","The cafeteria menu|Irrelevant."],
 "Timelines support analysis and reporting.")
S(R,"4.2","Which audience needs a short, non-technical impact summary after a major incident?",
 "Executive leadership",["The SOC analysts|They need detail.","The firewall|Not an audience.","The vendor's sales team|Not the audience."],
 "Leaders need business impact and decisions.")
S(R,"4.2","Which detail should a technical incident report include for the SOC?",
 "IOCs and affected systems",["Executive salary data|Irrelevant.","Marketing goals|Irrelevant.","Printer models|Irrelevant."],
 "IOCs help detection and hunting.")
S(R,"4.2","Why must incident communication follow a defined plan?",
 "To keep messages accurate and controlled",["To delay all updates|Not the aim.","To avoid legal review|Not the aim.","To hide all facts|Not the aim."],
 "Consistent messages avoid confusion and leaks.")
S(R,"4.2","A regulator requires notice of a breach within a set time. Which reporting need does this create?",
 "A timely, accurate breach notification",["A weekly newsletter|Not required.","A private diary|Not required.","A new logo|Not required."],
 "Legal deadlines shape communication.")
S(R,"4.2","Which metric helps leaders see how fast the team responds to incidents?",
 "Mean time to respond",["Mean time to lunch|Not a metric.","Number of monitors|Not a metric.","Cable length|Not a metric."],
 "MTTR style metrics track responsiveness.")
