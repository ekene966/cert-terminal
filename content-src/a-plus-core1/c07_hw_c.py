from qlib import Q
H="A1-HW"
# Scenario-driven hardware items. Distractors are kept close in length to the correct answer.
Q(H,"3.1","A technician is cabling a new office floor and needs to carry 10 Gbps over copper for about 40 metres. Which cable category is the minimum that supports this distance?",
 "Cat 6",[("Cat 5","It supports only 100 Mbps."),("Cat 3","It supports only 10 Mbps."),("Cat 5e","It reliably supports 1 Gbps, not 10 Gbps.")],
 "Cat 6 supports 10GBASE-T up to about 55 metres; Cat 6a reaches the full 100 metres.")
Q(H,"3.1","A customer's old monitor has a blue 15-pin connector, but the new laptop has only HDMI and USB-C ports. What is the best solution?",
 "An active HDMI-to-VGA converter or USB-C-to-VGA adapter",[("A passive RJ45-to-VGA cable","RJ45 does not carry video signals."),("A SATA-to-VGA adapter plugged in the dock","SATA is a storage interface."),("A coaxial F-type to VGA cable","Coax does not match the video signal.")],
 "VGA is analogue, so a digital-to-analogue converter is required.")
Q(H,"3.1","A technician must connect a laptop's USB-C port to a projector with an HDMI input and keep full audio. Which cable or adapter is appropriate?",
 "A USB-C to HDMI adapter that supports DisplayPort Alt Mode",[("A USB-A to serial adapter for the projector","Serial doesn't carry audio or video."),("A USB-C to RJ11 adapter for the projector","RJ11 is a telephone connector."),("A DVI-A to USB-A cable for the projector","DVI-A is analogue and this won't connect.")],
 "USB-C video output requires Alt Mode support on the port, which HDMI adapters use.")
Q(H,"3.1","A wiring closet has multimode fibre with SC connectors, but a new switch has SFP ports. Which hardware best bridges the connection?",
 "An SFP transceiver with SC-to-LC patch cables",[("A cat 6 coupler plus a crimped RJ45 plug","This is for copper cable."),("A USB-C docking station on the switch","It does not connect fibre."),("A coax F-type adapter with a splitter","Coax doesn't carry fibre signals.")],
 "SFP modules accept LC fibre connectors; hybrid patch cords convert SC to LC.")
Q(H,"3.1","A user complains that a USB 3.0 external drive transfers at USB 2.0 speeds. The port and the drive are both blue-coloured. What is the most likely cause?",
 "A USB 2.0-only cable is being used",[("The drive is formatted with exFAT","The filesystem doesn't cap the link."),("The monitor is using DisplayPort","It has no impact on USB speed."),("The keyboard is plugged into PS/2","It is on another bus.")],
 "A cable lacking the extra SuperSpeed wires forces the link down to USB 2.0 speeds.")
Q(H,"3.1","Which cable would a technician use to connect a modem to a cable-TV wall outlet?",
 "RG-6 coaxial cable",[("Cat 6 shielded twisted pair","Twisted pair doesn't connect to coax outlets."),("Multimode fibre patch cord","Fibre isn't used with a cable outlet."),("RJ11 telephone line cord","This is used with DSL, not cable.")],
 "Cable broadband uses RG-6 coax with F-type connectors.")
Q(H,"3.1","A DSL modem needs to connect to the wall jack. Which connector does the cable use?",
 "RJ11",[("RJ45","It is a wider Ethernet plug."),("F-type","It is a coax connector."),("BNC","It is a coax bayonet connector.")],
 "DSL uses telephone lines with 6-position RJ11 connectors.")
Q(H,"3.1","Which Thunderbolt version uses a USB-C connector and supports speeds up to 40 Gbps?",
 "Thunderbolt 3",[("Thunderbolt 1","It used a mini DisplayPort connector."),("Thunderbolt 2","It used a mini DisplayPort connector."),("FireWire 800","It is a different technology.")],
 "Thunderbolt 3 and 4 use USB-C at 40 Gbps.")
Q(H,"3.1","A technician needs to extend a USB device beyond the cable length limit across a large room. Which device makes this possible?",
 "An active USB extender or powered repeater cable",[("A passive splitter with a 10 m cable","Passive cables do not regenerate the signal."),("A VGA gender changer between the ports","It is for video connectors."),("An RJ45 coupler without a hub","It does not extend USB signals.")],
 "Active repeaters regenerate the signal past the 5 m USB limit.")
Q(H,"3.1","What do the colours blue and purple commonly signify on a legacy PC's back panel?",
 "Blue: VGA video; purple: PS/2 keyboard",[("Blue: PS/2 mouse; purple: serial","These are different colours."),("Blue: audio out; purple: USB","Audio out is lime green."),("Blue: parallel; purple: eSATA","These are different ports.")],
 "Legacy colour coding: blue VGA, purple keyboard, green mouse, pink mic, lime audio out.")
# ---- RAM ----
Q(H,"3.2","A technician installs two matching DIMMs, but the system shows only single-channel operation. What is the most likely cause?",
 "The modules are in slots of the same channel",[("The modules have too much capacity","Capacity doesn't affect channel mode."),("The BIOS has Secure Boot enabled","It doesn't affect memory channels."),("The monitor is on integrated graphics","It doesn't change memory channels.")],
 "Dual channel requires modules in the paired slots, usually the same colour, per the board manual.")
Q(H,"3.2","A PC freezes randomly, and Windows Memory Diagnostic reports errors. What is the best next step?",
 "Test and replace the failing RAM module",[("Replace the optical drive in the case","It is unrelated to memory errors."),("Reinstall the printer driver software","It is unrelated to memory errors."),("Update the monitor refresh rate setting","It is unrelated to memory errors.")],
 "Memory test failures indicate bad modules or slots. Test one stick at a time to isolate.")
Q(H,"3.2","A laptop's specification lists 'DDR4-3200 SODIMM'. What does '3200' describe?",
 "The data transfer rate in mega-transfers per second",[("The capacity in megabytes of the module","Capacity is stated in GB."),("The number of pins on the module","Pin count is separate."),("The voltage of the module in millivolts","Voltage is separate.")],
 "DDR4-3200 means 3200 MT/s (PC4-25600).")
Q(H,"3.2","A server administrator is choosing RAM for a mission-critical database server. Which feature protects against single-bit memory errors?",
 "ECC support",[("Heat spreader coating on the DIMM","It only dissipates heat."),("RGB lighting on the module top","It is cosmetic."),("Larger SODIMM form factor in a desktop","It doesn't correct errors.")],
 "ECC detects and corrects single-bit errors, important for data integrity.")
Q(H,"3.2","A technician upgrades a PC from 8 GB to 16 GB. What improvement should the user mainly notice?",
 "Smoother multitasking with fewer slowdowns from disk paging",[("Higher Wi-Fi speeds for downloads","RAM doesn't affect wireless."),("A brighter display with better colour","RAM doesn't change the display."),("Faster printing from the office printer","RAM doesn't affect printing speed.")],
 "More RAM reduces swapping to the page file when many apps are open.")
Q(H,"3.2","A technician installs a DIMM and the system beeps repeatedly without displaying video. What should be done first?",
 "Reseat the memory module and verify it is fully latched",[("Replace the CMOS battery on the board","It is unrelated to the beep pattern."),("Install a new network card in the slot","It is unrelated to the beep pattern."),("Update the printer firmware on the LAN","It is unrelated to the beep pattern.")],
 "A poorly seated DIMM is the usual cause of memory-related POST beep codes.")
Q(H,"3.2","Which RAM type is typically soldered directly to the board in many ultrabooks and cannot be upgraded?",
 "LPDDR on-board memory",[("Registered ECC DIMM modules","These are for servers."),("Standard SODIMM modules","These are removable."),("Rambus RIMM modules","These are obsolete.")],
 "Low-power DDR is often soldered, so capacity must be chosen at purchase.")
# ---- Storage ----
Q(H,"3.3","A user's PC has a 1 TB HDD and boots slowly. Which low-cost upgrade gives the greatest improvement in boot time?",
 "Replace the OS drive with a SATA or NVMe SSD",[("Add a larger secondary monitor","Monitors don't affect boot time."),("Install a faster printer driver","Drivers don't affect boot time."),("Replace the keyboard and mouse","These don't affect boot time.")],
 "Moving the OS to flash storage dramatically reduces boot and load times.")
Q(H,"3.3","A technician plans a RAID 1 array for a small business server and has two 2 TB drives. How much usable capacity will the array have?",
 "2 TB",[("4 TB","This would be RAID 0."),("1 TB","Only half of one drive is not used."),("3 TB","This does not match a mirror.")],
 "RAID 1 mirrors the data so usable capacity equals one drive.")
Q(H,"3.3","A RAID 5 array consists of four 1 TB drives. What is the usable capacity?",
 "3 TB",[("4 TB","One drive's worth is used for parity."),("2 TB","That is RAID 10 capacity."),("1 TB","This is far too low.")],
 "RAID 5 usable capacity is (n-1) × drive size.")
Q(H,"3.3","A RAID 10 array uses four 2 TB drives. What is the usable capacity?",
 "4 TB",[("8 TB","This would be RAID 0."),("6 TB","This would be RAID 5."),("2 TB","This would be one drive only.")],
 "RAID 10 mirrors pairs then stripes them, so usable capacity is half the total.")
Q(H,"3.3","A RAID 5 array reports that one drive has failed. What is the correct action?",
 "Replace the failed drive and let the array rebuild",[("Delete the array and recreate it empty","This would destroy the data."),("Convert the array to RAID 0 immediately","This removes protection."),("Remove a second drive to test it","A second failure would lose data.")],
 "RAID 5 continues in degraded mode; replace the drive promptly and rebuild.")
Q(H,"3.3","A technician is configuring a new server with an NVMe boot drive. Which statement about an M.2 slot is true?",
 "Some M.2 slots support only SATA while others support PCIe NVMe",[("All M.2 slots support every protocol","Support varies by slot."),("M.2 slots only hold wireless cards","They may also hold SSDs."),("M.2 slots need an external power cable","They draw power from the slot.")],
 "Check the manual: slots have keys (B, M) and may be SATA, NVMe or both.")
Q(H,"3.3","Which of these does NOT apply to solid-state drives?",
 "They should be defragmented regularly",[("They have no moving parts","This is true."),("They use flash memory cells","This is true."),("They wear out after many write cycles","This is true.")],
 "Defragmenting SSDs adds wear with no benefit; the OS uses TRIM instead.")
Q(H,"3.3","A user wants to move a 500 GB archive between two computers in an office quickly without a network. Which device is most appropriate?",
 "An external USB 3.x SSD",[("A floppy disk drive on the dock","The capacity is far too small."),("A CD-R from an optical drive","It holds only about 700 MB."),("A 1.44 MB cartridge in the bay","The capacity is far too small.")],
 "USB 3.x external SSDs offer high capacity and speed for large transfers.")
Q(H,"3.3","Which form factor is often used by compact cameras and phones for removable storage?",
 "microSD card",[("DIMM","It is memory."),("PCIe card","It is an expansion card."),("DVD-RAM","It is optical media.")],
 "microSD cards are tiny flash media cards used in phones and cameras.")
Q(H,"3.3","A hard drive in a desktop makes a repetitive clicking sound and files are inaccessible. What is the best course of action?",
 "Power down, back up from other sources if possible, and replace the drive",[("Keep using it and run a defrag every day","This can worsen damage."),("Format it with a quick format immediately","This can destroy recoverable data."),("Move it to a hot place to dry out","This isn't a fix and can cause damage.")],
 "Clicking suggests mechanical failure; continued use can worsen data loss.")
# ---- CPU / motherboard ----
Q(H,"3.4","A user cannot install Windows 11 because the PC reports that the TPM is missing or disabled. Where can the technician usually enable it?",
 "In UEFI firmware settings, under security or TPM options",[("In the printer's control panel","This isn't related to the PC."),("In the Wi-Fi router's admin page","It does not control PC security chips."),("In the monitor's on-screen menu","It does not control PC security chips.")],
 "TPM (or fTPM/PTT) is enabled in firmware, then Windows detects it.")
Q(H,"3.4","A technician installing a CPU notices a small triangle on the corner of the chip and one on the socket. What is its purpose?",
 "To show the correct orientation for installation",[("To mark the highest clock speed","Triangles don't show speed."),("To show the CPU is overclocked","Triangles don't show this."),("To identify the warranty date","Triangles don't show dates.")],
 "Alignment markers prevent installing the CPU rotated or damaging pins.")
Q(H,"3.4","A system powers on but displays nothing and the case fan spins. After reseating RAM, there is still no display. The CPU has bent socket pins (PGA). What is the best response?",
 "Carefully straighten the pins or replace the part if damaged",[("Add a second graphics card","It doesn't fix the pins."),("Increase the fan speed in firmware","It doesn't fix the pins."),("Reinstall the operating system","It doesn't fix the pins.")],
 "Bent pins prevent contact and the CPU may not be recognized; handle with care.")
Q(H,"3.4","Which expansion slot type is typically used for a low-profile wireless card inside a laptop?",
 "M.2 (Key E) or mini PCIe",[("PCIe x16 full-length","This is used in desktops."),("AGP 8x","This is obsolete."),("ISA","This is obsolete.")],
 "Modern laptop wireless cards use M.2 Key E; older ones use mini PCIe.")
Q(H,"3.4","A technician is asked why a motherboard has a chipset heat sink. What does the chipset do?",
 "It routes data between the CPU, storage and peripherals",[("It stores the user's files and documents long term","Storage drives do this."),("It converts the incoming AC mains power to DC","The PSU does this."),("It draws the BIOS screen on the attached monitor","The GPU and firmware do this.")],
 "The chipset (PCH) provides connectivity for USB, SATA, PCIe lanes and more.")
Q(H,"3.4","A technician is asked which processor feature allows a CPU to run multiple operating systems at the same time using hardware support?",
 "Virtualization extensions",[("Integrated graphics","It handles display."),("Turbo boost","It raises clock speed."),("Cache coherency","It keeps caches consistent.")],
 "Intel VT-x and AMD-V accelerate virtual machines.")
Q(H,"3.4","What is the main reason to use ESD protection when handling a CPU or RAM?",
 "Static discharge can silently damage sensitive parts",[("It increases the clock speed of the part","ESD gear has no effect on speed."),("It makes the components weigh a little less","It has no effect on weight."),("It improves compatibility with the software","It is unrelated.")],
 "ESD wrist straps and mats protect against latent damage from static electricity.")
Q(H,"3.4","A power-on self-test fails and the system emits a single long and several short beeps. Where should the technician look for the meaning?",
 "The motherboard maker's manual for beep codes",[("The monitor's user guide and menu pages","It does not explain board beeps."),("The printer's error code table and manual","It does not explain board beeps."),("The ISP's service status page online","It does not explain board beeps.")],
 "Beep codes vary by BIOS vendor, so check the board's manual.")
Q(H,"3.4","Which technology on a motherboard allows a CPU to automatically raise its clock speed when workload demands it and thermal headroom exists?",
 "Turbo Boost or Precision Boost",[("Hyper-threading","It adds threads, not clock speed."),("Secure Boot","It validates the boot loader."),("Wake-on-LAN","It powers on remotely.")],
 "Dynamic frequency scaling boosts single-core performance within limits.")
Q(H,"3.4","A user wants to add additional SATA ports to an older motherboard that has run out. Which add-on card should be installed?",
 "A PCIe SATA controller card",[("A sound card in the PCIe slot","It provides audio, not storage ports."),("A capture card for video input","It records video."),("A wireless NIC for the LAN","It provides wireless access.")],
 "A SATA controller expansion card adds extra storage connections.")
Q(H,"3.4","Which of these is a function of a graphics processing unit (GPU)?",
 "Rendering images and video for display",[("Storing the operating system","Storage drives do this."),("Providing network addressing","DHCP does this."),("Managing user logins","The OS does this.")],
 "GPUs accelerate graphics, video and parallel computing.")
Q(H,"3.4","A virtualization workstation needs many CPU cores and a lot of memory. Which processor trait best serves this workload?",
 "A high core and thread count",[("A very small die size alone","It does not add performance."),("A low base clock only","It reduces performance."),("An integrated sound controller","It does not help VMs.")],
 "VMs scale well with more cores and RAM.")
# ---- Power ----
Q(H,"3.5","A technician measures 11.8 V on the +12 V rail of an ATX power supply under load. The tolerance is plus or minus 5 percent. What can be concluded?",
 "The rail is within the acceptable range of 11.4 to 12.6 V",[("The PSU has failed and must be replaced at once","The reading is inside tolerance."),("The rail is overvoltage and unsafe for the board","11.8 V is below 12 V, not above it."),("The ground wire of the PSU is open","The measurement does not show this.")],
 "A 5 percent tolerance on 12 V allows 11.4 to 12.6 V, so 11.8 V is acceptable.")
Q(H,"3.5","A technician is choosing a UPS for a server rack. Which unit best protects against short outages while continuously conditioning the power?",
 "An online (double-conversion) UPS",[("A standard power strip","It has no battery."),("A simple surge protector","It has no battery."),("A voltage regulator without battery","It can't keep devices running.")],
 "Online UPS units continuously run from the inverter for clean power.")
Q(H,"3.5","What is the reason to use a power supply rated above the system's expected maximum draw?",
 "To provide headroom and run more efficiently and cooler",[("To make the PC run twice as fast","PSU rating doesn't affect speed."),("To reduce the need for a CPU fan","It doesn't replace CPU cooling."),("To increase network speed","It doesn't affect networking.")],
 "Operating at 50–70% of PSU capacity is typically most efficient and extends life.")
Q(H,"3.5","Which connector provides power to a modern graphics card that requires more than the slot can deliver?",
 "PCIe 6+2-pin power connector",[("SATA 15-pin connector","This powers drives."),("Molex 4-pin connector","This is for legacy peripherals."),("24-pin ATX connector","This connects to the motherboard.")],
 "High-end GPUs need extra 6/8-pin PCIe power leads from the PSU.")
Q(H,"3.5","A technician replaces a PSU. What should be done before connecting the new unit?",
 "Unplug the PC from the wall and disconnect the old connectors",[("Plug it in and leave it on while swapping","This is dangerous."),("Remove the CPU fan first","This isn't needed."),("Install a new CMOS battery","This isn't needed.")],
 "Always disconnect AC power before changing internal components.")
