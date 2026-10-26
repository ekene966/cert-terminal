from qlib import Q
Y="LX-Sys";V="LX-Svc"
# ===== 1.1 Linux basics =====
Q(Y,"1.1","Which directory holds system-wide configuration files according to the Filesystem Hierarchy Standard?",
 "/etc",[("/var","Variable data such as logs lives here."),("/usr","User programs and libraries live here."),("/opt","Optional third-party software lives here.")],
 "/etc stores host-specific configuration files.")
Q(Y,"1.1","Which directory typically stores log files that change while the system runs?",
 "/var/log",[("/etc/log","This is not a standard location."),("/usr/log","This is not a standard location."),("/boot/log","This is not a standard location.")],
 "/var holds variable data and /var/log holds most logs.")
Q(Y,"1.1","Which directory contains the kernel and bootloader files needed at startup?",
 "/boot",[("/lib","This holds shared libraries."),("/sbin","This holds system binaries."),("/srv","This holds data served by the system.")],
 "/boot contains the kernel image, initramfs and bootloader files.")
Q(Y,"1.1","Which command shows the full path of the current working directory?",
 "pwd",[("ls","This lists directory contents."),("cd","This changes directory."),("whoami","This shows the current user.")],
 "pwd prints the working directory.")
Q(Y,"1.1","Which pseudo-filesystem exposes information about running processes and kernel parameters?",
 "/proc",[("/mnt","This is a mount point directory."),("/media","This holds removable media mounts."),("/home","This holds user home directories.")],
 "/proc is a virtual filesystem showing process and system information.")
Q(Y,"1.1","Which command displays the kernel release currently running?",
 "uname -r",[("uname -n","This prints the hostname."),("uptime","This shows time since boot."),("lsmod","This lists loaded modules.")],
 "uname -r prints the kernel release.")
Q(Y,"1.1","Which file contains the standard initial login name and shell for local accounts?",
 "/etc/passwd",[("/etc/shadow","This holds password hashes."),("/etc/group","This lists groups."),("/etc/hosts","This maps names to addresses.")],
 "/etc/passwd lists accounts with UID, GID, home and shell.")
Q(Y,"1.1","Which init system is used by most modern mainstream distributions to start services?",
 "systemd",[("SysVinit only","This is an older system."),("Upstart only","This is largely retired."),("cron","This schedules jobs.")],
 "systemd manages services, targets and logging on most distributions.")
# ===== 1.2 Device management =====
Q(Y,"1.2","Which command lists block devices such as disks and partitions in a tree?",
 "lsblk",[("lspci","This lists PCI devices."),("lsusb","This lists USB devices."),("lscpu","This shows CPU information.")],
 "lsblk shows disks, partitions and mount points.")
Q(Y,"1.2","Which command lists PCI devices such as network and graphics cards?",
 "lspci",[("lsusb","This lists USB devices."),("lsblk","This lists block devices."),("lsmod","This lists kernel modules.")],
 "lspci enumerates hardware attached to the PCI bus.")
Q(Y,"1.2","Which system manages device nodes dynamically in /dev on modern Linux systems?",
 "udev",[("cron","This schedules jobs."),("rsyslog","This handles logging."),("crond","This runs scheduled jobs.")],
 "udev creates and removes device files and applies rules when devices appear.")
Q(Y,"1.2","Which command loads a kernel module and its dependencies?",
 "modprobe",[("insmod only","insmod does not resolve dependencies."),("lsmod","This lists loaded modules."),("depmod","This builds dependency maps.")],
 "modprobe loads modules and the modules they depend on.")
Q(Y,"1.2","Which command lists the currently loaded kernel modules?",
 "lsmod",[("modprobe","This loads modules."),("dmesg","This shows kernel messages."),("lspci","This lists PCI devices.")],
 "lsmod reads /proc/modules and displays loaded modules.")
Q(Y,"1.2","Which command shows kernel ring buffer messages such as hardware detection at boot?",
 "dmesg",[("journalctl --user","This shows the user journal."),("last","This shows login history."),("who","This shows logged-in users.")],
 "dmesg prints kernel messages useful for hardware troubleshooting.")
# ===== 1.3 Storage management =====
Q(Y,"1.3","Which command displays free and used space on mounted filesystems?",
 "df -h",[("du -sh","This summarises directory size."),("lsblk","This lists block devices."),("fdisk -l","This lists partition tables.")],
 "df reports filesystem usage; -h makes it human-readable.")
Q(Y,"1.3","Which command estimates how much disk space a directory uses?",
 "du -sh",[("df -h","This shows filesystem usage."),("lsblk","This lists devices."),("mount","This lists or mounts filesystems.")],
 "du summarises space used by files and directories.")
Q(Y,"1.3","Which file defines filesystems to mount automatically at boot?",
 "/etc/fstab",[("/etc/mtab","This reflects current mounts."),("/etc/hosts","This maps names to addresses."),("/etc/exports","This defines NFS exports.")],
 "/etc/fstab lists devices, mount points, types and options.")
Q(Y,"1.3","Which LVM object is a pool of physical volumes from which logical volumes are created?",
 "Volume group",[("Logical volume","This is carved from the group."),("Physical extent group only","This is not the main grouping object."),("Mount point","This is a directory used for mounting.")],
 "Physical volumes are combined into a volume group, then logical volumes are created from it.")
Q(Y,"1.3","Which command extends an ext4 filesystem to fill its enlarged logical volume?",
 "resize2fs",[("mkfs.ext4","This formats and would destroy data."),("fsck","This checks consistency."),("mount -o remount","This changes mount options.")],
 "resize2fs grows or shrinks ext2, ext3 and ext4 filesystems.")
Q(Y,"1.3","Which RAID level mirrors data across two or more disks?",
 "RAID 1",[("RAID 0","This stripes without redundancy."),("RAID 5","This uses distributed parity."),("RAID 6","This uses double parity.")],
 "RAID 1 duplicates data for redundancy.")
Q(Y,"1.3","Which RAID level stripes data with no redundancy for best speed?",
 "RAID 0",[("RAID 1","This mirrors."),("RAID 5","This adds parity."),("RAID 10","This combines mirroring and striping.")],
 "RAID 0 offers performance but any disk failure loses the array.")
Q(Y,"1.3","Which command creates a filesystem on a partition?",
 "mkfs",[("mount","This attaches a filesystem."),("fdisk","This edits partition tables."),("lsblk","This lists devices.")],
 "mkfs builds a filesystem such as ext4 or xfs on a device.")
Q(Y,"1.3","Which filesystem is the default on many Red Hat based distributions and supports large files and parallel I/O?",
 "XFS",[("FAT32","This is limited and non-journaled."),("ext2","This lacks journaling."),("NTFS","This is native to Windows.")],
 "XFS is a high-performance journaling filesystem.")
# ===== 1.4 Network configuration =====
Q(Y,"1.4","Which command shows IP addresses assigned to interfaces on modern Linux systems?",
 "ip addr",[("ifup","This brings an interface up."),("nslookup","This queries DNS."),("traceroute","This traces paths.")],
 "ip addr (or ip a) lists addresses; it replaces ifconfig.")
Q(Y,"1.4","Which file typically lists the DNS servers used by the resolver on many systems?",
 "/etc/resolv.conf",[("/etc/hosts","This maps names locally."),("/etc/nsswitch.conf","This sets lookup order."),("/etc/hostname","This stores the hostname.")],
 "resolv.conf holds nameserver entries, though it may be managed by systemd-resolved.")
Q(Y,"1.4","Which command shows the routing table?",
 "ip route",[("ip link","This shows link layer details."),("ss -tuln","This lists sockets."),("arp -a","This shows ARP entries.")],
 "ip route lists routes and the default gateway.")
Q(Y,"1.4","Which tool manages connections on systems that use NetworkManager from the command line?",
 "nmcli",[("nmap","This scans networks."),("netstat -r","This shows routes."),("ifconfig","This is deprecated.")],
 "nmcli controls NetworkManager connections and devices.")
Q(Y,"1.4","Which command lists listening TCP and UDP sockets with numeric ports?",
 "ss -tuln",[("ip addr","This lists addresses."),("ping","This tests reachability."),("dig","This queries DNS.")],
 "ss shows sockets; -t TCP, -u UDP, -l listening, -n numeric.")
Q(Y,"1.4","Which file maps hostnames to IP addresses locally before DNS is consulted by default?",
 "/etc/hosts",[("/etc/resolv.conf","This lists nameservers."),("/etc/passwd","This lists accounts."),("/etc/fstab","This lists mounts.")],
 "/etc/hosts provides local name resolution.")
Q(Y,"1.4","A bonded interface combining two NICs in active-backup mode primarily provides:",
 "Failover if one link fails",[("Double the bandwidth for one connection","Active-backup does not add bandwidth."),("Encryption of traffic","Bonding does not encrypt."),("DNS caching","Bonding does not cache DNS.")],
 "Active-backup keeps one link active with another standby.")
# ===== 1.5 Shell operations =====
Q(Y,"1.5","Which operator sends the output of one command to the input of another?",
 "|",[(">","This redirects output to a file."),("&&","This runs the next command if the first succeeds."),(";","This separates commands.")],
 "A pipe passes standard output of the left command to the right command's standard input.")
Q(Y,"1.5","Which redirection appends output to a file rather than overwriting it?",
 ">>",[(">","This overwrites."),("<","This reads input from a file."),("2>","This redirects errors only.")],
 ">> appends to the end of the file.")
Q(Y,"1.5","Which command searches text for lines matching a pattern?",
 "grep",[("sed","This edits streams."),("cut","This extracts fields."),("sort","This orders lines.")],
 "grep prints lines that match a pattern.")
Q(Y,"1.5","What does the command 'cat file | wc -l' output?",
 "The number of lines in the file",[("The number of words","wc -w counts words."),("The number of bytes","wc -c counts bytes."),("The file's permissions","wc does not show permissions.")],
 "wc -l counts newline characters, giving the line count.")
Q(Y,"1.5","Which variable holds the list of directories searched for executable commands?",
 "PATH",[("HOME","This is the user's home directory."),("SHELL","This is the user's login shell."),("PWD","This is the working directory.")],
 "The shell searches the directories in PATH when a command is typed.")
Q(Y,"1.5","Which command makes a shell variable available to child processes?",
 "export",[("alias","This creates a shortcut."),("source","This runs a script in the current shell."),("unset","This removes a variable.")],
 "export marks a variable for inheritance by subprocesses.")
Q(Y,"1.5","Which command shows a command's manual page?",
 "man",[("which","This shows an executable's path."),("whatis","This shows a short description."),("type","This shows how a name is interpreted.")],
 "man opens the manual page for a command.")
Q(Y,"1.5","Which key combination typically sends SIGINT to stop a running foreground command in a terminal?",
 "Ctrl+C",[("Ctrl+Z","This suspends the process."),("Ctrl+D","This sends end of file."),("Ctrl+L","This clears the screen.")],
 "Ctrl+C interrupts the foreground job.")
# ===== 1.6 Backups and restores =====
Q(Y,"1.6","Which command creates a compressed archive of a directory using gzip?",
 "tar -czf backup.tar.gz dir/",[("tar -xzf backup.tar.gz dir/","-x extracts."),("tar -tzf backup.tar.gz dir/","-t lists contents."),("gzip -d backup.tar.gz dir/","-d decompresses.")],
 "-c creates, -z gzips and -f names the file.")
Q(Y,"1.6","Which tool efficiently synchronises files and transfers only the differences, locally or over SSH?",
 "rsync",[("scp","This copies whole files."),("dd","This copies raw blocks."),("tar","This archives files.")],
 "rsync uses a delta algorithm and supports preserving attributes.")
Q(Y,"1.6","Which command can create a bit-for-bit copy of a disk to an image file?",
 "dd",[("cp","This copies files, not raw disks."),("rsync","This syncs files."),("tar","This archives files.")],
 "dd reads and writes raw blocks, often used for disk images.")
Q(Y,"1.6","Which backup type copies only data changed since the last backup of any kind?",
 "Incremental",[("Full","This copies everything."),("Differential","This copies changes since the last full backup."),("Mirror","This keeps an exact copy.")],
 "Incremental backups are small but need the chain to restore.")
Q(Y,"1.6","Why should backups be tested with a restore procedure?",
 "To confirm data can be recovered",[("To make future backups run much faster","Testing does not speed up backups."),("To delete old archives automatically","Testing does not delete archives."),("To compress files further","Testing does not compress.")],
 "An untested backup may be unusable when needed.")
Q(Y,"1.6","Which command extracts a gzip-compressed tar archive?",
 "tar -xzf backup.tar.gz",[("tar -czf backup.tar.gz","-c creates."),("gunzip -t backup.tar.gz","-t only tests the file."),("tar -tzf backup.tar.gz","-t only lists contents.")],
 "-x extracts, -z uses gzip, -f gives the file.")
# ===== 1.7 Virtualization =====
Q(Y,"1.7","Which Linux technology provides kernel-based virtualisation turning the kernel into a hypervisor?",
 "KVM",[("LXC only","This provides containers."),("systemd","This is an init system."),("SELinux","This is a security module.")],
 "KVM uses hardware virtualisation extensions to run virtual machines.")
Q(Y,"1.7","Which command-line library and tool set is commonly used to manage KVM virtual machines?",
 "libvirt (virsh)",[("iptables","This manages firewall rules."),("rsync","This synchronises files."),("cron","This schedules jobs.")],
 "libvirt provides an API and virsh to define and control guests.")
Q(Y,"1.7","What is the main difference between a virtual machine and a container?",
 "A VM runs its own kernel while containers share the host kernel",[("Containers always run their own kernel","Containers share the host kernel."),("VMs share the host kernel","VMs have their own kernel."),("There is no difference","There are important differences.")],
 "Containers are lighter because they share the host kernel.")
Q(Y,"1.7","Which file format is commonly used for QEMU/KVM virtual disk images that supports snapshots and thin provisioning?",
 "qcow2",[("iso","This is an optical disc image."),("tar","This is an archive."),("zip","This is an archive.")],
 "qcow2 supports snapshots, compression and thin provisioning.")
# ===== 2.1 Files and directories =====
Q(V,"2.1","Which command changes file permissions so the owner can read, write and execute and others can only read?",
 "chmod 744 file",[("chmod 477 file","This is not the intended permission set."),("chmod 777 file","This gives everyone full access."),("chmod 644 file","This removes owner execute.")],
 "7 = rwx for owner, 4 = r for group and others.")
Q(V,"2.1","Which command changes the owner of a file?",
 "chown",[("chmod","This changes permissions."),("chgrp","This changes group only."),("umask","This sets default permissions.")],
 "chown changes owner and optionally group.")
Q(V,"2.1","A file has permissions -rw-r--r--. What can members of the file's group do?",
 "Read it",[("Write to it","The group lacks write."),("Execute it","The group lacks execute."),("Delete it from any directory","Deletion depends on directory permissions.")],
 "The group triplet is r-- so read only.")
Q(V,"2.1","Which special permission on a directory ensures files can be deleted only by their owner or the directory owner?",
 "Sticky bit",[("Setuid","This runs executables as the file owner."),("Setgid","This makes new files inherit the group."),("Immutable attribute","This prevents any change.")],
 "The sticky bit, as on /tmp, restricts deletion within shared directories.")
Q(V,"2.1","Which command creates a symbolic link named link pointing to target?",
 "ln -s target link",[("ln target link","This creates a hard link."),("cp -l target link","This creates a hard link copy."),("mv target link","This moves the file.")],
 "ln -s creates a symbolic link.")
Q(V,"2.1","Which command finds files by name beneath a directory tree?",
 "find",[("grep -r","This searches file contents."),("locate only","This uses a database."),("ls -R","This lists files recursively without filtering by name.")],
 "find can filter by name, type, size, time and permissions.")
Q(V,"2.1","The umask is 022. What permissions does a newly created regular file have by default?",
 "644",[("755","This is for directories."),("666","This would be umask 000."),("600","This would be umask 077.")],
 "Files start at 666; subtracting 022 gives 644.")
Q(V,"2.1","Which command shows detailed file information such as inode, size and timestamps?",
 "stat",[("file","This identifies file type."),("wc","This counts lines."),("touch","This updates timestamps.")],
 "stat displays metadata for files and filesystems.")
Q(V,"2.1","Which ACL command sets a specific user's permission on a file?",
 "setfacl",[("chmod","This sets standard permissions only."),("getfacl","This displays ACLs."),("chattr","This sets attributes.")],
 "setfacl modifies POSIX access control lists.")
# ===== 2.2 Account management =====
Q(V,"2.2","Which command creates a new user account with a home directory on most systems?",
 "useradd -m",[("usermod -m","This modifies a user."),("passwd -m","This is not valid."),("groupadd -m","This creates groups.")],
 "useradd -m creates the account and its home directory.")
Q(V,"2.2","Which command sets or changes a user's password?",
 "passwd",[("chpasswd -d","This is not the intended meaning."),("usermod -p","This takes an encrypted password."),("su","This switches user.")],
 "passwd updates the password hash in /etc/shadow.")
Q(V,"2.2","Which file stores hashed user passwords and ageing information?",
 "/etc/shadow",[("/etc/passwd","This lists accounts."),("/etc/group","This lists groups."),("/etc/login.defs","This sets defaults.")],
 "/etc/shadow is readable only by privileged users.")
Q(V,"2.2","Which command adds an existing user to an additional group without removing existing groups?",
 "usermod -aG group user",[("usermod -G group user","Without -a this replaces supplementary groups."),("groupdel group user","This deletes a group."),("passwd group user","This is not valid.")],
 "-aG appends to supplementary groups.")
Q(V,"2.2","Which command locks a user account so password login is disabled?",
 "usermod -L",[("usermod -U","This unlocks."),("userdel","This deletes the account."),("passwd -d","This deletes the password.")],
 "-L locks the password hash with a leading mark.")
Q(V,"2.2","Which command shows a user's UID, GID and group memberships?",
 "id",[("who","This shows logged-in users."),("w","This shows activity."),("last","This shows login history.")],
 "id prints real and effective user and group IDs.")
Q(V,"2.2","Which file grants users permission to run commands as root through sudo?",
 "/etc/sudoers",[("/etc/shadow","This stores hashes."),("/etc/passwd","This lists accounts."),("/etc/hosts.allow","This controls TCP wrappers.")],
 "Edit /etc/sudoers with visudo to avoid syntax errors.")
Q(V,"2.2","Which command is recommended to safely edit the sudoers file?",
 "visudo",[("vi /etc/sudoers","This lacks syntax checking."),("nano /etc/shadow","This is the wrong file."),("sudoedit /etc/passwd","This is the wrong file.")],
 "visudo locks and validates the file before saving.")
# ===== 2.3 Process control =====
Q(V,"2.3","Which command shows a snapshot of current processes?",
 "ps aux",[("top","This updates continuously."),("jobs","This lists shell jobs only."),("uptime","This shows load averages.")],
 "ps aux lists all processes with owner and resource use.")
Q(V,"2.3","Which command sends SIGTERM to a process by default so it can shut down cleanly?",
 "kill PID",[("kill -9 PID","SIGKILL cannot be handled."),("killall -9","SIGKILL cannot be handled."),("pkill -STOP","This suspends.")],
 "The default signal is 15 (SIGTERM), allowing cleanup.")
Q(V,"2.3","Which signal cannot be caught or ignored and forcibly ends a process?",
 "SIGKILL",[("SIGTERM","This can be handled."),("SIGHUP","This can be handled."),("SIGINT","This can be handled.")],
 "SIGKILL (9) is handled by the kernel.")
Q(V,"2.3","Which command changes the priority of a running process?",
 "renice",[("nice","This starts a command with a priority."),("kill","This sends signals."),("nohup","This ignores hangups.")],
 "renice alters the niceness of running processes.")
Q(V,"2.3","What does appending & to a command do in a shell?",
 "Runs it in the background",[("Runs it with root privileges","& does not elevate."),("Runs it twice","& does not repeat."),("Redirects its output to a file","& does not redirect.")],
 "A trailing & starts the job in the background.")
Q(V,"2.3","Which command lists background jobs of the current shell?",
 "jobs",[("ps -ef","This lists all processes."),("top","This shows live processes."),("who","This shows users.")],
 "jobs lists jobs started from the current shell session.")
Q(V,"2.3","Which command keeps a process running after you log out?",
 "nohup",[("nice","This sets priority."),("time","This measures runtime."),("watch","This repeats a command.")],
 "nohup ignores the hangup signal.")
Q(V,"2.3","A process is in state Z in ps output. What does this mean?",
 "A zombie awaiting its parent",[("It is sleeping and waiting on an event","Sleeping is S."),("It is running on a CPU right now","Running is R."),("It was stopped by a job control signal","Stopped is T.")],
 "Zombie processes have finished but still have a process table entry.")
# ===== 2.4 Software management =====
Q(V,"2.4","Which package manager is used on Debian and Ubuntu to install .deb packages with dependency resolution?",
 "apt",[("dnf","This is used on Red Hat family systems."),("zypper","This is used on SUSE."),("pacman","This is used on Arch.")],
 "apt resolves dependencies for Debian-based distributions.")
Q(V,"2.4","Which command installs a package on a Fedora or RHEL system?",
 "dnf install package",[("apt install package","This is for Debian."),("zypper in package","This is for SUSE."),("pacman -S package","This is for Arch.")],
 "dnf is the package manager for modern Red Hat family systems.")
Q(V,"2.4","Which command lists files installed by an RPM package?",
 "rpm -ql package",[("rpm -qa","This lists all packages."),("rpm -qi package","This shows package information."),("rpm -e package","This removes the package.")],
 "-q query, -l list files.")
Q(V,"2.4","Which command updates the package index on a Debian-based system before installing?",
 "apt update",[("apt upgrade","This installs available updates."),("apt remove","This removes packages."),("dpkg -r","This removes a package.")],
 "apt update refreshes the list of available packages.")
Q(V,"2.4","Which command finds out which package owns a file on an RPM-based system?",
 "rpm -qf /path/file",[("rpm -qa","This lists all packages."),("rpm -ivh","This installs."),("rpm -V","This verifies a package.")],
 "-qf queries the package that owns a file.")
Q(V,"2.4","Why are GPG signatures used on packages and repositories?",
 "To verify packages are authentic",[("To speed up package downloads","Signatures do not accelerate downloads."),("To compress packages","Signatures do not compress."),("To delete old packages","Signatures do not delete.")],
 "Signature checks protect against tampered packages.")
Q(V,"2.4","Which tool installs a single local .deb file?",
 "dpkg -i",[("dnf install","This is for RPM systems."),("rpm -i","This installs RPMs."),("pacman -U","This is for Arch packages.")],
 "dpkg -i installs a .deb without fetching dependencies.")
# ===== 2.5 Systems management =====
Q(V,"2.5","Which command starts a systemd service immediately?",
 "systemctl start service",[("systemctl enable service","This enables at boot."),("systemctl mask service","This blocks starting."),("systemctl status service","This shows state.")],
 "start runs the unit now; enable only configures boot.")
Q(V,"2.5","Which command makes a service start automatically at boot?",
 "systemctl enable service",[("systemctl start service","This starts it now only."),("systemctl restart service","This restarts it now."),("systemctl reload service","This reloads config.")],
 "enable creates symlinks so the unit starts at boot.")
Q(V,"2.5","Which command views the system journal for a specific unit?",
 "journalctl -u service",[("dmesg -u","This is not valid for units."),("logger -u","This writes messages."),("tail -u","This is not valid.")],
 "journalctl -u filters messages by unit.")
Q(V,"2.5","Which systemd unit type triggers a service on a schedule similar to cron?",
 "Timer",[("Socket","This activates on connections."),("Mount","This handles mount points."),("Path","This triggers on file changes.")],
 "A .timer unit schedules a matching .service.")
Q(V,"2.5","Which target is roughly equivalent to a multi-user text mode runlevel?",
 "multi-user.target",[("graphical.target","This adds a GUI."),("rescue.target","This is single-user rescue mode."),("poweroff.target","This shuts down.")],
 "multi-user.target provides networking and services without a GUI.")
Q(V,"2.5","Which crontab entry runs a script at 02:30 every day?",
 "30 2 * * * /path/script",[("2 30 * * * /path/script","Fields are minute then hour."),("* * 2 30 * /path/script","This is not the intended schedule."),("30 2 1 * * /path/script","This runs only on day 1.")],
 "Fields are minute hour day-of-month month day-of-week.")
Q(V,"2.5","Which command schedules a one-time job at a later time?",
 "at",[("cron","This repeats jobs."),("watch","This repeats a command."),("sleep","This pauses.")],
 "at runs a command once at a specified time.")
Q(V,"2.5","Which command sets the system hostname persistently on systemd distributions?",
 "hostnamectl set-hostname",[("hostname -x","This is not valid."),("uname -n","This only displays."),("echo > /proc/hostname","This is not a valid method.")],
 "hostnamectl writes /etc/hostname and applies the name.")
# ===== 2.6 Containers =====
Q(V,"2.6","Which command lists running containers with Docker?",
 "docker ps",[("docker images","This lists images."),("docker build","This builds images."),("docker pull","This downloads images.")],
 "docker ps shows running containers.")
Q(V,"2.6","Which file defines how to build a container image?",
 "Dockerfile",[("docker-compose.yml","This defines multi-container applications."),("fstab","This defines mounts."),("sudoers","This defines sudo rules.")],
 "A Dockerfile lists build instructions.")
Q(V,"2.6","Which flag publishes a container's port 80 on host port 8080 in docker run?",
 "-p 8080:80",[("-p 80:8080","The host port comes first."),("-e 8080:80","-e sets environment variables."),("-v 8080:80","-v maps volumes.")],
 "-p host:container maps ports.")
Q(V,"2.6","How can container data persist after the container is removed?",
 "Store it in a volume or bind mount",[("Store it only in the container's writable layer","This is removed with the container."),("Use more CPU shares","CPU shares do not provide persistence."),("Set a restart policy","Restart policies do not persist data.")],
 "Volumes keep data outside the container's lifecycle.")
Q(V,"2.6","Which Linux kernel features provide container isolation of resources and views of the system?",
 "cgroups and namespaces",[("RAID and LVM","These are storage features."),("SELinux and AppArmor only","These are MAC systems."),("systemd and cron","These are service and scheduling tools.")],
 "Namespaces isolate views; cgroups limit resources.")
Q(V,"2.6","Which tool is a daemonless, Docker-compatible container engine commonly used on RHEL?",
 "Podman",[("Kubernetes","This orchestrates containers."),("Ansible","This automates configuration."),("Vagrant","This manages development VMs.")],
 "Podman runs containers without a central daemon and supports rootless operation.")
Q(V,"2.6","Which command pulls an image from a registry with Docker?",
 "docker pull",[("docker run","This starts a container."),("docker build","This builds from a Dockerfile."),("docker ps","This lists containers.")],
 "docker pull downloads an image.")
Q(V,"2.6","Why is running containers as a non-root user recommended?",
 "It limits the impact if the container is compromised",[("It makes containers faster","This is not the reason."),("It removes the need for images","Images are still required."),("It disables networking","This is unrelated.")],
 "Least privilege reduces escape and damage risk.")
