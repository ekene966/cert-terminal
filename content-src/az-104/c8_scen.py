"""AZ-104 scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
I="AZ1-Ident";S1="AZ1-Store";C="AZ1-Comp";N="AZ1-Net";M="AZ1-Mon"
S(I,"1.1","A new administrator needs permission to manage virtual machines in one resource group only. What is the BEST approach?",
 "Assign the Virtual Machine Contributor role at that resource group",["Assign Owner at the subscription|It is far more than needed.","Add the user as a Global Administrator|It is tenant-wide.","Share the subscription owner's password|It breaks accountability."],
 "Role-based access control at the narrowest scope follows least privilege.")
S(I,"1.2","A company wants all resources in a subscription to have a CostCenter tag and to block creation without one. Which feature is BEST?",
 "Azure Policy with a deny effect",["Resource locks|They block deletion or changes.","Azure Monitor alerts|They notify only.","Management groups alone|They organise subscriptions."],
 "Policies can require tags and deny non-compliant resources.")
S(I,"1.3","Contractors should have access to a project for 30 days and then automatically lose it. Which feature supports this BEST?",
 "Entra access reviews or time-bound access",["A permanent security group|Access never ends.","Shared passwords|They are insecure.","Network security groups|They filter network traffic."],
 "Access reviews and time-bound assignments remove stale access.")
S(S1,"2.1","Backups of VM disks must be retained for years at low cost and be recoverable. Which approach fits BEST?",
 "Azure Backup with long-term retention",["Copy disks manually to a laptop|It is unreliable.","Keep snapshots on the same disk|A disk loss removes them.","Disable backups to save cost|Data would be at risk."],
 "Recovery Services vaults manage backup and retention.")
S(S1,"2.2","An app needs a file share mountable by Windows and Linux machines over SMB. Which service fits BEST?",
 "Azure Files",["Azure Blob Storage with no SMB|It is object storage.","Azure Queue Storage|It holds messages.","Azure Table Storage|It stores key-value rows."],
 "Azure Files provides managed SMB shares.")
S(S1,"2.3","A storage account should only be reachable from one virtual network. Which setting is BEST?",
 "A private endpoint with selected networks only",["Public access from all networks|It exposes the account.","Shared keys sent by email|They are insecure.","An unrestricted SAS token|It gives broad access."],
 "Network rules limit who can reach storage.")
S(C,"3.1","A web tier must scale out automatically when CPU is high and scale in when quiet. Which feature is BEST?",
 "A scale set with autoscale rules",["A single larger VM|It does not scale out.","Manual VM cloning|It is slow.","Availability sets only|They provide redundancy, not scaling."],
 "Scale sets add or remove instances automatically.")
S(C,"3.3","A team wants to run containers without managing the VMs underneath. Which service is MOST suitable?",
 "Azure Container Instances or Container Apps",["Azure VMs with Docker installed|The team manages the VMs.","Azure Backup|It protects data.","Azure Bastion|It provides secure access."],
 "Managed container services remove VM management.")
S(N,"4.1","Traffic between two subnets should be restricted to only port 1433. Which feature should be used?",
 "A network security group rule",["An Azure Policy|It enforces resource rules.","A resource lock|It blocks deletion.","A storage firewall|It protects storage."],
 "NSGs filter traffic by port and address.")
S(N,"4.2","Two virtual networks in different regions must communicate privately over the Microsoft backbone. Which feature is BEST?",
 "Global virtual network peering",["A public IP on each VM|It uses the internet.","A VPN to the internet over a laptop|It is not scalable.","DNS forwarding only|It does not provide routing."],
 "Peering connects networks privately.")
S(M,"5.1","An administrator wants an alert when a VM's CPU stays above 90 percent for 15 minutes. Which tool is BEST?",
 "Azure Monitor metric alert",["Azure Policy|It enforces rules.","Resource locks|They block changes.","Azure Advisor|It gives advice."],
 "Azure Monitor alerts trigger on metrics.")
