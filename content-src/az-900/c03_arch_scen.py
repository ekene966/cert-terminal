from qlib import Q
A="AZ9-Arch"
Q(A,"2.1","A company wants to deploy a mission-critical VM that survives the failure of a single datacenter in a region. What should it use?",
 "Availability zones",[("A single availability set only","Sets protect within one datacenter."),("A resource lock on the VM","Locks prevent deletion, not outages."),("A larger VM size","Size doesn't provide resilience.")],
 "Zones are separate datacenters within a region.")
Q(A,"2.1","Which structure organizes multiple Azure subscriptions so that policies and access can be applied to all of them?",
 "Management groups",[("Resource groups","They sit inside one subscription."),("Availability sets","They organize VMs."),("Virtual networks","They are network containers.")],
 "Management groups sit above subscriptions in the hierarchy.")
Q(A,"2.1","When a resource group is deleted, what happens to the resources inside it?",
 "They are deleted too",[("They move to the default group","There is no automatic move."),("They stay and become orphaned","Deleting the group removes its resources."),("They are archived for a year","Azure doesn't archive them that way.")],
 "Deleting a resource group deletes all resources it contains.")
Q(A,"2.1","A team wants to separate billing for the marketing and engineering departments. Which Azure construct is used for billing boundaries?",
 "Subscriptions",[("Resource tags only","Tags help reporting but don't separate billing units."),("Availability zones","They provide resilience."),("Region pairs","They provide disaster recovery.")],
 "A subscription is a billing and access boundary.")
Q(A,"2.1","A company must keep data within a particular country for compliance. Which Azure concept supports data residency?",
 "Geographies",[("Availability sets","They relate to fault domains."),("Scale sets","They relate to scaling."),("Resource locks","They protect against deletion.")],
 "A geography preserves data residency boundaries.")
Q(A,"2.2","A web app must be deployed with minimal infrastructure management, automatic patching and built-in scaling. Which service fits best?",
 "Azure App Service",[("Azure Virtual Machines","The customer would manage the OS."),("Azure Dedicated Host","It's a physical server."),("Azure Batch","It runs large parallel jobs.")],
 "App Service is PaaS for hosting web apps.")
Q(A,"2.2","A team needs to run short snippets of code in response to an HTTP request or queue message, paying only when it runs. Which service fits?",
 "Azure Functions",[("Azure Virtual Machine Scale Sets","They run always-on VMs."),("Azure Virtual Desktop","It hosts desktops."),("Azure Dedicated Host","It is dedicated hardware.")],
 "Functions is event-driven serverless compute.")
Q(A,"2.2","An organization wants to orchestrate many containers across a cluster, including scaling and updates. Which service should it use?",
 "Azure Kubernetes Service",[("Azure Container Instances","It runs simple container groups without orchestration."),("Azure DNS","It resolves names."),("Azure Files","It provides file shares.")],
 "AKS is managed Kubernetes.")
Q(A,"2.2","Remote employees need a full Windows desktop experience hosted in Azure. Which service provides this?",
 "Azure Virtual Desktop",[("Azure Functions","It runs code."),("Azure Front Door","It accelerates web traffic."),("Azure Batch","It runs parallel jobs.")],
 "AVD delivers virtualized desktops and apps.")
Q(A,"2.2","A company needs a private, dedicated connection from its datacenter to Azure that does not travel over the public Internet. Which service fits?",
 "Azure ExpressRoute",[("Point-to-site VPN","It uses the Internet."),("Azure DNS","It resolves names."),("Network security group","It filters traffic.")],
 "ExpressRoute provides private connectivity.")
Q(A,"2.2","Two virtual networks in different regions must communicate privately using the Microsoft backbone. What should be configured?",
 "Virtual network peering",[("A public IP for each VM","This exposes them to the Internet."),("Azure Bastion","It provides secure management access."),("A resource lock","It protects against deletion.")],
 "Peering connects VNets, including across regions.")
Q(A,"2.2","Traffic to a VM subnet must be limited to TCP 443 from specific addresses. Which feature does this?",
 "Network security group",[("Azure Policy","It enforces governance rules."),("Azure Advisor","It gives recommendations."),("Azure Monitor","It collects telemetry.")],
 "NSGs filter inbound and outbound traffic.")
Q(A,"2.2","Administrators want to connect to VMs over RDP through the browser without exposing public IP addresses. What should they use?",
 "Azure Bastion",[("A public IP on each VM","It exposes the VMs."),("Azure Traffic Manager","It distributes DNS traffic."),("A site-to-site VPN only","It doesn't provide browser access.")],
 "Bastion provides secure RDP and SSH from the portal.")
Q(A,"2.2","A solution needs to distribute web traffic across regions based on DNS responses. Which service does this?",
 "Azure Traffic Manager",[("Azure Load Balancer","It balances within a region at layer 4."),("Azure Firewall","It filters traffic."),("Azure Bastion","It provides remote access.")],
 "Traffic Manager uses DNS routing.")
Q(A,"2.2","A web application needs layer 7 load balancing with a web application firewall. Which service fits?",
 "Azure Application Gateway",[("Azure Load Balancer","It works at layer 4."),("Azure DNS","It resolves names."),("ExpressRoute","It's a connectivity service.")],
 "Application Gateway understands HTTP and offers WAF.")
Q(A,"2.3","A company must store large amounts of images and videos that are accessed rarely but must be kept for years at the lowest cost. Which option fits?",
 "Blob storage in the archive tier",[("Blob storage in the hot tier","It costs more for storage."),("Azure Queue storage","It stores messages."),("Premium SSD managed disk","It is expensive and for VMs.")],
 "The archive tier has the lowest cost for rarely used data.")
Q(A,"2.3","An organization wants data replicated to a secondary region so it survives a regional outage. Which redundancy option is appropriate?",
 "Geo-redundant storage",[("Locally redundant storage","All copies stay in one datacenter."),("Zone-redundant storage","It protects within one region only."),("Premium LRS disks","They remain in one location.")],
 "GRS adds a copy in a paired region.")
Q(A,"2.3","A department needs file shares that can be mounted by Windows and Linux machines using SMB or NFS without managing file servers. Which service is suitable?",
 "Azure Files",[("Azure Table storage","It's a NoSQL store."),("Azure Queue storage","It stores messages."),("Azure Blob storage","It's object storage and not a native file share.")],
 "Azure Files provides managed file shares.")
Q(A,"2.3","A company has hundreds of terabytes of data and slow Internet. Which service helps move it to Azure offline?",
 "Azure Data Box",[("AzCopy over the Internet","It depends on bandwidth."),("Azure Bastion","It provides remote access."),("Azure DNS","It resolves names.")],
 "Data Box is a physical device for bulk transfer.")
Q(A,"2.3","An administrator needs to copy blobs between storage accounts from the command line. Which tool is most suitable?",
 "AzCopy",[("Azure Advisor","It gives recommendations."),("Azure Policy","It enforces rules."),("Network Watcher","It diagnoses networking.")],
 "AzCopy transfers data to and from storage.")
Q(A,"2.4","Users should sign in once and access Microsoft 365 and other apps without entering credentials again. Which feature provides this?",
 "Single sign-on",[("Azure Policy","It enforces resource compliance."),("A resource lock","It protects resources."),("Azure Firewall","It filters network traffic.")],
 "SSO lets one authentication cover many apps.")
Q(A,"2.4","A company wants to require MFA only when users sign in from outside the corporate network. Which feature enables this?",
 "Conditional Access",[("Resource locks","They block deletion."),("Azure Blueprints","They deploy standards."),("Availability sets","They protect VMs.")],
 "Conditional Access evaluates signals like location.")
Q(A,"2.4","Which role should be assigned to a user who needs to manage VMs but not grant others access?",
 "Contributor",[("Owner","It can assign access."),("Reader","It can only view."),("User Access Administrator","It manages access only.")],
 "Contributor can manage resources but not delegate access.")
Q(A,"2.4","A security principle states that users should receive only the permissions they need. What is this called?",
 "Least privilege",[("Defense in depth","It uses multiple layers."),("Elasticity","It's a scaling concept."),("Shared responsibility","It divides duties.")],
 "Least privilege limits access to what's required.")
Q(A,"2.4","Which Azure service stores application secrets, encryption keys and certificates securely?",
 "Azure Key Vault",[("Azure Monitor","It collects telemetry."),("Azure Advisor","It provides recommendations."),("Azure Blob storage","It isn't a dedicated secrets store.")],
 "Key Vault protects secrets, keys and certificates.")
Q(A,"2.4","A company wants a unified view of its security posture and recommendations across Azure and hybrid workloads. Which service provides this?",
 "Microsoft Defender for Cloud",[("Azure Cost Management","It tracks spending."),("Azure Service Health","It reports platform issues."),("Azure Arc","It extends management, not posture alone.")],
 "Defender for Cloud provides posture management and threat protection.")
Q(A,"2.4","Which approach assumes that a breach has already occurred and verifies every request explicitly?",
 "Zero Trust",[("Perimeter security only","It trusts internal traffic."),("Perimeter plus implicit trust","It trusts the internal network."),("Open access policy","It doesn't verify requests.")],
 "Zero Trust: verify explicitly, least privilege, assume breach.")
