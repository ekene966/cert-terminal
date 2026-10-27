from qlib import Q,Facts
G="AZ9-Gov"
COST=[("Resource type","Different services have different pricing meters"),("Region","Prices vary between Azure regions"),("Pricing calculator","Estimates the cost of Azure services before deployment"),("Total Cost of Ownership calculator","Compares on-premises costs with Azure costs"),("Azure Cost Management","Monitors, allocates and optimizes cloud spending"),("Budget","Alerts when spending reaches a threshold"),("Tag","Name and value pair used to organize and report on costs"),("Reservation","Discount for committing to one or three years of use"),("Azure Hybrid Benefit","Use existing Windows Server or SQL licenses in Azure"),("Spot pricing","Cheap, evictable capacity for interruptible workloads"),("Bandwidth","Data leaving Azure is generally billed while inbound is free"),("Free account","Limited services free for 12 months plus a starting credit"),("Azure Advisor cost recommendations","Suggests resizing or shutting down idle resources"),("Subscription type","Pay-as-you-go, enterprise agreement or CSP"),("Cost analysis","Visualizes spending by service, resource group or tag"),("Savings plan","Flexible commitment to hourly spend for a discount")]
Facts(G,"3.1",COST,"In Azure cost management, what is '{a}'?","Which cost management item is described as: {b}?",why="{a}: {b}.")
GOV=[("Microsoft Purview","Governance solution for data discovery, classification and compliance"),("Azure Policy","Enforces and audits rules on resources such as allowed regions"),("Policy initiative","Group of related policy definitions"),("Resource lock","Prevents accidental deletion or modification"),("CanNotDelete lock","Allows changes but blocks deletion"),("ReadOnly lock","Blocks both changes and deletion"),("Service Trust Portal","Provides compliance reports and audit documentation"),("Microsoft Privacy Statement","Explains how Microsoft handles personal data"),("Compliance Manager","Helps assess and track regulatory compliance"),("Azure Blueprints","Packages policies, roles and templates for repeatable environments"),("Role assignment","Gives a principal a role at a scope"),("Remediation task","Brings existing non-compliant resources into compliance"),("Tag policy","Requires or inherits tags on resources"),("Data classification","Labels data by sensitivity"),("Online Services Terms","Contract describing Microsoft's data protection commitments"),("Azure Government","Separate cloud for US government agencies"),("Azure China","Separate cloud operated in China"),("Regulatory compliance dashboard","Shows compliance against standards in Defender for Cloud")]
Facts(G,"3.2",GOV,"What is '{a}' used for in Azure governance?","Which governance feature is described as: {b}?",why="{a}: {b}.")
MGT=[("Azure portal","Web interface for managing resources"),("Azure Cloud Shell","Browser-based shell with Bash and PowerShell"),("Azure CLI","Cross-platform command-line tool using az commands"),("Azure PowerShell","Module providing cmdlets for managing Azure"),("Azure mobile app","Monitors and manages resources from a phone"),("Azure Resource Manager templates","JSON files that declare resources to deploy"),("Bicep","Declarative language that simplifies ARM template authoring"),("Infrastructure as code","Managing infrastructure through versioned definition files"),("Azure Arc","Projects non-Azure servers and Kubernetes into Azure management"),("Azure Resource Manager","Management layer that handles all deployment requests"),("Azure Automation","Runbooks and configuration for process automation"),("Azure Updates","Announcements of changes to Azure services"),("Azure REST API","Programmatic interface for resource management"),("Azure SDK","Libraries for managing Azure from code"),("Idempotency","Repeated deployments produce the same result"),("Declarative deployment","Describe the desired end state instead of the steps"),("Azure DevOps","Services for planning, source control and pipelines"),("GitHub Actions","Workflow automation for building and deploying"),("Deployment slots","Staging environments for App Service swaps"),("Azure Lighthouse","Lets service providers manage customer tenants")]
Facts(G,"3.3",MGT,"What is '{a}'?","Which management or deployment tool is described as: {b}?",why="{a}: {b}.")
MON=[("Azure Monitor","Collects, analyzes and acts on telemetry from resources"),("Log Analytics","Query logs using Kusto Query Language"),("Application Insights","Monitors application performance and usage"),("Azure Advisor","Recommends improvements for reliability, security, cost, performance and operational excellence"),("Azure Service Health","Personalized view of Azure service issues and planned maintenance"),("Azure status","Global view of Azure service health"),("Resource health","Health of an individual resource"),("Metrics","Numerical values collected at intervals"),("Logs","Records of events and activity"),("Alert rule","Triggers a notification or action when a condition is met"),("Action group","Collection of notification and action preferences"),("Activity log","Records subscription-level control plane events"),("Diagnostic settings","Send resource logs and metrics to destinations"),("Azure Workbooks","Interactive reports built from monitoring data"),("Azure dashboards","Customizable view of resources and metrics"),("VM insights","Monitors performance and dependencies of VMs"),("Network Watcher","Network diagnostics and monitoring"),("Container insights","Monitoring for AKS and containers"),("Kusto Query Language","Query language used in Log Analytics"),("Planned maintenance","Scheduled Microsoft changes announced in Service Health")]
Facts(G,"3.4",MON,"What does '{a}' do?","Which monitoring item is described as: {b}?",why="{a}: {b}.")
Q(G,"3.1","A company wants to estimate the monthly cost of a planned deployment before creating any resources. Which tool should it use?",
 "Pricing calculator",[("Azure Cost Management","It tracks actual spend."),("Azure Advisor","It gives recommendations."),("Service Health","It reports incidents.")],
 "The pricing calculator estimates costs ahead of time.")
Q(G,"3.1","A CFO asks for a comparison of current on-premises costs with the expected cost of running in Azure. Which tool helps?",
 "Total Cost of Ownership calculator",[("Pricing calculator","It estimates Azure services only."),("Azure Monitor","It collects telemetry."),("Resource locks","They prevent deletion.")],
 "The TCO calculator compares on-premises with Azure.")
Q(G,"3.1","Finance wants to group costs by project across many resource groups. What should be applied to the resources?",
 "Tags",[("Locks","They prevent changes."),("Availability zones","They provide resilience."),("Policies without tags","They don't label costs.")],
 "Tags enable cost reporting by project.")
Q(G,"3.1","A company with existing Windows Server licenses with Software Assurance wants to reduce the cost of Azure VMs. Which offer helps?",
 "Azure Hybrid Benefit",[("Spot pricing","It is for evictable workloads."),("Azure Free account","It's for new users."),("Resource locks","They protect resources.")],
 "Hybrid Benefit applies existing licenses to Azure.")
Q(G,"3.1","A steady production workload will run for three years. Which option reduces the cost the most?",
 "Reservations",[("Pay-as-you-go","It has no discount."),("Spot VMs","They can be evicted."),("Unused capacity","It still costs money.")],
 "Reserved capacity provides a discount for commitment.")
Q(G,"3.1","What can a team configure to receive an email when spending reaches 80% of the monthly limit?",
 "A budget with alerts in Cost Management",[("A resource lock","It doesn't track spending."),("A network security group","It filters traffic."),("A tag policy","It enforces tags.")],
 "Budgets send alerts at thresholds.")
Q(G,"3.2","An organization wants to prevent anyone from creating resources outside approved regions. Which service enforces this?",
 "Azure Policy",[("Resource locks","They prevent deletion or change."),("Azure Monitor","It collects data."),("Azure Advisor","It only recommends.")],
 "Policy can deny deployments that violate rules.")
Q(G,"3.2","A production database must not be deleted by accident, even by administrators. What should be applied?",
 "A CanNotDelete resource lock",[("A budget alert","It tracks cost."),("A tag","It labels resources."),("An availability zone","It provides resilience.")],
 "A delete lock stops accidental deletion.")
Q(G,"3.2","Where can an auditor download Microsoft's compliance and audit reports?",
 "Service Trust Portal",[("Azure Advisor","It gives recommendations."),("Azure Cost Management","It tracks cost."),("Cloud Shell","It's a command shell.")],
 "The Service Trust Portal hosts compliance documents.")
Q(G,"3.2","A company needs to discover and classify sensitive data across on-premises, multicloud and SaaS sources. Which service fits?",
 "Microsoft Purview",[("Azure Firewall","It filters network traffic."),("Azure Bastion","It provides secure remote access."),("Azure DNS","It resolves names.")],
 "Purview covers data governance and compliance.")
Q(G,"3.3","A team wants to deploy the same set of resources repeatedly and consistently from a file stored in source control. Which approach fits?",
 "Infrastructure as code using ARM templates or Bicep",[("Manually clicking through the portal","It is not repeatable."),("Using separate scripts for each admin","It's inconsistent."),("Deploying from email attachments","It's not controlled.")],
 "IaC gives repeatable, versioned deployments.")
Q(G,"3.3","An administrator wants to manage Azure from a browser using Bash without installing tools locally. Which option fits?",
 "Azure Cloud Shell",[("Azure Monitor","It collects telemetry."),("Azure Advisor","It gives recommendations."),("Azure Policy","It enforces rules.")],
 "Cloud Shell provides Bash and PowerShell in the browser.")
Q(G,"3.3","A company wants to manage on-premises servers and servers in another cloud using Azure tools. Which service enables this?",
 "Azure Arc",[("Azure Bastion","It provides remote access."),("Azure Front Door","It accelerates web apps."),("Azure Data Box","It transfers data offline.")],
 "Azure Arc extends Azure management to other environments.")
Q(G,"3.3","Which Azure tool is the single management layer through which all requests to create or change resources pass?",
 "Azure Resource Manager",[("Azure DNS","It resolves names."),("Azure Front Door","It routes web traffic."),("Azure Key Vault","It stores secrets.")],
 "ARM handles all deployment and management requests.")
Q(G,"3.4","A team wants personalised alerts when an Azure service issue or planned maintenance affects their resources. Which service provides this?",
 "Azure Service Health",[("Azure Advisor","It gives recommendations."),("Cost Management","It tracks spend."),("Azure Policy","It enforces standards.")],
 "Service Health reports issues affecting your resources.")
Q(G,"3.4","An administrator wants recommendations to improve reliability, security, performance and cost. Which service offers these?",
 "Azure Advisor",[("Azure Service Health","It reports outages."),("Azure Arc","It extends management."),("Azure Bastion","It provides remote access.")],
 "Advisor gives best-practice recommendations.")
Q(G,"3.4","A developer wants to understand response times and failures inside a web application. Which tool should be used?",
 "Application Insights",[("Azure Firewall","It filters network traffic."),("Azure Key Vault","It stores secrets."),("Azure Policy","It enforces rules.")],
 "Application Insights monitors application performance.")
Q(G,"3.4","Which Azure Monitor feature lets a team query collected logs using KQL?",
 "Log Analytics",[("Azure Advisor","It gives recommendations."),("Azure Cloud Shell","It is a shell."),("Azure Blueprints","It deploys environments.")],
 "Log Analytics workspaces are queried with Kusto Query Language.")
