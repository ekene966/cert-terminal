from qlib import Q,Facts
C="AZ9-Cloud"
CC=[("Cloud computing","Delivery of computing services over the Internet on demand"),("Public cloud","Resources owned and operated by a provider and shared among customers"),("Private cloud","Cloud resources used exclusively by one organization"),("Hybrid cloud","Combination of on-premises and public cloud that work together"),("Multi-cloud","Using services from more than one cloud provider"),("Shared responsibility model","Provider and customer divide security duties by service type"),("Provider responsibility in every model","Physical datacenter, hosts and network"),("Customer responsibility in every model","Data, accounts, identities and devices"),("Capital expenditure","Up-front spending on physical infrastructure"),("Operational expenditure","Ongoing spending on services as they are consumed"),("Consumption-based model","Pay only for the resources actually used"),("Economies of scale","Providers lower cost per unit by operating at huge volume"),("Total cost of ownership","All costs of owning and running a solution over time"),("Azure Arc","Extends Azure management to on-premises and other clouds"),("Azure Stack","Runs Azure services in your own datacenter"),("Infrastructure as a service","You manage the OS and applications; provider manages hardware"),("Platform as a service","Provider manages OS and runtime; you manage apps and data"),("Software as a service","Provider manages everything; you use the application"),("Serverless computing","Run code without managing servers and pay per execution")]
Facts(C,"1.1",CC,"What is meant by '{a}'?","Which cloud concept is described as: {b}?",why="{a}: {b}.")
BEN=[("High availability","Service stays accessible with minimal downtime"),("Scalability","Ability to handle increased load by adding resources"),("Vertical scaling","Adding more CPU or memory to an existing instance"),("Horizontal scaling","Adding more instances to share the load"),("Elasticity","Automatically adjusting resources to match demand"),("Reliability","System recovers from failures and keeps working"),("Predictability","Performance and cost can be forecast"),("Security in the cloud","Providers offer tools and certifications to protect resources"),("Governance in the cloud","Policies and templates keep resources compliant"),("Manageability","Ease of managing resources through portals, templates and automation"),("Geo-distribution","Deploying resources close to users around the world"),("Disaster recovery","Restoring services in another location after a major failure"),("Agility","Rapidly provisioning resources when needed"),("Fault tolerance","Continued operation even when a component fails"),("Auto scaling","Rules that add or remove instances by metrics"),("SLA","Commitment to a percentage of uptime for a service"),("Composite SLA","Combined uptime of multiple dependent services"),("Pay-as-you-go","No commitment; you are billed for what you consume"),("Reserved capacity","Commit to one or three years for a lower price"),("Spot pricing","Deeply discounted unused capacity that can be evicted")]
Facts(C,"1.2",BEN,"Which description fits '{a}' as a cloud benefit?","Which cloud benefit is described as: {b}?",why="{a}: {b}.")
SVC=[("Azure Virtual Machines","IaaS"),("Azure Virtual Network","IaaS"),("Azure Disk Storage","IaaS"),("Azure App Service","PaaS"),("Azure SQL Database","PaaS"),("Azure Functions","Serverless"),("Azure Logic Apps","Serverless"),("Microsoft 365","SaaS"),("Dynamics 365","SaaS"),("Outlook on the web","SaaS"),("Azure Kubernetes Service","Managed container orchestration"),("Azure Container Instances","Serverless containers"),("Azure Cosmos DB","PaaS globally distributed database")]
IAAS=[("Customer manages the guest operating system","IaaS"),("Customer manages only applications and data","PaaS"),("Customer manages only data and access","SaaS"),("Provider manages virtualization, servers, storage and networking only","IaaS"),("Provider manages operating system and runtime but not the application","PaaS"),("Provider manages everything except user data and configuration","SaaS")]
Q(C,"1.1","A company keeps sensitive data in its own datacenter and runs a public web app in Azure with a secure link between them. Which cloud model is this?",
 "Hybrid cloud",[("Public cloud only","Part of the workload stays on-premises."),("Private cloud only","Azure public cloud is also used."),("Community cloud","It is shared by organizations with common needs.")],
 "A mix of on-premises and public cloud is hybrid.")
Q(C,"1.1","A retailer needs servers for a three-day sale each year. Which characteristic of the cloud best supports this?",
 "Scalability with pay for what is used",[("A fixed monthly price regardless of use","It doesn't match the occasional load."),("Owning dedicated hardware year-round","That is the on-premises model."),("Manual hardware procurement","It is slow and costly.")],
 "The cloud lets you scale up temporarily and pay only for usage.")
Q(C,"1.1","Which of the following is always the customer's responsibility regardless of cloud service type?",
 "Data and access management",[("Physical datacenter security","The provider owns the datacenter."),("Host hypervisor patching","The provider handles hosts."),("Network cabling in the datacenter","The provider handles cabling.")],
 "Customers always own their data, identities and devices.")
Q(C,"1.1","Under the shared responsibility model, who is responsible for patching the guest operating system on an Azure virtual machine?",
 "The customer",[("Microsoft","Microsoft patches hosts, not guest OS in IaaS."),("Both equally in all cases","In IaaS the customer manages the OS."),("The internet service provider","They aren't involved.")],
 "With IaaS the customer manages the guest OS.")
Q(C,"1.2","A company wants an application to automatically add instances when CPU use exceeds 70% and remove them when load drops. Which cloud benefit is this?",
 "Elasticity",[("Reliability","It concerns recovery from failure."),("Geo-distribution","It places resources in many regions."),("Predictability","It relates to forecasting cost and performance.")],
 "Elasticity adjusts resources automatically to demand.")
Q(C,"1.2","Adding more memory and CPU cores to an existing virtual machine is an example of what?",
 "Vertical scaling",[("Horizontal scaling","This adds more instances."),("Geo-replication","It copies data to other regions."),("Load balancing","It distributes requests across servers.")],
 "Scaling up the size of one instance is vertical scaling.")
Q(C,"1.2","Running identical web servers behind a load balancer and adding more as traffic grows is what type of scaling?",
 "Horizontal scaling",[("Vertical scaling","It enlarges a single server."),("Disaster recovery","It restores service after a failure."),("Resource locking","It prevents deletion.")],
 "Adding instances is scaling out.")
Q(C,"1.2","Which statement correctly describes CapEx and OpEx?",
 "CapEx is up-front spending; OpEx is ongoing spending as services are used",[("CapEx is monthly billing; OpEx is hardware purchase","These are reversed."),("Both refer to employee salaries","They are not salary categories."),("CapEx and OpEx are the same","They are different cost models.")],
 "Cloud shifts spending from CapEx toward OpEx.")
Q(C,"1.2","A mission-critical service must tolerate the failure of a single datacenter. Which Azure feature helps?",
 "Deploying across availability zones",[("Placing everything in one zone","A zone failure would take it down."),("Using a single large VM","One VM is a single point of failure."),("Disabling auto scaling","It does not provide zone resilience.")],
 "Zone-redundant deployment survives datacenter failure.")
Q(C,"1.2","A solution uses two services with SLAs of 99.9% and 99.95%. How does the composite SLA compare?",
 "It is lower than either individual SLA",[("It is higher than either SLA","Dependencies multiply risk, lowering availability."),("It equals the higher SLA","The combined value is lower."),("It is always 100%","No SLA is 100%.")],
 "Multiplying availabilities gives a lower composite value.")
Q(C,"1.3","A developer wants to deploy code without managing the operating system or runtime. Which model suits best?",
 "Platform as a service",[("Infrastructure as a service","The developer would manage the OS."),("On-premises hosting","No cloud abstraction is used."),("Private colocation","The customer would manage hardware.")],
 "PaaS lets developers focus on code.")
Q(C,"1.3","Which Azure offering is an example of software as a service?",
 "Microsoft 365",[("Azure Virtual Machines","That is IaaS."),("Azure App Service","That is PaaS."),("Azure Virtual Network","That is a networking IaaS component.")],
 "Microsoft 365 is a finished application delivered as a service.")
Q(C,"1.3","A function runs only when a file is uploaded and the company is billed per execution. Which model is this?",
 "Serverless",[("Infrastructure as a service","It requires managing VMs."),("Private cloud","It is about ownership."),("Reserved virtual machine","Billing is fixed, not per execution.")],
 "Azure Functions is serverless and billed per execution.")
Q(C,"1.3","Which service model gives the customer the most control over the operating system?",
 "Infrastructure as a service",[("Platform as a service","The provider manages the OS."),("Software as a service","The provider manages everything."),("Serverless","The platform manages infrastructure.")],
 "IaaS leaves OS management to the customer.")
Q(C,"1.3","An organization needs complete control over its virtual machines, network configuration and installed software. Which Azure service fits?",
 "Azure Virtual Machines",[("Azure Functions","It abstracts servers away."),("Microsoft 365","It is a finished SaaS product."),("Azure Logic Apps","It is a workflow service.")],
 "VMs provide full OS-level control.")
Q(C,"1.3","Which Azure service lets a team run a managed relational database without managing the underlying server OS?",
 "Azure SQL Database",[("Azure Virtual Machines with SQL installed","The customer manages the OS."),("Azure Disk Storage","It stores VM disks."),("Azure Virtual Network","It provides networking only.")],
 "Azure SQL Database is a PaaS offering.")
