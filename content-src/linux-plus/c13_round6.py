"""Linux+ round 6: scenarios and multi-select. Original. Wrong options are 'text|reason'."""
from qlib import Q,M
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
Y="LX-Sys";V="LX-Svc";E="LX-Sec";P="LX-Script";R="LX-Trouble"
X(Y,"1.6","Which TWO commands can be used to display the IP addresses assigned to interfaces on a modern Linux system? Select TWO.",
 ["ip addr show","hostname -I"],["lsblk|It lists block devices.","df -h|It shows disk usage.","mount|It shows mounts."],
 "ip addr show and hostname -I list the addresses on the interfaces.")
X(R,"5.3","A service cannot be reached from another host. Select TWO checks that help locate the problem.",
 ["Confirm the service is listening with ss -tlnp","Check the host firewall rules"],["Run fsck on the root file system|It checks disks.","Change the system timezone|It does not affect reachability.","Reset the root password|It does not affect reachability."],
 "A listening service and open firewall are the first things to verify.")
X(E,"3.3","Which TWO commands change file ownership or permissions? Select TWO.",
 ["chown","chmod"],["grep|It searches text.","tar|It archives files.","find|It locates files."],
 "chown changes ownership and chmod changes permission bits.")
X(V,"2.2","Which TWO are container runtimes or tools commonly used on Linux? Select TWO.",
 ["Docker","Podman"],["Wireshark|It captures packets.","Nginx only|It is a web server.","Postfix|It is a mail server."],
 "Docker and Podman run containers.")
X(P,"4.2","Which TWO bash constructs repeat commands? Select TWO.",
 ["for loop","while loop"],["case statement|It selects among branches.","if statement|It tests a condition once.","function definition|It groups commands."],
 "for and while loops repeat commands.")
X(R,"5.2","A server runs out of memory. Select TWO tools that show memory use.",
 ["free -m","top"],["lsblk|It lists disks.","ping|It tests reachability.","chmod|It changes permissions."],
 "free and top show memory and process usage.")
S(R,"5.1","A server boots slowly. An administrator wants to see which units took longest to start. Which command is BEST?",
 "systemd-analyze blame",["journalctl -k only|It shows kernel messages.","df -h|It shows disk usage.","ls /etc/init.d|It lists scripts."],
 "systemd-analyze blame lists startup times per unit.")
S(R,"5.4","A file system shows 100 percent use but the administrator deleted large log files. The space is not released. A process still has them open. Which command helps find it?",
 "lsof | grep deleted",["df -i|It shows inode use.","free -m|It shows memory.","uptime|It shows load."],
 "Deleted files held open by a process keep space allocated until it closes them.")
S(Y,"1.4","A service should start on boot and an administrator wants to confirm it is enabled and running. Which commands do this?",
 "systemctl is-enabled and systemctl is-active",["systemctl mask and systemctl kill|They disable and stop.","journalctl --disk-usage|It reports log size.","systemd-analyze plot|It draws boot timing."],
 "is-enabled and is-active report boot and run state.")
S(E,"3.1","A server should accept SSH only from 10.0.5.0/24. Which firewalld approach is BEST?",
 "A rich rule allowing only that network to use ssh",["Open port 22 to the world|It is too broad.","Disable the firewall and rely on sshd|It removes protection.","Allow all ports from the network|It is too broad."],
 "A source-restricted rule limits SSH exposure.")
S(P,"4.4","An administrator needs to replace the string foo with bar in config.txt for every line and save the change. Which command is BEST?",
 "sed -i 's/foo/bar/g' config.txt",["grep -i foo config.txt|It only searches.","cut -d' ' -f1 config.txt|It extracts a field.","sort config.txt|It sorts lines."],
 "sed -i edits the file in place.")
S(V,"2.3","Users can ping a server by IP but not by name. The administrator wants to test name resolution against a specific DNS server. Which command is BEST?",
 "dig @server example.com",["ss -tlnp|It lists listening sockets.","traceroute -I|It maps the path.","ip route show|It shows routes."],
 "dig can query a chosen DNS server.")
