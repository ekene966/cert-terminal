"""Linux+ scenario and output-reading batch 2. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
Y="LX-Sys";V="LX-Svc";E="LX-Sec";P="LX-Script";R="LX-Trouble"
S(Y,"1.1","A server will not boot after a kernel update and the administrator wants to run the previous kernel. Where is the BEST place to choose it?",
 "The boot loader menu at startup",["The /etc/fstab file after boot|fstab lists file systems, not kernels.","The crontab of the root user|Cron does not select kernels.","The /var/log/messages file|Logs only record events."],
 "GRUB lists installed kernels so an older one can be chosen at boot.")
S(Y,"1.2","A new disk /dev/sdb must be used as one ext4 file system mounted at /data. Which sequence is correct?",
 "Partition, create the file system with mkfs.ext4, then mount it",["Mount the raw disk, then run mkfs on the mount point|A file system must exist before mounting.","Run fsck on the empty disk, then format it|fsck checks an existing file system.","Create a symlink named /data to /dev/sdb|A symlink does not create storage."],
 "Disks need a partition and file system before they can be mounted.")
S(Y,"1.2","The following output shows a full file system. Which action is MOST appropriate?\n```\n$ df -h /var\nFilesystem      Size  Used Avail Use% Mounted on\n/dev/sda3        20G   20G     0 100% /var\n```",
 "Find and remove or archive large files, such as old logs",["Reboot the server to clear the usage|A reboot does not free used space.","Run chmod 777 on /var|Permissions do not free space.","Change the hostname|It has no effect on storage."],
 "A full /var is commonly caused by large logs; free space by cleaning or archiving.")
S(Y,"1.3","A new LVM logical volume needs to be made bigger and the file system extended without unmounting. Which pair of commands is correct for ext4?",
 "lvextend followed by resize2fs",["lvcreate followed by mkfs|These create a new volume.","vgremove followed by pvcreate|These remove and create groups.","fdisk followed by mount|They manage partitions and mounts."],
 "Extend the logical volume, then grow the file system to fill it.")
S(Y,"1.4","An administrator wants a service to start at boot and start it now on a systemd system. Which command does BOTH?",
 "systemctl enable --now httpd",["systemctl status httpd|It only reports state.","systemctl mask httpd|It prevents starting.","systemctl daemon-reload|It rereads unit files."],
 "enable --now enables the unit for boot and starts it immediately.")
S(Y,"1.5","A script has the following permissions and is run by user bob, who is not the owner or in the group. Which statement is true?\n```\n-rwxr-x--- 1 alice dev 120 Jan 5 deploy.sh\n```",
 "Bob cannot run or read it because others have no permissions",["Bob can run it because the file is executable|Execute is set for owner and group only.","Bob can edit it because his group is dev|He is not in dev.","Bob can read it because it is a script|Scripts follow normal permissions."],
 "The last three characters (---) give others no access.")
S(Y,"1.6","A user needs to run a single administrative command with their own password and a logged record. Which approach is BEST?",
 "Grant that command through sudo",["Share the root password|This removes accountability.","Set the SUID bit on bash|This is a serious security hole.","Add the user to the root group|This is far too broad."],
 "Sudo gives controlled elevation with logging.")
S(Y,"1.7","A system needs the same time as an authoritative source. Which service should be configured on a modern Linux server?",
 "chrony or ntpd",["rsyslog|It handles logs.","cupsd|It handles printing.","sshd|It handles remote shells."],
 "Chrony and ntpd synchronise the system clock.")
S(V,"2.1","A web server must run a small script every night at 02:30. Which crontab entry is correct?",
 "30 2 * * * /usr/local/bin/backup.sh",["2 30 * * * /usr/local/bin/backup.sh|Minute comes before hour.","* * 2 30 * /usr/local/bin/backup.sh|These are day and month fields.","30 2 /usr/local/bin/backup.sh|The fields are incomplete."],
 "Cron fields are minute, hour, day of month, month and day of week.")
S(V,"2.2","A team runs an application as a container and needs it reachable on host port 8080 mapped to container port 80. Which option is correct?",
 "-p 8080:80",["-p 80:8080|The mapping is reversed.","-v 8080:80|This mounts a volume.","-e 8080=80|This sets an environment variable."],
 "Docker maps host port first, then container port.")
S(V,"2.3","Users cannot resolve hostnames, but pinging 8.8.8.8 works. Which file is the FIRST place to check for resolver settings on many distributions?",
 "/etc/resolv.conf",["/etc/passwd|It lists user accounts.","/etc/fstab|It lists mounts.","/etc/shadow|It stores password hashes."],
 "resolv.conf lists nameservers used for DNS lookups.")
S(V,"2.4","A user can log in but the home directory is missing. Which command would correctly create a new user with a home directory?",
 "useradd -m alice",["useradd alice with no options on every system|A home directory may not be created.","passwd -m alice|passwd changes passwords.","mkdir alice and nothing else|The account would still point elsewhere."],
 "The -m option creates the home directory.")
S(V,"2.5","An administrator must change a file's group to dev and give the owner full access and the group read-only. Which pair is correct?",
 "chgrp dev file and chmod 740 file",["chown 740 file and chmod dev file|The commands are swapped.","chgrp 740 file and chmod dev file|The arguments are swapped.","chmod dev file and chmod 740|chmod does not set groups."],
 "chgrp sets the group and 740 means owner rwx, group r, others none.")
S(V,"2.6","A Git repository has local changes that should be saved as a new snapshot with a message. Which commands do this?",
 "git add and git commit -m",["git clone and git push|These copy and upload.","git pull and git stash|These fetch and shelve.","git init and git remote|These set up a repository."],
 "Staging and committing records a snapshot locally.")
S(E,"3.1","A server shows many failed SSH logins from one address. Which action BEST reduces the risk with the LEAST disruption?",
 "Block the address and require SSH keys",["Disable SSH for all users permanently|This breaks legitimate access.","Delete /var/log/auth.log|This destroys evidence.","Reboot the server every hour|It does not stop attacks."],
 "Blocking the source and removing password logins stops brute force attempts.")
S(E,"3.1","Which firewalld approach opens HTTPS permanently for the public zone?",
 "firewall-cmd --permanent --zone=public --add-service=https then reload",["firewall-cmd --zone=public --add-service=https only|It is not permanent.","iptables -F|This flushes all rules.","systemctl stop firewalld|This removes the firewall."],
 "The --permanent flag keeps the rule across reloads, and a reload applies it.")
S(E,"3.2","A web process running as an unprivileged user cannot read a file that has correct Unix permissions, and the audit log shows an SELinux denial. What is the BEST fix?",
 "Fix the SELinux file context",["Disable SELinux permanently|This removes a security layer.","Run the web server as root|This increases risk.","Change permissions to 777|Permissions are not the cause."],
 "A wrong context blocks access; fix it with semanage and restorecon.")
S(E,"3.3","A company wants file ownership recorded and certain files immutable even to root until a flag is removed. Which command sets the immutable attribute?",
 "chattr +i file",["chmod +i file|There is no such mode.","chown immutable file|There is no such user.","setfacl -i file|This edits an ACL without that flag."],
 "chattr +i prevents modification or deletion until it is removed.")
S(E,"3.4","An engineer wants to log in to servers without typing passwords and to avoid password guessing attacks. Which solution is BEST?",
 "SSH key pairs with password authentication disabled",["A shorter, simpler password|This weakens security.","The same password on all servers|One breach exposes every server.","Telnet with a banner|Telnet is not encrypted."],
 "Public-key authentication is stronger than passwords and resists guessing.")
S(P,"4.1","A script must stop if any command fails. Which line at the top accomplishes this?",
 "set -e",["set +e|This disables exit on error.","exit 0|This ends the script at once.","trap '' ERR|This ignores error handling."],
 "set -e makes the shell exit when a command returns a non-zero status.")
S(P,"4.2","A script should loop over every .log file in a directory and print its name. Which snippet is correct?",
 "for f in *.log; do echo \"$f\"; done",["for f in *.log; echo $f; end|This is not valid bash syntax.","while *.log; do echo; done|A while loop needs a condition.","foreach f (*.log) echo $f|This is csh syntax."],
 "Bash for loops use do and done and expand the glob.")
S(P,"4.3","A team wants the same configuration applied to 200 servers repeatably without logging in to each one. Which tool type fits BEST?",
 "A configuration management tool such as Ansible",["A text editor on each server|It is manual and error-prone.","A single long shell history|It is not repeatable management.","A screen sharing session|It does not scale."],
 "Configuration management applies desired state across many hosts.")
S(P,"4.4","A developer wants to find which files in /var/log contain the word timeout. Which command is BEST?",
 "grep -ril timeout /var/log",["find /var/log -name timeout|This matches file names.","cat /var/log | timeout|This is not valid use.","ls -l timeout /var/log|This lists files only."],
 "grep -r searches recursively, -i ignores case and -l lists file names.")
S(R,"5.1","A service fails to start and the administrator wants the most recent unit log entries. Which command shows them?",
 "journalctl -u servicename -e",["dmesg -C|This clears the kernel buffer.","systemctl daemon-reexec|This restarts systemd.","lsblk -f|This lists block devices."],
 "journalctl filters by unit and -e jumps to the end.")
S(R,"5.2","A process is consuming all memory and the administrator wants to find its ID quickly. Which command is BEST?",
 "ps aux --sort=-%mem | head",["df -h|It shows disk space.","ip addr show|It shows network addresses.","who -b|It shows boot time."],
 "Sorting ps output by memory usage shows the heaviest processes first.")
S(R,"5.3","A user cannot connect to a server and the ping succeeds but the connection to port 443 times out. Which tool is BEST to test whether the port is reachable?",
 "nc -vz server 443",["traceroute --mtu|It maps the path, not a port.","hostnamectl|It shows host details.","uptime|It shows load."],
 "Netcat tests whether a TCP port accepts connections.")
S(R,"5.4","A system is very slow and the following output appears. What is the MOST likely cause?\n```\n$ uptime\n 10:22:01 up 21 days, load average: 24.10, 23.80, 22.50\n$ nproc\n4\n```",
 "The system is heavily overloaded for its four CPUs",["The system has run out of inodes|Inodes affect file creation, not load.","DNS is misconfigured|DNS does not raise load.","The clock is wrong|The clock does not affect load."],
 "A load average far above the CPU count means tasks are waiting for CPU time.")
S(R,"5.5","After editing /etc/fstab, a server drops into emergency mode at boot. Which action is the BEST first step?",
 "Check the fstab entry for typos or a missing device",["Reinstall the operating system|This is excessive.","Delete all files in /etc|This breaks the system.","Change the hostname|It does not affect mounts."],
 "A bad mount entry commonly causes emergency mode; correct it and retry.")
