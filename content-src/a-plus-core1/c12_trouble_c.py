from qlib import Q
T="A1-Trouble"
# Scenario items with plausible distractors (each distractor is a real technique that fits some other fault).
Q(T,"5.2","A newly built PC powers on, the fans spin for two seconds, then everything stops, and the cycle repeats. All cables are connected. What is the most likely cause?",
 "A short circuit, such as a stray standoff behind the motherboard",[("A corrupted Windows boot loader on the SSD","The system never reaches the OS stage."),("An incorrectly set screen refresh rate","The display is not involved yet."),("An outdated network adapter driver","Drivers load only after the OS starts.")],
 "Protection circuits shut the PSU down on a short; check standoffs, front-panel pins and loose screws.")
Q(T,"5.2","After upgrading RAM, a PC reports 4 GB of 16 GB installed. Both new 8 GB modules are listed in firmware as unknown. What should the technician do?",
 "Reseat the modules and confirm the board supports their type and speed",[("Replace the CMOS battery and reset the clock","A CMOS battery fault does not hide memory."),("Run chkdsk on the system drive","Disk checks do not affect memory detection."),("Reinstall the chipset driver in Windows","Firmware does not recognise them before Windows loads.")],
 "Compatibility or poor seating are the common causes; check the board's QVL.")
Q(T,"5.2","A user's PC fails to boot after the technician installed a second graphics card. The monitor shows no signal. What is the likely cause?",
 "Insufficient PSU power or a missing PCIe power connector",[("The monitor is set to the wrong colour profile","Colour profiles do not stop the signal."),("The keyboard layout is set to US","A keyboard layout cannot cause a no-signal state."),("The DHCP lease expired for the PC","DHCP does not affect video output.")],
 "High-end GPUs need extra 6/8-pin leads and enough wattage.")
Q(T,"5.2","A technician uses a PSU tester that reports the +12 V line out of tolerance. What does this indicate?",
 "The power supply is failing and should be replaced",[("The motherboard battery needs replacing","The CMOS battery is a separate 3 V cell."),("The case fan header has failed","Fan headers are not tested by the PSU tester."),("The hard drive needs defragmenting","Defragmentation does not change rail voltage.")],
 "Rails outside ±5% cause instability; replace the PSU.")
Q(T,"5.2","A tower is very loud and the CPU temperature is high. Compressed air does not help, but the heat sink feels loose. What is the best fix?",
 "Reseat the heat sink with fresh thermal paste",[("Increase the CPU voltage in firmware","More voltage produces more heat."),("Disable hyper-threading permanently","This does not fix poor contact."),("Install a larger power supply","The PSU is not the cause of the heat.")],
 "A loose cooler cannot transfer heat from the CPU.")
Q(T,"5.2","A PC begins to boot, then restarts when the Windows logo appears. This happens after installing new RAM. Safe Mode also fails. What is the best next step?",
 "Remove the new RAM and test it separately",[("Reinstall the printer driver","Printer drivers are unrelated to the boot loop."),("Replace the network cable","Cable faults do not cause boot restarts."),("Rebuild the Windows search index","Indexing is not involved in boot.")],
 "A change followed by a fault makes the change the first suspect.")
Q(T,"5.3","A user cannot save files to a secondary data drive. Disk Management shows the drive as Healthy but read-only. What is the likely cause?",
 "A read-only attribute or write-protect setting on the drive",[("Fewer than four RAM slots populated","RAM is unrelated to drive permissions."),("The drive uses an M.2 form factor","Form factor does not make a drive read-only."),("The motherboard has a CMOS battery warning","This has no relation to file saving.")],
 "Check diskpart attributes, a physical write-protect switch and file permissions.")
Q(T,"5.3","A technician replaces a failed disk in a RAID 1 pair, but the array does not begin rebuilding. What should be checked?",
 "That the new disk is large enough and has no old RAID data",[("That the monitor has a native resolution","The display has no bearing on rebuild."),("That the Wi-Fi is on the 5 GHz band","Wi-Fi is unrelated."),("That the printer queue is empty","Printing is unrelated.")],
 "Rebuilds fail when the replacement is smaller or carries old RAID metadata.")
Q(T,"5.3","A user complains that a workstation takes minutes to boot. An SSD health utility shows 98 percent health and no errors. Task Manager shows the system drive at 100 percent usage at startup. What is a reasonable next step?",
 "Review startup programs and check for background scans or malware",[("Replace the SSD immediately","Health is good, so replacing it is premature."),("Reformat the drive with a full format","This is destructive and unnecessary."),("Defragment the SSD","SSDs do not need defragmentation.")],
 "High drive usage with a healthy SSD points to software load at boot.")
Q(T,"5.3","A technician is asked to securely prepare a failing, encrypted drive for disposal, and the drive cannot spin up. What is the best method?",
 "Physically destroy the platters, for example by shredding",[("Format the drive using the quick option","The drive cannot be formatted if it won't spin."),("Delete the files and empty the Recycle Bin","This leaves data recoverable."),("Rename the volume label","This does nothing for data security.")],
 "When the drive can't be wiped by software, destroy it physically.")
Q(T,"5.3","A server shows a SMART predictive-failure alert on one disk in a hot-swap RAID 6 array. What should the technician do?",
 "Replace the flagged drive and let the array rebuild",[("Remove two drives to test redundancy","This puts the array at risk."),("Clear the SMART log and ignore the alert","A hidden warning doesn't fix the drive."),("Convert the array to RAID 0 for speed","This removes protection.")],
 "Proactive replacement avoids a double failure during a later rebuild.")
Q(T,"5.4","A user plugs in a second monitor, and it only mirrors the primary display. They want separate desktops. What should be done?",
 "Change the display setting from Duplicate to Extend",[("Replace the video cable with an adapter","The cable works since an image shows."),("Increase the refresh rate of the first monitor","The refresh rate doesn't change the mode."),("Reboot into UEFI and enable Secure Boot","Secure Boot is unrelated to display modes.")],
 "Use Win+P or Display settings to choose Extend.")
Q(T,"5.4","A conference-room projector shows a message that the input signal is out of range when a laptop connects. What is the most likely fix?",
 "Lower the laptop's resolution or refresh rate",[("Replace the projector lamp","A worn lamp dims the image, not signal range."),("Switch to a Cat 6 patch cable","The projector is not using Ethernet for video."),("Re-pair the Bluetooth keyboard","Bluetooth input is unrelated.")],
 "Out of range means the signal exceeds what the projector accepts.")
Q(T,"5.4","A display shows colours with a strong pink tint after a VGA cable was moved. What is the probable cause?",
 "A bent or loose pin in the VGA connector",[("An overheated CMOS battery","It does not control colour."),("A TCP port conflict","Ports do not affect colours."),("A mismatched RAM speed","RAM does not alter colour channels.")],
 "A missing colour pin or loose connector drops one colour channel.")
Q(T,"5.4","A monitor works with a laptop's HDMI port but not with its USB-C port, even with a USB-C cable. What is a likely reason?",
 "The USB-C port does not support DisplayPort Alternate Mode",[("The monitor has too many pixels for the laptop","The HDMI port shows it can drive it."),("Wi-Fi 6E is active","Wireless is unrelated."),("The SSD is formatted as NTFS","The filesystem is unrelated.")],
 "Not every USB-C port can carry video; check for the DP or Thunderbolt logo.")
Q(T,"5.5","A phone's screen is on but a black rectangle covers part of the display after a drop. Touch still works. What is the likely cause?",
 "Damaged display layers that need a new screen",[("A corrupted app cache","Cache faults cannot create permanent black areas."),("A pending OS update","Updates don't produce black rectangles."),("A blocked cellular carrier","Carriers have no impact on display faults.")],
 "Impact damage can leave dead zones even when the digitizer works.")
Q(T,"5.5","A user's phone repeatedly shows 'Charging paused: moisture detected'. What should be done?",
 "Disconnect the charger, dry the port and wait before charging again",[("Charge it with a higher wattage adapter","More power won't clear moisture detection."),("Put it in uncooked rice in a sealed bag for a day","It can leave debris and may not dry the port fully."),("Use a hair dryer on high heat at the port","Heat can damage the battery and seals.")],
 "Follow the manufacturer's guidance and let the port dry naturally.")
Q(T,"5.5","A smartphone runs slowly and apps close unexpectedly. Storage is 99 percent full. What is the best first action?",
 "Free up space by removing unused apps",[("Replace the SIM card","The SIM doesn't control app performance."),("Switch from 5G to 4G","Mobile standards don't free storage."),("Disable the rotation lock","The rotation lock doesn't affect storage.")],
 "Low free space prevents apps from caching and updating normally.")
Q(T,"5.5","A tablet keeps disconnecting from a Bluetooth keyboard. It works when the keyboard is within one metre. What is the likely cause?",
 "Low keyboard battery or radio interference",[("An outdated printer driver","Printer drivers have no effect on Bluetooth."),("A DNS misconfiguration","DNS does not affect local Bluetooth."),("A failed HDMI port","HDMI is unrelated.")],
 "Weak batteries and interference are common causes of short-range drops.")
Q(T,"5.6","A laser printer makes a loud grinding noise as it starts a job and then reports a paper jam. What is the most probable cause?",
 "A paper fragment or worn gear in the paper path",[("A DHCP lease conflict","Network settings don't cause grinding."),("An outdated PostScript driver","Drivers don't cause mechanical noise."),("A weak Wi-Fi signal","Wireless doesn't cause mechanical noise.")],
 "Mechanical noise points to obstructions or worn gears; power off and inspect the path.")
Q(T,"5.6","A multifunction device scans correctly but prints blank pages. The toner is new. Which part should be investigated?",
 "The transfer roller or drum contacts",[("The scanner glass","It affects scans, not prints."),("The Ethernet port","Network faults would prevent jobs, not blank prints."),("The feeder tray sensor","A sensor issue causes jams, not blank prints.")],
 "Blank pages with a good toner supply suggest a transfer or charging fault.")
Q(T,"5.6","A color laser printer produces pages with the colours misaligned and edges shown in rainbow fringes. Which maintenance task should be done?",
 "Run the printer's colour calibration routine",[("Replace the network cable","Cabling doesn't affect registration."),("Update the BIOS on the PC","The PC BIOS is unrelated."),("Increase the paper tray size","Tray size doesn't affect alignment.")],
 "Calibration realigns the colour planes for correct registration.")
Q(T,"5.6","Users report that a shared printer prints, but only the first page of each job comes out. Others never appear. What should the technician check?",
 "The printer memory and the driver settings",[("The monitor refresh rate","The monitor is not involved."),("The CPU cooler fan speed","The cooler is not involved."),("The keyboard backlight setting","The keyboard is not involved.")],
 "Memory limits or driver issues can cause truncated jobs.")
Q(T,"5.7","A technician plugs a laptop into a wall jack that tests as live on a cable tester, but the laptop shows 'Network cable unplugged'. The patch cable is new. What should be tested next?",
 "The patch panel to switch connection and the switch port",[("The Wi-Fi channel of the access point","The laptop is on a wired jack."),("The printer's toner level","Toner is unrelated."),("The monitor input","The monitor is unrelated.")],
 "Trace the whole link: wall jack, horizontal run, patch panel, patch cord and port.")
Q(T,"5.7","Users in one office can reach the file server but cannot reach the Internet; others in another office can. Both offices use the same router. What is the most likely cause?",
 "A VLAN or gateway fault on that office's subnet",[("A failing graphics card","The graphics card isn't involved."),("A low battery in the UPS","A UPS issue would affect more than Internet access."),("A wrong monitor refresh rate","It's unrelated.")],
 "Scope helps: if one subnet fails, check its gateway, VLAN and routing.")
Q(T,"5.7","A wireless user sees the SSID but cannot authenticate after the passphrase was changed on the access point. What should the user do?",
 "Forget the network and rejoin with the new key",[("Replace the NIC","The NIC is working."),("Disable the firewall","The firewall isn't blocking authentication."),("Change the monitor resolution","It's unrelated.")],
 "Cached credentials fail after a passphrase change.")
Q(T,"5.7","Pinging a server by IP address succeeds, but the same ping by hostname times out. Which command helps verify name resolution?",
 "nslookup",[("pathping","It measures hop loss, not name lookup."),("netstat","It lists connections and ports."),("route print","It shows routing entries.")],
 "nslookup queries DNS directly to see whether names resolve.")
Q(T,"5.7","A user's laptop cannot connect to a hidden SSID network after the administrator disabled SSID broadcast. What must the user do?",
 "Add the network manually with the exact SSID and security type",[("Replace the laptop's battery","The battery is unrelated."),("Update the display driver","The display driver is unrelated."),("Move the access point to channel 14","Channel 14 is not allowed in many regions.")],
 "Hidden networks must be added by name with matching security.")
Q(T,"5.7","A VoIP phone has choppy audio when users download large files. What network feature should be configured?",
 "Quality of Service (QoS) to prioritise voice traffic",[("Port mirroring on the switch","Mirroring copies traffic for analysis only."),("MAC filtering on the access point","Filtering controls who connects, not priority."),("A DHCP reservation for the PC","A reservation fixes an address only.")],
 "QoS marks voice packets for priority over bulk transfers.")
Q(T,"5.7","A technician needs to find which switch port a PC is plugged into, with no labels on the patch panel. Which tool helps trace the cable?",
 "Tone generator and probe",[("Loopback plug","It tests a port, not a path."),("Crimping tool","It terminates plugs."),("Multimeter set to AC voltage","It doesn't identify cables.")],
 "Toning identifies a wire run from one end to the other.")
Q(T,"5.7","A network technician discovers a loop that is flooding broadcasts after two switch ports were patched together. Which protocol should normally prevent this?",
 "Spanning Tree Protocol",[("Dynamic Host Configuration Protocol","DHCP assigns addresses."),("Simple Network Management Protocol","SNMP monitors devices."),("Network Time Protocol","NTP synchronises clocks.")],
 "STP blocks redundant paths to avoid loops.")
Q(T,"5.7","A user complains about slow web browsing on Wi-Fi. A Wi-Fi analyzer shows five neighbouring networks on the same channel. What is the best fix?",
 "Switch the access point to a less crowded channel or the 5 GHz band",[("Disable the DHCP server","This would stop addressing."),("Change the default gateway to the AP address","This would break routing."),("Increase the cable length to the router","Cables don't change wireless interference.")],
 "Channel overlap causes contention; move to a clean channel or band.")
Q(T,"5.1","A technician cannot reproduce a user's intermittent problem and it has not happened for a week. What is the best practice?",
 "Ask the user to note when it happens and keep logs",[("Close the ticket without any notes","The issue may return."),("Replace the computer to be safe","This is wasteful without evidence."),("Reinstall the OS immediately","This is excessive without evidence.")],
 "Intermittent issues need logs, timing and the context of when they happen.")
Q(T,"5.1","During troubleshooting, a technician finds the issue may impact other users. Which step belongs to the 'plan of action'?",
 "Notify users and schedule the change with rollback",[("Skip approval to resolve faster","Changes need approval."),("Delete the logs of the incident","Logs are needed for documentation."),("Ignore backup procedures","Backups protect against failure.")],
 "Plan of action covers communication, approvals and rollback.")
Q(T,"5.1","A technician replaces a failed NIC and the user reports the network works again. What should happen before closing the ticket?",
 "Verify with the user that all functions work and document the fix",[("Remove the old NIC from the ticket history","The ticket should record what changed."),("Immediately reboot every PC in the office","This is unnecessary."),("Leave notes undocumented to save time","Documentation is required.")],
 "Verification and documentation are final steps.")
