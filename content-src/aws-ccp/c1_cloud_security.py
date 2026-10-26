from qlib import Q
C="CCP-Cloud";S="CCP-Sec"
W="https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html"
SR="https://aws.amazon.com/compliance/shared-responsibility-model/"
# ===== 1.1 Benefits of the AWS Cloud =====
Q(C,"1.1","A start-up wants to try a new product without buying servers upfront. Which cloud benefit supports this?",
 "Trade fixed expense for variable expense",[("Own and maintain its own data centre","This is the opposite of the benefit."),("Pay for capacity in advance for three years","Cloud use does not require advance capacity purchase."),("Eliminate all security responsibilities","Security is still partly the customer's job.")],
 "Cloud lets you pay for what you use instead of making large capital purchases upfront.")
Q(C,"1.1","A retailer's website traffic jumps tenfold on a sale day, then falls back. Which cloud advantage lets resources follow demand?",
 "Elasticity",[("Fixed capacity planning","Fixed capacity cannot follow demand."),("Manual hardware procurement","Procurement is slow and not elastic."),("Single-AZ deployment","This is an availability weakness, not an elasticity benefit.")],
 "Elasticity means resources scale out and back in as demand changes.")
Q(C,"1.1","Which is one of the six advantages of cloud computing named by AWS?",
 "Go global in minutes",[("Buy hardware at wholesale prices","This is not an AWS-listed advantage."),("Guess capacity before launch","Cloud removes the need to guess."),("Run your own data centres","Cloud reduces this need.")],
 "AWS lists trading fixed for variable expense, economies of scale, no guessing capacity, speed and agility, no data centre spend, and going global in minutes.")
Q(C,"1.1","How does AWS achieve lower pay-as-you-go prices than most customers could get alone?",
 "Economies of scale from aggregating large usage",[("Hand-negotiated discounts per customer","Pricing is published, not negotiated per request."),("Using lower-quality hardware","Quality is not the source of savings."),("Shortening the exam syllabus","This is unrelated.")],
 "Aggregated usage from many customers lets AWS lower unit costs.")
Q(C,"1.1","A team needs new test environments in minutes rather than weeks. Which advantage does this show?",
 "Increased speed and agility",[("Higher capital expense","Cloud reduces capital expense."),("Longer procurement cycles","Cloud shortens procurement."),("Manual rack installation","Cloud avoids manual installation.")],
 "Provisioning on demand lets teams experiment and ship faster.")
Q(C,"1.1","Which statement describes high availability in the AWS Cloud?",
 "Workloads keep running even if one component or location fails",[("A workload runs in only one location","That creates a single point of failure."),("A workload is stopped nightly","That is not high availability."),("A workload cannot scale","That is unrelated to availability.")],
 "Using multiple AZs and redundancy keeps applications available during failures.")
Q(C,"1.1","What does it mean for a system to be fault tolerant?",
 "It continues operating correctly when a component fails",[("It never needs maintenance","Fault tolerance does not remove maintenance."),("It is cheaper than any other design","Fault tolerance usually costs more."),("It runs on a single server","One server is a single point of failure.")],
 "Fault tolerance keeps service going through failures, often with redundant components.")
Q(C,"1.1","A company no longer needs to pay for physical data centre space, power and cooling after moving to AWS. Which advantage is this?",
 "Stop spending on running data centres",[("Increase capacity guessing","Cloud removes guessing."),("Gain more physical servers","The company uses fewer physical servers."),("Reduce global reach","AWS increases reach.")],
 "AWS handles facilities, so customers focus on applications.")
Q(C,"1.1","Which term describes the ability to increase capacity automatically when demand rises and decrease it when demand falls?",
 "Elasticity",[("Durability","Durability describes data survival over time."),("Latency","Latency is delay in communication."),("Portability","Portability is moving workloads between environments.")],
 "Elasticity matches capacity to demand to avoid over- or under-provisioning.")
Q(C,"1.1","What is the main benefit of deploying an application in multiple AWS Regions?",
 "Lower latency and Regional outage resilience",[("Lower cost in every case","Multi-Region usually costs more."),("No need for backups","Backups are still needed."),("Automatic compliance with every law","Compliance still needs design and review.")],
 "Spreading workloads across Regions improves reach and resilience.")
# ===== 1.2 Design principles =====
Q(C,"1.2","Which AWS Well-Architected pillar focuses on running workloads effectively and learning from failures?",
 "Operational Excellence",[("Cost Optimization","This focuses on avoiding unneeded cost."),("Performance Efficiency","This focuses on using resources efficiently."),("Sustainability","This focuses on reducing environmental impact.")],
 "Operational Excellence covers operations, monitoring and continuous improvement.",ref=W)
Q(C,"1.2","Which pillar addresses protecting data, systems and assets?",
 "Security",[("Reliability","This covers recovering from failures."),("Cost Optimization","This covers spend."),("Operational Excellence","This covers operations.")],
 "The Security pillar covers identity, detection, data protection and incident response.",ref=W)
Q(C,"1.2","Which pillar covers the ability of a workload to recover from disruptions and meet demand?",
 "Reliability",[("Security","This covers protection."),("Sustainability","This covers environmental impact."),("Performance Efficiency","This covers efficient resource use.")],
 "Reliability covers recovery planning, change management and failure handling.",ref=W)
Q(C,"1.2","Which Well-Architected pillar was added to address environmental impact of cloud workloads?",
 "Sustainability",[("Reliability","This was original."),("Security","This was original."),("Operational Excellence","This was original.")],
 "AWS added Sustainability as the sixth pillar to minimise environmental impact.",ref=W)
Q(C,"1.2","A design principle says components should be loosely coupled. What is the benefit?",
 "One component can change or fail without bringing down the others",[("All components must be deployed together","That is tight coupling."),("Every component shares one database","That creates dependencies."),("Components cannot scale independently","Loose coupling helps independent scaling.")],
 "Loose coupling, for example through queues, improves resilience and scalability.")
Q(C,"1.2","Which design principle encourages replacing a failed server rather than repairing it by hand?",
 "Treat infrastructure as disposable",[("Never change a server","That is not the principle."),("Keep all servers permanently","That is the opposite."),("Run all services on one instance","That creates a single point of failure.")],
 "Automation and disposable resources make environments consistent and recoverable.")
Q(C,"1.2","Which AWS tool helps you review workloads against the Well-Architected Framework?",
 "AWS Well-Architected Tool",[("AWS Budgets","This tracks costs."),("AWS Snowball","This transfers data physically."),("AWS Direct Connect","This provides private network links.")],
 "The Well-Architected Tool guides reviews and suggests improvements.",ref=W)
Q(C,"1.2","Designing a system to scale by adding more instances rather than using a bigger single instance is called:",
 "Horizontal scaling",[("Vertical scaling","This increases the size of one instance."),("Cold storage","This is data archive storage."),("Provisioned throttling","This is not a standard scaling term.")],
 "Scaling out adds resources, which improves availability and elasticity.")
Q(C,"1.2","Which practice follows the Performance Efficiency pillar?",
 "Selecting resource types that match workload requirements",[("Using one size for every workload","This ignores workload differences."),("Over-provisioning to avoid reviews","This wastes resources."),("Avoiding monitoring","Monitoring supports efficiency.")],
 "Right-sizing and reviewing new options keep performance efficient.")
Q(C,"1.2","Which pillar encourages choosing the lowest cost that still meets requirements?",
 "Cost Optimization",[("Reliability","This focuses on recovery."),("Security","This focuses on protection."),("Sustainability","This focuses on environmental impact.")],
 "Cost Optimization avoids unnecessary spend and measures value.",ref=W)
# ===== 1.3 Migration =====
Q(C,"1.3","Moving an application to AWS without changing it is known as which migration strategy?",
 "Rehost (lift and shift)",[("Refactor","Refactor changes the architecture."),("Retire","Retire switches the application off."),("Repurchase","Repurchase moves to a different product.")],
 "Rehosting is the quickest approach and keeps the application as it is.")
Q(C,"1.3","Which migration strategy involves redesigning an application to use cloud-native features such as serverless?",
 "Refactor",[("Rehost","This moves the application unchanged."),("Retain","This keeps it where it is."),("Relocate","This moves virtual machines at the hypervisor level.")],
 "Refactoring modernises an application to gain agility and scale.")
Q(C,"1.3","Replacing an on-premises CRM with a software-as-a-service product is which strategy?",
 "Repurchase",[("Rehost","This moves it unchanged."),("Replatform","This makes small optimisations."),("Retain","This leaves it where it is.")],
 "Repurchase means moving to a different product, usually SaaS.")
Q(C,"1.3","Which AWS service helps move large amounts of data to AWS using a physical, ruggedised device?",
 "AWS Snowball",[("Amazon Route 53","This is DNS."),("AWS Shield","This protects against DDoS."),("Amazon Inspector","This assesses vulnerabilities.")],
 "Snow Family devices transfer data when networks are too slow or unavailable.")
Q(C,"1.3","Which AWS service helps discover on-premises servers and plan migrations by gathering utilisation data?",
 "AWS Application Discovery Service",[("AWS Config","This tracks resource configuration."),("AWS CloudTrail","This records API activity."),("AWS Artifact","This provides compliance reports.")],
 "Discovery tools collect server and dependency data to plan migrations.")
Q(C,"1.3","Which service helps migrate and replicate databases to AWS with minimal downtime?",
 "AWS Database Migration Service",[("AWS Glue","This is for data integration and ETL."),("Amazon Athena","This queries data in S3."),("AWS Batch","This runs batch computing jobs.")],
 "DMS migrates databases and can keep source and target in sync during cutover.")
Q(C,"1.3","What is the purpose of the AWS Cloud Adoption Framework?",
 "Guidance for planning cloud adoption",[("To bill customers monthly","This is done by billing services."),("To encrypt data at rest","This is done by encryption services."),("To monitor server temperature","This is not its purpose.")],
 "The AWS CAF organises guidance into perspectives such as business, people and governance.")
Q(C,"1.3","Which migration approach keeps an application on premises because it is not ready or suitable to move yet?",
 "Retain",[("Rehost","This moves it."),("Refactor","This moves and redesigns it."),("Repurchase","This replaces it.")],
 "Retaining defers the move until the application is ready.")
Q(C,"1.3","A company wants to move a 500 TB dataset and has limited bandwidth. Which approach is most practical?",
 "Use AWS Snow Family devices",[("Upload over a home internet connection","This could take very long."),("Email files in batches","This is impractical at this scale."),("Copy to USB drives and mail them to an employee","This is slow and insecure.")],
 "Physical transfer devices avoid long network transfers.")
# ===== 1.4 Cloud economics =====
Q(C,"1.4","Which describes operational expenditure (OpEx)?",
 "Paying for services as they are consumed",[("Buying servers upfront","This is capital expenditure."),("Depreciating owned hardware","This is a capital expense treatment."),("Constructing a data centre","This is capital expenditure.")],
 "Cloud services are usually OpEx because customers pay for what they use.")
Q(C,"1.4","Which cost belongs to total cost of ownership (TCO) when comparing on-premises with AWS?",
 "Power, cooling, hardware and staff costs",[("Only the monthly AWS bill","TCO includes both options' full costs."),("Only the software licence","TCO covers more than licences."),("Only network cables","TCO covers far more.")],
 "TCO compares all direct and indirect costs.")
Q(C,"1.4","Which AWS tool estimates monthly costs for a planned architecture before deployment?",
 "AWS Pricing Calculator",[("AWS Cost Explorer","This analyses past costs."),("AWS Trusted Advisor","This gives recommendations."),("AWS Budgets","This sets spending alerts.")],
 "The Pricing Calculator estimates costs for planned workloads.",ref="https://calculator.aws/")
Q(C,"1.4","Right-sizing resources helps a company primarily to:",
 "Match capacity to actual need",[("Increase idle capacity","This increases waste."),("Remove the need for monitoring","Monitoring supports right-sizing."),("Guarantee 100% uptime","Right-sizing does not guarantee that.")],
 "Right-sizing aligns resources with usage to cut cost.")
Q(C,"1.4","What is the benefit of AWS economies of scale to a customer?",
 "Lower pay-as-you-go prices over time",[("Guaranteed unlimited free usage","There is no such guarantee."),("Higher hardware cost","This is the opposite."),("Mandatory upfront contracts","These are not required.")],
 "Scale lets AWS reduce prices and pass savings on.")
Q(C,"1.4","Which statement about licensing in AWS is correct?",
 "Bring-your-own-licence is possible where terms allow",[("All licences are free in AWS","Licensing varies by software."),("AWS cannot run licensed software","It can, under various models."),("Licences never transfer","Some can, per vendor terms.")],
 "Licence-included and bring-your-own-licence options both exist.")
# ===== 2.1 Shared responsibility =====
Q(S,"2.1","Under the AWS shared responsibility model, which of the following is AWS's responsibility?",
 "Physical security of data centres",[("Managing IAM users in the customer account","Customers manage their IAM."),("Patching the guest operating system on EC2","Customers patch guest operating systems."),("Classifying customer data","Customers classify their data.")],
 "AWS is responsible for security of the cloud, including facilities and hardware.",ref=SR)
Q(S,"2.1","Which task is the customer's responsibility for an Amazon EC2 instance?",
 "Applying operating system patches",[("Replacing failed host hardware","AWS manages hardware."),("Securing the data centre perimeter","AWS manages facilities."),("Maintaining the hypervisor","AWS manages virtualisation.")],
 "For EC2, customers manage the guest OS, applications and security group rules.",ref=SR)
Q(S,"2.1","For Amazon RDS, which responsibility does AWS take over compared with running a database on EC2?",
 "Patching the database engine and operating system",[("Designing the database schema","The customer designs the schema."),("Managing database user permissions","The customer manages access."),("Deciding what data to store","The customer decides what data to store.")],
 "RDS is a managed service, so AWS handles underlying OS and engine patching.",ref=SR)
Q(S,"2.1","Who is responsible for encrypting customer data stored in an Amazon S3 bucket?",
 "The customer chooses and configures encryption options",[("AWS always encrypts with customer keys without configuration","Customers choose options."),("AWS alone is responsible","Encryption choices are shared."),("No one; encryption is not available","Encryption is available.")],
 "Security in the cloud is the customer's responsibility, including data protection choices.",ref=SR)
Q(S,"2.1","In the shared responsibility model, the phrase 'security of the cloud' refers to:",
 "Protecting the infrastructure that runs AWS services",[("Protecting customer applications","That is security in the cloud."),("Choosing strong passwords","That is a customer task."),("Configuring security groups","That is a customer task.")],
 "AWS secures hardware, software, networking and facilities.",ref=SR)
Q(S,"2.1","Which responsibility is shared between AWS and the customer?",
 "Awareness and training",[("Physical hardware replacement","This is AWS-only."),("Customer account IAM policies","This is customer-only."),("Customer application code","This is customer-only.")],
 "AWS describes patch management, configuration management and awareness and training as shared controls.",ref=SR)
Q(S,"2.1","For AWS Lambda, which item remains the customer's responsibility?",
 "Function code and its permissions",[("Operating system patching of the underlying hosts","AWS manages this for serverless."),("Physical servers","AWS manages hardware."),("The hypervisor","AWS manages virtualisation.")],
 "In serverless, customers still own code, data and access policies.",ref=SR)
Q(S,"2.1","Which security responsibility is the customer's for AWS Identity and Access Management?",
 "Creating users and policies and enabling MFA",[("Operating the IAM service infrastructure","AWS operates the service."),("Replacing IAM hardware","AWS manages hardware."),("Securing the IAM data centres","AWS manages facilities.")],
 "Customers configure who can do what in their own accounts.",ref=SR)
# ===== 2.2 Security, governance, compliance concepts =====
Q(S,"2.2","Which AWS service provides on-demand access to AWS compliance reports and agreements?",
 "AWS Artifact",[("AWS Config","This records resource configuration."),("AWS Shield","This protects against DDoS."),("Amazon Macie","This discovers sensitive data in S3.")],
 "Artifact is a portal for audit reports such as SOC and ISO, and for agreements.",ref="https://aws.amazon.com/artifact/")
Q(S,"2.2","Which service records API calls made in an AWS account for governance and auditing?",
 "AWS CloudTrail",[("Amazon CloudWatch","This collects metrics and logs."),("AWS Config","This tracks configuration changes."),("Amazon Inspector","This scans for vulnerabilities.")],
 "CloudTrail logs who did what, when and from where in your account.")
Q(S,"2.2","Which service continuously evaluates AWS resource configurations against desired settings?",
 "AWS Config",[("AWS CloudTrail","This records API calls."),("AWS KMS","This manages encryption keys."),("Amazon GuardDuty","This detects threats.")],
 "Config records resource configurations and checks them against rules.")
Q(S,"2.2","Which service uses encryption keys that customers can control to protect data across many AWS services?",
 "AWS Key Management Service",[("AWS Artifact","This provides reports."),("AWS Shield","This protects against DDoS."),("Amazon Route 53","This is DNS.")],
 "KMS creates and manages cryptographic keys and integrates with many services.")
Q(S,"2.2","Which type of encryption protects data while it moves between a client and an AWS service?",
 "Encryption in transit",[("Encryption at rest","This protects stored data."),("Data masking","This hides values for display."),("Tokenisation","This substitutes values.")],
 "TLS protects data in transit.")
Q(S,"2.2","Which AWS service helps discover and protect sensitive data such as personal information in Amazon S3?",
 "Amazon Macie",[("Amazon Inspector","This scans workloads for vulnerabilities."),("AWS WAF","This filters web requests."),("Amazon Detective","This investigates findings.")],
 "Macie uses machine learning and pattern matching to find sensitive data.")
Q(S,"2.2","Which service provides managed threat detection by analysing logs such as CloudTrail and VPC Flow Logs?",
 "Amazon GuardDuty",[("AWS Artifact","This provides compliance documents."),("AWS Organizations","This manages multiple accounts."),("AWS Cost Explorer","This shows costs.")],
 "GuardDuty identifies suspicious activity without agents.")
Q(S,"2.2","Which compliance programme does AWS typically cover with downloadable audit reports in Artifact?",
 "SOC reports",[("Company payroll records","These are not provided."),("Customer application logs","These are not provided."),("Competitor audit results","These are not provided.")],
 "AWS publishes third-party audit reports such as SOC 1, SOC 2 and ISO certifications.")
Q(S,"2.2","What is the purpose of AWS Organizations service control policies (SCPs)?",
 "Set maximum permissions for accounts in an organisation",[("Grant permissions directly to users","SCPs do not grant permissions."),("Encrypt S3 buckets","SCPs do not encrypt."),("Monitor network traffic","SCPs do not monitor traffic.")],
 "SCPs define guardrails limiting what accounts and their identities can do.")
Q(S,"2.2","Which practice helps meet governance requirements across many AWS accounts?",
 "Using AWS Organizations to manage accounts centrally",[("Sharing one root password across teams","This is insecure."),("Disabling logging","This removes visibility."),("Giving every user administrator rights","This violates least privilege.")],
 "Organizations provides central policy, billing and account management.")
# ===== 2.3 Access management =====
Q(S,"2.3","Which AWS account user has full access to all resources and should be used only for a few tasks?",
 "Root user",[("IAM group","A group is a collection of IAM users."),("IAM role","A role grants temporary permissions."),("Federated user","A federated user signs in through an external identity provider.")],
 "Protect the root user with MFA and avoid daily use.",ref="https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html")
Q(S,"2.3","What is the best practice for granting permissions to users in IAM?",
 "Grant least privilege",[("Attach administrator access to everyone","This is excessive."),("Share one set of keys","This removes accountability."),("Use the root user for daily work","The root user should be avoided.")],
 "Give only the permissions required to perform a task.",ref="https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html")
Q(S,"2.3","Which IAM entity provides temporary credentials that an application or service can assume?",
 "IAM role",[("IAM user","A user has long-term credentials."),("IAM group","A group has no credentials."),("Root account email","This is not an IAM entity.")],
 "Roles avoid long-term keys by issuing temporary credentials.")
Q(S,"2.3","Which IAM feature adds a second verification factor when signing in?",
 "Multi-factor authentication",[("Access key rotation","This changes keys."),("Password hashing","This stores passwords."),("Service control policy","This sets account guardrails.")],
 "MFA reduces the risk of compromised passwords.")
Q(S,"2.3","An EC2 instance needs to read objects from an S3 bucket without storing access keys on the instance. What should be used?",
 "An IAM role attached to the instance",[("An access key embedded in the code","This is insecure."),("The root user credentials","This is excessive and insecure."),("A shared password in a text file","This is insecure.")],
 "Instance profiles supply temporary credentials automatically.")
Q(S,"2.3","Which document defines permissions in IAM?",
 "Policy",[("Bucket","A bucket stores objects."),("Snapshot","A snapshot is a storage backup."),("Alias","An alias is an alternative name.")],
 "IAM policies are JSON documents that allow or deny actions on resources.")
Q(S,"2.3","Which service lets employees sign in once with corporate credentials to access multiple AWS accounts?",
 "AWS IAM Identity Center",[("Amazon Route 53","This is DNS."),("AWS Direct Connect","This provides dedicated connectivity."),("Amazon SQS","This is a message queue.")],
 "IAM Identity Center provides single sign-on across accounts and applications.")
Q(S,"2.3","Which service helps users and applications sign up and sign in to web or mobile apps?",
 "Amazon Cognito",[("AWS Config","This tracks configuration."),("AWS KMS","This manages keys."),("Amazon Inspector","This scans for vulnerabilities.")],
 "Cognito provides customer identity management, including sign-in and federation.")
Q(S,"2.3","An administrator wants to know which IAM users have not used their access keys recently. Which feature helps?",
 "IAM credential report",[("AWS Pricing Calculator","This estimates cost."),("AWS Snowball","This transfers data."),("AWS Direct Connect","This provides connectivity.")],
 "The credential report lists users and the status and age of their credentials.")
Q(S,"2.3","What is the benefit of using IAM groups?",
 "Permissions can be managed for many users at once",[("Groups can sign in on their own","Groups cannot sign in."),("Groups bypass policy checks","Policies still apply."),("Groups replace MFA","Groups do not replace MFA.")],
 "Attach policies to a group so members inherit the permissions.")
# ===== 2.4 Security components and resources =====
Q(S,"2.4","Which AWS service protects applications from common web exploits such as SQL injection and cross-site scripting?",
 "AWS WAF",[("AWS Shield","This protects against DDoS."),("AWS KMS","This manages keys."),("Amazon Macie","This finds sensitive data.")],
 "AWS WAF filters HTTP and HTTPS requests with rules.")
Q(S,"2.4","Which service provides managed protection against distributed denial of service attacks?",
 "AWS Shield",[("AWS WAF","This filters web requests."),("AWS Artifact","This provides reports."),("Amazon Cognito","This manages sign-in.")],
 "Shield Standard is on by default; Shield Advanced adds extra protection and support.")
Q(S,"2.4","Which AWS service automatically assesses EC2 instances and container images for software vulnerabilities?",
 "Amazon Inspector",[("Amazon GuardDuty","This detects threats from logs."),("AWS Config","This checks configurations."),("AWS CloudTrail","This records API calls.")],
 "Inspector scans for known vulnerabilities and unintended network exposure.")
Q(S,"2.4","Which feature acts as a virtual firewall at the instance level in a VPC?",
 "Security group",[("Network ACL","This acts at the subnet level."),("Route table","This directs traffic."),("Internet gateway","This connects a VPC to the internet.")],
 "Security groups are stateful and allow traffic that matches rules.")
Q(S,"2.4","Which statement about network ACLs is correct?",
 "They are stateless and apply at the subnet level",[("They are stateful","Security groups are stateful."),("They apply to individual instances only","They apply to subnets."),("They store encryption keys","They do not store keys.")],
 "Network ACLs evaluate inbound and outbound rules separately.")
Q(S,"2.4","Which service provides a central place to review security findings from multiple AWS security services?",
 "AWS Security Hub",[("AWS Snowball","This transfers data."),("AWS Budgets","This sets cost alerts."),("Amazon SES","This sends email.")],
 "Security Hub aggregates and prioritises findings and checks against standards.")
Q(S,"2.4","Which service helps you securely store and rotate database credentials and API keys?",
 "AWS Secrets Manager",[("Amazon S3 Glacier","This stores archives."),("Amazon CloudFront","This is a CDN."),("AWS Snowmobile","This transfers data by truck.")],
 "Secrets Manager stores secrets and can rotate them automatically.")
Q(S,"2.4","Which service investigates and visualises security findings to find their root cause?",
 "Amazon Detective",[("AWS Shield","This protects against DDoS."),("AWS WAF","This filters web traffic."),("AWS Budgets","This tracks cost.")],
 "Detective analyses logs to help trace the cause of findings.")
Q(S,"2.4","Which AWS Support resource gives checks across cost optimisation, security, fault tolerance and performance?",
 "AWS Trusted Advisor",[("AWS Artifact","This provides audit reports."),("Amazon Athena","This queries data."),("AWS Batch","This runs batch jobs.")],
 "Trusted Advisor inspects the account and recommends improvements.")
Q(S,"2.4","Which service provides hardware-based key storage that customers control with dedicated single-tenant hardware?",
 "AWS CloudHSM",[("AWS Shield","This protects against DDoS."),("Amazon Macie","This finds sensitive data."),("AWS Artifact","This provides reports.")],
 "CloudHSM gives customers dedicated hardware security modules.")
Q(S,"2.4","Which feature encrypts data at rest for Amazon EBS volumes?",
 "EBS encryption using AWS KMS keys",[("Security group rules","These control network traffic."),("Route table entries","These direct traffic."),("An internet gateway","This connects a VPC to the internet.")],
 "EBS encryption protects volumes, snapshots and data moving between instance and volume.")
