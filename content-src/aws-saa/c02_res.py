from qlib import Q,Facts
R="SAA-Res"
DEC=[("Amazon SQS","Managed message queue for decoupling components"),("SQS standard queue","At-least-once delivery with best-effort ordering"),("SQS FIFO queue","Exactly-once processing with strict ordering"),("Dead-letter queue","Holds messages that could not be processed successfully"),("Visibility timeout","Hides a message from other consumers while it is processed"),("Long polling","Reduces empty responses by waiting for messages"),("Amazon SNS","Pub/sub service that pushes messages to many subscribers"),("SNS fan-out","One SNS topic delivering to multiple SQS queues"),("Amazon EventBridge","Serverless event bus routing events between services and SaaS"),("AWS Step Functions","Orchestrates workflows of serverless steps"),("Amazon API Gateway","Managed service for creating and securing APIs"),("AWS Lambda","Runs code in response to events without servers"),("Lambda concurrency","Number of simultaneous executions of a function"),("Amazon MQ","Managed ActiveMQ and RabbitMQ brokers for migrations"),("AWS AppSync","Managed GraphQL service"),("Elastic Load Balancing","Distributes traffic across targets"),("Application Load Balancer","Layer 7 load balancer with path and host routing"),("Network Load Balancer","Layer 4 load balancer for extreme performance and static IPs"),("Gateway Load Balancer","Deploys and scales third-party virtual appliances"),("EC2 Auto Scaling","Adds or removes instances based on policies"),("Target tracking scaling","Keeps a metric such as CPU near a target value"),("Scheduled scaling","Scales at predictable times"),("Stateless application","Stores no session data on the server so any instance can serve any request"),("Microservices","Small independently deployable services"),("AWS Fargate","Serverless compute for containers"),("Amazon ECS","Container orchestration service from AWS"),("Amazon EKS","Managed Kubernetes service"),("Amazon Elastic File System","Shared NFS file system for many instances")]
Facts(R,"2.1",DEC,"What is '{a}'?","Which AWS decoupling or scaling item is described as: {b}?",why="{a}: {b}.")
HA=[("Multi-AZ deployment","Standby in another Availability Zone with automatic failover"),("RDS read replica","Asynchronous copy for read scaling and cross-region use"),("Aurora global database","Replicates across regions with low-latency reads"),("Route 53 failover routing","Sends traffic to a standby when the primary fails health checks"),("Route 53 latency routing","Sends users to the region with lowest latency"),("Route 53 weighted routing","Splits traffic by assigned proportions"),("Route 53 geolocation routing","Routes based on the user's location"),("Route 53 health check","Monitors endpoint health for DNS failover"),("Backup and restore","Cheapest DR strategy with the longest recovery time"),("Pilot light","Minimal core always running, scaled up during a disaster"),("Warm standby","Scaled-down full copy running continuously"),("Multi-site active-active","Full capacity in several regions at once"),("Recovery time objective","Maximum acceptable time to restore service"),("Recovery point objective","Maximum acceptable data loss measured in time"),("Cross-region replication","Copies S3 objects to a bucket in another region"),("AWS Elastic Disaster Recovery","Replicates servers for fast recovery"),("EBS snapshot","Point-in-time backup of a volume stored in S3"),("Amazon Data Lifecycle Manager","Automates EBS snapshot creation and retention"),("DynamoDB global tables","Multi-region, multi-active replication"),("S3 durability","Designed for 99.999999999 percent durability"),("Availability Zone","One or more discrete datacenters in a region"),("Region","Geographic area containing multiple Availability Zones"),("Elastic IP","Static IPv4 address that can be remapped to another instance"),("Placement group spread","Places instances on distinct hardware to reduce correlated failure"),("Chaos engineering","Deliberately injecting failure to test resilience"),("Aurora Multi-AZ","Storage replicated six ways across three AZs"),("Self-healing","Automatic replacement of failed components"),("Health check grace period","Time before Auto Scaling checks a new instance"),("Connection draining","Lets in-flight requests finish before deregistering targets")]
Facts(R,"2.2",HA,"What does '{a}' mean in AWS?","Which resilience concept is described as: {b}?",why="{a}: {b}.")
Q(R,"2.1","An order system's web tier is overwhelmed when traffic spikes, and processing servers lose orders when they crash. How can the architecture be decoupled?",
 "Place orders in an SQS queue that workers consume",[("Make the web servers larger","It doesn't remove coupling."),("Call processing servers directly from the web tier","This keeps the tight coupling."),("Store orders in instance memory","Orders would be lost on crash.")],
 "A queue buffers work and survives worker failures.")
Q(R,"2.1","One event must trigger an email, an inventory update and an analytics job independently. Which pattern fits?",
 "SNS topic fanning out to multiple SQS queues",[("A single SQS queue read by all consumers","Each message goes to one consumer."),("A cron job on one instance","It creates a single point of failure."),("Direct calls between services in sequence","It couples the services.")],
 "SNS fan-out delivers to many subscribers.")
Q(R,"2.1","A workflow with several steps, retries and human approval must run serverlessly. Which service orchestrates this?",
 "AWS Step Functions",[("Amazon SQS","It's a queue."),("AWS Config","It records configuration."),("Amazon Route 53","It handles DNS.")],
 "Step Functions coordinates multi-step workflows.")
Q(R,"2.1","Messages that fail processing repeatedly in a queue should be set aside for analysis. What is used?",
 "Dead-letter queue",[("Visibility timeout","It hides messages temporarily."),("Long polling","It reduces empty receives."),("FIFO group ID","It orders messages.")],
 "DLQs capture failed messages.")
Q(R,"2.1","An application needs strict ordering of messages and no duplicates. Which queue type should be used?",
 "SQS FIFO queue",[("SQS standard queue","Ordering is best effort."),("SNS standard topic","It does not guarantee ordering."),("Kinesis with no partition key","Ordering isn't ensured across shards.")],
 "FIFO queues preserve order and deduplicate.")
Q(R,"2.1","A web app needs session data to survive instance replacement behind a load balancer. How should sessions be handled?",
 "Store sessions in ElastiCache or DynamoDB",[("Store sessions in instance memory with sticky sessions only","Instance loss loses sessions."),("Store sessions on local instance store","It is ephemeral."),("Disable the load balancer","It removes resilience.")],
 "Externalizing state makes the tier stateless.")
Q(R,"2.1","HTTP traffic must be routed to different target groups based on URL path. Which load balancer should be selected?",
 "Application Load Balancer",[("Network Load Balancer","It routes at layer 4."),("Classic Load Balancer","It lacks advanced path routing."),("Gateway Load Balancer","It's for appliances.")],
 "ALB supports path- and host-based routing.")
Q(R,"2.1","A game needs ultra-low latency TCP load balancing with static IP addresses. Which load balancer fits?",
 "Network Load Balancer",[("Application Load Balancer","It does not provide static IPs by default."),("Classic Load Balancer","It's a legacy type."),("Amazon CloudFront","It's a CDN.")],
 "NLB works at layer 4 with static IPs.")
Q(R,"2.1","A company wants to run containers without managing servers or clusters. Which launch type fits?",
 "AWS Fargate",[("EC2 launch type","The customer manages instances."),("Dedicated Hosts","They are physical servers."),("Lightsail only","It's a simplified VPS offering.")],
 "Fargate is serverless compute for containers.")
Q(R,"2.1","Traffic is predictable every weekday at 9:00 and needs more capacity beforehand. Which Auto Scaling policy fits?",
 "Scheduled scaling",[("Target tracking only","It reacts after load increases."),("Manual scaling each day","It's error-prone."),("Step scaling with no schedule","It reacts to alarms only.")],
 "Scheduled actions anticipate predictable demand.")
Q(R,"2.2","A relational database must automatically fail over within minutes if an Availability Zone is lost. What should be enabled?",
 "RDS Multi-AZ deployment",[("A read replica in the same AZ","It doesn't protect against AZ loss."),("A larger instance class","Size does not provide failover."),("Daily snapshots only","Restore takes longer.")],
 "Multi-AZ provides a synchronous standby.")
Q(R,"2.2","A critical app needs an RTO and RPO of seconds and can pay for double the capacity across two regions. Which DR strategy?",
 "Multi-site active-active",[("Backup and restore","It takes hours."),("Pilot light","It takes longer to scale."),("Cold standby","It takes time to start.")],
 "Active-active gives the fastest recovery.")
Q(R,"2.2","A company wants a low-cost DR approach where critical components run minimally and are scaled up during failover. Which strategy?",
 "Pilot light",[("Multi-site active-active","It's the most expensive."),("Backup and restore","Nothing is running."),("Warm standby","A full scaled-down copy is running.")],
 "Pilot light keeps only the core running.")
Q(R,"2.2","Users worldwide should be directed to the region with the lowest network latency. Which Route 53 policy?",
 "Latency-based routing",[("Weighted routing","It splits by proportions."),("Failover routing","It handles outages."),("Simple routing","It returns one value.")],
 "Latency routing picks the fastest region.")
Q(R,"2.2","The primary website fails health checks and users must be sent automatically to a static maintenance page in S3. Which routing policy?",
 "Failover routing with a health check",[("Weighted routing at 50 percent","It sends traffic regardless of health."),("Geolocation routing","It routes by user location."),("Multivalue answer without health checks","It doesn't fail over cleanly.")],
 "Failover routing uses health checks to switch.")
Q(R,"2.2","Which option best protects an S3 bucket's data against the loss of an entire region?",
 "Cross-region replication to another bucket",[("Enabling versioning only","It remains in one region."),("A lifecycle rule to Glacier","It stays in the same region."),("Transfer Acceleration","It speeds uploads.")],
 "CRR copies objects to another region.")
Q(R,"2.2","An application running on a single EC2 instance in one AZ must become highly available. What is the best first step?",
 "Run instances in multiple AZs in an Auto Scaling group behind a load balancer",[("Increase the instance size and keep one instance","One instance remains a single point of failure."),("Attach a larger EBS volume to the instance","Storage size does not add redundancy."),("Associate an Elastic IP with the one instance","The single instance is still a single point of failure.")],
 "Spread across AZs with auto scaling and an ELB.")
Q(R,"2.2","What is the durability design goal of Amazon S3 Standard?",
 "99.999999999 percent (11 nines)",[("99.9 percent","That's an availability-level figure."),("99.99 percent","Much lower than S3 durability."),("100 percent","No service guarantees 100 percent.")],
 "S3 is designed for eleven nines of durability.")
