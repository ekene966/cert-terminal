from qlib import Q
T="A1-Trouble"
# ===== 5.1 Troubleshooting methodology =====
Q(T,"5.1","A user reports that a PC will not connect to the network. According to the CompTIA methodology, what should the technician do FIRST?",
 "Identify the problem by questioning the user and gathering information",[("Establish a plan of action and resolve the problem","This comes after a theory is confirmed."),("Document the findings and actions taken","This is the last step."),("Replace the network card right away","Parts are changed only after diagnosis.")],
 "Step one is to identify the problem: question the user, identify changes and back up if needed.")
Q(T,"5.1","A technician has a theory that a failed switch port is causing a user's outage. What should be done NEXT?",
 "Test the theory to determine the cause",[("Document the lessons learned","This is the final step."),("Implement the preventive measures","This follows verification."),("Escalate without any testing","Escalation follows a failed theory test.")],
 "After establishing a theory of probable cause, test it to confirm.")
Q(T,"5.1","A technician tests a theory and it is NOT confirmed. What are the next valid actions?",
 "Establish a new theory or escalate",[("Document and close the ticket","The problem is unresolved."),("Verify full system functionality","Nothing has been fixed yet."),("Implement preventive measures","The issue is not understood yet.")],
 "If the theory fails, either create a new theory or escalate the issue.")
Q(T,"5.1","After replacing a failed drive and restoring service, what should the technician do before closing the ticket?",
 "Verify full system functionality and implement preventive measures",[("Start questioning the user again","Information gathering was step one."),("Establish a new theory of probable cause","The cause is already resolved."),("Escalate the ticket to management","The issue is resolved.")],
 "Verification and preventive measures precede documentation.")
Q(T,"5.1","What is the final step of the CompTIA troubleshooting methodology?",
 "Document the findings, actions and outcomes",[("Identify the problem","This is the first step."),("Test the theory","This is in the middle."),("Establish a plan of action","This precedes implementation.")],
 "Documentation closes the process and creates a knowledge base.")
Q(T,"5.1","Before making changes to a user's computer, why should a technician back up the data when possible?",
 "To protect against data loss if the change goes wrong",[("To increase the speed of the CPU","A backup does not change performance."),("To satisfy the warranty requirement for RAM","This is not a warranty rule."),("To disable antivirus scans","A backup does not affect scanning.")],
 "Backups are part of identifying the problem, before any change that might lose data.")
Q(T,"5.1","A user says the printer 'stopped working yesterday'. Which question best identifies what changed?",
 "Were any updates or new devices installed recently?",[("What colour is the printer?","This does not help diagnose."),("How long have you worked here?","This is irrelevant."),("Do you like the new office layout?","This is irrelevant.")],
 "Asking about recent changes narrows the probable cause quickly.")
Q(T,"5.1","A technician confirms a theory that a faulty power supply is causing reboots, but replacing it needs approval and downtime. What should the technician do?",
 "Establish a plan of action and get approval before implementing",[("Swap the PSU during business hours without notice","Changes need approval and planning."),("Skip the change and document nothing","Documentation is required."),("Replace the motherboard instead","This is not warranted by the findings.")],
 "Plan of action includes change approval, scheduling and rollback.")
# ===== 5.2 Motherboard, RAM, CPU, power =====
Q(T,"5.2","A PC will not power on at all. No fans spin and no lights appear. The outlet works. What should the technician test first?",
 "The power supply and its connections",[("The optical drive firmware","This would not stop all power."),("The monitor settings","The monitor cannot stop the PC powering on."),("The network card driver","Drivers cannot stop power.")],
 "No power at all points to the PSU, power cable, switch or motherboard connections.")
Q(T,"5.2","A desktop restarts spontaneously under heavy load and the CPU temperature reads 100 °C. What is the most probable cause?",
 "Inadequate cooling or dried thermal paste",[("A mis-set time zone","Time zones don't cause restarts."),("An incorrect keyboard layout","The layout doesn't cause restarts."),("A lack of printer toner","Toner does not affect the PC.")],
 "Overheating triggers thermal shutdown. Reapply paste and check the heat sink and fans.")
Q(T,"5.2","After a power flicker, a PC shows 'CMOS checksum error' and resets the time at each boot. What should be replaced?",
 "The CMOS battery",[("The video card","It does not store the clock."),("The CPU cooler","It does not keep time."),("The NIC","It does not store BIOS settings.")],
 "A failing coin-cell battery cannot hold BIOS settings or the clock.")
Q(T,"5.2","A technician hears a continuous series of beeps at power-up and the screen is blank. Which component is a common cause?",
 "RAM that is faulty or poorly seated",[("The mouse","Mice don't cause POST beeps."),("The wireless router","It is unrelated to the PC's POST."),("The printer","It is unrelated to POST.")],
 "Repeating POST beeps often indicate memory errors; reseat or swap modules.")
Q(T,"5.2","A PC randomly blue-screens with different stop codes each time. What hardware test should be performed first?",
 "Run a memory diagnostic",[("Reset the monitor's colour balance","It doesn't cause blue screens."),("Re-crimp the network cable","It doesn't cause blue screens."),("Replace the keyboard","It doesn't cause blue screens.")],
 "Varying stop codes suggest failing RAM or unstable hardware.")
Q(T,"5.2","A system powers on and the fans spin, but there is no video and no beeps. Reseating RAM and the video card changes nothing. What is the next logical step?",
 "Test with a known good power supply or minimal configuration",[("Reinstall Windows from a recovery USB drive","The OS is not involved when there is no video."),("Flash the BIOS from a USB stick without display","Flashing blind is risky and premature."),("Replace the CPU with a faster model","Parts are swapped only after isolation.")],
 "Boot with the minimum components and swap suspected parts one at a time.")
Q(T,"5.2","A laptop shuts down when unplugged even though the battery shows 80 percent. What is the likely cause?",
 "A degraded battery that cannot supply sufficient current",[("A failing SSD that corrupts power-state files","A drive fault would not cause shutdown at 80 percent."),("An incorrect power plan in the OS settings","A power plan would not cut power abruptly."),("A loose SODIMM that resets under load","RAM faults do not depend on the charger.")],
 "Aged cells report charge but collapse under load.")
Q(T,"5.2","A computer reboots when a user plugs in a USB device. What could cause this?",
 "A short or overcurrent condition on the USB port or device",[("A corrupted DHCP lease on the wired adapter","Network leases do not reboot the PC."),("A pending Windows update waiting for restart","Plugging in a device would not trigger this."),("A low CMOS battery voltage on the board","A low CMOS battery affects the clock and settings.")],
 "A shorted USB device can trip protection or crash the system.")
Q(T,"5.2","An old PC is slow and its fan is loud. Task Manager shows 100% CPU usage with nothing running. Which hardware issue should be considered along with malware?",
 "A CPU throttling from poor cooling",[("A cracked screen","It does not cause CPU load."),("A loose Ethernet jack","It does not cause CPU load."),("A missing printer driver","It does not cause CPU load.")],
 "Thermal throttling slows the CPU; check cooling after ruling out software.")
Q(T,"5.2","A technician measures 0 V on the 24-pin connector of a PSU after jumping the green wire to a black wire. What does this indicate?",
 "The power supply has failed",[("The motherboard is bad","The PSU is disconnected for the test."),("The RAM is loose","RAM is not connected."),("The monitor is off","The monitor is not part of the test.")],
 "A PSU that will not turn on with the paperclip test should be replaced.")
Q(T,"5.2","A custom PC has all new parts but won't POST. A technician sees the 8-pin CPU power connector is not connected. What happens when it is attached?",
 "The CPU receives power and the system can POST",[("The monitor gets brighter","It's unrelated."),("The hard drive gains capacity","It's unrelated."),("The Wi-Fi turns on","It's unrelated.")],
 "Many boards will not start without the CPU's auxiliary power.")
Q(T,"5.2","A burning smell comes from a PC that suddenly shut off. What should the technician do FIRST?",
 "Unplug the PC and inspect for visible damage before powering on",[("Power it on again to check","This can cause fire or damage."),("Spray compressed air inside while it is on","Unsafe with power connected."),("Ignore the smell","Burning odours indicate a hazard.")],
 "Safety first: disconnect power, then locate the damaged component, often the PSU.")
Q(T,"5.2","A tech finds bulging capacitors on a motherboard. What does this indicate?",
 "Capacitor failure that can cause instability or no power",[("Dust that is only cosmetic and harmless","Bulging parts are a failure sign, not dust."),("Normal expansion when the board warms up","Healthy capacitors keep a flat top."),("Excess thermal paste leaking from the CPU","Paste leaks do not form bulges on capacitors.")],
 "Swollen or leaking capacitors need board repair or replacement.")
# ===== 5.3 Storage and RAID =====
Q(T,"5.3","A computer displays 'Operating system not found' after boot. The BIOS does not list the primary drive. What should be checked first?",
 "The drive's data and power cable connections",[("The graphics card power connector","The BIOS not listing the drive is not a GPU fault."),("The Wi-Fi card in its M.2 slot","The wireless card does not affect drive detection."),("The CMOS battery connector on the board","A CMOS fault resets settings but does not hide a drive.")],
 "If the BIOS cannot see the drive, check cables, power and the drive itself.")
Q(T,"5.3","A user hears grinding noises from a laptop hard drive, and files take a long time to open. What is the best advice?",
 "Back up immediately and replace the drive",[("Defragment the drive repeatedly","It won't fix mechanical failure."),("Install more RAM","It doesn't fix drive wear."),("Change the desktop theme","It's irrelevant.")],
 "Grinding or clicking indicates head or bearing failure.")
Q(T,"5.3","A RAID 5 array has been running slowly since a drive was replaced. What is the likely reason?",
 "The array is rebuilding the new drive from parity",[("The controller cache battery has been fully charged","A charged cache battery improves performance."),("The operating system has switched the array to RAID 0","The level does not change by itself."),("The spare drive is a different colour of tray","Tray colour has no bearing on speed.")],
 "Rebuilds use parity calculations and reduce performance until complete.")
Q(T,"5.3","A RAID 1 array loses one disk. What is the status of the data?",
 "The data is still available from the remaining mirrored disk",[("Only half of each file remains on the working disk","Each mirror member holds a complete copy."),("The array automatically converts into RAID 5","A two-disk mirror does not change level."),("All data is lost until a new disk is installed","Mirrors survive a single disk failure.")],
 "RAID 1 keeps a full copy on each drive.")
Q(T,"5.3","A technician sees S.M.A.R.T. warnings on an SSD that show rapidly increasing 'wear levelling count'. What should be done?",
 "Back up the data and replace the SSD soon",[("Defragment the SSD nightly","This accelerates wear."),("Disable the antivirus","It is irrelevant."),("Change the desktop resolution","It is irrelevant.")],
 "SSD wear indicators show that flash cells are approaching end of life.")
Q(T,"5.3","A user's external USB drive isn't detected. Windows Disk Management shows it as 'Unallocated'. What is the next step?",
 "Create a new volume only after trying recovery",[("Run a quick format to refresh the partition","Formatting overwrites structures needed for recovery."),("Convert the disk to dynamic in Disk Management","This could make recovery harder."),("Assign a new drive letter to the disk","Unallocated space has no volume to assign a letter to.")],
 "Unallocated space means no partition; attempt recovery before partitioning.")
Q(T,"5.3","Windows reports a drive as 'Foreign' in Disk Management after moving it from another PC. What does this mean?",
 "It is a dynamic disk from another computer and must be imported",[("The disk is infected with malware","It is a configuration state."),("The disk is encrypted with BitLocker","It is a different status."),("The disk uses the wrong cable","It is a configuration state.")],
 "Import the foreign disk to access its volumes.")
Q(T,"5.3","A server shows a RAID controller 'degraded' warning. Which action should be taken first?",
 "Identify the failed drive and replace it",[("Reformat the entire array","It destroys data."),("Switch the array to RAID 0","It removes redundancy."),("Disable the alarm","It hides a real problem.")],
 "Degraded means redundancy is lost; replace the failed member quickly.")
Q(T,"5.3","A technician must recover files from a failing drive. Which action reduces the risk of further damage?",
 "Create an image of the drive and work from the image",[("Run chkdsk repeatedly on the failing drive","It can worsen damage."),("Defragment the drive","It stresses failing media."),("Reformat to refresh sectors","It destroys data.")],
 "Imaging first preserves data from a drive that may fail completely.")
Q(T,"5.3","What is the effect of a bad sector on a hard drive?",
 "Data stored there may be unreadable",[("The drive gets faster","It does not improve speed."),("The drive stops spinning","It is a media issue."),("The BIOS clock stops","It is unrelated.")],
 "Bad sectors can corrupt files and signal drive deterioration.")
# ===== 5.4 Video, projector and display =====
Q(T,"5.4","A monitor displays 'No signal' although the PC is on. Which action should be taken first?",
 "Check the cable and the selected input source",[("Reinstall the video driver in Safe Mode","The cable and source are simpler checks that come first."),("Replace the graphics card with a new one","Parts are swapped only after the basics are checked."),("Reset the BIOS to defaults and reflash it","This is excessive for a possible loose cable.")],
 "Loose cables and incorrect input selection are the most common causes.")
Q(T,"5.4","A projector shows a dim and discoloured image after 2,000 hours of use. What is the most likely cause?",
 "The lamp is nearing the end of its life",[("The HDMI cable is too short","It would not dim the image."),("The laptop has too much RAM","It is unrelated."),("The Wi-Fi is on 5 GHz","It is unrelated.")],
 "Projector lamps dim and shift colour with age.")
Q(T,"5.4","A display has a vertical line of colour that runs the full height of the screen. The line appears even in the BIOS. What is the likely cause?",
 "A failed panel or ribbon connection",[("A corrupted graphics driver in Windows","A line visible in BIOS cannot be caused by a Windows driver."),("A virus affecting the display settings","Malware does not appear in firmware screens."),("An outdated monitor profile in the OS","Colour profiles do not draw lines in BIOS.")],
 "Defects visible in BIOS indicate hardware, not software.")
Q(T,"5.4","A user connects a laptop to a docking station and the external monitor shows the wrong resolution. What should be adjusted?",
 "Set the OS display to the monitor's native resolution",[("Lower the refresh rate to 24 Hz permanently","A lower rate does not fix a wrong resolution."),("Change the dock's firmware to the newest beta","The first check is the OS display settings."),("Replace the HDMI cable with a longer one","A cable length change does not alter the resolution.")],
 "Set native resolution and refresh rate for the clearest image.")
Q(T,"5.4","Display text looks fuzzy on a new LCD monitor connected by VGA. Which fix is most effective?",
 "Use HDMI or DisplayPort at native resolution",[("Use a longer VGA cable at a lower refresh rate","Longer analogue cables tend to add blur."),("Reduce the brightness and enable a blue filter","These do not fix scaling blur."),("Enable overscan on the monitor menu","Overscan can make text less sharp, not more.")],
 "Digital connections avoid analogue conversion and scaling blur.")
Q(T,"5.4","A monitor shows burn-in ghost images of a taskbar. Which display technology is most vulnerable to permanent image retention?",
 "OLED",[("IPS","It's an LCD type with less retention."),("TN","It's an LCD type with less retention."),("VA","It's an LCD type with less retention.")],
 "OLED pixels wear unevenly when static content is displayed for long periods.")
Q(T,"5.4","A projector shows an image that is trapezoid-shaped. Which setting corrects this?",
 "Keystone correction",[("Refresh rate","It is not related."),("Colour depth","It is not related."),("DPI scaling","It is not related.")],
 "Keystone correction squares the image when the projector is angled.")
Q(T,"5.4","After a driver update, a PC boots to a black screen after the logo. What can the technician do to reach the desktop?",
 "Boot to Safe Mode and roll back the driver",[("Replace the monitor with a different model","The black screen follows a driver change."),("Reseat the RAM modules in the slots","Memory is not the cause after a driver update."),("Reset the router to factory settings","The network is not related to a black screen.")],
 "Safe Mode loads basic drivers, allowing a rollback.")
Q(T,"5.4","A user sees flickering on a laptop display only when the lid is moved. What part should be inspected?",
 "The display cable and hinge",[("The SSD","It is unrelated."),("The Wi-Fi card","It is unrelated."),("The CPU fan","It is unrelated.")],
 "Cables flex in the hinge and can break over time.")
# ===== 5.5 Mobile devices =====
Q(T,"5.5","A phone battery drains in two hours and the device is hot. A swollen battery is NOT visible. What should be checked?",
 "Check battery health and heavy background apps",[("Replace the SIM card with a new one","A SIM does not drain a battery in two hours."),("Change the lock-screen wallpaper","A wallpaper has a negligible effect on drain."),("Clear the browser bookmarks on the phone","Bookmarks do not drain a battery.")],
 "Check battery health and apps and brightness settings; replace aged batteries.")
Q(T,"5.5","A tablet's screen does not rotate. The accelerometer is working. What setting should the technician check?",
 "Rotation lock",[("Airplane mode","It disables radios."),("Bluetooth","It is unrelated."),("NFC","It is unrelated.")],
 "A rotation lock keeps the screen in one orientation.")
Q(T,"5.5","A phone cannot connect to Wi-Fi at the office but connects at home. Other devices work in the office. What is the best first step?",
 "Forget the network and rejoin with the right credentials",[("Perform a factory reset on the phone at once","This is excessive for one network."),("Replace the SIM card with a new one","Wi-Fi does not use the SIM."),("Replace the battery with a new cell","A battery does not cause one network to fail.")],
 "Stale or incorrect saved credentials often cause failed joins.")
Q(T,"5.5","A phone's touchscreen is unresponsive in one area after a drop, but the display works. Which part has failed?",
 "The digitizer",[("The battery","It's unrelated."),("The SIM","It's unrelated."),("The Wi-Fi antenna","It's unrelated.")],
 "The touch layer can be damaged without damaging the LCD.")
Q(T,"5.5","A phone gets no cellular signal after a SIM swap. What should be checked first?",
 "Check that the SIM is seated and active",[("Update the lock-screen widgets and clock","Widgets do not control the cellular radio."),("Enable the rotation lock in settings","Rotation does not affect signal."),("Change the keyboard language to English","The keyboard language does not affect signal.")],
 "Seat the SIM and confirm the carrier has activated it.")
Q(T,"5.5","A smartphone's cracked screen has black spots spreading across the display. What does this indicate?",
 "The panel is damaged and needs replacing",[("The operating system needs an update","Spots that spread indicate physical damage."),("The Wi-Fi signal is too weak to display","Wi-Fi does not affect the display."),("The battery is fully charged and warm","Charge level does not cause spots.")],
 "Spreading dark spots indicate physical damage to the display layers.")
Q(T,"5.5","A phone does not charge from a wall adapter, but the cable and adapter work with another phone. What should be inspected?",
 "The charging port for debris or damage",[("The speaker grille","It is unrelated."),("The camera lens","It is unrelated."),("The SIM tray","It is unrelated.")],
 "Lint or bent pins in the port can prevent charging; clean with non-metal tools.")
Q(T,"5.5","A user's tablet will not turn on and shows no charging light. Which step best isolates the problem?",
 "Try a known-good charger and cable on another outlet",[("Install a new on-screen keyboard","A keyboard does not affect charging."),("Reset the home router and modem","The router is unrelated to charging."),("Change the wallpaper and theme","Themes do not affect charging.")],
 "Eliminate the cable, adapter and outlet before replacing the battery.")
Q(T,"5.5","A phone overheats while charging and the battery appears swollen. What should the user do?",
 "Stop using it and take it to a repair centre",[("Keep charging to reduce heat","It's dangerous."),("Put it in the freezer","It can cause damage."),("Press on the battery to flatten it","This is dangerous.")],
 "Swollen batteries are a fire risk and require safe replacement.")
# ===== 5.6 Printers =====
Q(T,"5.6","A laser printer prints pages with a faint ghost image repeated down the page. Which part should be checked?",
 "The imaging drum or fuser",[("The network cable","It is unrelated."),("The monitor settings","It is unrelated."),("The Wi-Fi channel","It is unrelated.")],
 "Ghosting is typically caused by a worn drum or a fuser issue.")
Q(T,"5.6","A printer jams frequently and feeds multiple sheets at once. Which action is most appropriate?",
 "Clean or replace the pickup and separation rollers",[("Change the DNS server on the printer","DNS does not affect paper feeding."),("Replace the toner with a high-yield cartridge","Toner does not cause feeding faults."),("Update the monitor driver on the PC","Monitor drivers are unrelated to paper feed.")],
 "Worn rollers or humid paper cause misfeeds.")
Q(T,"5.6","A network printer shows 'Offline' for all users but the printer is on. What should the technician check first?",
 "Check the printer's IP address and network link",[("Reinstall the BIOS on the workstation","A BIOS reinstall does not make a printer offline."),("Change the screen saver on each PC","Screen savers are unrelated."),("Replace the CMOS battery in each PC","CMOS batteries are unrelated to printer status.")],
 "Offline status often results from a lost network connection or changed IP.")
Q(T,"5.6","A laser printer's output is smudged and toner rubs off the page. Which component is not working properly?",
 "The fuser",[("The pickup roller","It feeds paper."),("The duplexer","It flips pages."),("The control panel","It is for settings.")],
 "If toner is not bonded to the page, the fuser is failing.")
Q(T,"5.6","Print jobs are stuck in the queue and new jobs do not print. What is the most common fix?",
 "Restart the Print Spooler and clear the queue",[("Replace the CPU in the print server","This is excessive and not a spooler fix."),("Reinstall the OS on the workstations","This is excessive."),("Add more RAM to the printer","RAM would not clear a stuck job.")],
 "A stuck job can block the spooler; restart the service and delete the job.")
Q(T,"5.6","A printer produces garbled characters on every page. What is the most likely cause?",
 "An incorrect or corrupted printer driver",[("A dirty mouse","It is unrelated."),("A dead pixel on the monitor","It is unrelated."),("A loose speaker wire","It is unrelated.")],
 "Garbled output results from using the wrong language driver such as PCL vs PostScript.")
Q(T,"5.6","An inkjet printer produces blank pages after a new cartridge was installed. What should be checked?",
 "Remove the protective tape from the nozzles",[("Update the router firmware to the latest","The router does not cause blank pages."),("Flash the PC's BIOS to a new version","The BIOS does not cause blank pages."),("Change the display resolution on the PC","The display resolution does not affect printing.")],
 "New cartridges often have a tape that must be removed.")
Q(T,"5.6","A laser printer shows vertical black lines on all prints. Cleaning the corona wire does not help. What is the next step?",
 "Replace the toner cartridge or drum",[("Reboot the router","It is unrelated."),("Reinstall Windows","It is excessive."),("Upgrade the RAM","It is unrelated.")],
 "A scratched drum or contaminated toner can cause lines.")
Q(T,"5.6","Users cannot print to a shared printer on a print server after a password change on the server's service account. What could be the cause?",
 "The spooler service account credentials are outdated",[("The monitor on the server is dim","A dim monitor does not stop printing."),("The server mouse is unplugged","A missing mouse does not stop printing."),("The server's Bluetooth radio is off","Bluetooth is unrelated to shared printing.")],
 "Services that use updated accounts must have their credentials changed too.")
# ===== 5.7 Network problems =====
Q(T,"5.7","A PC shows a limited connectivity warning and has the IP address 169.254.8.14. What is the most likely cause?",
 "The DHCP server is unreachable",[("The DNS cache is full","It does not cause APIPA."),("The web browser is outdated","It does not cause APIPA."),("The default gateway is correct","A correct gateway wouldn't give APIPA.")],
 "An APIPA address means the client failed to obtain a DHCP lease.")
Q(T,"5.7","A user can ping 8.8.8.8 but cannot open websites by name. What should be checked?",
 "The DNS server settings",[("The default gateway","Ping to an external IP works."),("The Ethernet cable","The link is working."),("The CMOS battery","It is unrelated.")],
 "Connectivity by IP but not name points to DNS.")
Q(T,"5.7","A single user on a wired network cannot connect, while others can. The link light on the NIC is off. What should be tested first?",
 "The patch cable and the wall jack",[("The DNS records","The link is down at layer 1."),("The firewall rules","The link is down at layer 1."),("The ISP modem","Others are working.")],
 "No link light points to physical cable or port problems.")
Q(T,"5.7","Wi-Fi is slow in a conference room with many users. A site survey shows many clients on one access point. What is the best fix?",
 "Add access points and balance clients across them",[("Replace the keyboard","It is unrelated."),("Disable the firewall","It would reduce security."),("Lower the monitor resolution","It is unrelated.")],
 "High-density areas need more APs and proper channel planning.")
Q(T,"5.7","A wireless client keeps disconnecting near a microwave oven. Which band is most likely affected?",
 "2.4 GHz",[("5 GHz","Microwaves don't affect it much."),("6 GHz","Microwaves don't affect it much."),("60 GHz","Microwaves don't affect it much.")],
 "Microwave ovens interfere with the 2.4 GHz band.")
Q(T,"5.7","Intermittent network drops happen only when the cleaning crew runs a vacuum near a cable run. What is a likely cause?",
 "Electromagnetic interference on unshielded cable",[("A wrong subnet mask on the workstation","A mask error would not correlate with a vacuum."),("An expired DHCP lease on the client","A lease expiry is not tied to the vacuum cleaner."),("A bad DNS entry for the file server","DNS faults do not follow the cleaning schedule.")],
 "EMI affects twisted-pair cable near motors; use shielded cable or reroute.")
Q(T,"5.7","A user's laptop has a valid IP address and can reach internal servers but not the Internet. Which setting is likely wrong?",
 "The default gateway",[("The subnet mask class name","It is not the issue."),("The screen brightness","It is unrelated."),("The BIOS date","It is unrelated.")],
 "Internal access with no external access suggests a missing or wrong gateway.")
Q(T,"5.7","A technician sees a duplicate IP address conflict warning. What is the most appropriate fix?",
 "Release and renew the lease or set a unique static IP",[("Replace the monitor on the affected PC","A monitor has no role in addressing."),("Reinstall the OS on both machines","This is excessive for an address conflict."),("Swap the RAM modules on both machines","RAM is unrelated to address conflicts.")],
 "Two hosts cannot share the same address; fix the duplicate assignment.")
Q(T,"5.7","A user reports slow downloads. A speed test shows the wired port negotiated at 100 Mbps on a gigabit switch. What is a likely cause?",
 "A damaged or Cat 5 cable limiting the speed",[("A low screen brightness on the laptop","Brightness does not affect link speed."),("A full hard drive on the file server","A full drive would not cut the negotiated link speed."),("An outdated printer driver on the PC","Printer drivers do not affect the link speed.")],
 "Poor cable quality or damaged pairs can force a link to 100 Mbps.")
Q(T,"5.7","A PoE phone does not power on when plugged into a switch port. Other devices on that port work. What could be the problem?",
 "The switch port lacks PoE or exceeds the power budget",[("The phone's keypad has too many keys","Keys do not affect power."),("The monitor on the desk is switched off","The monitor is unrelated to the phone's power."),("The DNS server answers slowly","DNS does not power the phone.")],
 "Check the PoE standard and the switch's power budget.")
Q(T,"5.7","A wireless access point is unreachable, and its power light is off. It is powered by PoE. What should the technician verify?",
 "The PoE switch port and cable",[("The DNS suffix","It is unrelated."),("The user's password","It is unrelated."),("The BIOS version","It is unrelated.")],
 "The same cable provides power and data; a failure affects both.")
