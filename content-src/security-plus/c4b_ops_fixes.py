from qlib import Q
O="Operations"
Q(O,"4.3","After a scan returns 400 findings, which approach best decides what to fix first?",
 "Rank by severity, exposure and asset value",[("Fix findings in alphabetical order by host name","Order by name ignores risk."),("Fix whichever findings are quickest to close","Ease alone ignores risk."),("Fix the oldest findings before newer ones","Age alone ignores risk.")],
 "Risk-based prioritisation focuses effort where impact and likelihood are highest.")
Q(O,"4.3","A critical system cannot be patched for two weeks. Which interim step reduces risk the most?",
 "Add a compensating control such as isolation or a virtual patch",[("Mark the finding as accepted and close the ticket","That ignores the exposure."),("Turn off logging to reduce alert noise","That removes visibility."),("Rerun the scan until the finding disappears","That does not change the vulnerability.")],
 "Compensating controls reduce exposure until a permanent fix can be applied.")
Q(O,"4.3","A researcher finds a flaw in a vendor's product. Which action matches responsible disclosure?",
 "Report it privately to the vendor and allow time to fix it",[("Post working exploit code publicly right away","That endangers users before a fix exists."),("Sell the details to the highest bidder","That is not responsible disclosure."),("Tell only the researcher's friends","That does not help the vendor fix it.")],
 "Coordinated disclosure gives the vendor time to patch before details are published.")
Q(O,"4.3","What is a bug bounty programme?",
 "Paying outside researchers who responsibly report flaws",[("Fining staff for faulty code","It is not punitive."),("A scheduled internal backup routine","It has nothing to do with backups."),("An insurance product for data breaches","It is a vulnerability discovery programme.")],
 "Bounties crowdsource testing within a defined scope and rules.")
Q(O,"4.4","Why is accurate time synchronisation across servers and devices important for security monitoring?",
 "It lets events from different systems be correlated in order",[("It makes disks read data faster","Time sync does not affect disk speed."),("It automatically encrypts log files","Time sync does not encrypt anything."),("It stops all hardware outages","It cannot prevent outages.")],
 "Mismatched clocks make timelines unreliable; NTP keeps them aligned.")
Q(O,"4.4","What does NetFlow data mainly provide for network monitoring?",
 "Metadata about conversations such as endpoints and volume",[("The full packet payload of every conversation","Flow data records metadata, not content."),("The passwords used by each user","Flow records do not hold passwords."),("The patch level of each host","Flow data does not show patch levels.")],
 "Flow records help spot unusual volumes and connections without storing every packet.")
Q(O,"4.4","A dashboard shows many failed logins at 3 a.m. from one foreign address. What should the analyst do next?",
 "Investigate the source and affected accounts, then contain if confirmed",[("Dismiss it because it happened overnight","Attacks often occur outside business hours."),("Clear the failed login events to reduce noise","That destroys evidence."),("Switch off the alert rule that fired","That removes detection."),],
 "Alerts should lead to triage and, when validated, to response actions.")
Q(O,"4.5","An employee leaves the company today. Which action is most appropriate for their accounts?",
 "Disable them and revoke access promptly",[("Leave them active for 90 days in case of questions","Dormant active accounts get abused."),("Give the password to the employee's team","Shared credentials remove accountability."),("Rename the account and leave access unchanged","Renaming does not remove access.")],
 "Prompt deprovisioning prevents orphaned accounts and insider misuse.")
Q(O,"4.7","Which sequence matches the NIST incident response lifecycle?",
 "Preparation; detection and analysis; containment, eradication and recovery; post-incident activity",[("Containment; preparation; analysis; recovery; lessons learned","Preparation comes first."),("Recovery; eradication; detection; preparation; review","This reverses the lifecycle."),("Lessons learned; detection; containment; preparation; recovery","Lessons learned comes last.")],
 "NIST SP 800-61 begins with preparation and ends with post-incident review.",ref="https://csrc.nist.gov/pubs/sp/800/61/r2/final")
Q(O,"4.7","What is the main goal of a post-incident review?",
 "Learn what happened and improve defences",[("Identify one person to blame","Reviews should be blameless and learning-focused."),("Remove the evidence from the systems","Evidence must be preserved."),("Keep the incident hidden from management","Concealment defeats improvement.")],
 "Lessons learned feed improvements to detection, response and prevention.")
Q(O,"4.7","Ransomware is spreading from one workstation. What is the best immediate action?",
 "Isolate the host from the network and start the response plan",[("Reboot every server straight away","That can destroy evidence and spread problems."),("Pay the ransom before investigating","Payment is not a containment step."),("Wait until the next maintenance window","Delay allows the spread to continue.")],
 "Containment limits damage while the team investigates.")
Q(O,"4.7","Which activity belongs to the preparation phase of incident response?",
 "Training the team and setting up contact lists",[("Wiping infected servers","That is eradication or recovery."),("Interviewing affected users","That belongs to investigation."),("Notifying regulators of a breach","That belongs to notification.")],
 "Preparation covers plans, tooling, contacts and exercises before any incident.")
Q(O,"4.8","Which tool would an investigator use to capture and inspect raw network traffic?",
 "A packet analyser such as Wireshark",[("A password manager used by staff","It stores credentials and does not capture traffic."),("A patch management repository","It stores updates and does not capture traffic."),("A virtual machine hypervisor","It runs guests and does not capture traffic.")],
 "Packet captures show exactly what crossed the network, subject to encryption.")
Q(O,"4.8","Why do forensic examiners compute a hash of a disk image?",
 "To prove the copy matches the original and is unchanged",[("To encrypt the image for storage","Hashing does not encrypt."),("To compress the image to save space","Hashing does not compress."),("To remove deleted files from the image","Hashing does not alter content.")],
 "Matching hashes show the evidence copy has integrity.")
Q(O,"4.8","What does a legal hold do?",
 "Preserves relevant data from deletion during a case",[("Speeds up scheduled backup jobs","It has nothing to do with speed."),("Encrypts every archived mailbox","It does not encrypt."),("Forces all users to reset passwords","It has nothing to do with passwords.")],
 "A legal hold overrides normal retention deletion.")
Q(O,"4.8","An investigator needs to know what a suspicious process did on a host. Which artifact helps most?",
 "Endpoint telemetry showing process and network activity",[("The vendor's quarterly sales report","It records no process activity."),("The printer's page counter","It records no process activity."),("The building's visitor sign-in sheet","It records no process activity.")],
 "EDR and OS logs show command lines, parent processes and connections.")
Q(O,"4.8","What helps analysts search very large log volumes quickly?",
 "Parsing logs into fields and querying them in a SIEM",[("Reading each log file line by line","That does not scale."),("Deleting older logs to shrink the data","That loses evidence."),("Printing the logs and highlighting by hand","That does not scale.")],
 "Normalised, centralised logs allow fast search and correlation.")
