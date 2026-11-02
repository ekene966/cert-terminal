"""Fill thin AWS DVA objective 3.3 (automate deployment testing). Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
D="DVA-Dep"
S(D,"3.3","A team wants unit tests to run automatically on every commit in AWS. Which service runs the build and tests?",
 "AWS CodeBuild",["AWS CodeCommit|Stores the repository.","AWS CodeDeploy|Deploys builds.","Amazon CloudFront|Delivers content."],
 "CodeBuild compiles and runs tests.")
S(D,"3.3","A CodeBuild project fails because it cannot find its build instructions in the repository root. Which file does it look for?",
 "buildspec.yml",["appspec.yml|Used by CodeDeploy.","template.yaml|Used by SAM or CloudFormation.","Dockerfile|Builds a container image."],
 "buildspec defines build phases.")
S(D,"3.3","Which AWS service orchestrates source, build, test and deploy stages?",
 "AWS CodePipeline",["AWS CodeStar Notifications|Only sends alerts.","AWS Config|Tracks resource config.","Amazon Inspector|Scans for vulnerabilities."],
 "CodePipeline models the release flow.")
S(D,"3.3","Which test should run after deployment to a staging environment to verify the app works end to end?",
 "Integration or smoke tests",["Only syntax checks|Too limited.","No tests|Unsafe.","Only a manual review|Not automated."],
 "Automated post-deploy tests catch environment issues.")
S(D,"3.3","A Lambda deployment should shift 10 percent of traffic to a new version first. Which feature does this?",
 "CodeDeploy canary deployment with aliases",["A larger memory setting|Not traffic shifting.","A new IAM role|Not traffic shifting.","A longer timeout|Not traffic shifting."],
 "Canary shifts a small share before full release.")
