"""AWS CloudOps scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
M="SOA-Mon";R="SOA-Rel";D="SOA-Dep";E="SOA-Sec";N="SOA-Net"
S(M,"1.1","An operations team wants an alert when the average CPU of an EC2 Auto Scaling group stays above 80 percent for 10 minutes. Which service should create the alert?",
 "Amazon CloudWatch alarms",["AWS CloudTrail|It records API calls.","AWS Config|It records configuration changes.","AWS Trusted Advisor|It gives best-practice checks."],
 "CloudWatch alarms watch metrics and trigger actions.")
S(M,"1.2","An administrator needs to find out who deleted a security group yesterday. Which service provides this?",
 "AWS CloudTrail",["Amazon CloudWatch metrics|They show numbers, not who acted.","Amazon Inspector|It scans for vulnerabilities.","AWS Budgets|It tracks costs."],
 "CloudTrail logs API activity including the caller.")
S(M,"1.3","A team wants to track configuration changes to resources and check compliance against rules. Which service is BEST?",
 "AWS Config",["Amazon Route 53|It provides DNS.","AWS Shield|It protects against DDoS.","Amazon SQS|It queues messages."],
 "AWS Config records configuration history and evaluates rules.")
S(R,"2.1","A web tier must keep serving users even if an instance fails. Which design is MOST appropriate?",
 "An Auto Scaling group behind an Elastic Load Balancer across Availability Zones",["One large instance in a single Availability Zone|One failure takes it down.","Instances launched manually from the console|Failures are not replaced automatically.","An elastic IP on a single instance|It does not provide redundancy."],
 "Load balancing and Auto Scaling replace failed instances automatically.")
S(R,"2.2","A database must recover from a failure of its primary instance with minimal downtime. Which RDS feature helps MOST?",
 "A Multi-AZ deployment",["A read replica in the same engine|It serves reads and needs manual promotion.","Manual snapshots only|Recovery is slow.","A larger instance class|It does not remove the single point of failure."],
 "Multi-AZ keeps a synchronous standby for automatic failover.")
S(R,"2.3","A company needs backups of EBS volumes and RDS databases managed by one policy across accounts. Which service fits BEST?",
 "AWS Backup",["AWS Snowball|It moves data offline.","Amazon S3 Glacier|It stores archives.","AWS Systems Manager Run Command|It runs commands."],
 "AWS Backup centralises backup policies.")
S(D,"3.1","A team wants to deploy the same infrastructure in several Regions from a template and keep it consistent. Which approach is BEST?",
 "AWS CloudFormation stacks or StackSets",["Create resources by hand in each console|It is inconsistent.","Email setup steps to each team|It is error-prone.","Use one instance and copy files|It is not infrastructure management."],
 "Templates make deployments repeatable.")
S(E,"4.1","An EC2 instance needs to read from an S3 bucket without storing long-term keys on it. What is the BEST method?",
 "Attach an IAM role to the instance",["Embed access keys in the application|Keys can leak.","Make the bucket public|It exposes data.","Share the root user keys|Root should not be used."],
 "Instance roles give temporary credentials.")
S(N,"5.1","Instances in a private subnet must download updates from the internet but must not accept inbound connections. Which component is needed?",
 "A NAT gateway in a public subnet",["An internet gateway attached to the private subnet route|It would allow inbound exposure.","A VPC endpoint for S3 only|It does not reach the general internet.","A Direct Connect gateway|It is for private links."],
 "A NAT gateway allows outbound-only internet access.")
S(N,"5.2","A company wants private connectivity from instances to S3 without using the internet. Which feature is BEST?",
 "A VPC gateway endpoint for S3",["A public IP on each instance|It uses the internet.","A NAT instance|It still uses the internet.","A second internet gateway|It is not private."],
 "Gateway endpoints keep S3 traffic on the AWS network.")
