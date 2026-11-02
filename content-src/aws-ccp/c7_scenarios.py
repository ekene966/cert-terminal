"""AWS Cloud Practitioner scenario questions. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
L="CCP-Cloud";E="CCP-Sec";T="CCP-Tech";B="CCP-Bill"
S(T,"3.1","A company has a website with traffic that is high at lunchtime and low overnight. It wants to pay only for what it uses and add capacity automatically. Which AWS capability fits best?",
 "EC2 Auto Scaling behind a load balancer",["A larger single EC2 instance running all day|This does not adjust to demand.","Buying Dedicated Hosts for a year|This is fixed capacity.","An on-premises server rack|This is not elastic."],
 "Auto Scaling adjusts capacity to demand, so you pay for what is used.")
S(T,"3.2","A team needs object storage for backups and images that is highly durable and cheap for rarely accessed data. Which choice is best?",
 "Amazon S3 with an infrequent access or archive storage class",["Amazon EBS attached to one instance|EBS is block storage tied to an instance.","Amazon RDS|This is a managed relational database.","Amazon Route 53|This is a DNS service."],
 "S3 classes trade retrieval cost for lower storage price.")
S(E,"2.1","A company wants to give a developer temporary access to a single S3 bucket without creating long-term keys. Which approach follows AWS best practice?",
 "Use an IAM role with a least-privilege policy and temporary credentials",["Share the root account password|The root user must not be shared.","Create access keys and email them|Long-term keys are riskier.","Attach AdministratorAccess to the developer|This is too broad."],
 "Roles provide temporary credentials and least privilege.")
S(E,"2.2","An auditor asks who deleted a resource last week. Which service records API calls made in the account?",
 "AWS CloudTrail",["Amazon CloudWatch Metrics|These track performance numbers.","AWS Trusted Advisor|This gives recommendations.","Amazon Inspector|This scans for vulnerabilities."],
 "CloudTrail logs API activity for governance and audit.")
S(E,"2.3","Under the shared responsibility model, who is responsible for the guest operating system on an EC2 instance?",
 "The customer, who must patch and configure it",["AWS, because it owns the servers|AWS manages the hardware and hypervisor.","The hardware vendor|Customers do not rely on vendors for the guest OS.","Nobody, because it is automatic|Patching the guest OS is the customer's job."],
 "On EC2, the customer manages the OS and above.")
S(E,"2.4","A company needs to protect a public web application from SQL injection and cross-site scripting. Which service helps?",
 "AWS WAF",["AWS Shield Standard only|Shield protects against DDoS.","Amazon Macie|This discovers sensitive data in S3.","AWS Artifact|This provides compliance reports."],
 "WAF filters web requests by rules.")
S(T,"3.3","A startup does not want to manage servers and wants to run code only when an event happens, paying per invocation. Which service fits?",
 "AWS Lambda",["Amazon EC2 On-Demand|This still requires managing instances.","AWS Direct Connect|This is a dedicated network link.","Amazon Lightsail|This offers simple virtual servers."],
 "Lambda runs code in response to events without servers to manage.")
S(T,"3.4","A company wants a managed relational database with automatic backups and patching. Which service should it use?",
 "Amazon RDS",["Amazon DynamoDB|This is a NoSQL database.","Amazon S3|This stores objects.","Amazon EMR|This runs big data frameworks."],
 "RDS manages backups, patching and failover for relational engines.")
S(T,"3.5","Users in Asia see slow downloads from a website hosted in one region. Which service caches content closer to them?",
 "Amazon CloudFront",["AWS Snowball|This transfers data physically.","Amazon VPC peering|This links VPCs.","AWS Config|This tracks resource configurations."],
 "CloudFront delivers content from edge locations near users.")
S(B,"4.1","A company runs a steady workload on EC2 for three years and wants the lowest cost. Which option is best?",
 "Reserved Instances or a Savings Plan with a long term commitment",["On-Demand with no commitment|It costs more for steady use.","Spot Instances for a database that must not stop|Spot can be interrupted.","Dedicated Hosts without need|These cost more."],
 "Commitments reduce price for predictable usage.")
S(B,"4.2","A team wants to be alerted when monthly spend passes a set limit. Which service does this?",
 "AWS Budgets",["AWS CloudHSM|This manages hardware keys.","Amazon Rekognition|This analyses images.","AWS Organizations|This groups accounts."],
 "Budgets send alerts on actual or forecast cost.")
S(B,"4.3","An organisation wants one consolidated bill and volume discounts across several accounts. Which feature provides this?",
 "AWS Organizations with consolidated billing",["Multiple separate payment cards|This does not combine usage.","AWS Direct Connect|This is a network link.","Amazon Route 53|This is a DNS service."],
 "Consolidated billing combines usage across accounts.")
S(L,"1.3","A company moves from buying servers to renting resources on demand. Which cloud benefit is it using?",
 "Trading upfront capital for variable cost",["Owning all of the hardware itself|This is the on-premises model.","Fixed capacity for several years|Cloud capacity is elastic.","Guaranteed zero downtime always|No provider guarantees that."],
 "Cloud replaces upfront capital cost with pay-as-you-go cost.")
S(L,"1.4","To keep a service running if one data centre fails, a company should deploy across what?",
 "Multiple Availability Zones",["A single Availability Zone with a larger instance|One zone is one failure domain.","One edge location|Edge locations cache content, not run databases.","Only one VPC subnet|This is one zone."],
 "Multi-AZ designs survive the loss of one zone.")
S(T,"3.6","A company wants a dedicated private network connection from its office to AWS with consistent performance. Which service is best?",
 "AWS Direct Connect",["A public internet VPN only|This varies with the internet.","Amazon CloudFront|This delivers content.","AWS Backup|This manages backups."],
 "Direct Connect provides a dedicated link to AWS.")
