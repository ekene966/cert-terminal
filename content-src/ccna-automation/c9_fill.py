"""Fill thin objectives (1.2, 2.5, 2.7, 2.9, 4.4, 4.9, 5.2, 5.5, 5.7, 6.7, 6.8). Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
D="CA-Dev";P="CA-API";Y="CA-Deploy";I="CA-Infra";N="CA-Net"
# 1.2 parsing data formats
S(D,"1.2","A script loads the JSON text below with json.loads(). Which expression returns the value 10?\n```\ndata = json.loads('{\"vlan\": {\"id\": 10, \"name\": \"SALES\"}}')\n```",
 "data['vlan']['id']",["data['id']|The id key is nested inside vlan.","data.vlan.id|Python dictionaries do not support attribute access.","data[0]['id']|The top level is a dictionary, not a list."],
 "json.loads returns nested dictionaries and lists that you index by key.")
S(D,"1.2","Which Python type does json.loads() produce for a JSON array such as [10, 20, 30]?",
 "A list",["A dictionary|Objects become dictionaries, not arrays.","A tuple|JSON arrays map to lists.","A set|Sets are not produced by the JSON parser."],
 "JSON arrays become Python lists and JSON objects become dictionaries.")
S(D,"1.2","A device returns XML. Which Python standard-library module is commonly used to parse it into a tree?",
 "xml.etree.ElementTree",["json|This parses JSON, not XML.","csv|This parses comma-separated files.","argparse|This parses command-line arguments."],
 "ElementTree reads XML into elements that can be searched and read.")
S(D,"1.2","A YAML file is read in Python and a key named 'hosts' holds a dash-prefixed list. What does the value of 'hosts' become?",
 "A Python list of items",["A dictionary of keys|Dashes in YAML mark sequence items.","A single string|A sequence is parsed as separate items.","A set of unique values|YAML sequences load as lists."],
 "A YAML sequence becomes a Python list.")
S(D,"1.2","What happens when json.loads() receives text with a trailing comma such as {\"a\": 1,}?",
 "It raises a JSONDecodeError because the text is not valid JSON",["It ignores the comma and returns the dictionary|JSON does not allow trailing commas.","It returns None|Parsing errors raise an exception.","It converts the data to XML|The module only parses JSON."],
 "Strict JSON parsers reject trailing commas, so code should handle JSONDecodeError.")
# 2.5 troubleshoot HTTP codes
S(P,"2.5","A script sends a POST to create a VLAN and receives the response below. What is the most likely cause?\n```\nHTTP/1.1 400 Bad Request\n{\"error\": \"missing required field: vlan-id\"}\n```",
 "The body is missing a required field",["The token has expired|An expired token produces 401.","The server crashed|That would be a 5xx error.","The URL does not exist|A missing URL produces 404."],
 "A 400 means the request was malformed or incomplete; the message names the field.")
S(P,"2.5","An API call returns 401 Unauthorized. Which action should be taken first?",
 "Check the credentials or token sent in the Authorization header",["Change the request method to DELETE|The method does not fix authentication.","Increase the request timeout|A timeout is unrelated to a 401.","Reboot the network device|The device is not the cause of rejected credentials."],
 "401 means the server did not accept the supplied authentication.")
S(P,"2.5","A request to /api/v1/interfaces/Gi0/9 returns 404 Not Found, but Gi0/9 exists on the switch. What should be checked?",
 "That the URI path matches the API docs",["Whether the server's CPU is high|High CPU does not cause 404.","Whether TLS is enabled|A TLS error would stop the connection first.","Whether the response is JSON|The format does not cause 404."],
 "A 404 means the server cannot find the requested resource at that path.")
S(P,"2.5","A script receives 429 Too Many Requests from a controller. What is the best fix?",
 "Slow down and retry after the stated delay",["Send the same request faster|This makes the problem worse.","Switch to HTTP 1.0|The protocol version is not the issue.","Delete the access token|This would cause 401 errors."],
 "429 indicates rate limiting, so back off and retry.")
S(P,"2.5","Which status code family tells a script that the failure is on the server side rather than in the request?",
 "5xx",["2xx|These indicate success.","3xx|These indicate redirection.","4xx|These indicate client errors."],
 "5xx codes signal server errors, such as 500 and 503.")
# 2.7 authentication
S(P,"2.7","A request carries the header 'Authorization: Bearer eyJhbGciOi...'. Which authentication mechanism is this?",
 "Token-based authentication",["Basic authentication|Basic sends Base64 of username and password.","Digest authentication|This uses a hashed challenge response.","Mutual TLS only|This uses client certificates, not a bearer header."],
 "Bearer tokens are sent in the Authorization header after login or OAuth.")
S(P,"2.7","Why is HTTP Basic authentication unsafe when sent over plain HTTP?",
 "The credentials are only Base64 encoded",["The password is encrypted with a weak key|Basic does not encrypt.","The server cannot verify the user|The server can verify the credentials.","The credentials expire immediately|Basic has no built-in expiry."],
 "Base64 is an encoding, so anyone who captures the header can read the credentials.")
S(P,"2.7","In OAuth 2.0, which component issues the access token to the client after the user approves access?",
 "The authorization server",["The resource owner's browser|The browser only carries redirects.","The API gateway only|Gateways validate tokens but do not issue them.","The DNS server|DNS does not take part in authorization."],
 "The authorization server grants tokens after authenticating the user and checking consent.")
S(P,"2.7","A script must call an API many times per hour. Which practice protects the secret that gets the token?",
 "Keep it in a secrets vault or environment variable",["Hard-code it in the script for convenience|Source control may expose it.","Print it in the console log|Logs can leak it.","Send it in the URL query string|URLs are stored in logs and history."],
 "Secrets must be kept out of code and logs.")
S(P,"2.7","What is a key advantage of token-based authentication over sending a username and password with every request?",
 "Tokens can expire and be revoked without exposing the password",["Tokens never need to be sent over HTTPS|Tokens still need encryption in transit.","Tokens make the request body smaller in every case|Size is not the benefit.","Tokens remove the need for any server-side checks|The server still validates them."],
 "Short-lived tokens limit damage if they are stolen.")
# 2.9 requests library
S(P,"2.9","Which call sends a GET request to a REST API and returns a response object using the requests library?",
 "requests.get('https://api.example.com/devices', headers=h)",["requests.fetch('https://api.example.com/devices')|There is no fetch function in requests.","requests.read('https://api.example.com/devices')|requests has no read function.","urllib.get('https://api.example.com/devices')|This is not the requests library."],
 "requests.get issues a GET and returns a Response.")
S(P,"2.9","After r = requests.get(url), which statement parses a JSON body into Python data?",
 "r.json()",["r.text.json|text is a string without a json attribute.","json(r)|This is not a built-in function.","r.parse()|Response has no parse method."],
 "Response.json() decodes the body as JSON.")
S(P,"2.9","Which argument sends a Python dictionary as a JSON request body with requests.post?",
 "json=payload",["data=json|This is not a valid use.","body=payload|requests has no body argument.","params=payload|params appends values to the URL."],
 "The json parameter serialises the dictionary and sets the content type.")
S(P,"2.9","A script should fail with an exception if the server returns 4xx or 5xx. Which method does this?",
 "r.raise_for_status()",["r.check()|No such method exists.","r.ok = False|This does not raise errors.","r.close()|This only closes the connection."],
 "raise_for_status raises HTTPError for error status codes.")
S(P,"2.9","Which argument stops a script from waiting forever when a controller does not answer?",
 "timeout=10",["wait=10|requests has no wait option.","retries=10|retries is not an argument of get.","sleep=10|There is no such argument."],
 "A timeout bounds how long requests waits for a response.")
# 4.4 CI/CD
S(Y,"4.4","Which pipeline stage automatically runs unit tests every time code is committed?",
 "Continuous integration",["Continuous delivery to production|Delivery handles release, not commit tests.","Manual change approval|This is not automatic testing.","Infrastructure drift detection|This checks deployed state."],
 "CI builds and tests each change as it is committed.")
S(Y,"4.4","Which element of a CI/CD pipeline stores built, versioned application files for later deployment?",
 "An artifact repository",["A DHCP server|This hands out IP addresses.","A syslog collector|This stores logs.","A load balancer|This distributes traffic."],
 "Artifact repositories hold build outputs such as packages and images.")
S(Y,"4.4","What is the main difference between continuous delivery and continuous deployment?",
 "Deployment releases automatically; delivery waits for approval",["Delivery needs no tests|Both rely on automated tests.","Deployment runs only on laptops|Both run on pipeline servers.","They are two names for exactly the same practice|They differ in the release step."],
 "Deployment removes the manual gate before production.")
S(Y,"4.4","A pipeline fails a build because a security scan found a vulnerable library. Which practice does this show?",
 "Shift-left security testing in the pipeline",["Manual penetration testing after release|This happens later, not in the pipeline.","Disabling the failing test|This hides the problem.","Rolling the change out to production first|This ignores the failed gate."],
 "Running scans early in the pipeline catches issues before release.")
S(Y,"4.4","Which tool is commonly used to run a CI/CD pipeline defined as code?",
 "Jenkins",["Wireshark|This is a packet analyser.","Putty|This is an SSH client.","Packet Tracer|This is a network simulator."],
 "Jenkins and similar tools run pipelines defined in files.")
# 4.9 secrets
S(Y,"4.9","A developer commits an API token to a public repository. What should be done first?",
 "Revoke the token and issue a new one, then remove it from the history",["Delete the file in the next commit and leave the token valid|The token stays in history and is still usable.","Rename the repository|The token remains exposed.","Ask users to ignore it|Attackers scan public repos for secrets."],
 "A leaked secret must be treated as compromised and rotated.")
S(Y,"4.9","Where should an application read a database password at runtime so it is not stored in the code?",
 "From a secrets manager or an environment variable injected at deploy time",["From a constant in the source file|This puts it in the repository.","From a comment at the top of main.py|Comments are still source code.","From a text file committed next to the code|This is still in version control."],
 "Secrets are supplied at runtime from a protected store.")
S(Y,"4.9","Which protocol protects an API's traffic from eavesdropping between client and server?",
 "HTTPS using TLS",["HTTP on port 80|This sends data in clear text.","Telnet|This sends data in clear text.","SNMPv1|This uses clear community strings."],
 "TLS encrypts data in transit.")
S(Y,"4.9","What does encrypting a database at rest protect against?",
 "Someone reading the stored data from a stolen disk or backup",["A man-in-the-middle attack on the network|This is in-transit protection.","A SQL injection from a web form|Encryption at rest does not stop injection.","A denial of service flood|This is unrelated."],
 "At-rest encryption protects stored data if media is lost.")
S(Y,"4.9","Which practice limits the damage if one service's credentials are stolen?",
 "Giving each service its own least-privilege credentials",["Sharing one admin credential among all services|One theft exposes everything.","Using the same password everywhere|This increases risk.","Never rotating the keys|Old keys stay valid for longer."],
 "Least privilege and separate credentials limit blast radius.")
# 5.2 IaC
S(I,"5.2","A team stores network configuration in version-controlled files and applies it with a tool. Which benefit is MOST direct?",
 "The same configuration can be reviewed, repeated and rolled back",["Devices no longer need an operating system|Devices still run an OS.","Network latency is reduced automatically|Latency is not changed by IaC.","Passwords are no longer needed|Authentication is still required."],
 "IaC makes changes repeatable and auditable.")
S(I,"5.2","Which statement describes an idempotent operation in infrastructure as code?",
 "Running it again leaves the system in the same state with no extra change",["It deletes the previous state each time it runs|That is not what idempotent means.","It must be run exactly once|Idempotent tasks are safe to repeat.","It only works on one device type|Idempotency is about repeated runs."],
 "Idempotent runs converge to the desired state without side effects.")
S(I,"5.2","A device's running configuration differs from the repository's intended version. What is this called?",
 "Configuration drift",["Latency|This is a delay measure.","Jitter|This is variation in delay.","Convergence|This is routing agreement."],
 "Drift means actual state has moved away from the declared state.")
S(I,"5.2","Which approach describes WHAT the end state should be and lets the tool decide how to reach it?",
 "Declarative",["Imperative|This lists the exact steps to run.","Procedural scripting|This is step-by-step.","Manual CLI changes|These are made by hand."],
 "Declarative tools such as Terraform describe the desired result.")
S(I,"5.2","Which problem does infrastructure as code help reduce when many engineers change devices by hand?",
 "Inconsistent, undocumented changes",["Cable damage|IaC does not affect cables.","Power outages|IaC does not affect power.","Slow optics|IaC does not affect hardware speed."],
 "Code-driven changes are tracked and consistent.")
# 5.5 Ansible
S(I,"5.5","What is the playbook below automating?\n```\n- hosts: switches\n  tasks:\n    - name: Create VLAN 20\n      cisco.ios.ios_vlans:\n        config:\n          - vlan_id: 20\n            name: ENG\n```",
 "Creating VLAN 20 named ENG on the switches group",["Upgrading the IOS image|No image task appears.","Backing up the running config|No backup module is used.","Enabling OSPF on the routers|The play targets switches and VLANs."],
 "The module ios_vlans configures VLANs on the hosts in the switches group.")
S(I,"5.5","Which file in Ansible lists the devices and groups that playbooks run against?",
 "The inventory file",["The playbook's handlers section|Handlers run after changes.","The ansible.cfg banner|This holds settings, not hosts.","The vault password file|This decrypts secrets."],
 "The inventory defines hosts and groups.")
S(I,"5.5","Which transport does Ansible normally use to reach network devices without an agent?",
 "SSH or a device API",["A proprietary agent installed on each switch|Ansible is agentless.","Telnet only|SSH is preferred.","SNMP set operations|Ansible does not use SNMP for configuration."],
 "Ansible connects to devices over SSH or API without agents.")
S(I,"5.5","In a playbook, what does the 'become: yes' line request?",
 "Privilege escalation for the tasks",["A reboot after the play|This is a separate task.","A copy of the inventory|This is unrelated.","Parallel execution of every task|This is controlled by forks."],
 "become elevates privileges to run tasks.")
S(I,"5.5","Which format are Ansible playbooks written in?",
 "YAML",["JSON only|Playbooks are usually YAML.","XML|This is not the playbook format.","CSV|This is not the playbook format."],
 "Playbooks use YAML.")
# 5.7 NETCONF RESTCONF YANG
S(I,"5.7","Which transport and encoding does NETCONF use by default?",
 "SSH on port 830 with XML",["HTTP on port 80 with JSON|This is closer to RESTCONF.","Telnet on port 23 with text|NETCONF does not use Telnet.","SNMP on port 161 with MIB objects|This is SNMP, not NETCONF."],
 "NETCONF runs over SSH, usually port 830, using XML messages.")
S(I,"5.7","Which protocol exposes YANG data over HTTPS using methods such as GET, PUT and PATCH?",
 "RESTCONF",["NETCONF|NETCONF uses SSH and XML RPC.","SNMP|This uses MIBs, not YANG over HTTP.","Syslog|This only carries event messages."],
 "RESTCONF is a REST-style interface for YANG-modelled data.")
S(I,"5.7","What is the role of YANG in network automation?",
 "It models configuration and state data so tools know the structure",["It encrypts management traffic|Encryption is done by SSH or TLS.","It transports the configuration to the device|NETCONF or RESTCONF transports it.","It replaces the device operating system|It is a modelling language."],
 "YANG defines data models; NETCONF and RESTCONF carry the data.")
S(I,"5.7","Which NETCONF operation retrieves only configuration data, not operational state?",
 "get-config",["get|This returns config and operational state.","edit-config|This modifies configuration.","lock|This locks a datastore."],
 "get-config reads the chosen datastore.")
S(I,"5.7","A RESTCONF request uses the PATCH method. What does it do?",
 "Merges a partial change into existing configuration",["Deletes the whole configuration|That is DELETE.","Reads the configuration without changes|That is GET.","Replaces the whole resource with new content|That is PUT."],
 "PATCH applies a partial update.")
# 6.7 port numbers
S(N,"6.7","A script must connect to a switch over SSH. Which port does it use by default?",
 "TCP 22",["TCP 23|This is Telnet.","TCP 443|This is HTTPS.","UDP 161|This is SNMP."],
 "SSH uses TCP port 22.")
S(N,"6.7","A controller offers a REST API over HTTPS. Which port is typically used?",
 "TCP 443",["TCP 80|This is plain HTTP.","TCP 21|This is FTP control.","UDP 69|This is TFTP."],
 "HTTPS uses TCP 443.")
S(N,"6.7","An engineer sets up a NETCONF session. Which port does it usually use?",
 "TCP 830",["TCP 22|This is the SSH default, used by NETCONF only when configured.","TCP 8080|This is a common alternate HTTP port.","TCP 53|This is DNS."],
 "The IANA-assigned NETCONF over SSH port is 830.")
S(N,"6.7","Which port does an SNMP agent listen on for polling requests?",
 "UDP 161",["UDP 162|This receives traps.","TCP 161|SNMP polling uses UDP.","UDP 123|This is NTP."],
 "SNMP queries use UDP 161, and traps go to UDP 162.")
S(N,"6.7","Which port number does a DNS server normally listen on?",
 "UDP and TCP 53",["TCP 25|This is SMTP.","UDP 67|This is DHCP server.","TCP 110|This is POP3."],
 "DNS uses port 53.")
# 6.8 ping traceroute nslookup
S(N,"6.8","A host can ping 8.8.8.8 but cannot open example.com. Which tool should be used next?",
 "nslookup example.com",["traceroute 8.8.8.8|IP connectivity already works.","ping 127.0.0.1|This only tests the local stack.","arp -a|This shows ARP cache entries."],
 "Working IP connectivity but failing names points to DNS.")
S(N,"6.8","A traceroute shows the response below. What does it indicate?\n```\n1  10.0.0.1   1 ms\n2  10.0.1.1   2 ms\n3  * * *\n4  * * *\n```",
 "Traffic is blocked or lost after hop 2",["The destination answered at hop 3|Asterisks mean no reply.","DNS is misconfigured|Traceroute here uses IP addresses.","The first hop is down|Hops 1 and 2 replied."],
 "Repeated timeouts after hop 2 suggest a break or filter beyond it.")
S(N,"6.8","Which ping result suggests that the remote host is reachable but the path is congested?",
 "Replies with very high and variable round-trip times",["Destination host unreachable messages|The host is not reachable.","Request timed out on every packet|No replies at all.","TTL expired in transit|A routing loop or low TTL."],
 "High variable latency indicates congestion or queueing.")
S(N,"6.8","What does 'TTL expired in transit' during a traceroute usually mean?",
 "A router cut the TTL to zero and sent ICMP back",["The destination host is shut down|A shut host does not send this.","The DNS server is slow|DNS is not part of traceroute hops.","The packet was encrypted|Encryption is unrelated."],
 "Traceroute relies on TTL expiry to identify each hop.")
S(N,"6.8","Which command verifies that a host's TCP/IP stack works without sending traffic to the network?",
 "ping 127.0.0.1",["ping 8.8.8.8|This tests the internet path.","traceroute example.com|This tests the path to a name.","nslookup localhost|This tests name lookup."],
 "The loopback address tests the local stack.")
