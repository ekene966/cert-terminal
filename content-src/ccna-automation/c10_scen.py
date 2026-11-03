"""DevNet Associate scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
D="CA-Dev";A="CA-API";P="CA-Plat";Y="CA-Deploy";I="CA-Infra";N="CA-Net"
S(D,"1.1","A team wants every change to its automation scripts tracked so it can see who changed what and revert mistakes. Which tool is BEST?",
 "A version control system such as Git",["A shared network drive with no history|Changes are not tracked.","Email attachments|They are not tracked.","A spreadsheet of file names|It does not store versions."],
 "Git records history and supports reverting.")
S(D,"1.2","A function must return the sum of a list. Which Python snippet is correct?",
 "def total(xs): return sum(xs)",["def total(xs) = sum(xs)|It is not valid Python syntax.","function total(xs) { return sum(xs) }|It is JavaScript syntax.","total = sum xs|It is not valid Python syntax."],
 "Python defines functions with def and return.")
S(A,"2.1","A script presents a valid token but the API answers 403 Forbidden for one resource. What is the MOST likely reason?",
 "The identity is valid but not permitted to use that resource",["The token has expired and was rejected as unknown|An invalid token usually gives 401.","The endpoint path does not exist|That usually gives 404.","The server crashed while handling the call|That usually gives 500."],
 "403 means the caller is authenticated but not authorised.")
S(A,"2.2","A script sends the same request to update one device's description five times because of retries. The team wants the result to be identical each time. Which API property is this?",
 "Idempotence, as with a PUT request",["Pagination of the result set|It splits large responses.","Rate limiting by the server|It restricts request volume.","Caching of the response|It stores replies for reuse."],
 "An idempotent request gives the same result when repeated; PUT is defined that way.")
S(A,"2.3","A response body contains {\"id\": 7, \"name\": \"sw1\"}. Which Python expression retrieves the name after parsing it into data?",
 "data[\"name\"]",["data.name()|Dictionaries do not use method access.","data(name)|It is not a valid lookup.","data->name|It is not Python syntax."],
 "Parsed JSON objects become dictionaries accessed by key.")
S(P,"3.1","A team wants to manage many network devices through one controller API instead of logging in to each device. Which approach is this?",
 "Controller-based network automation",["Manual CLI configuration|It is per device.","Console cable access only|It is manual.","Email requests to each administrator|It is manual."],
 "Controllers expose APIs for many devices.")
S(P,"3.2","A script must apply the same configuration to 50 routers, describing the desired end state. Which tool type fits BEST?",
 "A tool such as Ansible",["A text editor|It is manual.","A browser bookmark|It does not configure devices.","A spreadsheet|It does not apply configuration."],
 "Configuration management applies a desired state.")
S(Y,"4.1","A pipeline runs tests and deploys only if the tests pass. Which practice is this?",
 "Continuous integration and delivery",["Manual deployment|It is not automated.","Hot patching production|It skips testing.","Documentation review|It is not a pipeline."],
 "CI/CD automates testing and deployment.")
S(Y,"4.2","A team packages an application and its dependencies so it runs the same on any host. Which technology fits BEST?",
 "A container image",["A paper checklist|It does not package software.","A shared laptop|It is not portable.","A screenshot|It does not run."],
 "Containers bundle code and dependencies.")
S(I,"5.1","A network engineer wants to retrieve interface state from a device in a structured, model-driven way. Which protocol fits BEST?",
 "NETCONF or RESTCONF using YANG models",["Telnet screen scraping|It is unstructured.","SMTP|It sends email.","FTP|It transfers files."],
 "YANG models with NETCONF or RESTCONF give structured data.")
S(N,"6.1","An engineer wants to automate a task by running CLI commands over SSH from Python. Which library is commonly used?",
 "Netmiko",["Matplotlib|It draws charts.","Pandas|It analyses data.","Flask|It is a web framework."],
 "Netmiko connects to network devices and sends commands.")
