from qlib import Q
W="A2-SW"
Q(W,"3.1","A PC shows a blue screen that mentions a recently installed graphics driver and restarts. The user can boot into Safe Mode. What should the technician do?",
 "Roll back or remove the driver in Safe Mode",[("Reinstall the BIOS from a USB stick","The driver caused the fault, not the BIOS."),("Replace the SSD with a new drive","The drive is working in Safe Mode."),("Disable the Windows Firewall","The firewall isn't involved.")],
 "Safe Mode loads minimal drivers so the offending driver can be rolled back.")
Q(W,"3.1","A user complains that Windows takes five minutes to reach the desktop. Task Manager's Startup tab shows 40 enabled items. What is the best action?",
 "Disable unneeded startup items",[("Format the drive and reinstall the BIOS","This is far beyond what is needed."),("Install a second antivirus program","Two AV products slow the PC further."),("Increase the display resolution","This doesn't change boot time.")],
 "Trimming startup programs shortens boot time.")
Q(W,"3.1","After a power outage a workstation shows 'Boot Configuration Data is missing'. The drive is healthy. Which action helps repair this?",
 "Use the Windows recovery environment to rebuild the BCD",[("Replace the RAM sticks with matched pair","The BCD is a file on the boot volume."),("Run ipconfig /renew","Network commands don't fix boot data."),("Update the printer driver","Printers aren't involved.")],
 "Startup Repair or bootrec /rebuildbcd restores boot data.")
Q(W,"3.1","A Windows PC was recently updated and now the network adapter shows a yellow warning icon in Device Manager. What is a sensible first step?",
 "Roll back or reinstall the adapter driver",[("Run a defrag on the system drive","Defrag doesn't fix drivers."),("Replace the CMOS battery","A CMOS battery doesn't affect drivers."),("Format the secondary drive","This does not fix the adapter.")],
 "A driver problem after an update is typically fixed by a rollback or reinstall.")
Q(W,"3.1","A technician finds that Event Viewer shows many disk errors and the S.M.A.R.T. status is 'Caution'. What is the best recommendation?",
 "Back up the data and replace the drive",[("Disable the pagefile","This doesn't help drive health."),("Install a larger monitor","This is unrelated."),("Change the DNS server","DNS isn't involved.")],
 "Repeated disk errors and SMART cautions point to an impending failure.")
Q(W,"3.1","A user's application won't launch and reports 'The program can't start because MSVCP140.dll is missing'. What should be done?",
 "Install the Visual C++ Redistributable",[("Defragment the hard drive and restart the PC","This doesn't supply a DLL."),("Disable Secure Boot in the UEFI settings","Secure Boot is unrelated."),("Replace the RAM modules with a matched pair","RAM is not at fault.")],
 "Many programs require runtime libraries delivered by redistributable packages.")
Q(W,"3.1","A user logs in and sees a blank desktop with no taskbar. Task Manager works. Which action may restore the shell?",
 "Run explorer.exe from Task Manager",[("Run diskpart clean","This wipes a disk."),("Set the DNS to automatic","DNS doesn't affect the shell."),("Disable the Windows Update service","This doesn't restore the shell.")],
 "explorer.exe provides the taskbar and desktop; starting a new task restores it.")
Q(W,"3.1","After joining a laptop to the domain, the user's login is slow and Group Policy doesn't apply. gpresult shows no policy. What is a likely cause?",
 "The laptop cannot find a domain controller in DNS",[("The mouse driver is outdated on the laptop","The mouse doesn't affect policy."),("The monitor lacks an HDMI input for docking","This is unrelated."),("The BIOS clock displays AM and PM hours","The time format is unrelated.")],
 "Domain functions depend on DNS and connectivity to a domain controller.")
Q(W,"3.1","A user can't open a file and sees 'Access is denied'. The user is in the correct group per the access list. What should be checked next?",
 "Effective NTFS and share permissions",[("The desktop wallpaper and theme settings","They don't affect access."),("The graphics driver version on the PC","It doesn't affect access."),("The printer queue on the file server","It doesn't affect access.")],
 "The most restrictive combination of share and NTFS permissions applies.")
Q(W,"3.1","The PC reports a 'Low disk space' warning on C: and Windows Update fails. What is the best response?",
 "Run Storage Sense and remove unused apps",[("Disable the firewall and restart Windows Update","This doesn't free space."),("Reset the router and the modem at the office","This doesn't free space."),("Update the BIOS to the latest firmware version","This doesn't free space.")],
 "Freeing space allows updates and temporary files to function.")
Q(W,"3.1","A user's workstation reboots randomly. The System log shows Event ID 41 Kernel-Power with no crash dump. What is the best next check?",
 "Test the PSU and its connections",[("Rename the computer and rejoin the domain","The name is unrelated."),("Change the time zone and sync the clock","The time zone is unrelated."),("Reinstall the browser and clear its profile","The browser is unrelated.")],
 "Kernel-Power 41 without a dump suggests unexpected power loss.")
Q(W,"3.1","A technician needs to check whether a corrupted system file is the reason for repeated shell errors. Which command should be run in an elevated prompt?",
 "sfc /scannow",[("gpupdate /force","It refreshes policy."),("ipconfig /flushdns","It clears the DNS cache."),("netstat -an","It lists connections.")],
 "System File Checker verifies and replaces damaged system files.")
Q(W,"3.2","A user's browser keeps redirecting searches to an unfamiliar search engine. The antivirus found nothing. What should the technician check?",
 "Extensions, proxy settings and the hosts file",[("The monitor's refresh rate and colour depth","It's unrelated."),("The RAM timings in the UEFI firmware","It's unrelated."),("The SMART attributes of the system drive","It's unrelated.")],
 "Browser hijackers modify extensions, the home page or network settings.")
Q(W,"3.2","A user receives a pop-up claiming the computer is infected and offering to fix it for payment. What kind of threat is this?",
 "Rogue antivirus (scareware)",[("A legitimate Windows alert","Windows doesn't demand payment in pop-ups."),("A BIOS notification","The BIOS doesn't show web pop-ups."),("A normal printer message","Printers don't display this.")],
 "Scareware tricks users into paying or installing malware.")
Q(W,"3.2","Antivirus won't update and will not open. A scan from a bootable rescue disk finds a rootkit. Why was the rescue disk used?",
 "It scans while the infected OS is not running",[("It speeds up the Wi-Fi so definitions download","Wi-Fi is not relevant."),("It resets the BIOS settings to the factory state","It doesn't reset the BIOS."),("It formats the drive before scanning it","It scans; it does not format by default.")],
 "Rootkits hide from tools running inside the infected OS, so offline scanning is more reliable.")
Q(W,"3.2","A PC is infected with malware. Following the best-practice procedure, what should be done IMMEDIATELY after identifying the infection?",
 "Quarantine the machine by disconnecting it from the network",[("Run a full backup to the network share","This could spread the infection."),("Re-enable System Restore","This happens later in the procedure."),("Educate the user","This happens at the end.")],
 "Isolation stops the spread to other systems.")
Q(W,"3.2","Why is System Restore disabled during malware remediation?",
 "So old restore points can't bring the malware back",[("To increase CPU performance during the scan","It isn't a performance step."),("To allow Safe Mode to start without errors","Safe Mode isn't affected."),("To speed up network scans of the other PCs","It isn't related.")],
 "Restore points can store infected files and bring them back.")
Q(W,"3.2","After removing malware, what should the technician do before finishing?",
 "Re-enable System Restore, create a restore point and educate the user",[("Disable the antivirus to avoid false positives","Protection should stay on."),("Delete all event logs","Logs are needed for documentation."),("Remove the user's admin rights without informing them","Users should be educated and informed.")],
 "The last steps are re-enable System Restore, create a restore point, and educate.")
Q(W,"3.2","A user clicked a link in an email and now files have a new extension and cannot be opened. What should be done FIRST?",
 "Disconnect the PC from the network",[("Pay the ransom immediately","Payment is not advised."),("Reboot the computer repeatedly","Reboots can spread encryption."),("Rename all the files","This does not restore access.")],
 "Isolate the machine to stop the ransomware from encrypting shared data.")
Q(W,"3.2","A company PC has been sending out spam. Which tool is the best way to see what network connections are active?",
 "netstat -ano",[("diskpart","It manages disks."),("sfc /scannow","It checks system files."),("gpresult","It reports policies.")],
 "netstat -ano lists connections with process IDs.")
Q(W,"3.2","A user's accounts were compromised on a machine with a keylogger. What should be done in addition to cleaning the PC?",
 "Change passwords from a clean device and enable MFA",[("Use the same passwords after cleaning","They may be known to attackers."),("Share credentials with the help desk","This is unsafe."),("Disable the screen lock","This lowers security.")],
 "Credentials typed on a compromised system must be treated as exposed.")
Q(W,"3.4","A user's phone apps crash frequently after an OS update. Storage is available. What is the best first step?",
 "Update or reinstall the affected apps",[("Replace the SIM","The SIM is unrelated."),("Change the keyboard language","It's unrelated."),("Disable Bluetooth","It's unrelated.")],
 "Apps may need updates to be compatible with a new OS.")
Q(W,"3.4","A user's phone will not connect to the corporate email after the user changed their password. What should be done?",
 "Update the saved password on the phone",[("Replace the battery in the phone with a new cell","It's unrelated."),("Clear the browser history and the cached pages","It's unrelated."),("Change the wallpaper on the home screen","It's unrelated.")],
 "Mail apps keep using the old stored password until updated.")
Q(W,"3.4","A tablet freezes frequently. It has little free storage and many open apps. What should the technician do?",
 "Free storage and close unused apps, then restart",[("Replace the screen","The display is fine."),("Re-pair the Bluetooth keyboard","It's unrelated."),("Disable Wi-Fi permanently","It's unrelated.")],
 "Low storage and memory pressure cause lag and crashes.")
Q(W,"3.4","A phone shows 'No service' after a software update, but Wi-Fi works. What should be tried first?",
 "Restart, reseat the SIM and check carrier settings",[("Factory reset the phone immediately to be safe","It's excessive."),("Replace the display assembly on the phone","It's unrelated."),("Change the lock-screen PIN to a new code","It's unrelated.")],
 "Basic steps first: reboot, reseat the SIM and check updates.")
Q(W,"3.4","A user's GPS shows the wrong position indoors. What is the most likely reason?",
 "GPS signals are weak inside buildings",[("The phone has too much RAM","It's unrelated."),("The screen brightness is too high","It's unrelated."),("The ringer is silent","It's unrelated.")],
 "GPS needs a clear sky view; Wi-Fi and cell data help indoors.")
Q(W,"3.4","A user cannot pair a Bluetooth headset with a phone. The headset works with another device. What should be tried first?",
 "Remove the old pairing, then pair again",[("Reset the phone's DNS servers to automatic","DNS doesn't affect Bluetooth."),("Change the SSID of the home wireless network","Wi-Fi settings are unrelated."),("Replace the SIM card with a new one","The SIM is unrelated.")],
 "Stale pairing records are a common cause.")
Q(W,"3.5","A phone shows an alert for apps with 'excessive permissions' after the user installed a flashlight app. What is the best response?",
 "Revoke needless permissions or remove the app",[("Grant the app more permissions so it works well","This increases risk."),("Ignore the alert since it is only a flashlight","It signals risk."),("Root the phone to hide the permission list","This weakens security.")],
 "A flashlight app has no need for contacts or location.")
Q(W,"3.5","An employee's phone shows leaked data and unauthorized apps after sideloading. What should the MDM administrator do?",
 "Wipe corporate data remotely and review policy",[("Disable the MDM agent on the employee's phone","This removes control."),("Allow sideloading for every user going forward","This increases risk."),("Reuse the same passwords on the new device","This increases risk.")],
 "MDM can wipe or isolate compromised devices.")
Q(W,"3.5","A phone's battery drains quickly and its data usage doubles after installing an app from an unknown source. What is most likely?",
 "The app runs malware in the background",[("The screen brightness is set too high","It wouldn't double data use."),("The rotation lock is switched on at present","It's unrelated."),("The ringtone volume is set too loud","It's unrelated.")],
 "Unknown sources increase risk of hidden background activity.")
Q(W,"3.5","What is the safest way for users to install apps on a company mobile device?",
 "From the official app store or the company portal",[("From any website that offers a link","This risks malware."),("From attachments in email","This risks malware."),("By jailbreaking first","This weakens security.")],
 "Official stores vet apps; MDM portals deliver approved apps.")
Q(W,"3.5","A phone was lost. It has MDM enrolled. What should the administrator do FIRST?",
 "Locate or lock the device, and wipe it if it cannot be recovered",[("Wait for a week","Data may be exposed."),("Email the user's password to the helpdesk","This is unsafe."),("Reinstall the SIM","This doesn't help.")],
 "Lock first; wipe if recovery is unlikely.")
