"""AWS CCP long scenarios (round 2): multi-sentence business situations. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
L="CCP-Cloud";E="CCP-Sec";T="CCP-Tech";B="CCP-Bill"
S(L,"1.1","A media company streams a live sports event once a month. Traffic is tiny on most days but increases a hundredfold during the event. Management wants to avoid paying for unused servers the rest of the month. Which approach BEST fits?",
 "Use Auto Scaling so capacity grows for the event and shrinks afterwards",["Buy enough servers for peak traffic and keep them running|Most of the capacity sits idle.","Use a single small server and accept outages|The event would fail.","Move all viewers to email newsletters|It does not meet the business need."],
 "Elasticity matches capacity to demand and avoids paying for idle servers.")
S(L,"1.3","A bank wants to move a hundred applications to AWS. Leaders worry about people, skills and governance, not only technology. Which AWS resource is designed to help plan this organisational change?",
 "The AWS Cloud Adoption Framework",["AWS Trusted Advisor|It checks resource configuration.","Amazon Inspector|It scans for vulnerabilities.","AWS Direct Connect|It provides network links."],
 "The Cloud Adoption Framework guides business, people, governance and technical change.")
S(E,"2.1","A company hosts a web application on EC2 and stores data in Amazon RDS. An auditor asks which tasks AWS handles and which the company handles. Which pair is CORRECT?",
 "AWS secures the data centres, and the company manages the guest OS patching and its data access rules",["AWS patches the guest OS and the company secures the data centres|Responsibilities are reversed.","The company secures the physical hardware and AWS manages its users|Responsibilities are mixed up.","AWS manages everything, including the company's IAM users|Customers manage their own users."],
 "AWS secures the cloud infrastructure; customers secure what they run in it.")
S(E,"2.2","A development team shares one set of IAM access keys among five people to save time. A security review flags this. What is the BEST improvement?",
 "Create an IAM user or role for each person with only the permissions needed",["Keep sharing the keys but change them monthly|Accountability is still missing.","Give all five people the root user password|Root has full access.","Store the keys in a public repository|It exposes them."],
 "Individual identities with least privilege give accountability and reduce risk.")
S(E,"2.3","A company must prove to customers that its AWS environment meets industry compliance standards. The auditor asks for AWS's own audit reports and certifications. Where should the company get them?",
 "AWS Artifact",["AWS Budgets|It tracks costs.","Amazon CloudFront|It delivers content.","AWS Lambda|It runs code."],
 "Artifact provides on-demand compliance reports.")
S(T,"3.2","A company's customers are in Europe, Asia and North America. Pages load slowly for distant users, and the company wants lower latency and some protection against traffic spikes. Which approach BEST helps?",
 "Serve content through Amazon CloudFront edge locations",["Move all servers into one Availability Zone|Latency would not improve.","Use larger EC2 instances only|Distance remains the problem.","Add an extra Region without any routing|Users would not reach it automatically."],
 "Edge caching reduces latency for distributed users.")
S(T,"3.4","A game developer needs a database that stores player profiles with millisecond response times and scales automatically during launch week. The team does not want to manage servers. Which service BEST fits?",
 "Amazon DynamoDB",["Amazon RDS on a single instance|It requires sizing and management.","Amazon Redshift|It is for analytics.","Amazon S3 Glacier|It is archival storage."],
 "DynamoDB is a serverless NoSQL database with consistent low latency.")
S(T,"3.6","A hospital archives medical images that must be kept for seven years. They are rarely accessed, but when needed they can be retrieved within hours. The hospital wants the lowest storage cost. Which choice BEST fits?",
 "An S3 Glacier archive storage class",["S3 Standard for all images|It costs more for rarely accessed data.","An EBS volume attached to a large instance|It costs more and is not archival.","Instance store on a server|It is temporary."],
 "Glacier classes give the lowest cost for long-term archives with slower retrieval.")
S(T,"3.3","A company runs a nightly report that takes ten minutes and runs only when a file is uploaded. It does not want to manage or pay for servers between uploads. Which service BEST fits?",
 "AWS Lambda triggered by the upload",["A permanent EC2 instance|It costs money while idle.","An on-premises server|It requires hardware.","Amazon RDS Multi-AZ|It is a database."],
 "Lambda runs on events and bills only for execution time.")
S(B,"4.1","A company has a steady database workload that will run for the next three years. Its finance team wants the lowest price and can commit. Which option BEST reduces cost?",
 "Reserved Instances or a Savings Plan with a long commitment",["On-demand Instances with no commitment|They cost the most for steady use.","Spot Instances for the database|They can be interrupted.","Dedicated Hosts without a plan|They cost more."],
 "Commitments provide significant discounts for predictable workloads.")
S(B,"4.2","A company has separate AWS accounts for each team. Finance wants one invoice, shared volume discounts and a way to block certain services across all accounts. Which service BEST provides this?",
 "AWS Organizations",["AWS Artifact|It provides reports.","AWS Trusted Advisor|It provides recommendations.","Amazon CloudWatch|It monitors metrics."],
 "Organizations offers consolidated billing and service control policies.")
S(B,"4.3","A start-up runs production workloads and needs a response within one hour for urgent issues, with 24/7 access to cloud support engineers. It does not need a dedicated technical account manager. Which plan fits BEST?",
 "AWS Business Support",["AWS Basic Support|It has no technical support.","AWS Developer Support|It is for non-production use.","AWS Free Tier|It is not a support plan."],
 "Business Support provides 24/7 engineers with one-hour response for urgent production issues.")
