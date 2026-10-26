from qlib import Q
S="LX-Sec";A="LX-Script";T="LX-Trouble"
# ===== 3.1 Authentication and accounting =====
Q(S,"3.1","Which framework lets Linux applications use interchangeable authentication methods through configurable modules?",
 "PAM",[("SELinux","This is a mandatory access control system."),("LVM","This manages logical volumes."),("udev","This manages device nodes.")],
 "Pluggable Authentication Modules are configured under /etc/pam.d.")
Q(S,"3.1","Which log file typically records authentication attempts on Debian-based systems?",
 "/var/log/auth.log",[("/var/log/dmesg","This holds kernel messages."),("/var/log/boot.log","This holds boot messages."),("/var/log/cups","This holds print logs.")],
 "auth.log records logins, sudo use and SSH attempts; Red Hat systems use /var/log/secure.")
Q(S,"3.1","Which command shows recent login history from the wtmp file?",
 "last",[("lastlog -u","This shows each user's last login only."),("w","This shows current users."),("id","This shows identity information.")],
 "last reads /var/log/wtmp and lists logins and reboots.")
Q(S,"3.1","Which service provides Linux auditing of system calls and file access events?",
 "auditd",[("rsyslog","This handles log messages."),("chronyd","This keeps time."),("sshd","This provides remote login.")],
 "The audit daemon records events under rules defined with auditctl or rules files.")
Q(S,"3.1","Which protocol is commonly used to authenticate Linux users against a central directory such as Active Directory or OpenLDAP?",
 "LDAP",[("SNMP","This is for monitoring."),("NTP","This is for time."),("DHCP","This assigns addresses.")],
 "LDAP lets systems verify identities and fetch account data centrally.")
Q(S,"3.1","Which tool provides centralised Kerberos-based single sign-on in many Linux enterprise environments?",
 "SSSD with Kerberos",[("cron","This schedules jobs."),("logrotate","This rotates logs."),("rsync","This synchronises files.")],
 "SSSD caches identities and handles authentication with providers such as AD and IPA.")
# ===== 3.2 Firewalls =====
Q(S,"3.2","Which command adds a permanent rule allowing HTTP using firewalld?",
 "firewall-cmd --permanent --add-service=http",[("ufw allow 80/tcp comment web","This uses ufw."),("iptables -F INPUT && iptables -P INPUT ACCEPT","This flushes rules."),("nft flush ruleset && systemctl stop firewalld","This clears rules.")],
 "Add --permanent, then reload to apply to the runtime configuration.")
Q(S,"3.2","Which firewall front end is the default on Ubuntu and is designed to be simple?",
 "ufw",[("firewalld","This is used on RHEL."),("pf","This is used on BSD systems."),("nftables only","This is the backend framework.")],
 "ufw wraps iptables or nftables with a simpler syntax.")
Q(S,"3.2","Which iptables chain handles packets destined for the local machine?",
 "INPUT",[("OUTPUT","This handles locally generated packets."),("FORWARD","This handles routed packets."),("PREROUTING","This is in the nat and mangle tables.")],
 "INPUT applies to incoming traffic addressed to the host.")
Q(S,"3.2","Which kernel framework has largely replaced iptables as the modern packet filtering framework?",
 "nftables",[("SELinux","This is a MAC system."),("AppArmor","This is a MAC system."),("netfilter hooks only","Netfilter is the underlying hook framework.")],
 "nftables uses a unified rule syntax on top of netfilter.")
Q(S,"3.2","A default-deny firewall policy means:",
 "Traffic is blocked unless a rule explicitly allows it",[("Traffic is allowed unless blocked","This is default allow."),("Only outbound traffic is filtered","This does not describe default deny."),("All traffic is logged but allowed","This is not blocking.")],
 "Default deny is a safer baseline.")
Q(S,"3.2","Which command lists current iptables rules with packet counters in numeric form?",
 "iptables -L -n -v",[("iptables -F INPUT && iptables -P INPUT ACCEPT","This flushes rules."),("iptables -X","This deletes chains."),("iptables -Z","This zeroes counters.")],
 "-L lists, -n numeric, -v verbose with counters.")
# ===== 3.3 OS hardening =====
Q(S,"3.3","Which SELinux mode logs policy violations but does not block them?",
 "Permissive",[("Enforcing","This blocks violations."),("Disabled","This turns SELinux off."),("Strict","This is a policy type, not a mode.")],
 "Permissive mode is used for testing and troubleshooting.")
Q(S,"3.3","Which command shows the current SELinux mode?",
 "getenforce",[("setenforce","This changes the mode."),("sestatus -x","This is not the standard form."),("selinuxdefcon","This shows default contexts.")],
 "getenforce prints Enforcing, Permissive or Disabled.")
Q(S,"3.3","Which command restores default SELinux contexts on a file?",
 "restorecon",[("chcon -R only","This sets contexts manually."),("chmod","This changes permissions."),("setfacl","This sets ACLs.")],
 "restorecon applies the policy-defined context.")
Q(S,"3.3","Which mandatory access control system is used by default on Ubuntu and uses path-based profiles?",
 "AppArmor",[("SELinux","This is label-based."),("TOMOYO only","This is not Ubuntu's default."),("PAM","This is for authentication.")],
 "AppArmor confines programs by profile.")
Q(S,"3.3","Which sysctl setting disables IP forwarding on a host that is not a router?",
 "net.ipv4.ip_forward = 0",[("net.ipv4.ip_forward = 1","This enables forwarding."),("vm.swappiness = 0","This is a memory setting."),("kernel.pid_max = 0","This is a PID setting.")],
 "Disabling forwarding prevents the host from routing packets.")
Q(S,"3.3","Which mount option prevents execution of binaries on a filesystem such as /tmp?",
 "noexec",[("nosuid","This ignores setuid bits."),("ro","This mounts read only."),("sync","This forces synchronous writes.")],
 "noexec blocks running programs from the mount.")
Q(S,"3.3","Which practice reduces attack surface on a server?",
 "Remove or disable unused packages and services",[("Install every available package","This increases the attack surface."),("Leave default passwords","Defaults are widely known."),("Open all ports for convenience","This increases exposure.")],
 "Fewer components mean fewer vulnerabilities.")
Q(S,"3.3","Which setting in sshd_config prevents direct root login over SSH?",
 "PermitRootLogin no",[("PermitEmptyPasswords yes","This weakens security."),("PasswordAuthentication yes","This allows password logins."),("X11Forwarding yes","This forwards graphical sessions.")],
 "Administrators should log in as normal users and escalate with sudo.")
# ===== 3.4 Account security =====
Q(S,"3.4","Which setting is the strongest practice for SSH authentication?",
 "Public key authentication with passwords disabled",[("Password authentication only","Passwords can be guessed."),("Empty passwords allowed","This is insecure."),("Shared root password","This is insecure.")],
 "Key pairs resist brute force; disabling passwords removes guessing risk.")
Q(S,"3.4","Which command generates an SSH key pair?",
 "ssh-keygen",[("ssh-copy-id","This installs a public key on a server."),("ssh-agent","This holds decrypted keys."),("scp","This copies files.")],
 "ssh-keygen creates private and public keys.")
Q(S,"3.4","Which command copies your public key to a remote server's authorized_keys?",
 "ssh-copy-id",[("ssh-keygen","This creates keys."),("ssh-keyscan","This collects host keys."),("sftp","This transfers files.")],
 "ssh-copy-id appends the key and sets permissions correctly.")
Q(S,"3.4","Which tool temporarily bans IP addresses after repeated failed login attempts by watching logs?",
 "fail2ban",[("logrotate","This rotates logs."),("rsync","This synchronises files."),("chrony","This keeps time.")],
 "fail2ban updates firewall rules to block abusive hosts.")
Q(S,"3.4","Which command forces a user to change their password at next login?",
 "chage -d 0 user",[("passwd -l user","This locks the account."),("usermod -s /sbin/nologin","This changes the shell."),("userdel user","This deletes the account.")],
 "chage -d 0 expires the password immediately.")
Q(S,"3.4","What permission should an SSH private key file have?",
 "600",[("644","Others could read it."),("777","Everyone has full access."),("755","Others could read it.")],
 "SSH refuses keys readable by others.")
Q(S,"3.4","Which file lists public keys allowed to log in as a given user over SSH?",
 "~/.ssh/authorized_keys",[("~/.ssh/known_hosts","This records server host keys."),("/etc/ssh/ssh_config","This is client configuration."),("~/.bashrc","This is a shell startup file.")],
 "authorized_keys stores accepted public keys per account.")
# ===== 3.5 Cryptography =====
Q(S,"3.5","Which tool is commonly used to create and manage a LUKS-encrypted volume?",
 "cryptsetup",[("mkfs.xfs","This creates a filesystem."),("fdisk","This edits partitions."),("rsync","This synchronises files.")],
 "cryptsetup provides dm-crypt and LUKS operations.")
Q(S,"3.5","Which command generates a SHA-256 checksum of a file?",
 "sha256sum file",[("md5sum file","This uses MD5."),("cksum file","This uses a CRC."),("base64 file","This encodes data.")],
 "sha256sum prints the SHA-256 digest.")
Q(S,"3.5","Which command-line tool can encrypt and sign files using OpenPGP?",
 "gpg",[("gzip","This compresses."),("diff","This compares files."),("tar","This archives files.")],
 "GnuPG implements OpenPGP encryption and signatures.")
Q(S,"3.5","Which OpenSSL command can display the details of an X.509 certificate file?",
 "openssl x509 -in cert.pem -text -noout",[("openssl rand -hex 16","This generates random bytes."),("openssl dgst -sha256","This computes a hash."),("openssl enc -aes-256-cbc","This encrypts data.")],
 "openssl x509 parses and prints certificates.")
Q(S,"3.5","Which type of key must be kept secret in a public key infrastructure?",
 "Private key",[("Public key","This is shared openly."),("Certificate chain","This is shared."),("Certificate serial number","This is public information.")],
 "Anyone holding the private key can decrypt or impersonate.")
Q(S,"3.5","Which protocol replaced SSL for securing network connections such as HTTPS?",
 "TLS",[("IPX","This is an old network protocol."),("NetBEUI","This is an old Microsoft protocol."),("Telnet","This is unencrypted remote login.")],
 "TLS is the successor to SSL.")
# ===== 3.6 Compliance =====
Q(S,"3.6","Which tool can scan a Linux system against SCAP security baselines such as CIS or STIG?",
 "OpenSCAP",[("rsync","This synchronises files."),("lsblk","This lists block devices."),("chronyc","This reports time status.")],
 "OpenSCAP evaluates configuration against compliance profiles.")
Q(S,"3.6","Why do organisations keep system logs for a defined retention period?",
 "To support investigations and compliance",[("To reduce disk space use","Retention uses space."),("To avoid monitoring","Logs support monitoring."),("To speed up boot","Logs do not speed boot.")],
 "Retention policies are often set by regulation or contract.")
Q(S,"3.6","Which concept requires that sensitive configuration changes be recorded and attributable to a person?",
 "Auditing and accountability",[("Load balancing","This distributes traffic."),("Thin provisioning","This allocates storage on demand."),("Swapping","This moves memory pages.")],
 "Audit trails tie actions to identities.")
Q(S,"3.6","What does the principle of least privilege mean for sudo configuration?",
 "Grant only the specific commands a user needs",[("Grant ALL commands to every user","This is excessive."),("Allow passwordless root to everyone","This is insecure."),("Use one shared account for admins","This removes accountability.")],
 "Narrow sudo rules limit damage from mistakes or compromise.")
# ===== 4.1 Automation =====
Q(A,"4.1","Which tool uses YAML playbooks to automate configuration management over SSH without agents?",
 "Ansible",[("Puppet","This typically uses agents."),("Chef","This typically uses agents."),("Nagios","This is for monitoring.")],
 "Ansible is agentless and uses SSH by default.")
Q(A,"4.1","Which Ansible term describes a file listing hosts to be managed?",
 "Inventory",[("Playbook","This lists tasks to run."),("Role","This packages tasks and files."),("Handler","This runs when notified.")],
 "The inventory defines hosts and groups.")
Q(A,"4.1","Which property means running an automation task repeatedly has the same result as running it once?",
 "Idempotence",[("Concurrency","This is about parallelism."),("Latency","This is delay."),("Redundancy","This is duplication for resilience.")],
 "Idempotent tasks change state only if needed.")
Q(A,"4.1","Which tool provisions infrastructure from declarative configuration files and tracks state?",
 "Terraform",[("Ansible ad hoc commands","These execute actions without state tracking."),("cron","This schedules jobs."),("rsyslog","This handles logs.")],
 "Terraform plans and applies changes to match the declared state.")
Q(A,"4.1","Which tool is used to automate the initial configuration of cloud instances at first boot using user data?",
 "cloud-init",[("fsck","This checks filesystems."),("grub-install","This installs a bootloader."),("modprobe","This loads modules.")],
 "cloud-init applies configuration such as users and packages at launch.")
Q(A,"4.1","Which orchestration platform automates deployment, scaling and management of containers?",
 "Kubernetes",[("Git","This is version control."),("Make","This builds software."),("Bash","This is a shell.")],
 "Kubernetes schedules and manages containerised workloads.")
Q(A,"4.1","Which statement best describes infrastructure as code?",
 "Managing infrastructure through version-controlled definition files",[("Documenting servers in a spreadsheet","This is documentation, not code."),("Configuring each server by hand","This is manual."),("Replacing servers with containers only","This is not the definition.")],
 "IaC makes environments reproducible and reviewable.")
# ===== 4.2 Shell scripting =====
Q(A,"4.2","Which line at the top of a script tells the system to run it with Bash?",
 "#!/bin/bash",[("#bash/bin!","This is not valid."),("!#/bin/bash","This is reversed."),("//bin/bash","This is not valid.")],
 "The shebang names the interpreter.")
Q(A,"4.2","Which command makes a script executable by its owner?",
 "chmod u+x script.sh",[("chown u+x script.sh","chown changes owner."),("mkdir u+x script.sh","This creates directories."),("sudo script.sh","This runs a command with privileges.")],
 "u+x adds execute permission for the owner.")
Q(A,"4.2","Which variable holds the exit status of the last command in Bash?",
 "$?",[("$$","This is the shell's PID."),("$#","This is the argument count."),("$0","This is the script name.")],
 "A status of 0 means success.")
Q(A,"4.2","In a Bash script, what does $1 represent?",
 "The first command-line argument",[("The script name","That is $0."),("The number of arguments","That is $#."),("All arguments","That is $@ or $*.")],
 "Positional parameters start at $1.")
Q(A,"4.2","Which construct repeats commands for each item in a list in Bash?",
 "for item in list; do ...; done",[("if list; then ...; fi","This is a conditional."),("case $x in ...; esac","This matches patterns."),("function name() { ...; }","This defines a function.")],
 "A for loop iterates over words in a list.")
Q(A,"4.2","Which test checks whether a file exists and is a regular file in Bash?",
 "[ -f file ]",[("[ -d file ]","This tests for a directory."),("[ -x file ]","This tests for execute permission."),("[ -z file ]","This tests for an empty string.")],
 "-f is true for a regular file.")
Q(A,"4.2","What does 'set -e' do in a Bash script?",
 "Exits the script when a command fails",[("Prints every command","That is set -x."),("Treats unset variables as errors","That is set -u."),("Disables globbing","That is set -f.")],
 "set -e stops on non-zero exit codes in most cases.")
Q(A,"4.2","Which command captures a command's output into a variable?",
 "result=$(command)",[("result=command","This assigns the text."),("result<command","This is not valid."),("result|command","This is a pipe.")],
 "Command substitution replaces $(...) with the output.")
Q(A,"4.2","Which operator runs the second command only if the first one succeeds?",
 "&&",[("||","This runs the second if the first fails."),(";","This always runs the second."),("&","This runs the first in the background.")],
 "&& chains commands conditionally on success.")
# ===== 4.3 Python basics =====
Q(A,"4.3","Which Python data type stores key-value pairs?",
 "Dictionary",[("List","This is an ordered collection."),("Tuple","This is an immutable sequence."),("Set","This is an unordered collection of unique values.")],
 "Dictionaries map keys to values.")
Q(A,"4.3","Which keyword defines a function in Python?",
 "def",[("func","This is not a Python keyword."),("function","This is not a Python keyword."),("lambda only","This defines anonymous functions.")],
 "def introduces a named function.")
Q(A,"4.3","Which statement imports the standard library module for operating system interfaces?",
 "import os",[("include os","This is not Python."),("using os","This is not Python."),("require os","This is not Python.")],
 "The os module provides OS-level functions.")
Q(A,"4.3","What does the output of print(type([1,2,3])) show?",
 "<class 'list'>",[("<class 'tuple'>","Square brackets make a list."),("<class 'dict'>","A dict uses braces with keys."),("<class 'set'>","A set uses braces.")],
 "Square brackets create a list.")
Q(A,"4.3","Which construct handles errors raised during execution in Python?",
 "try/except",[("if/else","This is conditional logic."),("for/while","These are loops."),("import/from","These load modules.")],
 "except blocks catch exceptions raised in the try block.")
Q(A,"4.3","Which command installs a third-party Python package from PyPI?",
 "pip install package",[("apt install package","This uses the OS package manager."),("python install package","This is not valid."),("git install package","This is not valid.")],
 "pip installs Python packages.")
Q(A,"4.3","Why use a Python virtual environment?",
 "To isolate project dependencies",[("To make Python run faster","It does not speed execution."),("To encrypt source code","It does not encrypt."),("To remove the need for pip","It uses pip.")],
 "Virtual environments prevent version conflicts.")
Q(A,"4.3","Which Python expression produces 2 raised to the power 3?",
 "2 ** 3",[("2 ^ 3","This is bitwise XOR."),("2 // 3","This is floor division."),("2 % 3","This is modulus.")],
 "** is the exponent operator.")
# ===== 4.4 Version control =====
Q(A,"4.4","Which Git command records staged changes into the repository history?",
 "git commit",[("git add","This stages changes."),("git push","This sends commits to a remote."),("git clone","This copies a repository.")],
 "A commit creates a snapshot with a message.")
Q(A,"4.4","Which Git command downloads and integrates changes from a remote into the current branch?",
 "git pull",[("git push","This uploads commits."),("git init","This creates a repository."),("git status","This shows state.")],
 "git pull is fetch plus merge or rebase.")
Q(A,"4.4","Which Git command creates and switches to a new branch in one step?",
 "git switch -c feature",[("git branch -d feature","This deletes a branch."),("git merge feature","This merges."),("git log feature","This shows history.")],
 "git switch -c (or git checkout -b) creates and switches.")
Q(A,"4.4","Which file tells Git to ignore certain files such as build output?",
 ".gitignore",[(".gitkeep","This keeps empty directories."),(".gitattributes","This sets attributes."),("README.md","This is documentation.")],
 "Patterns in .gitignore stop untracked files being added.")
Q(A,"4.4","Which Git command shows differences between the working directory and the staging area?",
 "git diff",[("git log","This lists commits."),("git remote","This lists remotes."),("git tag","This manages tags.")],
 "git diff shows unstaged changes.")
Q(A,"4.4","What is the purpose of a merge conflict resolution?",
 "To decide how conflicts are combined",[("To delete the branch","This is not required."),("To encrypt the repository","This is not related."),("To change the commit author","This is not related.")],
 "Git cannot automatically combine overlapping edits.")
# ===== 4.5 AI best practices =====
Q(A,"4.5","An administrator uses an AI assistant to generate a shell script. What should they do before running it in production?",
 "Review and test it in a safe environment",[("Run it as root immediately","This is risky."),("Assume it is correct","AI output can be wrong."),("Remove all comments","This does not make it safe.")],
 "AI-generated code must be reviewed like any other untrusted code.")
Q(A,"4.5","Which information should never be pasted into a public AI chat service?",
 "Passwords, private keys and confidential customer data",[("Public documentation text","This is public."),("A generic command question","This is generally safe."),("The name of a public open-source tool","This is public.")],
 "Secrets and sensitive data can be exposed or retained.")
Q(A,"4.5","What is a known risk of relying on generated code without understanding it?",
 "It may contain bugs or insecure patterns",[("It always runs slower","This is not guaranteed."),("It cannot be edited","It can be edited."),("It is always more secure","This is not guaranteed.")],
 "Understanding and validating output is essential.")
Q(A,"4.5","Which practice improves the quality of prompts when asking an AI for a Linux command?",
 "State the distribution, version, goal and constraints",[("Keep the request as vague as possible","Vague prompts give vague answers."),("Omit the operating system","Commands differ between systems."),("Ask for every possible option at once","This reduces focus.")],
 "Context helps produce accurate, relevant answers.")
# ===== 5.1 System monitoring =====
Q(T,"5.1","Which command shows real-time CPU, memory and process usage?",
 "top",[("df","This shows disk space."),("lsblk","This lists block devices."),("uname","This shows kernel information.")],
 "top displays live resource use per process.")
Q(T,"5.1","Which command displays memory usage including swap in human-readable units?",
 "free -h",[("df -h","This shows filesystem space."),("du -sh","This shows directory size."),("ls -lh","This lists files.")],
 "free reports total, used and available memory.")
Q(T,"5.1","What do the three numbers in the output of uptime represent?",
 "Load averages for 1, 5 and 15 minutes",[("CPU temperatures","This is not shown."),("Memory in MB","This is not shown."),("Disk IOPS","This is not shown.")],
 "Load average counts processes running or waiting.")
Q(T,"5.1","Which log is read with journalctl -b -1?",
 "Messages from the previous boot",[("Messages from the current boot","That is journalctl -b."),("Kernel ring buffer only","That is dmesg."),("Audit events only","That is ausearch.")],
 "-b -1 selects the prior boot's journal.")
Q(T,"5.1","Which command shows I/O statistics per device and CPU use?",
 "iostat",[("netstat","This shows network connections."),("lsof","This lists open files."),("nice","This sets priority.")],
 "iostat reports disk throughput and utilisation.")
Q(T,"5.1","Which tool lists open files and the processes using them?",
 "lsof",[("ps","This lists processes."),("lsblk","This lists block devices."),("lspci","This lists PCI devices.")],
 "lsof shows files, sockets and ports in use.")
Q(T,"5.1","Which command displays virtual memory, process and CPU statistics at an interval?",
 "vmstat 2",[("df 2","This is not valid for intervals."),("du 2","This is not valid for intervals."),("who 2","This is not valid.")],
 "vmstat 2 prints statistics every two seconds.")
# ===== 5.2 Hardware and storage =====
Q(T,"5.2","A filesystem reports 'No space left on device' even though df -h shows free blocks. What should be checked?",
 "Inode usage with df -i",[("CPU temperature","This is unrelated."),("Swap size","This is unrelated."),("Time zone","This is unrelated.")],
 "A filesystem can run out of inodes before it runs out of blocks.")
Q(T,"5.2","Which tool checks a disk's SMART health data?",
 "smartctl",[("lsblk","This lists devices."),("badblocks only","This scans for bad blocks."),("fdisk","This edits partitions.")],
 "smartctl reads self-monitoring data from drives.")
Q(T,"5.2","Which command checks and repairs an unmounted ext4 filesystem?",
 "fsck",[("mkfs","This creates a filesystem."),("mount","This attaches a filesystem."),("tune2fs","This adjusts parameters.")],
 "fsck verifies and repairs filesystem consistency.")
Q(T,"5.2","A mounted filesystem has become read-only after errors. What is the most likely cause?",
 "The kernel remounted it read-only on errors",[("The user ran sudo","This does not cause it."),("The hostname changed","This does not cause it."),("The firewall blocked SSH","This does not cause it.")],
 "Many filesystems remount read-only on error to protect data.")
Q(T,"5.2","Which command shows which process is using a mount point that cannot be unmounted?",
 "lsof +f -- /mnt or fuser -m /mnt",[("ping /mnt","This tests networks."),("uname /mnt","This is invalid."),("dig /mnt","This queries DNS.")],
 "These tools identify open files that block unmounting.")
Q(T,"5.2","After adding a disk to a live system, which command can rescan SCSI buses to detect it without a reboot?",
 "echo '- - -' > /sys/class/scsi_host/host0/scan",[("systemctl daemon-reload && systemctl restart udev","This reloads unit files."),("hostnamectl set-hostname newdisk","This sets the hostname."),("timedatectl set-ntp true","This manages time.")],
 "Writing wildcards to the scan file triggers rediscovery.")
# ===== 5.3 Networking =====
Q(T,"5.3","Which command tests basic reachability to a host using ICMP?",
 "ping",[("dig","This queries DNS."),("curl","This transfers data using URLs."),("ss","This lists sockets.")],
 "ping sends echo requests.")
Q(T,"5.3","Which command shows the hops a packet takes to a destination?",
 "traceroute",[("ping","This tests reachability."),("nslookup","This queries DNS."),("ip link","This shows interfaces.")],
 "traceroute reveals the path and latency per hop.")
Q(T,"5.3","Which command queries a DNS server and shows detailed responses?",
 "dig",[("ping","This tests reachability."),("traceroute","This traces paths."),("nc","This opens network connections.")],
 "dig is the standard DNS troubleshooting tool.")
Q(T,"5.3","A host can ping 8.8.8.8 but cannot resolve names. What is the most likely problem?",
 "DNS configuration",[("A bad network cable","Connectivity by IP works."),("An unplugged power cable","The host is responding."),("A full disk","This is unrelated.")],
 "IP connectivity works, so name resolution is the issue.")
Q(T,"5.3","Which command checks whether a remote TCP port is open?",
 "nc -zv host 443",[("ls host 443","This lists files."),("cat host 443","This prints files."),("df host 443","This shows disk space.")],
 "nc -zv scans without sending data and prints the result.")
Q(T,"5.3","Which command displays the link state and MAC address of interfaces?",
 "ip link",[("ip route","This shows routes."),("ip neigh","This shows ARP entries."),("ss -s","This shows socket statistics.")],
 "ip link shows interface state, MTU and MAC addresses.")
Q(T,"5.3","Which command captures packets on an interface for analysis?",
 "tcpdump",[("ping","This sends echo requests."),("curl","This transfers data."),("lsblk","This lists block devices.")],
 "tcpdump captures and displays packets.")
Q(T,"5.3","A service is running but clients cannot connect. Which command confirms whether it listens on the expected port?",
 "ss -tlnp",[("ip addr","This lists addresses."),("hostname","This shows the name."),("date","This shows the time.")],
 "-p shows the owning process, -l listening, -n numeric.")
# ===== 5.4 Security troubleshooting =====
Q(T,"5.4","A web server cannot read content in a directory, and SELinux is enforcing. Where should you look first for denials?",
 "/var/log/audit/audit.log",[("/var/log/dmesg only","The audit log records AVC denials."),("/etc/hosts","This maps names."),("/var/log/cups","This holds print logs.")],
 "AVC denials are logged by auditd.")
Q(T,"5.4","A user cannot log in over SSH using a key. The key file permissions are 666. What is the likely cause?",
 "SSH rejects keys that are too open",[("DNS is slow","This does not block key use."),("The kernel is old","This is unrelated."),("The disk is full","This is unrelated.")],
 "Private keys must be unreadable by others.")
Q(T,"5.4","Which tool helps analyse and suggest fixes for SELinux denials?",
 "sealert or audit2allow",[("lsblk","This lists devices."),("modprobe","This loads modules."),("crontab","This edits scheduled jobs.")],
 "These tools interpret AVC messages and propose policy changes.")
Q(T,"5.4","A sudo command fails with 'user is not in the sudoers file'. What is the correct fix?",
 "Add the user or their group to sudoers using visudo",[("Change the user's shell to /bin/false","This blocks login."),("Delete the user's home directory","This is destructive."),("Rename the host","This is unrelated.")],
 "Grant access properly through sudoers.")
Q(T,"5.4","Which command checks a user's account lock status and password ageing?",
 "passwd -S user or chage -l user",[("ls -l user","This lists files."),("who user","This shows logins."),("uname user","This shows system information.")],
 "These show whether an account is locked and when passwords expire.")
Q(T,"5.4","A firewall rule blocks traffic that should be allowed. What is the best first step?",
 "Review rule order and logs, then test",[("Disable the firewall permanently","This removes protection."),("Delete all rules","This removes protection."),("Reboot repeatedly","This does not help.")],
 "Methodical changes keep protection while fixing the issue.")
# ===== 5.5 Performance =====
Q(T,"5.5","A server has high load but low CPU use. Which resource is the most likely bottleneck?",
 "Disk or network I/O",[("The monitor","This is unrelated."),("Keyboard layout","This is unrelated."),("System clock","This is unrelated.")],
 "Processes waiting on I/O raise load without using CPU.")
Q(T,"5.5","Which command shows which process is using the most memory when sorted?",
 "ps aux --sort=-%mem",[("ls -lS","This sorts files by size."),("df -hT","This shows filesystem types."),("who -a","This shows logged-in users.")],
 "Sorting by memory identifies heavy processes.")
Q(T,"5.5","A system is swapping heavily. What is the most direct remedy?",
 "Add RAM or reduce memory use",[("Add more cron jobs","This increases load."),("Increase screen resolution","This is unrelated."),("Rename the swap file","This does not help.")],
 "Heavy swapping means insufficient memory for the workload.")
Q(T,"5.5","Which command lists processes waiting on I/O and shows blocked processes?",
 "vmstat",[("whoami","This shows the user."),("pwd","This shows the directory."),("echo","This prints text.")],
 "The b column in vmstat shows blocked processes.")
Q(T,"5.5","Which setting controls how aggressively the kernel moves memory pages to swap?",
 "vm.swappiness",[("kernel.hostname","This is the hostname."),("net.ipv4.ip_forward","This enables routing."),("fs.file-max","This sets open file limits.")],
 "Lower values make the kernel prefer keeping pages in RAM.")
Q(T,"5.5","A process cannot open any more files and reports 'Too many open files'. Which limit is likely reached?",
 "The file descriptor limit (ulimit -n)",[("The CPU frequency","This is unrelated."),("The screen size","This is unrelated."),("The swap partition size","This is unrelated.")],
 "Processes are limited in open file descriptors.")
