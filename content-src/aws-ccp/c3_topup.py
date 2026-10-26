from qlib import Q
C="CCP-Cloud";S="CCP-Sec"
# 1.2 / 1.3 / 1.4 / 2.x top-up
Q(C,"1.2","A design keeps working when one Availability Zone fails because workloads run in two or more zones. Which Well-Architected pillar does this mainly support?",
 "Reliability",[("Cost optimization","This pillar is about avoiding unnecessary spend."),("Sustainability","This pillar is about environmental impact."),("Performance efficiency","This pillar is about using resources efficiently.")],
 "Multi-AZ design helps a workload recover from failure, which is the reliability pillar.")
Q(C,"1.2","Which design principle means components are loosely coupled so one failure does not bring down the others?",
 "Design for failure",[("Provision for peak load","This wastes capacity."),("Keep one large server","This creates a single point of failure."),("Tightly couple services","This spreads failures.")],
 "Systems should expect and tolerate failure of individual parts.")
Q(C,"1.2","Which Well-Architected pillar covers running and monitoring systems and improving procedures over time?",
 "Operational excellence",[("Security","This pillar covers protecting data and systems."),("Reliability","This pillar covers recovery and availability."),("Cost optimization","This pillar covers spend.")],
 "Operational excellence is about operations, monitoring and continuous improvement.")
Q(C,"1.3","Which AWS Cloud Adoption Framework perspective focuses on people, culture and skills?",
 "People",[("Security","This perspective covers protecting workloads."),("Platform","This perspective covers technology foundations."),("Operations","This perspective covers running workloads.")],
 "The People perspective covers culture, skills and organisational change.")
Q(C,"1.3","Which migration strategy moves an application to the cloud with no changes?",
 "Rehost",[("Refactor","This changes the application design."),("Retire","This switches the application off."),("Repurchase","This moves to a different product.")],
 "Rehosting is often called lift and shift.")
Q(C,"1.3","Which AWS service helps move very large amounts of data when the network is too slow?",
 "AWS Snowball",[("Amazon Route 53","This is a DNS service."),("AWS Shield","This protects against DDoS."),("Amazon CloudFront","This is a content delivery network.")],
 "Snow family devices move data physically.")
Q(C,"1.3","Which service helps plan and track migrating on-premises servers to AWS?",
 "AWS Migration Hub",[("AWS Artifact","This provides compliance reports."),("AWS Config","This records resource configuration."),("Amazon Inspector","This scans for vulnerabilities.")],
 "Migration Hub gives one place to track migration progress.")
Q(C,"1.4","Which pricing model offers a large discount in exchange for a one or three year usage commitment?",
 "Savings Plans",[("On-Demand","This has no commitment and no discount."),("Free Tier","This gives limited free usage."),("Dedicated Hosts only","This is not a commitment discount model.")],
 "Savings Plans trade commitment for lower prices.")
Q(C,"1.4","Which Amazon EC2 purchasing option can be interrupted but is the cheapest for fault-tolerant work?",
 "Spot Instances",[("On-Demand Instances","These are not interrupted."),("Reserved Instances","These need a commitment."),("Dedicated Hosts","These are physical servers.")],
 "Spot uses spare capacity at a steep discount, and AWS can reclaim it.")
Q(C,"1.4","Which statement describes total cost of ownership (TCO) for moving to the cloud?",
 "It compares all on-premises costs with cloud costs",[("It counts only the monthly cloud bill","This leaves out on-premises costs."),("It measures network speed","This is unrelated."),("It lists the free services","This is unrelated.")],
 "TCO includes hardware, power, space and staff, not only licences.")
Q(C,"1.4","Why does the economy of scale in AWS lower prices for customers?",
 "AWS aggregates huge usage, so its unit costs fall",[("Customers share one server","This is not the reason."),("AWS removes support","This is not the reason."),("Prices are set by regulators","This is not the reason.")],
 "Large aggregate usage lets AWS pass lower costs on.")
Q(C,"1.4","Which cost model best describes paying only for what you consume with no upfront payment?",
 "Pay-as-you-go",[("Capital expense","This is an upfront purchase."),("Fixed licence","This is a fixed fee."),("Prepaid hardware","This is an upfront purchase.")],
 "Pay-as-you-go is the on-demand model.")
Q(C,"1.4","A team wants to see which services drive spending over the last six months. Which tool fits?",
 "AWS Cost Explorer",[("AWS Config","This records configuration changes."),("Amazon Inspector","This finds vulnerabilities."),("AWS Artifact","This gives compliance documents.")],
 "Cost Explorer visualises and filters past costs.")
Q(S,"2.1","In AWS, who is responsible for patching the guest operating system on an Amazon EC2 instance?",
 "The customer",[("AWS","AWS manages the host and hardware."),("The hardware vendor","The vendor is not part of the model."),("The ISP","The ISP is not part of the model.")],
 "Security in the cloud covers the guest OS and applications.")
Q(S,"2.1","Who is responsible for the physical security of AWS data centres?",
 "AWS",[("The customer","Customers do not control AWS facilities."),("The customer's ISP","The ISP is not part of the model."),("The auditor","Auditors only assess.")],
 "Security of the cloud, including facilities, belongs to AWS.")
Q(S,"2.1","For Amazon S3, who decides whether a bucket is public?",
 "The customer",[("AWS Support","Support does not set bucket policy."),("The AWS Region","A Region does not decide access."),("The bucket's size","Size does not decide access.")],
 "Customers configure access to their own data.")
Q(S,"2.1","In the shared responsibility model, which task does AWS handle for Amazon RDS but not for a database on EC2?",
 "Patching the database software",[("Designing the schema","This remains with the customer."),("Setting IAM permissions","This remains with the customer."),("Choosing the data to store","This remains with the customer.")],
 "RDS is a managed service, so AWS patches the engine.")
Q(S,"2.1","As you move from EC2 to a managed service such as AWS Lambda, what happens to your responsibility?",
 "It shrinks, because AWS manages more",[("It grows, because AWS manages less","This is the opposite."),("It stays identical","More abstraction shifts work to AWS."),("It moves to your ISP","This is not part of the model.")],
 "The more managed the service, the less you operate.")
Q(S,"2.2","Which service evaluates resource configurations against desired rules and records changes?",
 "AWS Config",[("AWS CloudTrail","This records API activity."),("Amazon Inspector","This scans for vulnerabilities."),("AWS Shield","This protects against DDoS.")],
 "Config tracks configuration history and compliance.")
Q(S,"2.3","Which IAM feature gives temporary credentials to an application or service instead of long-term keys?",
 "IAM role",[("Root user","This should not be used for daily work."),("Access key stored in code","This is a long-term credential."),("Inline user password","This is a long-term credential.")],
 "Roles provide short-lived credentials.")
Q(S,"2.3","Which practice means giving a user only the permissions needed for their job?",
 "Least privilege",[("Separation of tenancy","This is not an IAM principle."),("Open access by default","This grants too much."),("Shared administrator login","This removes accountability.")],
 "Start with minimal permissions and add only what is needed.")
Q(S,"2.4","Which service helps protect web applications from common exploits such as SQL injection?",
 "AWS WAF",[("AWS Shield Standard","This protects against network-layer DDoS."),("Amazon Inspector","This scans for vulnerabilities."),("AWS KMS","This manages encryption keys.")],
 "WAF filters web requests with rules.")
Q(S,"2.4","Which service manages the encryption keys used to protect data in many AWS services?",
 "AWS Key Management Service",[("AWS Artifact","This provides compliance documents."),("Amazon Macie","This discovers sensitive data."),("AWS Organizations","This manages accounts.")],
 "KMS creates and controls encryption keys.")
