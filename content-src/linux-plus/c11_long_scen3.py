"""Linux+ long scenarios with output (round 3). Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
Y="LX-Sys";V="LX-Svc";E="LX-Sec";P="LX-Script";R="LX-Trouble"
S(R,"5.1","A server rejects new files even though df shows free space. The administrator runs the commands below. What is the MOST likely cause?\n```\n$ df -h /srv\nFilesystem  Size  Used Avail Use% Mounted on\n/dev/sdc1   100G   40G   60G  40% /srv\n$ df -i /srv\nFilesystem   Inodes  IUsed  IFree IUse%\n/dev/sdc1   6553600 6553600      0  100%\n```",
 "The file system has run out of inodes",["The disk is physically failing|Space and inode counts show a clear limit.","The mount is read-only|The output does not show that.","The quota for root is full|No quota output is shown."],
 "IFree is zero, so no new files can be created despite free space.")
S(R,"5.2","A user's script hangs forever. The administrator checks the process state below. What does this suggest?\n```\n$ ps -o pid,stat,cmd -p 4121\n  PID STAT CMD\n 4121 D    ./export.sh\n```",
 "The process is in uninterruptible sleep, usually waiting on I/O",["The process is a zombie waiting to be reaped|Zombies show Z.","The process is stopped by a signal|Stopped shows T.","The process is running normally on a CPU|Running shows R."],
 "State D means uninterruptible sleep, commonly blocked on disk or NFS I/O.")
S(R,"5.3","Users report they cannot browse the web from a Linux server, but pinging 1.1.1.1 works. The administrator runs the commands below. What is the BEST next step?\n```\n$ cat /etc/resolv.conf\nnameserver 10.9.9.9\n$ dig @10.9.9.9 example.com\n;; connection timed out; no servers could be reached\n```",
 "Fix or replace the unreachable DNS server",["Replace the network cable|Pings to an address succeed.","Reinstall the web browser|The resolver is failing.","Change the system's hostname|It does not affect DNS reachability."],
 "The configured nameserver does not respond, so name resolution fails.")
S(R,"5.4","A web application returns 'Permission denied' when writing uploads to /var/www/uploads. The file listing is below and the web server runs as www-data. Which fix is BEST?\n```\n$ ls -ld /var/www/uploads\ndrwxr-xr-x 2 root root 4096 Mar 3 /var/www/uploads\n```",
 "Change the directory's owner to www-data",["Make the directory 777 for everyone|It is too permissive.","Run the web server as root|It increases risk.","Move the uploads to /tmp|Data in /tmp is temporary."],
 "The web server needs write access, so give the directory to the service account.")
S(R,"5.5","After a kernel update, the system boots into emergency mode. The log shows the line below. Which action is BEST?\n```\nA start job is running for /dev/disk/by-uuid/1f2e-9a (1min 30s)\n```",
 "Check that the UUID in fstab matches the disk",["Reinstall the kernel|The message points to a missing device.","Delete the swap partition|It is unrelated.","Disable the network service|It is unrelated."],
 "A device referenced by UUID that does not exist makes boot wait and fail.")
S(Y,"1.1","A server must keep working if the root disk fails, with no downtime. The server has two identical disks. Which storage design is BEST?",
 "A software RAID 1 mirror with monitoring",["RAID 0 stripe across both disks|It doubles failure risk.","Copying files to the second disk weekly|Recent data would be lost.","Using one disk as swap only|It does not protect data."],
 "Mirroring keeps the system running after one disk fails.")
S(Y,"1.3","A server needs to start a service at boot but only after a database and the network are ready. Which approach is BEST on a systemd system?",
 "Define After= and Requires= in the unit file",["Add a sleep command in rc.local|It is fragile.","Start it manually after each reboot|It is not automatic.","Put it in the user's crontab|It does not order boot."],
 "Unit dependencies control start order reliably.")
S(Y,"1.6","An administrator wants a regular user to manage only the nginx service with sudo, not other services. Which entry is BEST?",
 "A sudoers rule allowing only systemctl on nginx",["The user in the wheel group with full rights|It grants too much.","The root password shared with the user|It is insecure.","Setting the SUID bit on systemctl|It is dangerous."],
 "Sudoers rules can limit users to specific commands.")
S(V,"2.1","A log cleanup script must run on the first day of each month at 04:15. Which crontab entry is correct?",
 "15 4 1 * * /usr/local/bin/clean.sh",["4 15 1 * * /usr/local/bin/clean.sh|Minute comes before hour.","15 4 * * 1 /usr/local/bin/clean.sh|That runs every Monday.","15 4 * 1 * /usr/local/bin/clean.sh|That runs daily in January."],
 "Fields are minute, hour, day of month, month, weekday.")
S(E,"3.4","An administrator wants to confirm that the SSH daemon only allows key login and no root login. Which settings in sshd_config are BEST?",
 "PasswordAuthentication no and PermitRootLogin no",["PasswordAuthentication yes and PermitRootLogin yes|They allow weak access.","PermitEmptyPasswords yes|It is dangerous.","X11Forwarding yes only|It does not harden login."],
 "Disabling passwords and root login enforces key-based, non-root access.")
S(E,"3.1","A server has a public IP and the following rules. A scan shows port 3306 open to the internet. What should the administrator do?\n```\n$ sudo ss -tlnp | grep 3306\nLISTEN 0 80 0.0.0.0:3306 users:((\"mysqld\",pid=900))\n```",
 "Bind MySQL to localhost or a private address and restrict the firewall",["Leave it open because MySQL has passwords|It exposes the service.","Change the MySQL data directory|It does not fix exposure.","Reboot the server|It does not change binding."],
 "Databases should not listen on public interfaces unless required.")
S(P,"4.2","A script receives a filename as its first argument and must exit with a message if no argument is given. Which snippet is BEST?",
 "if [ -z \"$1\" ]; then echo usage; exit 1; fi",["if $1 then echo usage|It is not valid bash syntax.","while [ \"$1\" ]; do exit; done|It does not report usage.","echo $1 || echo usage|It does not stop the script."],
 "Test for an empty first argument and exit non-zero with a message.")
S(P,"4.4","An administrator wants to count how many times each IP address appears in an access log. Which pipeline is BEST?",
 "awk '{print $1}' log | sort | uniq -c | sort -nr",["cat access.log | uniq -c on the unsorted file|Unsorted duplicates are not grouped.","sort access.log | wc -l to count the lines|It counts lines, not addresses.","grep -c IP access.log to count matches|It counts lines matching the word IP."],
 "Extract the field, sort, count duplicates and rank them.")
