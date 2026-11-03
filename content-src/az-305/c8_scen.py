"""AZ-305 scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
I="AZ3-Ident";D="AZ3-Data";B="AZ3-BCDR";F="AZ3-Infra"
S(I,"1.1","A company with many subscriptions needs consistent policy and access control applied across all of them. Which design is BEST?",
 "Management groups with inherited policy and RBAC",["Configure each subscription by hand|It is inconsistent.","One shared Owner account|It lacks accountability.","Resource locks only|They do not apply policy."],
 "Management groups apply governance across subscriptions.")
S(I,"1.2","An app must call Azure resources without storing credentials in code. Which design is BEST?",
 "A managed identity assigned to the app",["Store a secret in the config file|It can leak.","Use the owner's password|It is insecure.","Embed a certificate in the repo|It can leak."],
 "Managed identities remove stored credentials.")
S(I,"1.3","Partners from other organisations need limited access to internal apps with their own identities. Which approach is BEST?",
 "Entra B2B guest users with conditional access",["Create shared internal accounts|They lack accountability.","Give partners the admin password|It is insecure.","Open the app to everyone|It is not secure."],
 "B2B lets external users sign in with their own identity.")
S(D,"2.1","An app needs globally distributed, low-latency NoSQL data with multi-region writes. Which service fits BEST?",
 "Azure Cosmos DB",["Azure SQL Database single region|It is not multi-write.","Azure Blob Storage|It is not a database.","Azure Table with one region|It is limited."],
 "Cosmos DB supports global distribution and multi-region writes.")
S(D,"2.2","A reporting workload needs fast analytics over very large data sets with separated compute and storage. Which service is BEST?",
 "Azure Synapse Analytics",["Azure Queue Storage|It holds messages.","Azure Cache for Redis|It is a cache.","Azure DNS|It resolves names."],
 "Synapse is built for large-scale analytics.")
S(D,"2.3","Data in Azure SQL must be encrypted with keys the company controls. Which solution fits BEST?",
 "TDE with a customer-managed Key Vault key",["No encryption|It does not meet the need.","Base64 encoding|It is not encryption.","A shared password in the app|It is not key management."],
 "TDE with CMK gives customer control of keys.")
S(B,"3.1","A critical VM workload must fail over to another region with minimal data loss. Which service helps MOST?",
 "Azure Site Recovery",["Azure Policy|It enforces rules.","Azure Cost Management|It tracks spending.","Azure Advisor|It gives advice."],
 "Site Recovery replicates and fails over workloads.")
S(B,"3.2","A database needs automatic backups with point-in-time restore across the last 30 days. Which design fits BEST?",
 "Built-in automated backups with a 30-day retention",["Manual exports once a year|The recovery point is far.","Snapshots on the same server|A loss removes them.","No backups|It does not meet the need."],
 "Automated backups support point-in-time restore.")
S(F,"4.1","A company must connect a private datacenter to Azure with a dedicated, predictable link. Which design is BEST?",
 "ExpressRoute with a resilient circuit",["A VPN over the public internet only|It is less predictable.","A public IP on each server|It exposes servers.","A shared Wi-Fi network|It is not suitable."],
 "ExpressRoute provides a dedicated, predictable connection.")
S(F,"4.2","A web app needs global load balancing with failover between regions and WAF. Which service is BEST?",
 "Azure Front Door with WAF",["Azure Load Balancer in one region|It is regional.","Azure DNS only|It lacks WAF and probing.","A single App Service plan|It lacks global failover."],
 "Front Door provides global routing and WAF.")
