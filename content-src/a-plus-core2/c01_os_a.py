from qlib import Q
O="A2-OS"
# ===== 1.1 Windows editions =====
Q(O,"1.1","A small business wants to join its Windows 11 PCs to an Active Directory domain and use BitLocker. Which is the lowest edition that supports domain join?",
 "Windows 11 Pro",[("Windows 11 Home","Home cannot join a domain."),("Windows 11 S mode only","S mode restricts apps and cannot join a domain."),("Windows 11 SE","SE is built for education devices, not domain-joined business use.")],
 "Pro, Enterprise and Education can join a domain; Home cannot.")
Q(O,"1.1","A user on Windows 11 Home wants to use Remote Desktop to accept connections into the PC from the office. What is the limitation?",
 "Home can connect out with RDP but cannot host incoming RDP sessions",[("Home blocks all outbound network traffic","Outbound connections work."),("Home needs a separate server license for RDP","No such license is required."),("Home supports only wired connections for RDP","The connection type is not the limitation.")],
 "RDP host capability requires Pro or higher.")
Q(O,"1.1","An enterprise needs features such as Credential Guard, AppLocker and DirectAccess across many managed devices. Which edition is the best match?",
 "Windows 11 Enterprise",[("Windows 11 Home","Home lacks these management features."),("Windows 11 Pro for Workstations","It adds hardware features like ReFS and more CPUs, not enterprise security suites."),("Windows 11 SE","It's an education-focused edition with limited management.")],
 "Enterprise adds advanced security and management features.")
Q(O,"1.1","What is the maximum amount of RAM supported by a 32-bit version of Windows?",
 "4 GB",[("2 GB","This is the per-process limit in some cases."),("8 GB","This is beyond 32-bit addressing."),("16 GB","This is beyond 32-bit addressing.")],
 "32-bit operating systems can address 4 GB of memory.")
Q(O,"1.1","A technician is asked which Windows feature allows a signed-in user to keep their settings and files across multiple domain PCs using a server-based store.",
 "Roaming profile or folder redirection",[("Safe Mode","This is a diagnostic boot mode."),("System Restore","It reverts system settings, not roam them."),("BitLocker","It encrypts drives.")],
 "Domain profiles can follow the user via roaming profiles or folder redirection.")
Q(O,"1.1","Which Windows 11 requirement blocks installation on many older PCs, even if they meet CPU and RAM minimums?",
 "TPM 2.0 and UEFI with Secure Boot capability",[("A 4K display and a discrete graphics card","Resolution and a GPU are not hard requirements."),("A built-in optical drive and 16 GB of RAM","Neither is required."),("A legacy BIOS with CSM mode enabled","Windows 11 needs UEFI, not legacy BIOS.")],
 "Windows 11 requires a TPM 2.0 chip and UEFI Secure Boot support.")
Q(O,"1.1","Which of the following supports running an unlimited number of domain-joined, remotely managed PCs with deployment tools such as MDM and Autopilot?",
 "Pro, Enterprise or Education",[("Home only","Home is limited."),("N editions only","These omit media features, not management."),("S mode only","S mode limits software.")],
 "Business editions enable domain and MDM management.")
Q(O,"1.1","What does an 'N' version of Windows omit?",
 "Windows Media Player and related media technologies",[("The Command Prompt and PowerShell tools","The shells are included in every edition."),("The Windows Update and servicing features","Update is included in N editions."),("The TCP/IP networking stack and Wi-Fi support","Networking is included in N editions.")],
 "N editions are sold in regions where media components are separated by regulation.")
# ===== 1.2 Command-line tools =====
Q(O,"1.2","A technician needs to scan and repair corrupted protected system files in Windows. Which command should be run from an elevated prompt?",
 "sfc /scannow",[("chkdsk /f","It checks and repairs disk file-system errors."),("gpupdate /force","It refreshes Group Policy."),("diskpart","It manages disks and partitions.")],
 "System File Checker repairs protected system files using the component store.")
Q(O,"1.2","A drive reports file system errors and the user wants to scan for bad sectors and repair errors at the next reboot. Which command fits best?",
 "chkdsk /r",[("sfc /scannow","It checks Windows system files."),("format C:","It would erase the volume."),("defrag C:","It optimises file layout, not repair errors.")],
 "chkdsk /r locates bad sectors and recovers readable information; /f fixes errors.")
Q(O,"1.2","A technician has just edited Group Policy on the domain controller. Which client command applies it immediately?",
 "gpupdate /force",[("gpresult /r","It shows applied policy results."),("ipconfig /renew","It renews the DHCP lease."),("net use","It maps drives.")],
 "gpupdate /force reapplies all policy settings; gpresult reports what applied.")
Q(O,"1.2","Which command displays which Group Policy objects were applied to a user and computer?",
 "gpresult /r",[("gpupdate /force","It refreshes policies but does not report."),("sfc /verifyonly","It verifies system files."),("tasklist","It lists processes.")],
 "gpresult shows the resultant set of policy for troubleshooting.")
Q(O,"1.2","From an elevated command prompt, which command-line utility is used to create, delete and format partitions?",
 "diskpart",[("chkdsk","It scans file systems."),("robocopy","It copies files."),("netstat","It lists connections.")],
 "diskpart is the interactive disk partitioning utility.")
Q(O,"1.2","A technician must copy a large folder tree including permissions and mirror it to a share, resuming if interrupted. Which tool is best suited?",
 "robocopy",[("copy","It lacks mirroring and resilience."),("move","It moves files and offers no mirror or retry."),("attrib","It changes file attributes.")],
 "robocopy is robust and supports mirroring, retries and permissions.")
Q(O,"1.2","A frozen application must be ended from the command line. Which command lists running processes to find its ID?",
 "tasklist",[("sc query","It lists services."),("msinfo32","It opens System Information."),("hostname","It shows the computer name.")],
 "tasklist lists processes and PIDs; taskkill /PID ends them.")
Q(O,"1.2","Which command ends a process by its name from the command prompt?",
 "taskkill /IM name.exe",[("tasklist /IM","This lists processes, not ends them."),("shutdown /s","It shuts down the computer."),("net stop","It stops a service.")],
 "taskkill terminates processes by name (/IM) or PID (/PID).")
Q(O,"1.2","Which command schedules a system restart in 60 seconds?",
 "shutdown /r /t 60",[("shutdown /a","It aborts a pending shutdown."),("restart /60","This isn't a valid command."),("logoff /60","Logoff does not restart the PC.")],
 "shutdown /r restarts, and /t sets the delay in seconds.")
Q(O,"1.2","A technician wants to map a shared folder \\\\server\\data to drive Z: from the command line. Which command does this?",
 "net use Z: \\\\server\\data",[("net user Z: \\\\server\\data","net user manages accounts."),("mount Z: \\\\server\\data","This is a Linux command."),("map Z: \\\\server\\data","This isn't a Windows command.")],
 "net use maps and disconnects network drives.")
Q(O,"1.2","Which command lists the files and folders in the current directory?",
 "dir",[("ls","This is Linux and macOS."),("cd","It changes directory."),("md","It makes a directory.")],
 "dir lists directory contents in the Windows command prompt.")
Q(O,"1.2","A technician needs to remove an empty directory called OLD from the command line. Which command is appropriate?",
 "rd OLD",[("md OLD","It creates a directory."),("cd OLD","It enters a directory."),("del OLD","It deletes files, not directories.")],
 "rd (rmdir) removes directories; /s removes a tree.")
Q(O,"1.2","Which command renews the DHCP lease and which releases it? Pick the correct pair.",
 "ipconfig /renew and ipconfig /release",[("ipconfig /flushdns and ipconfig /registerdns","These affect DNS only."),("netsh winsock reset and netsh int ip reset","These reset the network stack."),("nslookup and ping","These are lookup and test tools.")],
 "/release drops the lease, and /renew requests a new one.")
Q(O,"1.2","Which command displays the OS version, build and installed hotfix information in a pop-up dialog?",
 "winver",[("hostname","It shows the name only."),("whoami","It shows the current user."),("systeminfo","It prints extensive details in the console, not a dialog.")],
 "winver opens a small About Windows window.")
Q(O,"1.2","Which command shows who is currently logged in at the console and the domain they belong to?",
 "whoami",[("hostname","It shows the computer name."),("ver","It shows the OS version."),("path","It shows the search path.")],
 "whoami prints the current domain and username.")
Q(O,"1.2","A technician wants to verify the integrity of the Windows component store and repair it using Windows Update. Which tool is used?",
 "DISM /Online /Cleanup-Image /RestoreHealth",[("diskpart clean all on the system disk","This would wipe a disk."),("chkdsk C: /x to dismount and scan the volume","It checks disk errors, not the component store."),("bcdedit /enum to list the boot entries","It lists boot data and repairs nothing.")],
 "DISM repairs the component store that SFC relies on.")
Q(O,"1.2","Which command formats drive E: with the NTFS file system?",
 "format E: /FS:NTFS",[("chkdsk E: /NTFS","This isn't valid syntax."),("diskpart format E:","This isn't valid syntax."),("convert E: /FS:NTFS","It converts FAT32 to NTFS without erasing, not a format.")],
 "format writes a new file system, erasing data.")
Q(O,"1.2","Which command safely converts a FAT32 volume to NTFS without losing data?",
 "convert D: /FS:NTFS",[("format D: /FS:NTFS","It erases the volume."),("diskpart clean","It wipes the disk."),("chkdsk D: /F","It repairs errors.")],
 "convert upgrades FAT/FAT32 to NTFS in place.")
Q(O,"1.2","Which command shows the IP address of a host name by querying the DNS server?",
 "nslookup",[("ipconfig /all","It displays local config."),("netstat -an","It lists connections."),("net view","It lists network resources.")],
 "nslookup queries DNS records.")
# ===== 1.3 Windows tools =====
Q(O,"1.3","A technician needs to see which process is consuming the most CPU and memory, and to end it. Which tool is best?",
 "Task Manager",[("Device Manager","It manages hardware drivers."),("Disk Management","It manages volumes."),("Event Viewer","It displays logs.")],
 "Task Manager shows performance and processes, and allows ending tasks.")
Q(O,"1.3","A service failed to start after reboot and the technician wants to see the detailed error messages. Which tool is best?",
 "Event Viewer",[("Task Manager","It shows current performance."),("Disk Cleanup","It frees space."),("Windows Defender Firewall","It filters network traffic.")],
 "Event Viewer logs system, application and security events.")
Q(O,"1.3","A technician needs to initialise a new drive, create volumes and assign drive letters in the GUI. Which tool is used?",
 "Disk Management",[("Device Manager","It manages devices and drivers."),("Task Scheduler","It runs tasks on schedules."),("Local Users and Groups","It manages accounts.")],
 "Disk Management (diskmgmt.msc) handles partitions and volumes.")
Q(O,"1.3","A technician needs to update a driver or roll back a faulty driver. Which MMC tool is best?",
 "Device Manager",[("Disk Management","It handles volumes."),("Performance Monitor","It tracks counters."),("Services","It controls services.")],
 "Device Manager updates, disables and rolls back drivers.")
Q(O,"1.3","Which tool runs scripts or programs automatically at set times or events?",
 "Task Scheduler",[("Task Manager","It shows running processes."),("Event Viewer","It reads logs."),("Resource Monitor","It tracks resources.")],
 "Task Scheduler creates triggers and actions.")
Q(O,"1.3","Which utility opens a console where a technician can create and manage local user accounts and groups on a Pro PC?",
 "lusrmgr.msc",[("devmgmt.msc","It opens Device Manager."),("diskmgmt.msc","It opens Disk Management."),("services.msc","It opens Services.")],
 "Local Users and Groups is available in Pro and above.")
Q(O,"1.3","A technician needs to view detailed CPU, memory, disk and network usage by process, including handles. Which tool is the best fit?",
 "Resource Monitor",[("Disk Cleanup","It frees space."),("Windows Memory Diagnostic","It tests RAM."),("System Restore","It reverts system state.")],
 "Resource Monitor (resmon) shows detailed per-process use.")
Q(O,"1.3","Which tool is used to view and edit hardware configuration data such as IRQs and system summary, in a non-editable summary?",
 "System Information (msinfo32)",[("Registry Editor","It edits registry keys."),("Command Prompt","It runs commands."),("Disk Defragmenter","It optimises drives.")],
 "msinfo32 shows hardware resources, components and software environment.")
Q(O,"1.3","A technician wants to edit settings in the Windows registry. Which tool is used?",
 "regedit",[("msconfig","It controls startup options."),("services.msc","It controls services."),("compmgmt.msc","It opens Computer Management.")],
 "Registry Editor edits keys and values; back them up first.")
Q(O,"1.3","Which tool allows a technician to control which programs start with Windows and boot options like Safe Boot?",
 "msconfig",[("regedit","It edits registry data."),("perfmon","It monitors performance."),("eventvwr","It shows logs.")],
 "System Configuration manages startup selections and boot settings.")
Q(O,"1.3","A user needs to restore the PC to an earlier state without losing personal files after a bad driver install. What should be used?",
 "System Restore",[("Reset this PC with remove everything","It deletes user data."),("Disk Cleanup","It frees space."),("File History","It restores user file versions, not system state.")],
 "System Restore reverts system files and settings using restore points.")
Q(O,"1.3","A technician wants to test the PC's memory for faults on next reboot. Which tool should be used?",
 "Windows Memory Diagnostic",[("Disk Defragmenter","It optimises drives."),("Device Manager","It manages drivers."),("Print Management","It manages printers.")],
 "mdsched.exe schedules a memory test at restart.")
Q(O,"1.3","Which Windows tool lets an administrator view and stop services such as the Print Spooler?",
 "Services console (services.msc)",[("Event Viewer","It displays logs."),("Disk Management","It handles partitions."),("Task Scheduler","It schedules tasks.")],
 "services.msc starts, stops and configures services.")
Q(O,"1.3","Which Windows feature gives time-based file versioning from an external drive to recover older versions of user files?",
 "File History",[("BitLocker","It encrypts the drive."),("Windows Defender","It scans for malware."),("Disk Cleanup","It removes temp files.")],
 "File History backs up user libraries and allows restoring prior versions.")
Q(O,"1.3","Which tool should a technician use to view disk use by file type and remove temporary files to recover space?",
 "Disk Cleanup or Storage Sense",[("Device Manager","It manages drivers."),("Task Manager","It shows processes."),("Registry Editor","It edits registry keys.")],
 "Storage Sense and Disk Cleanup remove temp files, caches and old updates.")
Q(O,"1.3","What does Windows Defender Firewall with Advanced Security allow an administrator to configure?",
 "Inbound and outbound rules by program, port and profile",[("Disk quotas for each NTFS user volume","Quotas are an NTFS volume feature."),("Printer queues and driver packages for users","This is done in Print Management."),("Driver signing requirements for the kernel","This is a separate policy setting.")],
 "Advanced firewall rules apply per profile: domain, private and public.")
Q(O,"1.3","Which snap-in allows an administrator to manage local security policy such as password length requirements on a standalone PC?",
 "secpol.msc (Local Security Policy)",[("diskmgmt.msc","It opens Disk Management."),("devmgmt.msc","It opens Device Manager."),("perfmon.msc","It opens Performance Monitor.")],
 "Local Security Policy covers account and password rules on a standalone system.")
Q(O,"1.3","Which Windows utility provides a view of real-time performance counters such as processor queue length and disk transfers?",
 "Performance Monitor",[("Task Scheduler","It automates tasks."),("Registry Editor","It edits settings."),("Disk Management","It handles volumes.")],
 "perfmon graphs counters and can log them over time.")
# ===== 1.4/1.5 Control Panel and Settings =====
Q(O,"1.4","A technician needs to uninstall a desktop application in Windows 11. Which path is the standard way?",
 "Settings > Apps > Installed apps",[("Settings > Accounts > Sign-in options","This manages sign-in."),("Settings > Time & language","This sets time and language."),("Settings > Privacy & security","This manages permissions.")],
 "Apps are removed from Installed apps or Programs and Features.")
Q(O,"1.4","A user wants to change how a laptop behaves when the lid is closed. Which Control Panel item contains this setting?",
 "Power Options",[("Mail","It configures Outlook profiles."),("Sound","It controls audio devices."),("Region","It controls formats.")],
 "Power Options hold lid, sleep and power button actions.")
Q(O,"1.4","Which Control Panel utility is used to configure a proxy or manage browser security zones for legacy settings?",
 "Internet Options",[("Sound","It controls audio."),("Devices and Printers","It lists devices."),("Credential Manager","It stores saved credentials.")],
 "Internet Options holds connections, proxy and security settings.")
Q(O,"1.4","A technician needs to see and change the network adapter's IPv4 properties. Which path is correct?",
 "Network and Sharing Center > Change adapter settings",[("Programs and Features > Turn Windows features on","This installs optional features."),("User Accounts > Manage another account","This manages accounts."),("Credential Manager > Windows Credentials","This stores saved logins.")],
 "Adapter properties include IPv4 settings and bindings.")
Q(O,"1.4","A user wants to see all saved website passwords and Windows credentials. Which tool is used?",
 "Credential Manager",[("Device Manager","It manages drivers."),("Sync Center","It manages offline files."),("Windows Update","It installs updates.")],
 "Credential Manager stores web and Windows credentials.")
Q(O,"1.4","Which Control Panel item lets a user configure offline files for network shares?",
 "Sync Center",[("Credential Manager","It stores logins."),("Region","It sets formats."),("Power Options","It sets power plans.")],
 "Sync Center manages offline file synchronization.")
Q(O,"1.4","Which Settings area lets an administrator enable BitLocker device encryption on a Pro PC?",
 "Settings > Privacy & security > Device encryption",[("Apps > Default apps > Choose by file type","This sets default programs."),("Personalization > Themes > Desktop icon settings","This changes appearance."),("Gaming > Game bar > Capture settings","This controls gaming overlays.")],
 "BitLocker is turned on from Control Panel or Settings device encryption.")
Q(O,"1.4","Which Windows 11 Settings category contains Windows Update, Recovery and Reset this PC options?",
 "Windows Update and System > Recovery",[("Accessibility","It adjusts accessibility options."),("Bluetooth & devices","It manages devices."),("Personalization","It manages themes.")],
 "Updates are under Windows Update; recovery options are under System.")
Q(O,"1.4","A user needs to adjust the Windows indexing options to speed up search. Which item controls this?",
 "Indexing Options",[("Power Options","They manage power."),("Troubleshooting","It runs diagnostics."),("Fonts","It manages fonts.")],
 "Indexing Options defines locations and file types in the search index.")
# ===== 1.5 Windows networking =====
Q(O,"1.5","A technician is joining a Windows 11 Pro PC to a domain. Which pre-requisite on the PC is required?",
 "Pointing the PC's DNS settings at the domain DNS server",[("Disabling the Windows Firewall permanently","The firewall can stay on."),("Using the Home edition","Home cannot join domains."),("Setting a static MAC address","MAC addresses are not required.")],
 "The domain controller's SRV records are resolved via DNS.")
Q(O,"1.5","Which network profile should be chosen for a laptop on a public coffee-shop network to be least discoverable?",
 "Public",[("Private","It enables discovery and sharing."),("Domain","It's for domain-joined networks."),("Work","It's no longer a profile name.")],
 "The Public profile blocks discovery and file sharing by default.")
Q(O,"1.5","Which Windows feature allows a user to share a folder with another computer on the same network using a UNC path?",
 "File sharing using SMB",[("BitLocker","It encrypts drives."),("System Restore","It restores state."),("Windows Hello","It supports sign-in.")],
 "SMB shares use \\\\computer\\share paths.")
Q(O,"1.5","A user cannot access \\\\FS01\\Reports but can ping FS01. Permissions are correct on the share. What should the technician check on the user's PC?",
 "That File and Printer Sharing is allowed in the firewall",[("That the monitor uses a DisplayPort connection","The monitor isn't involved in share access."),("That the CMOS battery on the PC is charged","It isn't involved in share access."),("That the keyboard uses the US layout","It isn't involved in share access.")],
 "SMB access requires firewall rules; the Public profile blocks sharing.")
Q(O,"1.5","A technician sets an administrative share. Which name is an example of a default hidden administrative share?",
 "C$",[("Public","This is a shared folder, not hidden."),("Users","This is a standard folder."),("Temp","This is a normal folder.")],
 "Hidden shares end with $ and include C$ and ADMIN$.")
Q(O,"1.5","A user needs to connect securely to the company network from home. Which Windows feature should be configured?",
 "VPN connection",[("Remote Assistance only","It lets someone view the screen."),("HomeGroup","It's removed and local only."),("Airplane mode","It disables radios.")],
 "Windows supports built-in VPN profiles in Network settings.")
Q(O,"1.5","Which setting must be configured to access the Internet through a corporate proxy server?",
 "Proxy server address and port in Network settings",[("A new MAC address for the NIC","MAC isn't a proxy setting."),("The Windows product key","Licensing isn't involved."),("The screen resolution","It isn't involved.")],
 "Proxies are configured in Internet Options or Settings > Network > Proxy.")
Q(O,"1.5","A laptop connects to a metered cellular network. Which feature limits background data usage?",
 "Metered connection setting",[("Airplane mode","It disables radios."),("Safe Mode","It's a boot mode."),("Hibernation","It saves power.")],
 "Marking a connection as metered reduces background downloads.")
Q(O,"1.5","A user's Windows PC has two network adapters, wired and wireless, both connected. Which setting controls which is preferred?",
 "Interface metric",[("Screen resolution","Unrelated."),("Page file size","Unrelated."),("Time zone","Unrelated.")],
 "Lower metric values are preferred when multiple routes exist.")
Q(O,"1.5","What is the purpose of the Windows hosts file?",
 "It maps host names to IP addresses on the local PC",[("It stores the encrypted passwords for each local user","Password hashes are in the SAM database."),("It lists all installed programs and versions","Installed programs are tracked in the registry."),("It lists the programs that run at startup","Startup entries are elsewhere.")],
 "The hosts file overrides DNS lookups locally; malware also abuses it.")
Q(O,"1.5","Which tool would a technician use to configure a static IP address on a Windows client from the GUI?",
 "Network adapter properties > TCP/IPv4",[("Task Scheduler","It automates tasks."),("Registry Editor","It's not the standard method."),("Disk Management","It manages volumes.")],
 "Static settings are entered in the adapter's IPv4 properties.")
