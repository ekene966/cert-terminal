"""CISSP long scenarios (round 2): multi-sentence, several defensible answers, one BEST from a manager's risk viewpoint. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
R="CS-Risk";A="CS-Asset";H="CS-Arch";N="CS-Net";I="CS-IAM";X="CS-Assess";O="CS-Ops";D="CS-SDLC"
S(R,"1.9","A company is about to launch a customer portal. The security team's assessment finds a high-rated risk that cannot be fixed before the launch date. The sales director insists the date cannot move. What should the security manager do?",
 "Present the risk to the accountable executive to decide",["Block the launch on their own authority|The decision belongs to the accountable owner.","Approve the launch quietly to avoid conflict|The risk would be accepted without authority.","Remove the finding so the report looks clean|This hides a known risk."],
 "Security informs risk decisions; the business owner accepts, mitigates or delays.")
S(R,"1.3","A board asks why the company spends money on security when no breach has occurred in five years. The security manager must give the BEST explanation. Which should be given?",
 "Controls reduce risk to a level the board has accepted, and no breach is evidence of that",["Security is a legal requirement with no business value|It ignores risk reduction.","The money was spent because competitors spend more|It does not explain the value.","No breach means the controls are no longer needed|Removing controls would raise risk."],
 "Governance ties security spending to managing risk within tolerance.")
S(R,"1.4","A multinational's cloud provider stores customer data in a country whose laws allow government access without notice. Some customers are in a region with strict data transfer rules. What should the privacy team do FIRST?",
 "Review the transfer requirements and decide on lawful safeguards with counsel",["Ignore the requirements because the data is encrypted|Laws may still apply.","Move all data to a random country|The choice must be lawful.","Delete all customer data to avoid the issue|This destroys business records."],
 "Cross-border transfers need a lawful basis, assessed with legal counsel.")
S(R,"1.7","Following a business impact analysis, the finance system must be restored within two hours. The current disaster recovery plan restores it in nine hours from tape. The budget is limited. What is the BEST next step?",
 "Evaluate recovery options that meet the two-hour objective and present their costs",["Lower the objective to nine hours to match the plan|The business set the objective.","Order more tapes and keep the plan|It does not shorten recovery.","Remove the finance system from the plan|It is business critical."],
 "Strategy follows the recovery objective, with costs presented for a business decision.")
S(A,"2.4","A hospital is replacing old laptops that held patient records. Staff propose donating them to a school after deleting the files. A regulation requires proof that data cannot be recovered. What should the manager require?",
 "Verified sanitisation such as cryptographic erase or destruction, with a certificate",["Deleting the files and emptying the recycle bin|Data can be recovered.","A quick format by the school's IT team|Data can still be recovered.","Leaving the decision to each department|There is no assurance or evidence."],
 "Regulated data needs verified sanitisation and records that prove it.")
S(H,"3.6","A company wants to encrypt backups so that they can be restored even if the encryption administrator leaves. Which key management practice BEST supports this?",
 "Key escrow or recovery with dual control and documented procedures",["Storing the key on the administrator's personal laptop|It creates a single point of failure.","Using a key that only one person knows|It is lost if they leave.","Writing the key on the backup label|Anyone could read the data."],
 "Controlled escrow keeps recovery possible without trusting one individual.")
S(H,"3.1","An internal application stores passwords in a way that lets support staff read them in plain text to help users. An architect wants to redesign the system. Which design is BEST?",
 "Store salted hashes and offer a reset process instead of password recovery",["Encrypt passwords with a key in the same database|Staff or attackers could decrypt them.","Hide the password column from the support screen only|The data remains readable.","Keep the plain text but limit who may log in|It is still exposed to attackers."],
 "Hashes cannot be reversed, so resets replace recovery.")
S(N,"4.1","A manufacturer needs remote vendors to maintain factory equipment on an industrial network. The vendors currently use a shared VPN account that reaches the entire plant network. What is the BEST improvement?",
 "Individual accounts with MFA and access limited to the specific equipment through a jump host",["Keep the shared account and rotate the password monthly|Accountability and scope remain poor.","Open the plant network to the internet for the vendors|It is highly risky.","Give vendors the plant administrator password|It is excessive."],
 "Least privilege and individual accountability are applied through scoped access and a controlled entry point.")
S(I,"5.5","A contractor's engagement ended last month, yet the contractor's account still logged in last week. Investigation shows the account was never disabled because the contract ended through a vendor. What should the manager fix?",
 "Tie account lifecycle to contract end dates with an owner who must approve removal",["Remind everyone to disable accounts when they remember|Manual memory fails.","Wait for the contractor to resign the account|It will not happen.","Remove the policy requirement to avoid findings|It hides the problem."],
 "Provisioning needs an owner and automatic expiry linked to engagement dates.")
S(I,"5.4","A company wants managers to approve their staff's access to sensitive systems every quarter. Several managers approve everything without reading. Which control would BEST improve this?",
 "Add usage data and require justification",["Remove the review to save time|Excess access would go unchecked.","Let staff approve their own access|There is no independent check.","Review access only when employees leave|Excess access persists for years."],
 "Context and justification make access reviews meaningful rather than a rubber stamp.")
S(X,"6.2","A penetration test finds that an administrator panel is reachable from the internet with a weak password. The test is still in progress. What should the tester do?",
 "Report the critical finding to the designated contact immediately",["Wait until the final report in two weeks|The exposure continues unchecked.","Use the access to look at all customer data|It exceeds the agreed scope.","Fix the password without telling anyone|It is outside the tester's authority."],
 "Critical findings are escalated at once through the agreed contact.")
S(X,"6.1","A company wants evidence that its security controls work, not only that they exist. It has policies, tools and training records. Which assessment approach BEST gives this?",
 "Test effectiveness through sampling and independent review",["Counting the number of policies written|Existence is not effectiveness.","Asking staff whether they feel secure|It is opinion only.","Reviewing the vendor's brochures|It is not evidence of operation."],
 "Effectiveness is shown by testing that controls operate as intended.")
S(O,"7.6","A company's website is down because of a flood of traffic from many addresses. The hosting provider offers a scrubbing service, but it is expensive. Customers cannot place orders. What should the incident manager do FIRST?",
 "Engage the scrubbing service and inform management",["Wait for the traffic to stop by itself|Revenue is lost meanwhile.","Block every address in the world|Legitimate customers are blocked too.","Delete the website's logs to save disk space|Evidence is destroyed."],
 "Mitigation follows the response plan and management is informed of costs.")
S(O,"7.9","An emergency fix has been applied directly to production at night without review. The service is working again. What should happen NEXT?",
 "Record it as an emergency change and review it",["Leave it undocumented so it can be forgotten|The next change may break it.","Roll it back immediately without checking|It may restore the outage.","Blame the engineer in the team chat|It does not fix the process."],
 "Emergency changes still need retrospective review and records.")
S(O,"7.11","During a recovery test the backup restores correctly, but the application then fails because a required licence server was not in the plan. Which lesson is MOST important?",
 "Include all dependencies in the recovery plan and retest",["Backups are unnecessary since the test passed|The test exposed a gap.","Skip future tests because they cause failures|Finding gaps is their purpose.","Blame the backup team for the licence server|The gap is a planning issue."],
 "Tests exist to expose missing dependencies before a real disaster.")
S(O,"7.15","A company sends staff to a high-risk country for a conference. Which action BEST protects both people and data?",
 "Brief them on local risks and provide clean loaner devices with limited data",["Allow them to take their usual laptops with all data|Devices may be compromised.","Tell them to avoid the conference to be safe|The business need remains.","Have them use hotel computers for work|Public machines are risky."],
 "Travel security combines awareness with protected, minimal devices.")
S(D,"8.1","A development team is under pressure to release quickly. Security testing is currently done only after a feature is complete and often causes delays. Which change would BEST improve both speed and security?",
 "Integrate automated security tests into the pipeline from early in development",["Skip security testing for minor features|Vulnerabilities could ship.","Do security testing only once a year|Problems are found too late.","Ask developers to test their own work with no tools|It is inconsistent."],
 "Early, automated checks find defects cheaply and avoid late rework.")
S(D,"8.4","A company wants to adopt a free open-source component with an active community. Its security team has not reviewed it. Which action should come BEFORE adoption?",
 "Assess it and add it to the inventory",["Adopt it because it is popular|Popularity is not assurance.","Fork it and stop all updates|It would collect vulnerabilities.","Delay until a breach occurs to justify review|It is too late."],
 "Third-party code must be assessed and tracked as part of supply chain risk.")
