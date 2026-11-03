"""AWS Developer Associate scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
D="DVA-Dev";S1="DVA-Sec";P="DVA-Dep";O="DVA-Opt"
S(D,"1.1","A Lambda function is invoked by many events and occasionally fails. The team wants failed events captured for later analysis. Which feature is BEST?",
 "A dead-letter queue",["Increasing the memory only|It does not capture failures.","Disabling retries|It loses events.","A larger timeout only|It does not store failures."],
 "Dead-letter queues hold events that could not be processed.")
S(D,"1.2","An application stores user sessions with millisecond access and automatic expiry. Which service fits BEST?",
 "Amazon DynamoDB with TTL",["Amazon Glacier|It is slow archival.","Amazon RDS for batch|It is heavier.","Amazon EBS snapshots|They are backups."],
 "DynamoDB supports fast key-value access and TTL expiry.")
S(D,"1.3","A producer and consumer should run independently, with the consumer reading at its own pace. Which service decouples them BEST?",
 "Amazon SQS",["Amazon CloudFront|It caches content.","AWS Direct Connect|It provides a private link.","Amazon Rekognition|It analyses images."],
 "Queues decouple producers from consumers.")
S(S1,"2.1","A mobile app needs users to sign in with social providers and receive temporary AWS credentials. Which service is MOST suitable?",
 "Amazon Cognito",["AWS Shield|It protects against DDoS.","AWS Artifact|It provides reports.","Amazon Inspector|It scans for vulnerabilities."],
 "Cognito provides user pools and identity federation.")
S(S1,"2.2","An application must store a database password and rotate it automatically. Which service is BEST?",
 "AWS Secrets Manager",["An environment variable in the code repository|It exposes the secret.","A plain text file on S3|It is insecure.","AWS CloudTrail|It logs activity."],
 "Secrets Manager stores and rotates secrets.")
S(S1,"2.3","Data in an S3 bucket must be encrypted with keys the company controls and audit usage. Which option fits BEST?",
 "SSE-KMS with a customer managed key",["No encryption with a private bucket|Data is unencrypted at rest.","Base64 encoding|It is not encryption.","Client-side compression|It is not encryption."],
 "KMS keys provide controlled, auditable encryption.")
S(P,"3.1","A team wants every code commit to be built and tested automatically and deployed through stages. Which approach is BEST?",
 "A CI/CD pipeline with CodePipeline",["Manual builds on a laptop|They are inconsistent.","Emailing the zip file|It is error-prone.","Copying files through the console|It is not automated."],
 "Pipelines automate build, test and deployment.")
S(P,"3.2","A Lambda deployment should shift traffic gradually and roll back if errors rise. Which feature should be used?",
 "Alias traffic shifting with CodeDeploy",["Deploying straight to all users|There is no gradual shift.","Deleting the old version|There is no rollback.","Increasing the timeout|It does not manage releases."],
 "Gradual traffic shifting limits the blast radius.")
S(O,"4.1","A function is slow because it reads the same data repeatedly. Which change would help MOST?",
 "Add a cache such as ElastiCache or DAX",["Increase the number of IAM roles|It does not speed reads.","Disable logging|It does not help the root cause.","Use a smaller instance|It reduces capacity."],
 "Caching avoids repeated reads from the data store.")
S(O,"4.2","A team needs to trace a request across several microservices to find where latency occurs. Which service is BEST?",
 "AWS X-Ray",["AWS Config|It records configuration.","AWS Artifact|It provides reports.","Amazon Macie|It finds sensitive data."],
 "X-Ray traces requests through distributed applications.")
