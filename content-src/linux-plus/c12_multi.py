"""Linux+ multi-select (choose TWO/THREE; exact match). Original. Wrong options are 'text|reason'."""
from qlib import M
def X(dom,obj,q,cs,w,why):
    M(dom,obj,q,cs,[tuple(t.split("|",1)) for t in w],why)
Y="LX-Sys";V="LX-Svc";E="LX-Sec";P="LX-Script";R="LX-Trouble"
X(E,"3.4","An administrator wants to harden SSH on a server. Select TWO settings that help.",
 ["PermitRootLogin no","PasswordAuthentication no with key login"],["PermitEmptyPasswords yes|It weakens access control.","X11Forwarding yes to all users|It adds exposure.","Port 22 left open to the internet with no limits|It does not harden SSH."],
 "Disabling root login and passwords reduces brute-force risk.")
X(R,"5.1","A system shows high load and slow responses. Select TWO commands that help identify the cause.",
 ["top","vmstat"],["chown|It changes file owners.","useradd|It creates accounts.","touch|It creates empty files."],
 "top and vmstat show CPU, memory and process activity.")
X(Y,"1.2","A new data disk must be prepared for use. Select THREE steps that are needed.",
 ["Create a partition","Create a file system","Mount the file system"],["Run chmod 777 on the raw device|It is not preparation.","Delete /etc/passwd|It breaks the system.","Flush the DNS cache|It is unrelated."],
 "A disk needs a partition, a file system and a mount point before use.")
X(V,"2.1","Which TWO are valid ways to schedule a recurring task on Linux? Select TWO.",
 ["cron with a crontab entry","A systemd timer unit"],["Editing /etc/hosts|It maps names to addresses.","Running ping in a loop by hand|It is not scheduling.","Adding a line to /etc/fstab|It defines mounts."],
 "Cron and systemd timers both run scheduled jobs.")
X(E,"3.1","A web server must be reachable on HTTPS only. Select TWO configuration steps that accomplish this.",
 ["Allow TCP port 443 in the firewall","Block or close plain HTTP on port 80"],["Allow all inbound ports for testing|It exposes the server.","Disable the firewall to simplify access|It removes protection.","Open UDP port 53 to the world|It is not HTTPS."],
 "Allow 443 and remove other web exposure.")
X(P,"4.2","A bash script should stop on errors and fail on undefined variables. Select TWO options that help.",
 ["set -e","set -u"],["set +x to hide all output|It does not control errors.","exit 0 at the top|It ends the script immediately.","trap '' ERR|It ignores errors."],
 "set -e stops on failures and set -u errors on unset variables.")
