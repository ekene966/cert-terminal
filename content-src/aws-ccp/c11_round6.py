"""AWS CCP round 6: multi-response and scenarios. Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
L="CCP-Cloud";E="CCP-Sec";T="CCP-Tech";B="CCP-Bill"
X(T,"3.3","A company wants to run code without managing servers. Which TWO services are serverless compute options? Select TWO.",
 ["AWS Lambda","AWS Fargate"],["Amazon EC2|You manage the instances.","Amazon Lightsail|It provides virtual servers.","AWS Direct Connect|It is a network connection."],
 "Lambda and Fargate remove server management for the user.")
X(T,"3.4","Which TWO are managed database services on AWS? Select TWO.",
 ["Amazon RDS","Amazon DynamoDB"],["Amazon S3 Glacier|It is archive storage.","AWS Snowball|It moves data offline.","Amazon Route 53|It provides DNS."],
 "RDS and DynamoDB are managed database services.")
X(E,"2.3","A company wants better visibility into account activity and threats. Which TWO services help? Select TWO.",
 ["AWS CloudTrail","Amazon GuardDuty"],["Amazon Polly|It converts text to speech.","AWS Snowmobile|It moves data physically.","Amazon Lex|It builds chatbots."],
 "CloudTrail records API activity and GuardDuty detects threats.")
X(B,"4.3","Which TWO are included with AWS Basic Support? Select TWO.",
 ["Customer service for account and billing questions","Access to the AWS Health Dashboard"],["24/7 access to cloud support engineers|It requires a paid plan.","A designated technical account manager|It requires Enterprise Support.","Architecture reviews by AWS experts|It requires a paid plan."],
 "Basic Support covers account and billing help and service health information.")
X(L,"1.2","Which TWO are pillars of the AWS Well-Architected Framework? Select TWO.",
 ["Security","Cost optimisation"],["Marketing|It is not a pillar.","Hardware ownership|It is not a pillar.","Office design|It is not a pillar."],
 "Security and cost optimisation are among the six pillars.")
X(T,"3.6","Which TWO are block or file storage services for use with EC2 instances? Select TWO.",
 ["Amazon EBS","Amazon EFS"],["Amazon CloudFront|It is a content delivery network.","AWS Lambda|It runs code.","Amazon Route 53|It provides DNS."],
 "EBS provides block storage and EFS provides shared file storage.")
S(L,"1.1","A company runs a payroll system that is busy only on two days each month. It wants high availability but wants to avoid paying for unused capacity. Which design BEST fits?",
 "Auto Scaling with a baseline and scale-out for the two peak days",["A fixed fleet sized for peak all month|Most capacity sits idle.","One small server and manual restarts|It is not highly available.","A weekly paper process|It does not meet the need."],
 "Auto Scaling matches capacity to demand while keeping a baseline for availability.")
S(E,"2.2","A company wants an application on EC2 to call other AWS services without storing credentials on the server. Which approach is BEST?",
 "Attach an IAM role to the instance",["Put the access keys in the source code|They could leak.","Use the root user keys|Root should not be used.","Share one user's keys across servers|It lacks accountability."],
 "Roles provide temporary credentials to services.")
S(T,"3.2","A company needs to deliver video quickly to customers in many countries and wants to keep origin load low. Which combination is BEST?",
 "S3 as the origin with CloudFront caching at edge locations",["A single EC2 server in one Region|Distant users stay slow.","A Direct Connect link to each customer|It is not for public delivery.","An RDS read replica per country|It is a database feature."],
 "CloudFront caches content close to users and reduces origin traffic.")
S(B,"4.1","A development team runs short, unpredictable test jobs for a few hours and can restart them if interrupted. Which pricing choice is MOST cost-effective?",
 "Spot Instances",["Three-year Reserved Instances|They are for steady use.","Dedicated Hosts|They cost more.","On-demand only with no discounts|They cost more."],
 "Spot gives deep discounts for interruptible work.")
S(E,"2.1","A company stores data in Amazon S3. A new employee asks who is responsible for deciding which users can read the data. What is the BEST answer?",
 "The customer, using IAM and bucket policies",["AWS, because S3 is managed|AWS manages the service, not your access rules.","The data centre's security staff|They secure facilities.","The employee who created the bucket automatically|Access is set by policy, not by creator."],
 "Customers define access to their own data.")
S(T,"3.8","A company wants to decouple an order-processing system so spikes in orders do not overload the back end. Which service BEST fits?",
 "Amazon SQS",["Amazon Route 53|It provides DNS.","AWS Shield|It protects against DDoS.","Amazon Macie|It finds sensitive data."],
 "Queues buffer work so consumers process at their own pace.")
S(L,"1.3","A company plans a large migration and wants help assessing readiness across business, people, governance and technology perspectives. Which AWS resource fits BEST?",
 "The AWS Cloud Adoption Framework",["AWS Free Tier|It is a pricing offer.","AWS Trusted Advisor|It checks resources.","Amazon CloudFront|It delivers content."],
 "The CAF guides organisational readiness and change.")
X(B,"4.2","A finance team wants to see costs by project tag and get alerts when spend passes a limit. Which TWO tools help? Select TWO.",
 ["AWS Cost Explorer","AWS Budgets"],["AWS Shield|It protects against DDoS.","Amazon Polly|It converts text to speech.","AWS Artifact|It provides compliance reports."],
 "Cost Explorer analyses spend and Budgets alerts on thresholds.")
