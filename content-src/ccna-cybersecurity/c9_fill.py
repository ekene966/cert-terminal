"""Fill thin objectives for 200-201. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
C="CB-Concepts";M="CB-Mon";H="CB-Host";N="CB-Net";P="CB-Policy"
# 1.4 compare security concepts
S(C,"1.4","A company encrypts customer records and restricts who can read them. Which security concept does this mainly protect?",
 "Confidentiality",["Availability|Availability is about access when needed.","Integrity|Integrity is about unauthorised change.","Non-repudiation|This is about proving who acted."],
 "Encryption and access limits keep information private.")
S(C,"1.4","A hash of a downloaded file does not match the vendor's published value. Which property has most likely been violated?",
 "Integrity",["Confidentiality|The mismatch is not about disclosure.","Availability|The file was reachable.","Authentication|Identity was not the issue."],
 "A hash mismatch shows the data changed.")
S(C,"1.4","A weakness in a web server could let an attacker run code. What is that weakness called?",
 "A vulnerability",["A threat|A threat is the potential danger.","An exploit|An exploit is the method that uses the weakness.","A risk|Risk combines likelihood and impact."],
 "A vulnerability is a flaw that can be exploited.")
S(C,"1.4","A script that takes advantage of a flaw to gain access is called what?",
 "An exploit",["A vulnerability|This is the flaw itself.","A countermeasure|This is a defence.","An asset|This is something of value."],
 "Exploits are the tools or code that use a vulnerability.")
S(C,"1.4","An organisation estimates the chance and cost of a breach to decide how to spend its budget. Which concept is this?",
 "Risk assessment",["Penetration testing|This tests defences.","Packet capture|This records traffic.","Patch management|This applies updates."],
 "Risk combines likelihood and impact to prioritise spending.")
# 1.6 access control models
S(C,"1.6","In which model does the data owner decide who can access a file?",
 "Discretionary access control",["Mandatory access control|A central policy decides.","Role-based access control|Roles decide, not the owner.","Attribute-based access control|Attributes and policy decide."],
 "DAC gives owners control over access.")
S(C,"1.6","A government system labels files Secret and users with clearances. Which model is used?",
 "Mandatory access control",["Discretionary access control|Owners do not choose.","Rule-based on time of day|The labels are not time rules.","Open access|There is enforced labelling."],
 "MAC uses labels and clearances set by policy.")
S(C,"1.6","Access depends on job function, such as 'payroll clerk' or 'auditor'. Which model is this?",
 "Role-based access control",["Mandatory access control|Labels are not used.","Discretionary access control|Owners are not choosing.","Time-based access control|Time is not the factor."],
 "RBAC maps permissions to roles.")
S(C,"1.6","A policy allows access only from managed devices in the office during work hours. Which model fits best?",
 "Attribute-based access control",["Role-based access control|Roles alone do not capture device and time.","Discretionary access control|Owners do not decide this.","Anonymous access|Access is restricted."],
 "ABAC evaluates attributes like device, location and time.")
S(C,"1.6","Which principle gives users only the permissions needed for their tasks?",
 "Least privilege",["Separation of duties|This splits tasks.","Defence in depth|This layers controls.","Need to patch|This is not a principle."],
 "Least privilege limits rights to the minimum.")
# 1.9 data loss traffic profiles
S(C,"1.9","A workstation sends 4 GB of data to an unfamiliar external address at 2 a.m. Which risk does this most suggest?",
 "Data exfiltration",["Denial of service|This floods a target.","Port scanning|This probes ports.","Password expiry|This is not traffic behaviour."],
 "Large unusual outbound transfers can indicate data theft.")
S(C,"1.9","A DNS log shows thousands of long, random subdomain queries from one host to one domain. What is a likely cause?",
 "DNS tunnelling used to leak data",["A normal software update|Updates use stable names.","A DHCP renewal|DHCP does not use DNS queries like this.","A slow DNS server|Query content is not slowness."],
 "Encoded data in subdomains is a known exfiltration method.")
S(C,"1.9","Which traffic profile would be MOST suspicious for an office printer?",
 "Large outbound HTTPS sessions to the internet",["Occasional SNMP polling from the NMS|This is normal management.","Print jobs from office workstations|This is its normal use.","DHCP requests at power on|This is normal startup."],
 "Printers rarely send large volumes to external hosts.")
S(C,"1.9","An analyst sees file uploads to a personal cloud storage site from a finance server. Which control best limits this?",
 "DLP rules and egress filtering",["A longer password policy|This does not control uploads.","More switch ports|This adds capacity only.","Disabling NTP|This is unrelated."],
 "DLP and egress controls restrict where data can go.")
S(C,"1.9","Which indicator in NetFlow data points to possible data theft?",
 "A high outbound byte count to a rare destination",["Many small DNS lookups to the internal resolver|This is normal.","Short pings to the default gateway|This is normal.","Routine NTP traffic|This is normal."],
 "Volume and destination rarity help spot exfiltration.")
# 1.11 detection types
S(C,"1.11","A sensor raises an alert because a packet contains a stored byte sequence from a malware family. Which detection style is this?",
 "Rule or signature-based detection",["Behavioural detection|This looks for unusual actions.","Statistical anomaly detection|This uses baselines.","Heuristic guessing only|Signatures are exact patterns."],
 "Signatures match known indicators.")
S(C,"1.11","A system alerts because a user logged in at an unusual hour and downloaded far more data than normal. Which method is this?",
 "Behavioural and statistical detection",["Signature matching|No known pattern was matched.","Port filtering|This is not detection.","Manual review only|The alert was automated."],
 "Baselines flag deviations from normal behaviour.")
S(C,"1.11","What is a main weakness of purely signature-based detection?",
 "It misses new or modified attacks with no signature",["It cannot detect any known attack|It detects known ones well.","It needs no updates|Signatures must be updated.","It always creates false negatives for known malware|Known malware is detected."],
 "Signatures only cover what is already known.")
S(C,"1.11","What is a common drawback of anomaly-based detection?",
 "More false positives from normal but unusual activity",["It cannot detect zero-days|It can sometimes find them.","It requires exact attack signatures|It does not.","It never needs tuning|It does need tuning."],
 "Unusual is not always malicious, so tuning is needed.")
S(C,"1.11","An alert for a known exploit fires, but the target host is not vulnerable. What is the result called?",
 "False positive",["False negative|A real attack was missed.","True positive|The attack was real.","True negative|No alert was correctly absent."],
 "The alert was wrong because no real risk exists.")
# 2.7 social engineering
S(M,"2.7","An employee receives a call from someone claiming to be IT and asking for a password reset code. Which attack is this?",
 "Vishing, a form of social engineering",["Smishing|This uses text messages.","Pharming|This alters name resolution.","Cross-site scripting|This targets browsers."],
 "Voice-based social engineering is vishing.")
S(M,"2.7","A visitor follows an employee through a badge-controlled door without scanning a badge. What is this?",
 "Tailgating",["Shoulder surfing|This is watching a screen.","Dumpster diving|This is searching trash.","Baiting|This leaves tempting media."],
 "Tailgating gains physical entry by following someone.")
S(M,"2.7","Which defence is MOST effective against phishing emails?",
 "Awareness training plus mail filtering",["A faster internet link|This does not stop phishing.","More RAM in servers|This is unrelated.","A larger hard disk|This is unrelated."],
 "Training and filtering reduce phishing success.")
S(M,"2.7","An attacker posts infected USB sticks labelled 'Salaries' in a car park. Which technique is this?",
 "Baiting",["Pretexting|This uses an invented story.","Whaling|This targets executives by email.","Spoofing|This forges an identity or address."],
 "Baiting relies on curiosity about tempting items.")
S(M,"2.7","A message claims to be from the CEO and urgently asks the finance team to pay an invoice. Which attack is this?",
 "Business email compromise",["A DDoS attack|This floods systems.","A rootkit|This is hidden malware.","ARP poisoning|This alters ARP caches."],
 "Impersonating executives to move money is BEC.")
# 3.2 OS components
S(H,"3.2","Which part of an operating system manages processes, memory and hardware access at the lowest level?",
 "The kernel",["The shell|This is a user command interface.","The registry only|This is a Windows settings store.","The bootloader|This starts the OS."],
 "The kernel controls core resources.")
S(H,"3.2","Which Windows component stores configuration settings for the OS and applications?",
 "The registry",["The page file|This extends memory.","The kernel|This manages resources.","The service control manager|This starts services."],
 "The registry holds hierarchical settings.")
S(H,"3.2","In Linux, which directory typically contains configuration files?",
 "/etc",["/bin|This holds essential commands.","/var|This holds variable data like logs.","/tmp|This holds temporary files."],
 "System configuration lives in /etc.")
S(H,"3.2","Which Windows feature runs background programs without a logged-in user?",
 "Services",["Startup folders|These run at logon.","The clipboard|This is temporary data.","The taskbar|This is a UI element."],
 "Services run in the background.")
S(H,"3.2","On a host, which description best fits a process?",
 "A running instance of a program",["A file stored on disk|That is the program.","A network connection|That is a socket.","A user account|That is an identity."],
 "A process is a program in execution.")
# 3.4 evidence type
S(H,"3.4","A log shows a file was altered on a host and the altered file is the key proof of an intrusion. Which evidence type is it?",
 "Direct evidence",["Corroborating evidence|This supports other evidence.","Indirect evidence|This suggests a fact by inference.","Hearsay|This is second-hand statements."],
 "Direct evidence proves a fact without inference.")
S(H,"3.4","A user's badge record places them in the building while a login occurred. How is this evidence best described?",
 "Corroborating evidence",["Best evidence|This is the original item.","Direct evidence|It does not prove the login by itself.","Volatile evidence|It is stored data."],
 "Corroborating evidence supports another finding.")
S(H,"3.4","A responder captures memory before shutting down a compromised server. Why?",
 "Memory is volatile and lost at power off",["Disk data is always encrypted|This is not true.","Logs are deleted at shutdown|This is not usual.","Memory is not useful as evidence|It often holds keys and processes."],
 "Collect the most volatile evidence first.")
S(H,"3.4","Which log would show which user ran a command with elevated rights on Linux?",
 "The authentication or sudo log",["The printer log|This is unrelated.","The DHCP lease file|This lists IP leases.","The web cache log|This lists web requests."],
 "Sudo events are recorded in auth logs.")
S(H,"3.4","An analyst needs proof of the order of events across several systems. What is the most important prerequisite?",
 "Synchronised clocks across the systems",["Larger log files|Size does not fix ordering.","Faster hard drives|This does not fix ordering.","More monitors|This is irrelevant."],
 "Consistent time lets events be correlated.")
# 3.5 tampered disk image
S(H,"3.5","An analyst hashes a disk image and compares it to the hash taken at collection. The hashes differ. What does this show?",
 "The image has been altered or corrupted",["The image is untouched|Matching hashes show this.","The hash algorithm is too short|A mismatch shows change.","The disk is encrypted|Encryption is not shown by a mismatch."],
 "A different hash means the data changed.")
S(H,"3.5","Which action keeps the original evidence drive from being modified during analysis?",
 "Use a write blocker and work on a forensic copy",["Mount the drive normally and open files|This can alter timestamps.","Boot the suspect OS from the drive|This changes data.","Run antivirus on the original|This may modify files."],
 "Write blockers preserve original evidence.")
S(H,"3.5","Why is a cryptographic hash taken when a disk image is created?",
 "To prove the image is unchanged",["To encrypt the image|Hashes do not encrypt.","To compress the image|Hashes do not compress.","To recover deleted files|This is a different task."],
 "Hashes verify integrity over time.")
S(H,"3.5","A hash of a copy matches the hash of the original drive. What can be concluded?",
 "The copy is a bit-for-bit identical",["The copy is encrypted|Hashing does not show this.","The original has no malware|Hashes do not show this.","The copy is smaller|Identical copies are the same size."],
 "Matching hashes show identical content.")
S(H,"3.5","Which term describes keeping a record of who handled evidence and when?",
 "Chain of custody",["Order of volatility|This ranks evidence types.","Legal hold|This preserves data for litigation.","Data retention|This sets how long data is kept."],
 "Chain of custody documents evidence handling.")
# 4.2 impact / no impact
S(N,"4.2","Which change would have NO impact on a pattern-matching IDS signature that looks for a specific string?",
 "Changing the packet's source port",["Encrypting the payload|The string is no longer visible.","Fragmenting the string across packets in a way the IDS cannot reassemble|The pattern may not match.","Altering the string in the payload|The signature no longer matches."],
 "Source port changes do not alter payload content.")
S(N,"4.2","Which of these would reduce a sensor's visibility into the contents of web traffic?",
 "TLS encryption of the traffic",["A higher TTL|This does not hide content.","A different MAC address|This does not hide content.","A longer cable|This does not hide content."],
 "Encryption stops payload inspection without decryption.")
S(N,"4.2","NAT is used between the sensor and the internet. What is the impact on the analyst?",
 "Internal addresses are hidden behind translations",["Packets lose their payload entirely|NAT does not remove payload.","Timestamps are removed from logs|NAT does not remove them.","Logs are encrypted by the device|NAT does not encrypt."],
 "Translation can obscure the original source.")
S(N,"4.2","Which technology has an impact on the visibility of inner packet details in an IPsec tunnel?",
 "Encryption of the inner packet",["A higher MTU|This does not hide details.","A static route|This does not hide details.","A VLAN tag|This does not hide inner details."],
 "ESP encryption hides the inner packet from inspection.")
S(N,"4.2","A load balancer rewrites source addresses. What does this do to logs on the web servers?",
 "They show the load balancer's address instead of the client's",["They show nothing|Logs still exist.","They show the clients' MAC addresses|MACs are not preserved across routing.","They are encrypted|Logs are not encrypted by this."],
 "Preserving client addresses needs headers such as X-Forwarded-For.")
# 4.4 inline vs tap
S(N,"4.4","Which sensor placement can block malicious traffic in real time?",
 "Inline in the traffic path",["On a network tap|A tap only copies traffic.","On a SPAN port|SPAN gets a copy.","In a log archive|This is after the fact."],
 "Only inline devices can drop packets.")
S(N,"4.4","What is a key risk of placing a security device inline?",
 "A device failure can interrupt traffic",["It cannot see the traffic|It sees all traffic.","It cannot block anything|It can block.","It needs no power|It does."],
 "Inline devices are a possible single point of failure.")
S(N,"4.4","Which method passively copies traffic to a monitoring device without affecting the live path?",
 "A network tap",["An inline IPS|This sits in the path.","A proxy server|This handles traffic.","A DHCP relay|This forwards DHCP."],
 "Taps provide copies of traffic for monitoring.")
S(N,"4.4","A switch is configured to send a copy of traffic from one port to an analyser. What is this feature called?",
 "Port mirroring or SPAN",["Port security|This limits MACs.","VLAN trunking|This carries VLANs.","EtherChannel|This bundles links."],
 "SPAN copies traffic for analysis.")
S(N,"4.4","Why might a team choose a tap over an inline sensor in a critical data centre?",
 "A tap adds no failure point to the live path",["A tap blocks more attacks|It cannot block.","A tap encrypts the traffic|It does not.","A tap replaces the firewall|It does not."],
 "Passive monitoring does not risk disrupting traffic.")
# 4.8 protocol header fields
S(N,"4.8","Which TCP flag combination starts a connection from a client?",
 "SYN",["ACK|This acknowledges data.","FIN|This closes a connection.","RST|This resets a connection."],
 "The first segment of the handshake has SYN set.")
S(N,"4.8","Many packets from one source have only the SYN flag set to different ports of one host. What does this suggest?",
 "A port scan",["A DNS query|This uses UDP or TCP 53 normally.","A file download|It would complete handshakes.","An SSH session|One port only."],
 "SYN to many ports indicates scanning.")
S(N,"4.8","Which IP header field limits how many hops a packet can travel?",
 "Time to Live",["Protocol|This identifies the next protocol.","Identification|This helps with fragments.","Type of Service|This marks priority."],
 "TTL is decremented at each hop.")
S(N,"4.8","Which field in the IP header tells the receiver whether the payload is TCP, UDP or ICMP?",
 "Protocol",["Version|This shows IPv4 or IPv6.","Header length|This gives the header size.","Checksum|This verifies the header."],
 "The protocol field identifies the transport.")
S(N,"4.8","A packet shows source port 49152 and destination port 443. Which is the most likely situation?",
 "A client connecting to an HTTPS server",["A server replying to a client|Ports would be reversed.","An SMTP server sending mail|SMTP uses port 25.","A DNS reply|DNS uses port 53."],
 "Clients use high ephemeral ports to reach well-known server ports.")
# 4.10 regex
S(N,"4.10","In a regular expression, what does the dot (.) match?",
 "Any single character",["Only a literal dot|That needs an escape.","Any number of characters|That is .* .","The end of a line|That is $."],
 "A dot matches one character of any kind.")
S(N,"4.10","Which regular expression matches the digits 0 to 9 appearing one or more times?",
 "[0-9]+",["[0-9]*|This allows zero.","[a-z]+|This matches letters.","\\D+|This matches non-digits."],
 "[0-9]+ means one or more digits.")
S(N,"4.10","What does the caret (^) mean at the start of a regular expression?",
 "Match from the start of the line",["Match at the end of the line|That is $.","Match any digit|That is \\d.","Match a literal caret only|It is an anchor."],
 "The caret anchors the match to the start.")
S(N,"4.10","Which regular expression best matches an IPv4-like pattern of four groups of digits separated by dots?",
 "[0-9]{1,3}(\\.[0-9]{1,3}){3}",["[0-9]+|This matches one number.","[a-z]+@[a-z]+|This is email-like.","\\w+\\s\\w+|This matches two words."],
 "The pattern repeats dot-number groups three times.")
S(N,"4.10","What does 'ERROR|FAIL' match in a log search?",
 "Lines containing ERROR or FAIL",["Lines containing ERRORFAIL|The pipe means or.","Only lines with both words|The pipe is OR.","Lines that start with ERROR|No anchor is used."],
 "The pipe is alternation.")
# 5.2 NIST 800-61
S(P,"5.2","According to NIST SP 800-61, which phase includes building the team and tools before any incident?",
 "Preparation",["Containment, eradication and recovery|This follows detection.","Post-incident activity|This is lessons learned.","Detection and analysis|This identifies incidents."],
 "Preparation sets up people, tools and plans.")
S(P,"5.2","Which phase in NIST 800-61 includes holding a lessons-learned meeting?",
 "Post-incident activity",["Preparation|This is before incidents.","Detection and analysis|This identifies events.","Containment|This limits spread."],
 "Post-incident work reviews and improves.")
S(P,"5.2","What belongs in an incident response plan?",
 "Roles, communication paths and escalation steps",["Only the list of firewall rules|This is not a plan.","Employee salary data|This is irrelevant.","Marketing goals|This is irrelevant."],
 "The plan assigns who does what and when.")
S(P,"5.2","The NIST four-phase life cycle is preparation, detection and analysis, containment eradication and recovery, and what?",
 "Post-incident activity",["Pre-incident planning|This is preparation.","Evidence disposal|This is not a phase.","Vendor selection|This is not a phase."],
 "The cycle loops back through lessons learned.")
S(P,"5.2","Who should be informed first when a major incident is confirmed, according to a typical plan?",
 "The response team and management",["All customers immediately|Communication follows the plan.","The press office alone|This is part of a wider plan.","No one until it is resolved|Escalation is needed."],
 "Plans define who is notified and when.")
# 5.3 incident handling process
S(P,"5.3","An IDS alert shows malware on a workstation. After confirming it, what should the analyst do NEXT?",
 "Contain the host by isolating it from the network",["Wipe the host immediately|This destroys evidence.","Ignore it until the next scan|This delays response.","Delete the logs|This destroys evidence."],
 "Containment limits spread after confirmation.")
S(P,"5.3","After removing malware from a server, which step restores service safely?",
 "Recovery from clean backups with monitoring",["Reconnecting it to the network without checks|This risks reinfection.","Leaving it offline forever|This does not restore service.","Reinstalling the malware|This is wrong."],
 "Recovery restores systems and watches for reinfection.")
S(P,"5.3","Which action is part of eradication?",
 "Removing the malware and the entry point",["Writing a press release|This is communication.","Training new staff|This is not eradication.","Buying new hardware|This is not eradication."],
 "Eradication removes the cause of the incident.")
S(P,"5.3","A user reports a suspicious email. The analyst checks headers and finds it is phishing. Which phase is this?",
 "Detection and analysis",["Preparation|This is before an event.","Recovery|This restores service.","Post-incident activity|This follows closure."],
 "Triage and validation occur in detection and analysis.")
S(P,"5.3","Why should responders document each action they take during an incident?",
 "To support analysis, legal needs and later review",["To make the incident last longer|It does not.","To avoid backups|It does not.","To replace the plan|It does not."],
 "Records support investigations and lessons learned.")
# 5.7 network profiling
S(P,"5.7","Which element describes how many bytes pass through a link over time during normal operation?",
 "Throughput",["Session duration|This is how long a session lasts.","Open ports|These list listening services.","Critical assets|These are valued systems."],
 "Throughput is a profiling baseline element.")
S(P,"5.7","Which element lists the ports that listen on a server in a network profile?",
 "Listening ports",["Session duration|This is time.","Total throughput|This is volume.","User names|These are accounts."],
 "Port inventories help spot unexpected services.")
S(P,"5.7","Why do teams build a baseline of normal network behaviour?",
 "To notice deviations that suggest an attack",["To avoid logging traffic at all|Baselines need logging.","To remove the need for firewalls|They do not.","To speed up the routers a lot|They do not."],
 "A baseline makes anomalies visible.")
S(P,"5.7","A server that normally talks to three hosts suddenly connects to 200 hosts. Which profiling element reveals this?",
 "Session and connection patterns",["Link colour|Irrelevant.","Cable type|Irrelevant.","Rack position|Irrelevant."],
 "Connection counts show unusual spreading behaviour.")
S(P,"5.7","Which item is part of a host profile rather than a network profile?",
 "Running processes and installed software",["Link throughput|This is network.","Listening ports across the network|This is network.","Session duration across the segment|This is network."],
 "Host profiles describe what is on the system.")
# 5.9 protected data
S(P,"5.9","Which information is protected under PCI DSS?",
 "Payment cardholder data",["Student grades|This is FERPA.","Patient records|This is HIPAA.","Source code|This is intellectual property."],
 "PCI DSS covers cardholder data.")
S(P,"5.9","A clinic stores patient visit notes and must follow a US federal privacy law. Which law applies?",
 "HIPAA",["PCI DSS|This covers cards.","SOX|This covers financial reporting.","GLBA|This covers financial customer data."],
 "HIPAA protects health information.")
S(P,"5.9","Which data type is considered personally identifiable information?",
 "A full name with a national ID number",["A public product price|This is not personal.","A server hostname|This is not personal.","A software version|This is not personal."],
 "PII identifies a person.")
S(P,"5.9","Which network-visible sign could suggest protected data is leaving in clear text?",
 "Card numbers in unencrypted HTTP traffic",["Encrypted VPN sessions|The content is encrypted.","ICMP echo replies|These carry little data.","NTP queries|These carry time data."],
 "Clear-text sensitive data is exposed to anyone who captures it.")
S(P,"5.9","Which term describes data that must be kept confidential because disclosure would cause harm?",
 "Sensitive data",["Public data|Disclosure is acceptable.","Metadata only|This is data about data.","Cache data|This is stored copies."],
 "Sensitive data needs classification and protection.")
