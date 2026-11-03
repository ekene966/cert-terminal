"""AZ-900 scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
C="AZ9-Cloud";A="AZ9-Arch";G="AZ9-Gov"
S(C,"1.1","A company wants to avoid buying hardware and instead pay only for the resources it uses each month. Which benefit of cloud is this?",
 "Consumption-based pricing",["Capital expenditure on servers|The company wants to avoid this.","Fixed annual licensing only|It is not usage based.","A private data centre lease|It is not pay-as-you-go."],
 "Cloud services are billed by usage rather than upfront hardware.")
S(C,"1.2","A company needs to run its own application on virtual machines without managing physical servers. Which service model is this?",
 "Infrastructure as a service",["Software as a service|The vendor supplies the whole app.","Platform as a service|The platform runs the code.","Serverless only|There are no VMs to manage."],
 "IaaS provides virtual machines the customer manages.")
S(C,"1.3","A company wants to keep sensitive systems on-premises but burst to Azure during peaks. Which model is this?",
 "Hybrid cloud",["Public cloud only|It does not keep systems on-premises.","Private cloud only|It does not use Azure for peaks.","Community cloud|It is shared by a group."],
 "Hybrid combines on-premises and public cloud.")
S(A,"2.1","An application must stay available if one datacenter in a region fails. Which feature helps?",
 "Availability Zones",["Resource tags|They organise resources.","Azure Policy|It enforces rules.","Cost Management|It tracks spend."],
 "Zones are separate datacenters within a region.")
S(A,"2.2","A company needs a managed service to host a web app without managing the operating system. Which service fits BEST?",
 "Azure App Service",["Azure Virtual Machines|The customer manages the OS.","Azure Backup|It protects data.","Azure Bastion|It provides secure RDP and SSH."],
 "App Service is a PaaS for web apps.")
S(A,"2.3","A company needs highly durable storage for unstructured data such as images and videos. Which service is BEST?",
 "Azure Blob Storage",["Azure Table Storage for relational data|It is for key-value data.","Azure SQL Database|It is relational.","Azure Files for objects|It provides file shares."],
 "Blob storage holds unstructured objects.")
S(A,"2.4","An organisation wants private connectivity to Azure that does not cross the public internet. Which service is designed for this?",
 "Azure ExpressRoute",["Azure VPN Gateway over the internet|It uses the public internet.","Azure Front Door|It is for web delivery.","Azure DNS|It resolves names."],
 "ExpressRoute provides a private connection.")
S(G,"3.1","A company wants to prevent resources from being created in unapproved regions. Which service is BEST?",
 "Azure Policy",["Azure Monitor|It collects telemetry.","Azure Advisor|It gives recommendations.","Microsoft Defender for Cloud|It assesses security posture."],
 "Azure Policy enforces organisational rules.")
S(G,"3.2","A finance team wants to see spending by project and set budgets with alerts. Which tool fits BEST?",
 "Microsoft Cost Management",["Azure Advisor reliability checks|They are not for budgets.","Azure Policy|It enforces rules.","Azure Service Health|It shows incidents."],
 "Cost Management analyses and budgets spending.")
S(G,"3.3","A company needs to be notified of Azure service issues affecting its resources. Which service is BEST?",
 "Azure Service Health",["Azure Policy|It enforces rules.","Azure Cost Management|It tracks spend.","Azure Blueprints|It deploys templates."],
 "Service Health shows incidents affecting your resources.")
