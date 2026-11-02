"""Linux+ scenario and output-reading questions. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
Y="LX-Sys";V="LX-Svc";E="LX-Sec";P="LX-Script";R="LX-Trouble"
S(R,"5.1","A web service will not start after a reboot. The output is shown. What is the cause?\n```\n$ systemctl status nginx\n● nginx.service - nginx\n   Active: failed (Result: exit-code)\n nginx: [emerg] bind() to 0.0.0.0:80 failed (98: Address already in use)\n```",
 "Another process is already listening on port 80",["The nginx binary is missing|The error is about binding, not a missing file.","SELinux denied reading the config|The message is an address-in-use error.","The disk is full|A full disk would show a write error."],
 "Error 98 means something else holds the port; find it with ss -tlnp.")
S(R,"5.2","A user cannot write to a shared directory. The listing is shown. Which change lets the group developers write?\n```\n$ ls -ld /srv/project\ndrwxr-xr-x 2 root developers 4096 Nov 2 09:00 /srv/project\n```",
 "chmod g+w /srv/project",["chmod o+w /srv/project|This opens write access to everyone.","chown root:root /srv/project|The group would lose its link.","chmod u-w /srv/project|This removes the owner's write permission."],
 "The group has only read and execute, so it needs write added for group.")
S(R,"5.3","A server runs out of space on /var. Which command finds the largest directories fastest?\n",
 "du -sh /var/* | sort -h",["ls -l /var|This lists entries but not directory totals.","df -i /var|This shows inode use, not what is large.","free -m|This shows memory, not disk."],
 "du summarises usage by directory, and sort -h orders it by size.")
S(R,"5.4","The command below shows high load on a host. What does the output suggest?\n```\n$ top\n%Cpu(s):  2.0 us,  1.0 sy,  0.0 ni,  5.0 id, 90.0 wa\n```",
 "The system is waiting on I/O, which suggests a storage bottleneck",["The CPU is busy running user programs|User time is only 2 percent.","The system has no memory available|Memory is not shown in this line.","The network is down|Network status is not shown here."],
 "A very high iowait value points to slow disk or storage.")
S(E,"3.1","A new user must be able to run only one administrative command without a full root shell. Which approach fits best?",
 "Add a sudoers rule limited to that command",["Add the user to the root group|This gives broad rights.","Share the root password|This destroys accountability.","Set the SUID bit on the shell|This grants root to anyone running it."],
 "Limited sudo rules apply least privilege.")
S(E,"3.2","Employees must log in to a Linux server over SSH without passwords, using their own keys. Which settings are best on the server?",
 "PubkeyAuthentication yes and PasswordAuthentication no",["PermitRootLogin yes and PasswordAuthentication yes|This weakens security.","Protocol 1 for compatibility|This is an obsolete, weak protocol.","PermitEmptyPasswords yes|This allows blank passwords."],
 "Key-based logins and disabling passwords prevent guessing attacks.")
S(E,"3.3","A SELinux denial blocks a web server from reading content in /data/www. The files are in the correct place. What is the best fix?",
 "Fix the file context with semanage and restorecon",["Disable SELinux permanently|This removes a protection layer.","Run the web server as root|This increases risk.","Set permissions 777 on the directory|SELinux denials are separate from DAC permissions."],
 "Labelling the files with the right context lets the policy allow access.")
S(E,"3.4","A firewall must allow SSH and HTTPS only on a server using firewalld. Which approach is correct?",
 "Add the ssh and https services to the zone and reload",["Disable firewalld to avoid conflicts|This leaves every port open.","Open all ports above 1024|This is excessive.","Allow ICMP only|This does not permit those services."],
 "Zone service rules allow only the required traffic.")
S(V,"2.1","A custom script must run automatically at boot as a service. Which file type is created?",
 "An enabled systemd unit file",["An entry in /etc/hosts for the service|This maps names to addresses.","A cron job using @daily for the script|This runs on a schedule, not as a service.","A .bashrc entry for root|This runs only for interactive shells."],
 "Unit files define services that systemd starts and manages.")
S(V,"2.2","A backup job must run every night at 02:30. Which crontab entry is correct?",
 "30 2 * * * /usr/local/bin/backup.sh",["2 30 * * * /usr/local/bin/backup.sh|Minute and hour are reversed.","* * 2:30 * * /usr/local/bin/backup.sh|The time format is invalid.","30 2 1 1 * /usr/local/bin/backup.sh|This runs only once a year."],
 "Cron fields are minute, hour, day of month, month, day of week.")
S(Y,"1.4","A volume group has free space and an administrator wants to grow a mounted ext4 logical volume by 10 GB without downtime. Which sequence is correct?",
 "lvextend the volume, then resize2fs",["resize2fs first, then lvextend|The volume must grow before the filesystem.","mkfs.ext4 on the volume|This destroys the existing data.","fdisk to delete the partition|This risks data loss."],
 "Extend the logical volume and then the filesystem on it.")
S(Y,"1.5","A new disk /dev/sdb must be mounted persistently at /data. Which is the best approach?",
 "Create a filesystem, then add a UUID entry to /etc/fstab",["Mount it by hand after each boot|This is not persistent.","Link it in /etc/hosts|This file maps names to IPs.","Add it to /etc/passwd|This file holds user accounts."],
 "fstab entries by UUID keep mounts stable across reboots.")
S(P,"4.1","A script runs a long loop and must stop when any command fails. Which line at the top helps?",
 "set -e",["set +x|This turns off tracing.","exit 0|This ends the script immediately.","trap '' INT|This ignores interrupts."],
 "set -e exits the script when a command returns a non-zero status.")
S(P,"4.2","Which command shows the lines of app.log that contain ERROR and counts them?",
 "grep -c ERROR app.log",["cat ERROR app.log|This treats ERROR as a file.","ls ERROR app.log|This lists files.","wc -c ERROR|This counts characters in a file named ERROR."],
 "grep -c counts matching lines.")
S(P,"4.4","A deployment uses Git and the team wants to see what changed in the last commit. Which command does this?",
 "git show HEAD",["git init|This creates a repository.","git clone HEAD|This copies a repository.","git push origin|This sends commits to a remote."],
 "git show displays the changes in a commit.")
S(R,"5.5","Name resolution fails but pinging 8.8.8.8 works. Which file or service should be checked first?\n",
 "/etc/resolv.conf and the DNS resolver service",["The default gateway entry|The IP ping already proves routing works.","The NIC speed and duplex|The link carries traffic, so it works.","The firewall rule for ICMP|ICMP to an IP already succeeds."],
 "If IP connectivity works but names fail, DNS configuration is the suspect.")
S(R,"5.5","A host can reach local systems but not the internet. The route output is shown. What is missing?\n```\n$ ip route\n192.168.1.0/24 dev eth0 proto kernel scope link src 192.168.1.20\n```",
 "A default route via the gateway",["A static ARP entry|ARP is for local neighbours.","A longer subnet mask|The /24 is fine for local traffic.","A second NIC bonded to eth0|This does not supply a route."],
 "Only the connected network is present, so there is no path off the subnet.")
S(E,"3.5","A security team wants to detect when critical system files are changed. Which tool is designed for this?",
 "A file integrity tool such as AIDE",["A text editor|It cannot monitor changes.","A package mirror|This distributes packages.","A DHCP client|This obtains addresses."],
 "File integrity monitoring compares files to a known baseline.")
S(V,"2.4","A container needs to expose port 8080 on the host as 80. Which Docker option does this?",
 "-p 80:8080 in the run command",["-v 80:8080|This mounts a volume.","-e 80=8080|This sets an environment variable.","--rm 80:8080|This removes the container on exit."],
 "-p maps host:container ports.")
