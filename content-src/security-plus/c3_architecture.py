from qlib import Q
A="Architecture"
# ---------- 3.1 Architecture model implications ----------
Q(A,"3.1","In the shared responsibility model for software as a service (SaaS), which item is the customer still responsible for?",
 "Managing user access and protecting their own data",[("Patching the provider's application servers","The SaaS provider manages the application platform."),("Maintaining the data centre power systems","The provider is responsible for facilities."),("Updating the provider's hypervisor","The provider manages the infrastructure.")],
 "Even in SaaS, customers manage identities, access and the data they put into the service.")
Q(A,"3.1","Which cloud model gives the customer the most control over the operating system and installed software?",
 "IaaS",[("SaaS","The provider manages almost everything in SaaS."),("PaaS","PaaS customers manage applications but not the OS."),("FaaS","Function-as-a-service abstracts the runtime and OS.")],
 "In infrastructure as a service the customer runs and secures the guest operating system.")
Q(A,"3.1","An organisation runs sensitive workloads in a private data centre and bursts to a public cloud for peak demand. Which model is this?",
 "Hybrid cloud",[("Community cloud","Community cloud is shared by organisations with similar needs."),("Public cloud only","Part of the workload stays private."),("Air-gapped network","Air-gapped networks have no connection to outside networks.")],
 "Hybrid cloud combines private infrastructure with public cloud services.")
Q(A,"3.1","A network is physically isolated from all other networks, including the internet. What is it called?",
 "Air-gapped",[("Segmented VLAN","A VLAN is logically separated but still connected."),("Demilitarised zone","A DMZ is a semi-trusted network connected to the internet."),("Hybrid network","Hybrid networks mix environments and are connected.")],
 "An air gap means no network connection to untrusted networks, used for highly sensitive systems.")
Q(A,"3.1","Defining servers, networks and firewall rules in version-controlled code files so they can be reproduced consistently is known as:",
 "Infrastructure as code",[("Software-defined perimeter","That is a network access model."),("Platform as a service","That is a cloud service model."),("Microsegmentation","That is fine-grained network isolation.")],
 "IaC makes environments repeatable and reviewable, reducing configuration drift.")
Q(A,"3.1","Which statement describes serverless computing?",
 "The provider runs code on demand and the customer does not manage servers",[("The customer must patch the underlying OS","The provider manages the OS in serverless."),("It requires dedicated physical hardware","Serverless abstracts hardware."),("It cannot scale automatically","Automatic scaling is a core feature.")],
 "Serverless platforms execute functions on demand; the provider handles infrastructure and scaling.")
Q(A,"3.1","An application is split into small independently deployed services that communicate over APIs. What is this architecture?",
 "Microservices",[("Monolith","A monolith is a single deployable unit."),("Mainframe","That is a large centralised computer."),("Thin client","That is a lightweight endpoint.")],
 "Microservices separate functions into small services, which helps isolation but multiplies interfaces to secure.")
Q(A,"3.1","A company must keep citizens' data within the country's borders by law. Which consideration is this?",
 "Data sovereignty",[("Data masking","That obscures values."),("Data tokenization","That replaces values with tokens."),("Data lifecycle","That describes stages from creation to disposal.")],
 "Data sovereignty means data is subject to the laws of the country where it is stored.")
Q(A,"3.1","Which is a security drawback of using a single cloud provider for all workloads?",
 "One provider's outage or breach hits every workload",[("Cloud use removes the need for any risk assessment","Risk always remains."),("Costs always drop to zero once workloads are moved","That is false."),("Encryption becomes impossible on provider platforms","Encryption remains available.")],
 "Concentration on one provider creates a single point of failure; multicloud can spread that risk but adds complexity.")
Q(A,"3.1","Operational technology (OT) such as industrial controllers is often hard to secure because:",
 "Systems are long-lived, rarely patched and sensitive to downtime",[("They are always air-gapped and unreachable","Many are connected to IT networks."),("They never run software","They run specialised software and firmware."),("They use only modern operating systems","Many use legacy systems.")],
 "Availability and safety requirements make patching and change difficult in industrial environments.")
Q(A,"3.1","Which approach reduces the impact of a breach by splitting a network into small zones with their own access policies?",
 "Microsegmentation",[("Load balancing","That spreads traffic across servers."),("Mirroring","That copies traffic for analysis."),("Failover","That switches to a standby system.")],
 "Microsegmentation limits lateral movement by enforcing granular policy between workloads.")
Q(A,"3.1","Using proprietary, closed-source components can affect security architecture because:",
 "The organisation depends on the vendor for fixes and cannot inspect the code",[("Closed-source software is always insecure","Security depends on practices, not only licensing."),("Open-source software is never updated","Many projects are well maintained."),("Vendors cannot be audited under any circumstances","Contracts can allow assessments.")],
 "Vendor reliance and limited transparency are trade-offs of proprietary software.")
Q(A,"3.1","Which model places computing resources close to where data is created to cut latency?",
 "Edge computing",[("Cold site","That is a disaster recovery location."),("Air-gapped computing","That is network isolation."),("Quantum computing","That is a different computing paradigm.")],
 "Edge computing processes data near its source, but it adds many distributed devices to secure.")
Q(A,"3.1","A logical separation of a network into groups at Layer 2 using tags is implemented with:",
 "VLANs",[("RAID","RAID combines disks."),("NAT","NAT translates addresses."),("DNSSEC","That secures DNS records.")],
 "VLANs create logical broadcast domains and are a basic segmentation tool.")
# ---------- 3.2 Managing security architecture ----------
Q(A,"3.2","Where should public-facing web servers typically be placed in a network design?",
 "In a screened subnet (DMZ) separated from the internal network",[("On the same flat network as database servers","A compromise would expose internal systems."),("Directly connected to the internet with no firewall","This removes protection."),("In the same segment as employee workstations","This mixes trust levels.")],
 "A DMZ isolates exposed services so a compromise does not give direct access to internal resources.")
Q(A,"3.2","Which device would be placed in front of web applications to filter HTTP traffic for attacks such as SQL injection?",
 "Web application firewall",[("Layer 2 switch","Switches forward frames and do not inspect application attacks."),("Load balancer without inspection","That distributes traffic only."),("Network tap","That copies traffic for monitoring.")],
 "A WAF inspects HTTP requests and blocks malicious patterns.")
Q(A,"3.2","Remote employees connect to the company network through an encrypted tunnel only for traffic destined to internal resources, while other traffic goes directly to the internet. What is this configuration?",
 "Split tunnel VPN",[("Full tunnel VPN","A full tunnel sends all traffic through the VPN."),("Site-to-site VPN","That connects networks rather than individual users."),("Clientless SSL portal","That provides browser-based access only.")],
 "Split tunnelling reduces VPN load but sends internet traffic outside corporate inspection.")
Q(A,"3.2","Which protocol suite provides network-layer encryption and authentication for VPNs?",
 "IPsec",[("DNSSEC","That signs DNS records."),("SNMP","That manages devices."),("DHCP","That assigns addresses.")],
 "IPsec secures IP packets using ESP and AH with IKE negotiation.")
Q(A,"3.2","What is the purpose of a jump server (bastion host)?",
 "A controlled, logged entry point for administering protected systems",[("To store encrypted backups at an offsite location","That is a backup solution."),("To cache web content for faster browsing by staff","That is a proxy."),("To replace the perimeter firewall entirely","It complements the firewall.")],
 "Administrators connect through a hardened host, which concentrates access control and logging.")
Q(A,"3.2","Where should an intrusion prevention system sit to block malicious traffic before it reaches servers?",
 "Inline in the traffic path",[("Out of band on a mirror port","Mirrored copies cannot be blocked."),("On a separate offline management VLAN","It would see no traffic."),("In a backup system","That would see no live traffic.")],
 "Only an inline device can drop packets in real time.")
Q(A,"3.2","Fail-open and fail-closed describe what a security device does when it fails. Which is the safer choice for a firewall protecting sensitive data?",
 "Fail-closed",[("Fail-open","Fail-open lets traffic through unfiltered."),("Fail-over","That switches to a standby."),("Fail-forward","That is a change management approach.")],
 "Fail-closed blocks traffic on failure, favouring confidentiality over availability.")
Q(A,"3.2","Which technology lets users sign in once and receive access to many cloud applications?",
 "Single sign-on",[("Network address translation","That translates IP addresses."),("RAID","That combines disks."),("Port mirroring","That copies traffic.")],
 "SSO uses an identity provider and standards such as SAML or OpenID Connect.")
Q(A,"3.2","In a Zero Trust model, access to an application is granted based on:",
 "Verified identity, device health and context per request",[("Being connected to the corporate office network","Network location is not trusted by itself."),("Having a static IP address on the device","IP alone does not prove identity."),("Having a VPN client installed on the device","VPN presence is not enough alone.")],
 "Zero Trust continuously verifies users and devices rather than trusting a location.")
Q(A,"3.2","Which method lets administrators manage servers through a dedicated channel that works even when the main network is down?",
 "Out-of-band management",[("In-band management","In-band uses the production network."),("Split tunnelling","That is a VPN routing option."),("Load balancing","That distributes traffic.")],
 "Out-of-band access uses separate links, such as a management port or console server.")
Q(A,"3.2","What does a load balancer primarily contribute to security architecture?",
 "Availability by distributing traffic across multiple servers",[("Confidentiality by encrypting disks","That is disk encryption."),("Non-repudiation by signing logs","That is digital signatures."),("Integrity by hashing files","That is file hashing.")],
 "Load balancers improve availability and resilience, and often terminate TLS.")
Q(A,"3.2","Which description matches a screened subnet architecture?",
 "A perimeter zone between the internet and internal network, behind firewalls",[("A network with no connection to any other network","That is an air gap."),("A single flat network shared by all devices","That is no segmentation."),("A separate network used only for storing backups","That is a backup network.")],
 "The screened subnet (DMZ) hosts exposed services behind an outer firewall and in front of an inner firewall.")
Q(A,"3.2","Privilege creep can be reduced in an identity architecture by:",
 "Performing regular access reviews and removing unneeded permissions",[("Granting all users administrator rights","That increases risk."),("Disabling auditing","That removes visibility."),("Using one shared account","That removes accountability.")],
 "Periodic recertification catches permissions that remain after role changes.")
Q(A,"3.2","Which secure communication method is most appropriate for transferring files to a partner over the internet?",
 "SFTP",[("FTP","FTP sends credentials and data in clear text."),("Telnet","Telnet is unencrypted remote login."),("TFTP","TFTP is unauthenticated and unencrypted.")],
 "SFTP runs over SSH and encrypts credentials and data.")
# ---------- 3.3 Data protection ----------
Q(A,"3.3","Data stored on a laptop's hard drive is in which state?",
 "At rest",[("In transit","Data in transit moves across a network."),("In use","Data in use is being processed in memory."),("In escrow","Escrow refers to keys held by a third party.")],
 "Data at rest is stored on media, and disk or file encryption protects it.")
Q(A,"3.3","Which protocol protects data in transit between a user's browser and a bank's website?",
 "TLS",[("AES-XTS","That is a disk encryption mode."),("RAID","That is a storage technique."),("NTFS","That is a file system.")],
 "TLS encrypts data moving over the network.")
Q(A,"3.3","An organisation classifies documents as Public, Internal and Confidential. What is the main benefit?",
 "Protection can be matched to how sensitive the data is",[("All data is made public","Classification restricts rather than publishes."),("Encryption is no longer required","Classification guides when encryption is needed."),("Backups are unnecessary","Backups are still required.")],
 "Classification labels drive controls such as access, encryption and retention.")
Q(A,"3.3","Replacing a credit card number with a random surrogate value that maps back to the original in a secure vault is called:",
 "Tokenization",[("Hashing","Hashing is one-way with no mapping back."),("Masking","Masking hides parts of the value."),("Salting","Salting adds random data to hashes.")],
 "Tokenization keeps real data out of systems that do not need it.")
Q(A,"3.3","In privacy regulations, which role decides why and how personal data is processed?",
 "Data controller",[("Data processor","The processor handles data on the controller's behalf."),("Data custodian","The custodian manages storage and safeguards."),("Data subject","The subject is the person the data is about.")],
 "Under GDPR-style terminology the controller determines purposes and means of processing.")
Q(A,"3.3","Which role is responsible for the technical protection of data, such as backups and access controls, but does not decide how it is used?",
 "Custodian",[("Owner","The owner is accountable for classification and use decisions."),("Controller","The controller determines purposes of personal data processing."),("Subject","The subject is the individual the data describes.")],
 "Custodians implement and maintain safeguards for data owned by the business.")
Q(A,"3.3","Why is geolocation restriction used in data protection?",
 "To keep data from being stored or accessed outside allowed regions",[("To increase the strength of the encryption used","Geofencing does not change encryption strength."),("To speed up backups to remote locations","That is not its purpose."),("To remove the need for user authentication","It complements authentication.")],
 "Geographic restrictions help satisfy sovereignty and compliance requirements.")
Q(A,"3.3","A developer replaces real customer names in a test database with realistic but fake names. Which technique is this?",
 "Data masking",[("Data wiping","That erases data."),("Data escrow","That stores data with a third party."),("Data carving","That recovers files from raw disk.")],
 "Masked or de-identified data lets teams test without exposing real personal information.")
Q(A,"3.3","Which step belongs at the end of the data lifecycle?",
 "Secure disposal or destruction",[("Initial classification","That happens early."),("Data creation","That starts the lifecycle."),("Data collection","That happens near the start.")],
 "Data must be disposed of securely, for example by cryptographic erase, wiping or physical destruction, once retention ends.")
Q(A,"3.3","A DLP solution blocks an email that contains many credit card numbers sent to an external address. Which data state is mainly protected?",
 "Data in transit",[("Data at rest","The data is being sent, not stored."),("Data in use","The data is not being processed in memory in the scenario."),("Data in escrow","No escrow is involved.")],
 "Network DLP inspects data moving across channels such as email and web.")
Q(A,"3.3","Which statement about unstructured data is correct?",
 "It does not follow a fixed schema, such as documents and emails",[("It is always stored in relational tables","That describes structured data."),("It cannot be classified","It can and should be classified."),("It never contains sensitive information","It often does.")],
 "Unstructured data is harder to discover and protect than rows in a database.")
Q(A,"3.3","Data is encrypted while being processed in memory using a hardware-based trusted execution environment. This protects data in which state?",
 "In use",[("At rest","This protects stored data."),("In transit","This protects network data."),("In archive","That is a storage location, not a state.")],
 "Confidential computing aims to protect data while it is being used.")
# ---------- 3.4 Resilience and recovery ----------
Q(A,"3.4","Which backup type copies only the data that has changed since the last full backup?",
 "Differential",[("Incremental","Incremental copies changes since the last backup of any type."),("Full","Full copies everything."),("Snapshot clone","That is a point-in-time copy of the whole volume.")],
 "A differential backup grows each day until the next full; restore needs the full plus the latest differential.")
Q(A,"3.4","To restore from incremental backups, what is required?",
 "The last full backup and every incremental since",[("Only the latest incremental","Earlier incrementals are needed too."),("Only the first incremental","Later ones are also required."),("Only the latest differential","Differentials are a different method.")],
 "Incrementals depend on each other, so the chain must be complete.")
Q(A,"3.4","Which backup feature prevents ransomware from encrypting or deleting backup copies?",
 "Immutable storage",[("Compression","That reduces size."),("Deduplication","That removes duplicate data."),("Tiering","That moves data between storage classes.")],
 "Immutable (write-once) backups cannot be altered for the retention period.")
Q(A,"3.4","A company can tolerate the application being down for up to four hours. Which metric is this?",
 "Recovery time objective",[("Recovery point objective","That is acceptable data loss."),("Mean time between failures","That is average time between failures."),("Annualised rate of occurrence","That is expected frequency of events per year.")],
 "RTO is the target time to restore service after a disruption.")
Q(A,"3.4","Which metric describes the average time it takes to repair a failed component and return it to service?",
 "MTTR",[("MTBF","That is average time between failures."),("RPO","That is acceptable data loss."),("ALE","That is annualised loss expectancy.")],
 "Mean time to repair measures how quickly failures are fixed.")
Q(A,"3.4","A recovery site that has space and utilities but no equipment is called a:",
 "Cold site",[("Hot site","A hot site is fully equipped and mirrored."),("Warm site","A warm site has some equipment."),("Mobile site","That is a transportable facility.")],
 "Cold sites are cheapest but have the longest recovery time.")
Q(A,"3.4","Which technique lets a system continue to operate if one of its disks fails?",
 "RAID with redundancy",[("Data masking","That obscures values."),("Hashing","That creates digests."),("Salting","That randomises hashes.")],
 "RAID levels such as 1, 5 and 6 provide redundancy to tolerate disk failures.")
Q(A,"3.4","Why should organisations perform periodic restore tests from backups?",
 "To confirm backups are usable and recovery procedures work",[("To delete old backups automatically","Testing does not delete backups."),("To increase storage capacity","Testing does not change capacity."),("To avoid creating documentation","Documentation is still needed.")],
 "A backup that cannot be restored provides no protection.")
Q(A,"3.4","Which testing method walks stakeholders through a disaster scenario using discussion only, without touching systems?",
 "Tabletop exercise",[("Failover test","That actually switches to the standby."),("Parallel processing test","That runs systems in parallel."),("Full interruption test","That takes the production system offline.")],
 "Tabletop exercises are low-cost ways to review plans and roles.")
Q(A,"3.4","Which plan focuses on keeping critical business functions running during and after a disruption?",
 "Business continuity plan",[("Incident response plan","That addresses handling security incidents."),("Acceptable use policy","That sets user behaviour rules."),("Change management plan","That governs changes.")],
 "BCP covers continuing operations; disaster recovery focuses on restoring IT systems.")
Q(A,"3.4","Which backup rule suggests keeping three copies of data on two different media types with one copy offsite?",
 "3-2-1 rule",[("2-1-3 rule","That is not a standard rule."),("1-2-3 rule","That is not a standard rule."),("5-4-3 rule","That is a networking design rule of thumb for Ethernet segments, unrelated to backups.")],
 "The 3-2-1 approach spreads risk across copies, media and location.")
