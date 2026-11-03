"""Linux+ long scenarios (round 2). Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split('|',1)) for x in w],why,**kw)
Y="LX-Sys";V="LX-Svc";E="LX-Sec";P="LX-Script";R="LX-Trouble"
S(R,"5.1","A web service fails to start after a configuration change. The administrator runs the commands below. What is the MOST likely cause?\n```\n$ systemctl status nginx\nActive: failed (Result: exit-code)\n$ journalctl -u nginx -e\nnginx: [emerg] bind() to 0.0.0.0:80 failed (98: Address already in use)\n```",
 "Another process is already listening on port 80",["The nginx package is not installed|The service started and failed at bind.","The firewall is dropping outbound traffic|The error is a local bind failure.","The server has run out of disk space|The log shows a port conflict."],
 "Error 98 means the address and port are already in use by another process.")
S(R,"5.2","A database server becomes unresponsive each afternoon. The output below is captured at that time. Which action BEST addresses the cause?\n```\n$ free -m\n       total  used  free  available\nMem:    8000  7900    50       100\nSwap:   2000  1990    10\n```",
 "Find the memory-hungry process and fix the leak or add memory",["Reboot the server every afternoon|It hides the problem.","Add a larger swap file only|It slows the system further.","Disable the firewall to free memory|The firewall is not the cause."],
 "Memory and swap are exhausted, so the cause must be found and fixed or memory increased.")
S(R,"5.3","A user cannot SSH to a server. The administrator tests from the same network as shown. What does this MOST likely indicate?\n```\n$ ping -c 2 server\n2 packets transmitted, 2 received\n$ nc -vz server 22\nnc: connect to server port 22 (tcp) failed: Connection refused\n```",
 "The host answers but nothing listens on port 22",["The server is powered off|Pings succeed.","The network cable is unplugged|Pings succeed.","DNS is failing to resolve the name|The name resolved to an address."],
 "Connection refused means the host answered but no service listens on that port.")
S(R,"5.4","After a reboot, a server's /data directory is empty, but the disk was filled with files before. The administrator runs the commands below. What should be done?\n```\n$ mount | grep data\n$ grep data /etc/fstab\n/dev/sdb1 /data ext4 defaults 0 2\n```",
 "Mount the file system, then check why it did not mount at boot",["Recreate the files from scratch|The files are on the unmounted device.","Reinstall the operating system|It is unnecessary.","Change the permissions on /data to 777|Permissions do not mount a device."],
 "The device is not mounted, so the files exist on /dev/sdb1 and the mount issue must be fixed.")
S(R,"5.5","A cron job should run nightly but nothing happens. The crontab entry is below. What is the MOST likely problem?\n```\n30 2 * * * backup.sh\n```",
 "The script is not run by its full path",["Cron runs only on weekends|The fields say every day.","The minute and hour are reversed|30 2 means 02:30.","The job needs root's home directory|It is a path issue."],
 "Cron has a minimal PATH, so use the full path to the script.")
S(Y,"1.2","A logical volume is full. The volume group has free extents. The administrator wants to grow /var by 10 GB without downtime. Which commands do this on an ext4 file system?",
 "lvextend then resize2fs on the volume",["lvreduce -L +10G then mkfs.ext4|mkfs would erase data.","vgcreate then mount|These do not extend the volume.","fdisk then fsck|They do not grow the logical volume."],
 "Extend the logical volume first, then resize the file system.")
S(Y,"1.4","A service must start only after the network is up and must restart automatically if it crashes. Which systemd unit settings are BEST?",
 "After=network-online.target and Restart=on-failure",["Wants=multi-user.target only|It does not order after the network.","ExecStop=/bin/true|It does not restart the service.","Type=oneshot with no restart|It will not restart after a crash."],
 "After orders startup and Restart controls crash recovery.")
S(V,"2.2","A team wants the same Linux environment for development and production, with applications isolated from each other on the same host. Which technology BEST fits?",
 "Containers using a container runtime",["A shared home directory for all apps|It does not isolate.","One large script running all apps|It does not isolate.","Telnet access for developers|It is insecure and not isolation."],
 "Containers isolate applications and package their dependencies.")
S(E,"3.1","A company must allow a web server to accept HTTPS from anywhere but allow SSH only from the management network 10.0.5.0/24. Which firewall policy BEST meets this?",
 "Allow 443 anywhere and 22 from 10.0.5.0/24 only",["Allow all ports from anywhere|It is too open.","Block 443 and allow 22 from anywhere|It breaks the web service.","Allow 22 from anywhere for convenience|SSH would be exposed."],
 "Least privilege rules with a default deny limit exposure.")
S(E,"3.3","An administrator needs to stop users from reading each other's home directories, which are currently 755. Which command is BEST?",
 "chmod 700 on each home directory",["chmod 777 on /home|It allows everyone to read and write.","chown root on every file|Users lose their files.","chattr +a on /home|It only allows appends."],
 "700 gives the owner full access and others none.")
S(P,"4.1","A backup script should stop with an error message if the source directory is missing instead of continuing and deleting the old backup. Which approach is BEST?",
 "Check the directory and exit non-zero if missing",["Delete the old backup first, then test|It risks data loss.","Ignore the error codes to keep going|It hides failures.","Run the script twice for safety|It does not add checks."],
 "Validate inputs before destructive actions and fail loudly.")
