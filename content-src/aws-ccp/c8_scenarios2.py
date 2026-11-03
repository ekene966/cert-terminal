"""AWS Cloud Practitioner scenario batch 2: choose the BEST service or practice for a business need. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
L="CCP-Cloud";E="CCP-Sec";T="CCP-Tech";B="CCP-Bill"
S(L,"1.1","A retailer expects traffic to spike for a few days each year and wants to avoid buying servers that sit idle the rest of the time. Which cloud benefit BEST addresses this?",
 "Elasticity, scaling resources up and down with demand",["Fixed capacity bought a year in advance|This is the idle-server problem.","Manual hardware upgrades by the retailer|These are slow and costly.","A single data centre for simplicity|This offers no scaling or resilience."],
 "Elasticity matches capacity to demand so you pay for what you use.")
S(L,"1.2","A team reviews its workload against AWS guidance on operational excellence, security, reliability, performance efficiency, cost optimisation and sustainability. Which framework is this?",
 "The AWS Well-Architected Framework",["The AWS Shared Responsibility Model|It divides security duties.","The AWS Cloud Adoption Framework|It guides organisational change.","The AWS Free Tier|It describes free usage limits."],
 "The Well-Architected Framework is organised around those six pillars.")
S(L,"1.3","A company wants to move an on-premises app to AWS quickly with no code changes. Which migration strategy is this?",
 "Rehost, also called lift and shift",["Refactor to cloud-native services|This changes the code.","Retire the application|The app would be removed.","Repurchase as a new product|It replaces the app."],
 "Rehosting moves workloads as they are with minimal change.")
S(L,"1.4","A start-up wants to avoid large upfront hardware purchases and pay only for what it uses. Which cloud economics concept is this?",
 "Moving from capital expenses to operational expenses",["Moving from operational expenses to capital expenses|This is the reverse.","Increasing fixed costs for predictability|Costs are variable.","Buying reserved data centre space|This is a capital purchase."],
 "Cloud replaces upfront capital spending with pay-as-you-go operating costs.")
S(E,"2.1","A company runs servers on Amazon EC2. Who is responsible for patching the guest operating system?",
 "The customer",["AWS, because it owns the hardware|AWS secures the underlying infrastructure.","Both equally in every case|Responsibility splits by service.","The software vendor of the operating system|Vendors provide patches; the customer applies them."],
 "For EC2 the customer manages the guest OS, applications and data.")
S(E,"2.1","A company uses Amazon S3. Which task remains the customer's responsibility?",
 "Deciding who can read each bucket and its data",["Replacing failed storage hardware|AWS handles this.","Securing the data centre buildings|AWS handles this.","Updating the S3 service software|AWS handles this."],
 "Customers control access to their data even in managed services.")
S(E,"2.2","A new developer needs read-only access to a single Amazon S3 bucket. What is the BEST practice?",
 "Create an IAM user or role with a policy granting only that access",["Share the root user's credentials|Root has unlimited access.","Give the developer administrator access|This is far more than needed.","Make the bucket public to everyone|This exposes the data to all."],
 "IAM supports least privilege through scoped policies.")
S(E,"2.2","A company wants an extra layer of protection for the AWS account root user. Which action is BEST?",
 "Enable multi-factor authentication on the root user",["Use the root user for daily tasks|The root user should rarely be used.","Share the root password with administrators|Credentials should not be shared.","Disable CloudTrail logging|This removes visibility."],
 "MFA on root greatly reduces the chance of account takeover.")
S(E,"2.3","An auditor asks for AWS compliance reports such as SOC and ISO certifications. Where can the company download them?",
 "AWS Artifact",["AWS Config|It records resource configurations.","AWS Budgets|It tracks costs.","Amazon Inspector|It scans for vulnerabilities."],
 "Artifact provides on-demand access to AWS compliance reports.")
S(E,"2.3","A company wants to detect unusual API activity and possible account compromise using machine learning. Which service fits BEST?",
 "Amazon GuardDuty",["AWS Shield|It protects against DDoS.","AWS WAF|It filters web requests.","AWS Artifact|It provides reports."],
 "GuardDuty analyses logs to detect threats.")
S(E,"2.3","A web application must be protected from common attacks such as SQL injection and cross-site scripting. Which service should be used?",
 "AWS WAF",["Amazon GuardDuty|It detects threats; it does not filter requests.","AWS Direct Connect|It provides a private link.","AWS Trusted Advisor|It gives best-practice checks."],
 "WAF lets you write rules to block malicious web requests.")
S(E,"2.3","A company wants managed protection against large DDoS attacks on its public applications. Which service is designed for this?",
 "AWS Shield",["AWS KMS|It manages encryption keys.","Amazon Macie|It finds sensitive data.","AWS CloudFormation|It deploys resources from templates."],
 "Shield provides DDoS protection, with a standard tier at no extra cost.")
S(E,"2.4","A company wants automatic checks that point out unused resources, open security groups and cost savings. Which tool provides these?",
 "AWS Trusted Advisor",["AWS CloudTrail|It records API calls.","AWS Organizations|It manages multiple accounts.","Amazon Route 53|It provides DNS."],
 "Trusted Advisor inspects an account and recommends improvements.")
S(T,"3.2","A company wants its application to stay available even if one data centre in a Region fails. What should it do?",
 "Deploy across multiple Availability Zones",["Use a single Availability Zone with larger instances|One zone remains a single point of failure.","Use one edge location|Edge locations do not host the whole app.","Disable automatic backups|This reduces resilience."],
 "Multiple Availability Zones protect against the loss of one facility.")
S(T,"3.2","Users in Asia see slow downloads of static images served from a Region in the US. Which service BEST reduces latency?",
 "Amazon CloudFront",["AWS Direct Connect|It is a private link, not a cache.","Amazon RDS read replicas|They serve databases.","AWS Snowball|It moves bulk data offline."],
 "CloudFront caches content at edge locations close to users.")
S(T,"3.3","A team wants to run code in response to events without managing any servers. Which service should it use?",
 "AWS Lambda",["Amazon EC2|You manage the instances.","Amazon Lightsail|It provides virtual servers.","AWS Direct Connect|It provides network links."],
 "Lambda runs code on demand and charges per execution.")
S(T,"3.3","An application needs steady, predictable capacity for months with full control of the operating system. Which compute choice fits BEST?",
 "Amazon EC2 instances",["AWS Lambda functions|Lambda does not give OS control.","Amazon S3|It is storage.","Amazon CloudFront|It is a content delivery network."],
 "EC2 gives virtual servers with control of the guest OS.")
S(T,"3.4","A company wants a managed relational database that handles backups and patching and is compatible with MySQL. Which service should it choose?",
 "Amazon RDS",["Amazon DynamoDB|It is a NoSQL service.","Amazon S3|It is object storage.","Amazon Redshift|It is a data warehouse."],
 "RDS manages relational engines such as MySQL.")
S(T,"3.4","An application needs a key-value database with single-digit millisecond latency at any scale and no servers to manage. Which service fits BEST?",
 "Amazon DynamoDB",["Amazon RDS for Oracle|It is relational and needs sizing.","Amazon Redshift|It is for analytics.","Amazon EBS|It is block storage for instances."],
 "DynamoDB is a serverless NoSQL database.")
S(T,"3.5","A company needs a private, dedicated network connection from its data centre to AWS instead of the public internet. Which service provides this?",
 "AWS Direct Connect",["Amazon CloudFront|It delivers content.","AWS WAF|It filters web traffic.","Amazon Route 53|It provides DNS."],
 "Direct Connect creates a dedicated connection to AWS.")
S(T,"3.5","A company wants to launch resources in a logically isolated section of the AWS cloud that it controls. Which service provides this?",
 "Amazon VPC",["Amazon SNS|It sends notifications.","AWS Lambda|It runs code.","Amazon Glacier|It archives data."],
 "A VPC is the customer's private virtual network in AWS.")
S(T,"3.6","A company must store rarely accessed compliance archives at the lowest cost and can wait hours for retrieval. Which storage choice fits BEST?",
 "Amazon S3 Glacier Deep Archive",["Amazon EBS General Purpose volumes|They are for active instance data.","Amazon S3 Standard|It costs more for rarely used data.","Amazon EFS|It is a shared file system."],
 "Deep Archive offers the lowest storage cost for long-term data.")
S(T,"3.6","An application needs shared file storage that many Linux EC2 instances can mount at the same time. Which service should be used?",
 "Amazon EFS",["Amazon EBS|A volume attaches to one instance at a time.","Amazon S3 Glacier|It is for archives.","Amazon CloudFront|It caches content."],
 "EFS provides a scalable shared file system for multiple instances.")
S(T,"3.7","A company wants to add image recognition to its app without building its own machine learning models. Which service is MOST appropriate?",
 "Amazon Rekognition",["Amazon Polly|It converts text to speech.","Amazon Transcribe|It converts speech to text.","Amazon Lex|It builds chatbots."],
 "Rekognition analyses images and video with pre-trained models.")
S(T,"3.8","A company wants to send notifications to many subscribers when an event occurs. Which service fits BEST?",
 "Amazon SNS",["Amazon SQS|It is a message queue for consumers to pull from.","Amazon Athena|It queries data in S3.","AWS Config|It tracks configuration."],
 "SNS publishes messages to many subscribers.")
S(T,"3.1","A team wants to create the same set of AWS resources repeatedly and consistently from a template. Which service should it use?",
 "AWS CloudFormation",["AWS Trusted Advisor|It gives recommendations.","AWS Artifact|It provides reports.","Amazon Inspector|It scans for vulnerabilities."],
 "CloudFormation provisions infrastructure from templates.")
S(B,"4.1","A workload runs steadily for three years. Which pricing option typically saves the MOST compared with on-demand?",
 "Reserved Instances or Savings Plans with a long commitment",["Spot Instances with guaranteed uptime|Spot can be interrupted.","On-demand with no commitment|It is the most expensive for steady use.","Dedicated hardware with no discount|It adds cost."],
 "Commitments earn large discounts for predictable use.")
S(B,"4.1","A batch job can be stopped and restarted without harm and needs the lowest possible compute cost. Which option fits BEST?",
 "Spot Instances",["Reserved Instances for three years|They are for steady workloads.","On-demand instances|They cost more.","Dedicated hosts|They cost the most."],
 "Spot uses spare capacity at a deep discount but can be interrupted.")
S(B,"4.2","A company with several AWS accounts wants one bill and central policy control. Which service provides this?",
 "AWS Organizations",["AWS Config|It records configuration.","Amazon CloudWatch|It monitors metrics.","AWS Support|It provides help from AWS."],
 "Organizations offers consolidated billing and service control policies.")
S(B,"4.2","A team wants an alert when monthly spend is forecast to pass a limit. Which tool should it use?",
 "AWS Budgets",["AWS Artifact|It provides compliance reports.","Amazon GuardDuty|It detects threats.","AWS Snowball|It moves data offline."],
 "Budgets alert you when costs exceed thresholds.")
S(B,"4.3","A company running production workloads wants a designated technical account manager and proactive guidance. Which support plan includes this?",
 "AWS Enterprise Support",["AWS Basic Support|It has no technical account manager.","AWS Developer Support|It is for non-production use.","AWS Free Tier|It is not a support plan."],
 "Enterprise-level plans include a technical account manager.")
