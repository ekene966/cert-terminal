"""AWS Solutions Architect Associate scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
S1="SAA-Sec";R="SAA-Res";P="SAA-Perf";C="SAA-Cost"
S(S1,"1.1","A company wants to give a partner account temporary, limited access to one S3 bucket without sharing credentials. Which method is BEST?",
 "A cross-account IAM role the partner assumes",["Share an IAM user's access keys|Long-term keys can leak.","Make the bucket public|It exposes it to all.","Give the partner the root login|It is unlimited access."],
 "Cross-account roles provide temporary scoped access.")
S(S1,"1.2","Traffic to a web tier must be limited so only the load balancer can reach the instances. Which control is BEST?",
 "A security group allowing only the load balancer",["A public subnet route for everyone|It exposes the instances.","Disabling the security group|It removes protection.","A bigger instance size|It does not control access."],
 "Security groups can reference other groups.")
S(S1,"1.3","Sensitive data in S3 must be encrypted with keys rotated and audited by the company. Which solution fits BEST?",
 "SSE-KMS with a customer managed key",["Unencrypted storage|It does not meet the need.","Base64 encoding|It is not encryption.","A shared password|It is not key management."],
 "KMS provides managed, auditable keys.")
S(R,"2.1","A workload must survive the loss of an entire Availability Zone. Which architecture is MOST appropriate?",
 "Instances in several zones behind a load balancer",["All instances in one zone|One zone failure takes it down.","A single larger instance|It is a single point of failure.","One zone with extra snapshots|Recovery is slow."],
 "Spreading across zones tolerates a zone outage.")
S(R,"2.2","A company needs a disaster recovery plan with recovery within minutes and minimal data loss, accepting higher cost. Which strategy fits?",
 "Warm standby or multi-site active-active",["Backup and restore only|Recovery takes hours.","Pilot light with no replication|Recovery is slower.","Manual rebuild from documents|It is slow."],
 "Warm standby and active-active give the fastest recovery.")
S(P,"3.1","A read-heavy relational database is slow under load. Which change helps MOST with the LEAST code change?",
 "Add Amazon RDS read replicas",["Move to a larger single-AZ instance only|It may not scale reads enough.","Add more snapshots|They do not improve reads.","Switch to tape backup|It is unrelated."],
 "Read replicas offload read traffic.")
S(P,"3.2","Static website content is served to a global audience with high latency. Which solution is BEST?",
 "Amazon S3 with CloudFront",["One EC2 instance in a single Region|Latency stays high.","A Direct Connect link|It is a private link.","An internal load balancer|It is not for global delivery."],
 "CloudFront caches content near users.")
S(P,"3.3","An application needs shared POSIX file storage across many instances in several zones. Which service fits BEST?",
 "Amazon EFS",["Amazon EBS|It attaches to one instance.","Amazon S3 Glacier|It is archival.","Instance store|It is not shared."],
 "EFS is a shared network file system.")
S(C,"4.1","A steady production database will run for three years. Which purchasing option reduces cost MOST?",
 "A reserved instance or Savings Plan",["On-demand for all hours|It costs the most.","Spot for the primary database|It can be interrupted.","Dedicated hosts without commitment|It costs more."],
 "Commitments lower the price for steady use.")
S(C,"4.2","Log files must be kept for seven years and are almost never read. Which storage approach is MOST cost-effective?",
 "S3 lifecycle rules moving to Glacier Deep Archive",["S3 Standard for the entire period|It costs more.","EBS volumes attached to instances|They are expensive for archives.","EFS Standard|It costs more for archives."],
 "Lifecycle rules move cold data to cheaper classes.")
S(C,"4.3","A batch job can tolerate interruption and runs for a few hours. Which compute option is the MOST cost-effective?",
 "Spot Instances",["On-demand Instances|They cost more.","Dedicated Hosts|They cost the most.","Reserved Instances for three years|They are for steady use."],
 "Spot gives deep discounts for interruptible work.")
