"""Exhibit questions: read the log, header, rule or output and decide. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
T="Threats";O="Operations";A="Architecture";G="Governance";C="Concepts"
S(O,"4.8","Review the authentication log excerpt. What does it most likely show?\n```\nNov 02 02:14:01 sshd: Failed password for admin from 203.0.113.9\nNov 02 02:14:03 sshd: Failed password for root from 203.0.113.9\nNov 02 02:14:05 sshd: Failed password for test from 203.0.113.9\nNov 02 02:14:07 sshd: Failed password for oracle from 203.0.113.9\n```",
 "One source guessing common SSH usernames, a brute-force attempt",
 ["A user forgetting one password four times|Four different accounts were tried, not one.","A scheduled backup job logging in|Backup jobs do not fail with several usernames.","A normal DHCP renewal sequence|DHCP does not use SSH password logins."],
 "Rapid failures against several common usernames from one address are typical of automated guessing.")
S(T,"2.5","A web server log contains the line below. Which attack is being attempted?\n```\n203.0.113.50 - - [02/Nov/2026:09:12:44] \"GET /products.php?id=5' OR '1'='1 HTTP/1.1\" 200 4821\n```",
 "SQL injection against the id parameter",
 ["Cross-site scripting in the page footer|There is no script tag in the request.","Directory traversal using dot-dot sequences|No ../ sequences appear.","A buffer overflow in the server process|The request carries no oversized payload."],
 "The quote and OR condition alter the database query logic, a classic SQL injection pattern.")
S(T,"2.5","The log lines below come from a web server. What is the attacker trying to do?\n```\nGET /download?file=../../../../etc/passwd HTTP/1.1\nGET /download?file=..%2f..%2f..%2fetc%2fshadow HTTP/1.1\n```",
 "Read sensitive files outside the web root using directory traversal",
 ["Overload the server with a flood of requests|The two requests do not flood the server.","Hijack an authenticated user session|No session token is involved.","Redirect users to a phishing site|No redirect is attempted."],
 "Repeated ../ sequences try to climb out of the intended directory to read system files.")
S(O,"4.8","An analyst reads this Windows event summary. What should the analyst conclude?\n```\nEvent 4625  Failed logon  Account: svc-backup  Source: 10.2.4.77  (x 412 in 10 minutes)\nEvent 4624  Successful logon  Account: svc-backup  Source: 10.2.4.77\n```",
 "A likely brute-force success; investigate and reset the account",
 ["A harmless user mistyping a password once|There were 412 failures.","A routine scheduled job refreshing a token|The pattern is rapid failures then success.","A normal domain controller replication event|Replication does not use failed logons like this."],
 "Hundreds of failures followed by a success from the same source is a compromise indicator.")
S(O,"4.8","Which conclusion is best supported by this email header excerpt?\n```\nFrom: ceo@example.com\nReceived: from mail.badhost.test (198.51.100.23)\nAuthentication-Results: spf=fail; dkim=none; dmarc=fail\nReturn-Path: <x7@badhost.test>\n```",
 "The message is likely spoofed because SPF and DMARC failed and the path does not match the claimed sender",
 ["The message is genuine because the From address looks correct|The From field is easily forged.","The message is encrypted end to end|Nothing in the header shows encryption.","The message came from the company's own server|The received line shows an external host."],
 "Failed authentication results and a mismatched return path point to spoofing.")
S(A,"3.2","Review the firewall rule list, processed top to bottom. A host at 10.1.1.20 tries to reach the database at 10.9.9.5 on TCP 3306. What happens?\n```\n1  permit  10.1.1.0/24  ->  any      tcp/443\n2  deny    10.1.1.0/24  ->  10.9.9.0/24  any\n3  permit  any          ->  10.9.9.5   tcp/3306\n4  deny    any          ->  any   any\n```",
 "It is denied by rule 2 before rule 3 is evaluated",
 ["It is permitted by rule 3|Rule 2 matches first and stops processing.","It is permitted by rule 1|Rule 1 only covers TCP 443.","It is dropped silently by the implicit deny only|Rule 2 matches before the final deny."],
 "Firewalls use the first matching rule, so order matters.")
S(O,"4.4","A netstat output from a workstation is shown. Which line is most suspicious?\n```\nTCP 192.168.1.15:50321  93.184.216.34:443   ESTABLISHED  chrome.exe\nTCP 192.168.1.15:50455  203.0.113.77:4444   ESTABLISHED  svchost32.exe\nTCP 192.168.1.15:50590  192.168.1.1:53      ESTABLISHED  dnsclient\n```",
 "The connection to port 4444 from a misspelled svchost process",
 ["The HTTPS connection from the browser|Browsing over 443 is normal.","The DNS query to the local gateway|DNS to the gateway is expected.","None, since all connections are ESTABLISHED|Established state does not make a connection safe."],
 "An odd process name and a high port to an external address is a common malware sign.")
S(A,"3.3","The certificate details below were seen by a user on a bank site. Why does the browser warn the user?\n```\nSubject: CN=www.examplebank.com\nIssuer:  CN=www.examplebank.com\nValid:   2024-01-01 to 2034-01-01\n```",
 "It is self-signed because the subject and issuer are the same",
 ["It uses a wildcard in the subject name|There is no wildcard in the name.","The validity period has already expired|The dates are still valid in the scenario.","It is a code-signing certificate|Nothing indicates code signing."],
 "A certificate signed by itself is not trusted by public CAs.")
S(O,"4.7","A responder sees this process tree on a user's PC. What is the best interpretation?\n```\nwinword.exe\n  └─ cmd.exe\n       └─ powershell.exe -enc JABzAD0ATgBlAHcA...\n            └─ connects to 198.51.100.8:8080\n```",
 "A malicious document ran a shell and encoded PowerShell",
 ["Normal Word spell checking behaviour|Word does not spawn shells for spell checking.","A scheduled Windows update|Updates do not use encoded PowerShell from Word.","A user opening a printer driver|Printer drivers do not look like this."],
 "Office spawning shells and encoded scripts is a typical macro-malware chain.")
S(G,"5.2","A risk register entry is shown. What is the residual risk treatment most consistent with?\n```\nRisk: Unpatched legacy server\nLikelihood: High   Impact: High\nControl: Isolated VLAN, application allow list\nDecision: Management accepts remaining risk until replacement in Q3\n```",
 "Mitigation followed by formal acceptance of the remaining risk",
 ["Complete avoidance of the risk|The server is still in use.","Transfer to a cyber insurance provider|No insurance is mentioned.","Ignoring the risk without review|Management made a documented decision."],
 "Compensating controls reduce risk, and management formally accepts what remains.")
S(O,"4.3","Read the scan summary. Which item should be fixed first?\n```\nHost A (public web)    CVSS 9.8  RCE, exploit public\nHost B (internal test) CVSS 9.8  RCE, no exploit known\nHost C (public web)    CVSS 5.3  info disclosure\nHost D (internal HR)   CVSS 7.5  auth bypass\n```",
 "Host A, since it is critical, exposed and has a public exploit",
 ["Host B, because it has the same score as A|It is internal with no known exploit.","Host C, because it is easy to fix|Ease alone does not set priority.","Host D, because HR data is sensitive|It is less severe and not exposed like Host A."],
 "Severity plus exposure plus exploit availability drive priority.")
S(A,"3.1","A cloud storage policy is shown. What is the main problem?\n```\n{ \"Effect\": \"Allow\", \"Principal\": \"*\", \"Action\": \"s3:GetObject\", \"Resource\": \"arn:aws:s3:::customer-exports/*\" }\n```",
 "Anyone on the internet can read the objects because the principal is a wildcard",
 ["The policy blocks all users from the bucket|The effect is Allow.","The bucket data is encrypted with a weak key|No encryption setting is shown.","The policy only allows administrators|A wildcard principal means everyone."],
 "A wildcard principal with allow gives public read access, a common data exposure cause.")
S(O,"4.4","An IDS alert is shown. How should the analyst classify it if the host in question runs no web server?\n```\nALERT  HTTP exploit attempt  src 203.0.113.9  dst 10.0.5.30:80  severity high\nHost 10.0.5.30: no listening service on port 80\n```",
 "A failed attempt, since nothing listens on port 80",
 ["A confirmed breach of the web server|There is no web server to breach.","A successful data exfiltration|Nothing in the alert shows data leaving.","A routine DHCP request|The alert is an HTTP exploit signature."],
 "Attacks against a closed port cannot succeed, but the attempt is still worth logging and tracking.")
S(A,"3.2","A switch shows this port-security result. What happened?\n```\nInterface Fa0/5  Port-security: enabled  Max MAC: 1\nViolation: shutdown  Status: err-disabled  Last MAC: 00:11:22:33:44:99\n```",
 "A second, unknown MAC address appeared on the port and the port was shut down",
 ["The cable was unplugged and nothing else happened|The violation mode shows a MAC event.","The port was upgraded to a trunk|Nothing indicates a trunk change.","The switch rebooted after a power failure|A reboot would not show a violation."],
 "Exceeding the allowed MAC count triggers the configured violation action.")
S(T,"2.5","The DNS query log below was captured from one host. What is most likely happening?\n```\n09:00:01 a8f3k2l9.badc2.test TXT\n09:00:03 q9x2m7d1.badc2.test TXT\n09:00:05 z4t8n6p3.badc2.test TXT\n```",
 "DNS tunnelling or beaconing to an attacker's domain using unique subdomains",
 ["Normal website browsing by the user|Random subdomains with TXT queries are not normal browsing.","A DHCP lease being renewed|DHCP does not use DNS queries like this.","An email being delivered to the mail server|Mail delivery uses MX records, not these."],
 "Frequent queries to random subdomains of one unknown domain can carry hidden data.")
S(O,"4.5","A cloud audit log is shown. What should be concluded?\n```\n03:12  user=jsmith  action=AssumeRole  role=Admin  source=198.51.100.44 (new country)\n03:13  user=jsmith  action=DeleteBackupPolicy\n03:14  user=jsmith  action=CreateAccessKey\n```",
 "Possible account takeover; revoke sessions, rotate keys and review the changes",
 ["Normal routine administration; no action needed|The location, time and actions are unusual.","A scheduled maintenance task|Deleting backup policies and creating keys is not routine.","A report that MFA is working|Nothing indicates MFA success."],
 "Privilege use from a new location and destructive actions suggest compromise.")
S(G,"5.4","A data inventory entry is shown. Which compliance concern does it raise?\n```\nData: customer names, EU residents, marketing preferences\nStorage: US cloud region\nLegal basis recorded: none\nRetention: indefinite\n```",
 "Missing legal basis, retention limit and transfer safeguards",
 ["Excess network bandwidth use|Bandwidth is not mentioned.","A hardware compatibility problem|No hardware issue is described.","A weak password length requirement|Passwords are not part of the entry."],
 "Personal data of EU residents needs a lawful basis, limits on retention and transfer safeguards.")
S(C,"1.3","A TLS scan reports the following. Which setting should be disabled first?\n```\nProtocols: TLS 1.3 enabled, TLS 1.2 enabled, TLS 1.0 enabled, SSL 3.0 enabled\nCiphers: AES-256-GCM, RC4-128\n```",
 "SSL 3.0, TLS 1.0 and the RC4 cipher",
 ["TLS 1.3 because it is new|TLS 1.3 is the current and strongest version.","AES-256-GCM because it is long|AES-GCM is a strong cipher.","TLS 1.2 because it is older than 1.3|TLS 1.2 is still acceptable."],
 "Legacy protocol versions and weak ciphers should be turned off.")
S(O,"4.1","A DNS record set is shown for example.com. Which entry helps stop spoofed email from the domain?\n```\nexample.com.  TXT  \"v=spf1 ip4:203.0.113.0/24 -all\"\nexample.com.  MX   10 mail.example.com.\nwww           A    203.0.113.10\n```",
 "The SPF TXT record, which lists authorised sending servers and rejects others",
 ["The MX record, which lists web servers|The MX record lists mail servers for receiving.","The A record for www, which signs messages|An A record maps a name to an address.","None of them, since DNS cannot affect email|SPF is published in DNS."],
 "SPF publishes which hosts may send mail for the domain.")
