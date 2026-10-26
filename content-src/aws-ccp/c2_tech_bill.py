from qlib import Q
T="CCP-Tech";B="CCP-Bill"
GI="https://aws.amazon.com/about-aws/global-infrastructure/"
# ===== 3.1 Deploying and operating =====
Q(T,"3.1","Which method lets you manage AWS resources through a web-based interface?",
 "AWS Management Console",[("AWS CLI","This is command line."),("AWS SDK","This is used from code."),("AWS CloudFormation template","This defines resources as code.")],
 "The console is the browser-based interface for AWS services.")
Q(T,"3.1","Which tool lets you control AWS services using commands from a terminal and in scripts?",
 "AWS Command Line Interface",[("AWS Management Console","This is a web interface."),("Amazon Route 53","This is DNS."),("AWS Snowball","This transfers data physically.")],
 "The AWS CLI automates tasks and works across services.")
Q(T,"3.1","Which service lets you define infrastructure in templates and create it repeatably?",
 "AWS CloudFormation",[("AWS Config","This tracks configuration."),("Amazon Inspector","This scans for vulnerabilities."),("AWS Artifact","This provides reports.")],
 "CloudFormation provisions resources from JSON or YAML templates.")
Q(T,"3.1","Developers want to call AWS services from a Python application. What should they use?",
 "An AWS SDK",[("AWS Snowmobile","This moves data by truck."),("AWS Artifact","This provides reports."),("Amazon Macie","This finds sensitive data.")],
 "SDKs provide language-specific libraries for AWS APIs.")
Q(T,"3.1","Which approach is described as infrastructure as code?",
 "Defining resources in version-controlled templates",[("Clicking through the console for each change","This is manual."),("Writing resource details in a spreadsheet","This does not create resources."),("Phoning support to provision servers","This is manual.")],
 "IaC makes deployments consistent and repeatable.")
Q(T,"3.1","Which AWS service simplifies deploying web applications by handling capacity provisioning, load balancing and scaling?",
 "AWS Elastic Beanstalk",[("AWS Snowball","This transfers data."),("Amazon Glacier","This archives data."),("AWS Shield","This protects against DDoS.")],
 "Elastic Beanstalk deploys code and manages the environment for you.")
Q(T,"3.1","Which tool lets developers define cloud infrastructure using familiar programming languages such as Python or TypeScript?",
 "AWS Cloud Development Kit",[("Amazon Polly","This converts text to speech."),("AWS Shield","This protects against DDoS."),("Amazon Macie","This finds sensitive data.")],
 "The AWS CDK synthesises code into CloudFormation templates.")
Q(T,"3.1","Which deployment model uses only cloud resources and no on-premises infrastructure?",
 "Cloud-based",[("On-premises","This uses only local resources."),("Hybrid","This combines both."),("Air-gapped","This has no external connection.")],
 "A cloud-native deployment runs entirely in the cloud.")
Q(T,"3.1","Which service provides a unified view for managing nodes and automating patching across AWS and on-premises servers?",
 "AWS Systems Manager",[("Amazon Cognito","This manages user sign-in."),("AWS KMS","This manages keys."),("Amazon QuickSight","This visualises data.")],
 "Systems Manager supports patching, run command, parameter store and more.")
# ===== 3.2 Global infrastructure =====
Q(T,"3.2","What is an AWS Region?",
 "A geographic area with multiple Availability Zones",[("A single data centre building","A Region has several AZs."),("A content delivery edge location only","Edge locations are separate."),("A type of EC2 instance","A Region is not an instance type.")],
 "Regions are physical locations made of multiple, isolated AZs.",ref=GI)
Q(T,"3.2","What is an Availability Zone?",
 "One or more discrete data centres within a Region",[("A user-defined network segment","That is a subnet."),("A DNS record set","That is a hosted zone."),("A pricing tier","That is not an AZ.")],
 "AZs have independent power, cooling and networking, connected by low-latency links.",ref=GI)
Q(T,"3.2","To make an application highly available within a Region, you should:",
 "Deploy across multiple Availability Zones",[("Deploy in one AZ with more memory","One AZ is a single point of failure."),("Use a larger instance","Size does not give redundancy."),("Disable health checks","Health checks support availability.")],
 "Multi-AZ designs survive the loss of one AZ.")
Q(T,"3.2","Which AWS service caches content at edge locations close to users to reduce latency?",
 "Amazon CloudFront",[("Amazon RDS","This is a managed database."),("AWS Config","This tracks configuration."),("Amazon EFS","This is a file system.")],
 "CloudFront is a content delivery network using edge locations worldwide.")
Q(T,"3.2","Which factor should come first when choosing a Region for a workload with legal data residency needs?",
 "Compliance and data governance requirements",[("The Region with the most Availability Zones","This ignores legal needs."),("The Region closest to the CEO","This ignores legal needs."),("The newest Region","Newness ignores legal needs.")],
 "Compliance requirements may limit where data can be stored.")
Q(T,"3.2","What are AWS Local Zones designed for?",
 "Latency-sensitive workloads near big cities",[("Storing archives for decades","This is Glacier."),("Hosting AWS billing","This is not their purpose."),("Replacing Regions","They extend Regions.")],
 "Local Zones place compute and storage near end users for single-digit-millisecond latency.")
Q(T,"3.2","Which AWS offering extends AWS infrastructure and services to a customer's own data centre?",
 "AWS Outposts",[("Amazon Route 53","This is DNS."),("AWS Snowball","This is for transferring data."),("Amazon Athena","This queries data in S3.")],
 "Outposts brings AWS-managed hardware on premises.")
Q(T,"3.2","Which service routes users to the lowest-latency Regional endpoint?",
 "Amazon Route 53 latency-based routing",[("AWS Shield","This protects against DDoS."),("Amazon EBS","This provides block storage."),("AWS Glue","This is ETL.")],
 "Route 53 supports routing policies including latency, geolocation and failover.")
# ===== 3.3 Compute =====
Q(T,"3.3","Which service provides resizable virtual servers in the cloud?",
 "Amazon EC2",[("Amazon S3","This is object storage."),("Amazon RDS","This is managed relational databases."),("AWS Lambda","This runs functions without servers.")],
 "EC2 provides virtual machines with a choice of instance types.")
Q(T,"3.3","Which service runs code in response to events without provisioning servers?",
 "AWS Lambda",[("Amazon EC2","This requires you to manage instances."),("Amazon EBS","This is block storage."),("AWS Direct Connect","This is a network link.")],
 "Lambda is serverless and charges for compute time used.")
Q(T,"3.3","Which EC2 feature automatically adds or removes instances based on demand?",
 "EC2 Auto Scaling",[("Elastic IP","This is a static address."),("AMI","This is an image template."),("Placement group","This controls instance placement.")],
 "Auto Scaling keeps capacity matched to load and replaces unhealthy instances.")
Q(T,"3.3","Which service distributes incoming traffic across multiple targets such as EC2 instances?",
 "Elastic Load Balancing",[("Amazon CloudFront","This is a content delivery network."),("AWS WAF","This filters requests."),("Amazon Macie","This finds sensitive data.")],
 "ELB improves availability by spreading traffic and checking target health.")
Q(T,"3.3","Which service is a managed container orchestration service compatible with Kubernetes?",
 "Amazon EKS",[("Amazon ECS only","ECS is AWS's own orchestrator, not Kubernetes."),("AWS Batch","This runs batch jobs."),("Amazon Lightsail","This offers simple virtual private servers.")],
 "EKS runs Kubernetes control planes managed by AWS.")
Q(T,"3.3","Which service lets you run containers without managing servers or clusters?",
 "AWS Fargate",[("Amazon EBS","This is storage."),("AWS Snowball","This transfers data."),("Amazon Route 53","This is DNS.")],
 "Fargate is serverless compute for ECS and EKS.")
Q(T,"3.3","Which EC2 purchasing option fits a steady, predictable workload running for one or three years at a discount?",
 "Reserved Instances or Savings Plans",[("Spot Instances","These can be interrupted."),("On-Demand Instances","These have the highest hourly rate."),("Dedicated Hosts only","These are for licensing or compliance needs.")],
 "Commitments to a usage level or term lower the price compared with On-Demand.")
Q(T,"3.3","Which instance family type is best for memory-intensive workloads such as in-memory databases?",
 "Memory optimised",[("Compute optimised","This is for CPU-bound workloads."),("Storage optimised","This is for high disk throughput."),("General purpose","This balances resources.")],
 "Memory optimised instances offer a high ratio of memory to CPU.")
Q(T,"3.3","What is an Amazon Machine Image (AMI)?",
 "A template used to launch EC2 instances",[("A billing report","This is not an AMI."),("A type of load balancer","This is not an AMI."),("A network firewall rule","This is not an AMI.")],
 "AMIs contain the operating system and software configuration for instances.")
Q(T,"3.3","Which service is the simplest way to launch a basic virtual private server with a predictable monthly price?",
 "Amazon Lightsail",[("AWS Outposts","This brings AWS on premises."),("AWS Batch","This runs batch jobs."),("Amazon EMR","This runs big data frameworks.")],
 "Lightsail offers simple instances, storage and networking for small projects.")
# ===== 3.4 Databases =====
Q(T,"3.4","Which service is a managed relational database service supporting engines such as MySQL and PostgreSQL?",
 "Amazon RDS",[("Amazon DynamoDB","This is NoSQL."),("Amazon S3","This is object storage."),("Amazon Redshift","This is a data warehouse.")],
 "RDS handles provisioning, patching, backups and failover for relational engines.")
Q(T,"3.4","Which service is a fully managed NoSQL key-value and document database with single-digit millisecond performance?",
 "Amazon DynamoDB",[("Amazon RDS","This is relational."),("Amazon EBS","This is block storage."),("Amazon Aurora","This is relational.")],
 "DynamoDB scales automatically and suits high-traffic key-value workloads.")
Q(T,"3.4","Which service is a MySQL- and PostgreSQL-compatible relational database built for the cloud with high performance?",
 "Amazon Aurora",[("Amazon DynamoDB","This is NoSQL."),("Amazon Neptune","This is a graph database."),("Amazon ElastiCache","This is an in-memory cache.")],
 "Aurora offers up to several times the throughput of standard engines with replication across AZs.")
Q(T,"3.4","Which service is a petabyte-scale data warehouse for analytic queries?",
 "Amazon Redshift",[("Amazon RDS","This is for transactional databases."),("Amazon DynamoDB","This is NoSQL."),("Amazon ElastiCache","This is a cache.")],
 "Redshift runs complex SQL analytics across large datasets.")
Q(T,"3.4","Which service provides an in-memory cache to reduce database load and improve response time?",
 "Amazon ElastiCache",[("Amazon Neptune","This is a graph database."),("Amazon QLDB","This is a ledger database."),("Amazon Redshift","This is a data warehouse.")],
 "ElastiCache supports Redis and Memcached engines.")
Q(T,"3.4","Which database service is built for highly connected data such as social networks?",
 "Amazon Neptune",[("Amazon RDS","This is relational."),("Amazon Redshift","This is a data warehouse."),("Amazon ElastiCache","This is a cache.")],
 "Neptune is a managed graph database.")
Q(T,"3.4","What does enabling Multi-AZ for Amazon RDS provide?",
 "Automatic failover to a standby in another AZ",[("Lower storage prices","It adds cost."),("Faster reads from a second Region","This is a read replica or global feature."),("Free backups forever","Backups have retention rules.")],
 "Multi-AZ improves availability and durability.")
Q(T,"3.4","Which feature of RDS offloads read-heavy workloads?",
 "Read replicas",[("Multi-AZ standby","This is for failover, not reads."),("Snapshots","These are backups."),("Parameter groups","These hold engine settings.")],
 "Read replicas serve read traffic to reduce load on the primary.")
Q(T,"3.4","Which service helps move a database from on premises to AWS?",
 "AWS Database Migration Service",[("Amazon Neptune","This is a graph database."),("AWS Shield","This protects against DDoS."),("Amazon Macie","This finds sensitive data.")],
 "DMS migrates databases with minimal downtime.")
# ===== 3.5 Networking =====
Q(T,"3.5","Which service lets you provision a logically isolated section of the AWS Cloud?",
 "Amazon VPC",[("Amazon CloudFront","This is a CDN."),("AWS Lambda","This runs functions."),("Amazon SNS","This sends notifications.")],
 "A VPC is your private network in AWS, with subnets, routing and gateways.")
Q(T,"3.5","What allows resources in a public subnet to communicate with the internet?",
 "An internet gateway",[("A NAT gateway only","NAT is for private subnets to reach out."),("A VPN tunnel only","VPN connects to other networks."),("A bucket policy","This controls S3 access.")],
 "An internet gateway enables VPC resources with public addresses to reach the internet.")
Q(T,"3.5","Instances in a private subnet need outbound internet access for updates but must not be reachable from the internet. What should be used?",
 "A NAT gateway",[("An internet gateway attached directly to the subnet","This could expose instances."),("An Elastic IP on every instance","This makes them reachable."),("AWS Shield","This protects against DDoS.")],
 "NAT gateways allow outbound connections while blocking unsolicited inbound traffic.")
Q(T,"3.5","Which service provides a dedicated private network connection from on premises to AWS?",
 "AWS Direct Connect",[("Amazon CloudFront","This is a CDN."),("AWS Snowball","This transfers data physically."),("Amazon SES","This sends email.")],
 "Direct Connect gives consistent, private connectivity instead of the public internet.")
Q(T,"3.5","Which service creates encrypted tunnels between on-premises networks and a VPC over the internet?",
 "AWS Site-to-Site VPN",[("AWS Direct Connect","This is a dedicated link, not over the internet."),("Amazon Route 53","This is DNS."),("AWS Config","This tracks configuration.")],
 "Site-to-Site VPN uses IPsec over the public internet.")
Q(T,"3.5","Which service provides a highly available DNS web service?",
 "Amazon Route 53",[("AWS Direct Connect","This is private connectivity."),("Amazon CloudFront","This caches content."),("Elastic Load Balancing","This distributes traffic.")],
 "Route 53 translates domain names and supports health checks and routing policies.")
Q(T,"3.5","Which service connects VPCs and on-premises networks through a central hub?",
 "AWS Transit Gateway",[("AWS Shield","This protects against DDoS."),("Amazon Macie","This finds sensitive data."),("Amazon Athena","This queries data.")],
 "Transit Gateway simplifies network topology by acting as a regional router hub.")
Q(T,"3.5","What does VPC peering allow?",
 "Private routing between two VPCs",[("Public access to a database","Peering is private."),("Encryption of S3 buckets","Peering does not encrypt buckets."),("Automatic cost savings","Peering does not reduce cost by itself.")],
 "Peered VPCs communicate using private IP addresses.")
Q(T,"3.5","Which service accelerates global application traffic using the AWS global network and static anycast IP addresses?",
 "AWS Global Accelerator",[("Amazon EBS","This is block storage."),("AWS Backup","This centralises backups."),("Amazon SQS","This is a queue.")],
 "Global Accelerator routes users to optimal endpoints over the AWS backbone.")
# ===== 3.6 Storage =====
Q(T,"3.6","Which service provides virtually unlimited object storage?",
 "Amazon S3",[("Amazon EBS","This is block storage for EC2."),("Amazon EFS","This is a file system."),("Amazon RDS","This is a relational database.")],
 "S3 stores objects in buckets with high durability.")
Q(T,"3.6","Which storage provides block volumes attached to a single EC2 instance?",
 "Amazon EBS",[("Amazon S3","This is object storage."),("Amazon Glacier","This is archive storage."),("Amazon EFS","This is a shared file system.")],
 "EBS volumes behave like hard drives for instances.")
Q(T,"3.6","Which service provides a shared, elastic file system that many Linux instances can mount at once?",
 "Amazon EFS",[("Amazon EBS","This attaches to one instance at a time."),("Amazon S3","This is object storage."),("AWS Snowball","This transfers data.")],
 "EFS scales automatically and supports concurrent access.")
Q(T,"3.6","Which S3 storage class is intended for long-term archival with retrieval times of minutes to hours at the lowest cost?",
 "S3 Glacier Flexible Retrieval",[("S3 Standard","This is for frequent access."),("S3 Intelligent-Tiering","This moves objects between tiers."),("S3 One Zone-IA","This is infrequent access in a single AZ.")],
 "Glacier classes trade retrieval speed for low storage cost.")
Q(T,"3.6","Which S3 storage class automatically moves objects between access tiers based on changing access patterns?",
 "S3 Intelligent-Tiering",[("S3 Standard","This does not move objects automatically."),("S3 Glacier Deep Archive","This is the lowest cost archive tier."),("S3 Express One Zone","This is for very low latency in one AZ.")],
 "Intelligent-Tiering optimises cost when access patterns are unknown.")
Q(T,"3.6","How can an S3 bucket automatically transition objects to cheaper storage after 30 days?",
 "Configure a lifecycle policy",[("Enable versioning","This keeps multiple versions."),("Create a security group","This is for network traffic."),("Add a route table entry","This directs network traffic.")],
 "Lifecycle rules move or expire objects based on age.")
Q(T,"3.6","Which feature protects S3 objects from accidental overwrites and deletions by keeping previous versions?",
 "Versioning",[("Transfer Acceleration","This speeds uploads."),("Static website hosting","This serves web content."),("Requester Pays","This changes who pays transfer costs.")],
 "With versioning, each change creates a new version that can be restored.")
Q(T,"3.6","Which service centralises and automates backups across AWS services?",
 "AWS Backup",[("AWS Config","This tracks configuration."),("AWS Shield","This protects against DDoS."),("Amazon Inspector","This scans for vulnerabilities.")],
 "AWS Backup manages policies and retention for many services.")
Q(T,"3.6","Which service provides hybrid cloud storage, giving on-premises applications access to cloud storage?",
 "AWS Storage Gateway",[("Amazon CloudFront","This is a CDN."),("Amazon Route 53","This is DNS."),("AWS Lambda","This runs code.")],
 "Storage Gateway connects on-premises software to cloud storage.")
Q(T,"3.6","What is the durability design goal of Amazon S3 Standard?",
 "99.999999999% (11 nines)",[("99%","This is far lower."),("99.9%","This is far lower."),("100% with no loss ever","No service promises absolute perfection.")],
 "S3 is designed for eleven nines of object durability.")
# ===== 3.7 AI/ML and analytics =====
Q(T,"3.7","Which service lets you build, train and deploy machine learning models?",
 "Amazon SageMaker",[("Amazon Polly","This converts text to speech."),("Amazon Athena","This queries data."),("AWS CloudTrail","This logs API calls.")],
 "SageMaker provides tools to prepare data and train and host models.")
Q(T,"3.7","Which service analyses images and videos to detect objects and faces?",
 "Amazon Rekognition",[("Amazon Comprehend","This analyses text."),("Amazon Polly","This converts text to speech."),("Amazon Lex","This builds chatbots.")],
 "Rekognition provides image and video analysis.")
Q(T,"3.7","Which service converts text into lifelike speech?",
 "Amazon Polly",[("Amazon Transcribe","This converts speech to text."),("Amazon Translate","This translates text."),("Amazon Rekognition","This analyses images.")],
 "Polly turns text into spoken audio.")
Q(T,"3.7","Which service converts speech to text?",
 "Amazon Transcribe",[("Amazon Polly","This converts text to speech."),("Amazon Comprehend","This analyses text meaning."),("Amazon Textract","This extracts text from documents.")],
 "Transcribe produces transcripts from audio.")
Q(T,"3.7","Which service lets you query data in Amazon S3 using standard SQL without managing servers?",
 "Amazon Athena",[("Amazon RDS","This is a managed database."),("Amazon EMR","This runs big data clusters."),("AWS Glue","This prepares and catalogues data.")],
 "Athena is a serverless interactive query service.")
Q(T,"3.7","Which service provides business intelligence dashboards and visualisations?",
 "Amazon QuickSight",[("Amazon Athena","This queries data."),("Amazon Kinesis","This streams data."),("AWS Glue","This performs ETL.")],
 "QuickSight is a cloud BI service.")
Q(T,"3.7","Which service collects and processes real-time streaming data?",
 "Amazon Kinesis",[("Amazon S3 Glacier","This archives data."),("AWS Snowball","This moves data physically."),("Amazon Lightsail","This offers simple servers.")],
 "Kinesis ingests and analyses streams such as logs and clickstreams.")
Q(T,"3.7","Which service gives access to foundation models through an API so you can build generative AI applications?",
 "Amazon Bedrock",[("Amazon Rekognition","This analyses images."),("AWS Direct Connect","This provides dedicated connectivity."),("Amazon Inspector","This scans for vulnerabilities.")],
 "Bedrock is a managed service for foundation models from multiple providers.")
# ===== 3.8 Other service categories =====
Q(T,"3.8","Which service provides a managed message queue that decouples application components?",
 "Amazon SQS",[("Amazon SNS","This is publish/subscribe notifications."),("Amazon SES","This sends email."),("AWS Step Functions","This coordinates workflows.")],
 "SQS stores messages until consumers process them.")
Q(T,"3.8","Which service sends notifications to many subscribers using publish/subscribe?",
 "Amazon SNS",[("Amazon SQS","This is a queue."),("Amazon Kinesis","This streams data."),("AWS Lambda","This runs code.")],
 "SNS delivers messages to endpoints such as email, SMS and Lambda.")
Q(T,"3.8","Which service monitors metrics and logs, and can trigger alarms?",
 "Amazon CloudWatch",[("AWS CloudTrail","This records API calls."),("AWS Config","This tracks configuration."),("AWS Artifact","This provides reports.")],
 "CloudWatch collects metrics and logs and supports dashboards and alarms.")
Q(T,"3.8","Which service coordinates multiple AWS services into serverless workflows?",
 "AWS Step Functions",[("Amazon SQS","This is a queue."),("Amazon Cognito","This manages sign-in."),("AWS Shield","This protects against DDoS.")],
 "Step Functions orchestrates tasks as state machines.")
Q(T,"3.8","Which service offers a managed API front door for creating, publishing and securing APIs?",
 "Amazon API Gateway",[("Amazon CloudFront","This is a CDN."),("AWS Direct Connect","This provides dedicated connectivity."),("Amazon Macie","This finds sensitive data.")],
 "API Gateway handles traffic management, authorisation and throttling for APIs.")
Q(T,"3.8","Which service enables event-driven applications by routing events between AWS services and applications?",
 "Amazon EventBridge",[("Amazon Polly","This converts text to speech."),("AWS Snowball","This transfers data."),("Amazon Neptune","This is a graph database.")],
 "EventBridge delivers events from sources to targets by rules.")
# ===== 4.1 Pricing models =====
Q(B,"4.1","Which EC2 pricing option offers up to a large discount but can be interrupted when AWS needs the capacity back?",
 "Spot Instances",[("On-Demand Instances","These are not interrupted."),("Reserved Instances","These are committed and not interrupted."),("Dedicated Hosts","These are physical servers.")],
 "Spot uses spare capacity and suits flexible, fault-tolerant workloads.")
Q(B,"4.1","Which pricing model lets you pay by the second with no long-term commitment?",
 "On-Demand",[("Reserved Instances","These need a commitment."),("Savings Plans","These need a commitment."),("Dedicated Hosts reservation","This needs a commitment.")],
 "On-Demand has no upfront payment or term.")
Q(B,"4.1","What do Savings Plans require in exchange for lower prices?",
 "A commitment to a consistent amount of usage over one or three years",[("An upfront payment of all lifetime costs","Commitments are for one or three years."),("Moving all workloads to one Region","Plans can be flexible."),("Giving up all other pricing models","Models can be combined.")],
 "Savings Plans trade commitment for savings.")
Q(B,"4.1","Which statement about data transfer pricing is generally true?",
 "Data transfer into AWS is typically free while transfer out has charges",[("All data transfer is free","Charges apply to outbound transfers."),("Data transfer in costs more than out","Inbound is typically free."),("Transfers between Regions are always free","Inter-Region transfer has charges.")],
 "Outbound internet transfer and cross-Region transfer are usually charged.")
Q(B,"4.1","What can lower your cost for Amazon S3 as the amount stored increases?",
 "Tiered pricing as volume grows",[("Higher prices per GB","The reverse is true."),("Fixed price regardless of size","Pricing is tiered."),("Free storage beyond 1 TB","This is not a general rule.")],
 "Many services give lower unit prices at higher usage.")
Q(B,"4.1","Which EC2 option provides a physical server dedicated to your use, often for licensing or compliance?",
 "Dedicated Hosts",[("Spot Instances","These use spare capacity."),("On-Demand Instances","These run on shared hardware."),("Burstable instances","These share hardware.")],
 "Dedicated Hosts give visibility of sockets and cores for per-socket licences.")
Q(B,"4.1","Which feature gives free usage of certain services for a limited amount or time to new customers?",
 "AWS Free Tier",[("Consolidated billing","This combines accounts' bills."),("Reserved Instances","These are discounted commitments."),("AWS Budgets","This tracks spend.")],
 "Free Tier offers always-free, 12-month and trial offers depending on the service.")
Q(B,"4.1","Which statement about AWS Lambda pricing is correct?",
 "You pay for requests and compute time used",[("You pay a fixed monthly server fee","You pay for usage."),("You pay for idle capacity all day","You do not pay when code is not running."),("You must pay for a one-year contract","No contract is needed.")],
 "Lambda bills by the number of requests and duration.")
Q(B,"4.1","Which model suits a workload that can start and stop at any time and wants the lowest possible EC2 price?",
 "Spot Instances",[("Reserved Instances","These suit steady usage."),("Dedicated Hosts","These are costly."),("On-Demand Instances","These cost more than Spot.")],
 "Spot works for batch, testing and stateless jobs.")
# ===== 4.2 Billing, budget, cost management =====
Q(B,"4.2","Which tool analyses past AWS costs and usage with charts and filters?",
 "AWS Cost Explorer",[("AWS Pricing Calculator","This estimates future costs."),("AWS Artifact","This provides compliance reports."),("Amazon Inspector","This finds vulnerabilities.")],
 "Cost Explorer visualises spending and forecasts usage.")
Q(B,"4.2","Which service sends alerts when spending exceeds or is forecast to exceed a threshold?",
 "AWS Budgets",[("AWS CloudTrail","This records API calls."),("AWS Config","This tracks configuration."),("Amazon GuardDuty","This detects threats.")],
 "Budgets track cost and usage and notify you of overruns.")
Q(B,"4.2","How does consolidated billing in AWS Organizations help?",
 "One bill and combined volume discounts",[("It deletes unused accounts","It does not delete accounts."),("It removes the need for tags","Tags are still useful."),("It encrypts all invoices","It does not encrypt invoices.")],
 "A single payer account gets one bill and can benefit from aggregated usage.")
Q(B,"4.2","Which feature helps allocate costs to teams or projects by labelling resources?",
 "Cost allocation tags",[("Security groups","These control network traffic."),("AMIs","These are image templates."),("Route tables","These direct traffic.")],
 "Tags appear in billing reports for grouping costs.")
Q(B,"4.2","Which report gives the most detailed breakdown of your AWS usage and costs?",
 "AWS Cost and Usage Report",[("AWS Trusted Advisor report","This gives recommendations."),("Service Health Dashboard","This shows service status."),("Personal Health Dashboard summary","This shows account events.")],
 "The Cost and Usage Report contains line-item detail for analysis.")
Q(B,"4.2","Which tool lets you estimate the cost of a planned workload before deploying it?",
 "AWS Pricing Calculator",[("AWS Cost Explorer","This reviews past spend."),("AWS Budgets","This alerts on spend."),("AWS Config","This tracks configuration.")],
 "Use the calculator to model costs of services and configurations.")
Q(B,"4.2","Where can a customer view the current month's charges and manage payment methods?",
 "AWS Billing and Cost Management console",[("AWS Config console","This tracks configuration."),("Amazon CloudFront console","This manages CDN settings."),("AWS KMS console","This manages encryption keys.")],
 "The billing console provides invoices, payment methods and cost tools.")
Q(B,"4.2","Which approach helps avoid surprise charges from forgotten resources?",
 "Set budgets, alerts and review usage",[("Disable billing emails","This hides problems."),("Share the root password","This is insecure."),("Never use tags","Tags help find owners.")],
 "Cost monitoring catches unexpected usage early.")
# ===== 4.3 Support and technical resources =====
Q(B,"4.3","Which AWS Support plan provides a designated Technical Account Manager?",
 "Enterprise Support",[("Basic Support","This has no TAM."),("Developer Support","This has no TAM."),("Business Support","This does not include a designated TAM.")],
 "Enterprise tiers include a TAM and proactive guidance.",ref="https://aws.amazon.com/premiumsupport/plans/")
Q(B,"4.3","Which support plan is included for all AWS customers at no additional cost?",
 "Basic Support",[("Developer Support","This is paid."),("Business Support","This is paid."),("Enterprise Support","This is paid.")],
 "Basic includes customer service, documentation and Trusted Advisor core checks.",ref="https://aws.amazon.com/premiumsupport/plans/")
Q(B,"4.3","Where can customers find whitepapers, best practices and architecture guidance from AWS?",
 "AWS Architecture Center and whitepapers",[("AWS Snowball","This transfers data."),("Amazon Lightsail","This offers simple servers."),("AWS Direct Connect","This provides connectivity.")],
 "AWS publishes technical documentation, whitepapers and reference architectures.")
Q(B,"4.3","Which AWS Partner Network offering lets customers find third-party software and services?",
 "AWS Marketplace",[("AWS Config","This tracks configuration."),("AWS Artifact","This provides reports."),("Amazon Detective","This investigates findings.")],
 "Marketplace lists software, data and services from independent vendors.")
Q(B,"4.3","Which resource provides personalised information about AWS events that might affect your account?",
 "AWS Health Dashboard",[("AWS Pricing Calculator","This estimates costs."),("AWS Artifact","This provides reports."),("Amazon SES","This sends email.")],
 "The Health Dashboard shows service issues and scheduled changes relevant to you.")
Q(B,"4.3","Which service provides guidance such as cost optimisation, security and fault tolerance checks?",
 "AWS Trusted Advisor",[("AWS Config","This tracks configuration."),("Amazon Macie","This finds sensitive data."),("AWS Snowball","This transfers data.")],
 "Trusted Advisor checks against best practices and shows recommendations.")
Q(B,"4.3","What is AWS re:Post?",
 "A community Q and A site for AWS",[("A billing report","This is not re:Post."),("A type of storage","This is not re:Post."),("A load balancer","This is not re:Post.")],
 "re:Post lets customers ask and answer technical questions.")
Q(B,"4.3","Which AWS Support plan includes 24/7 access to Cloud Support Engineers by phone, chat and email for production issues?",
 "Business Support",[("Basic Support","This does not include this."),("Developer Support","This offers business-hours access."),("AWS Free Tier","Free Tier is not a support plan.")],
 "Business and above include 24/7 support by phone, chat and email.",ref="https://aws.amazon.com/premiumsupport/plans/")
Q(B,"4.3","Which professional resource helps customers design and implement solutions through AWS-certified consultants?",
 "AWS Professional Services",[("AWS Config","This tracks configuration."),("AWS Shield","This protects against DDoS."),("Amazon Rekognition","This analyses images.")],
 "Professional Services and partners help with design and delivery.")
