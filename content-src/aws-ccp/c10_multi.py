"""AWS CCP multi-response (choose TWO; exact match). Original. Wrong options are 'text|reason'."""
from qlib import M
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
L="CCP-Cloud";E="CCP-Sec";T="CCP-Tech";B="CCP-Bill"
X(L,"1.1","Which TWO are benefits of using the AWS Cloud? Select TWO.",
 ["Pay only for the resources you use","Scale capacity up or down with demand"],["Buy and own all hardware upfront|This is the on-premises model.","Fixed capacity that never changes|The cloud is elastic.","Manage the physical data centres yourself|AWS manages them."],
 "Pay-as-you-go pricing and elasticity are core cloud benefits.")
X(E,"2.1","Under the AWS shared responsibility model, which TWO are the customer's responsibility? Select TWO.",
 ["Managing IAM users and permissions","Patching the guest operating system on EC2"],["Physical security of AWS data centres|AWS is responsible.","Maintaining the hypervisor|AWS is responsible.","Replacing failed hardware in AWS facilities|AWS is responsible."],
 "Customers secure what they run and who can access it.")
X(E,"2.3","A company wants to protect a public web application. Which TWO services help? Select TWO.",
 ["AWS WAF","AWS Shield"],["AWS Artifact|It provides compliance reports.","AWS Budgets|It tracks costs.","Amazon Rekognition|It analyses images."],
 "WAF filters web attacks and Shield protects against DDoS.")
X(T,"3.2","Which TWO statements about AWS global infrastructure are correct? Select TWO.",
 ["A Region contains multiple Availability Zones","Edge locations are used by CloudFront to cache content"],["An Availability Zone is a single server rack|It is one or more data centres.","All Regions share a single data centre|Regions are separate.","A Region always has exactly one Availability Zone|Regions have multiple zones."],
 "Regions contain several zones, and edge locations cache content near users.")
X(T,"3.6","A company needs low-cost storage for long-term backups. Which TWO S3 storage classes are designed for archival data? Select TWO.",
 ["S3 Glacier Flexible Retrieval","S3 Glacier Deep Archive"],["S3 Standard|It is for frequently accessed data.","S3 Express One Zone|It is for very frequent access.","Amazon EBS gp3|It is block storage for instances."],
 "Glacier classes are built for rarely accessed archives.")
X(B,"4.1","Which TWO pricing models can reduce EC2 cost compared with on-demand for suitable workloads? Select TWO.",
 ["Savings Plans for steady usage","Spot Instances for interruptible work"],["Paying monthly with no commitment|It is the on-demand price.","Dedicated Hosts for the lowest price|They usually cost more.","Using larger instances only|It does not reduce price per unit."],
 "Commitments and spare capacity both lower price for the right workloads.")
X(E,"2.2","A security review recommends improvements for the AWS account root user. Select TWO.",
 ["Enable multi-factor authentication","Avoid using the root user for daily tasks"],["Share the root password with administrators|It removes accountability.","Create access keys for the root user|They should be avoided.","Disable CloudTrail|It reduces visibility."],
 "Protect root with MFA and use it only when required.")
X(B,"4.2","A company has many AWS accounts. Which TWO features of AWS Organizations help? Select TWO.",
 ["Consolidated billing","Service control policies"],["Per-account hardware purchases|AWS is a service.","Direct access to AWS data centres|It is not offered.","Free unlimited support plans|Support is separate."],
 "Organizations provides one bill and central guardrails.")
