from qlib import Q
H="A1-HW"
# ===== 3.4 Motherboards, CPUs, add-on cards =====
Q(H,"3.4","A technician is building a gaming PC and needs a motherboard that accepts an Intel CPU with a specific pin layout. Which feature must match?",
 "The CPU socket type",[("The number of USB ports on the case","Case ports don't affect compatibility."),("The colour of the RAM heat spreader","Colour is cosmetic only."),("The length of the power cord","The cord has no influence on fitment.")],
 "The processor and motherboard must share the same socket (for example LGA 1700).")
Q(H,"3.4","Which motherboard form factor is the largest of the common choices and offers the most expansion slots?",
 "ATX",[("Mini-ITX","It is the smallest of these."),("Micro-ATX","It is smaller than ATX."),("Thin Mini-ITX","It is for slim systems.")],
 "ATX boards are 12 × 9.6 inches with up to seven expansion slots.")
Q(H,"3.4","Which motherboard form factor is suitable for a small, low-profile home theatre PC with only one expansion slot?",
 "Mini-ITX",[("Full ATX","It is much larger."),("E-ATX","It is larger than ATX."),("Server rackmount board","It is for servers.")],
 "Mini-ITX boards are 6.7 × 6.7 inches with a single PCIe slot.")
Q(H,"3.4","A user wants to add a high-end graphics card to a desktop. Which expansion slot is normally used?",
 "PCIe x16",[("PCI","It's an older slow bus."),("PCIe x1","It's a smaller lane count."),("M.2 key E","It's for wireless cards.")],
 "Graphics cards use the long PCIe x16 slot closest to the CPU.")
Q(H,"3.4","Which add-on card provides additional wired network ports or replaces a failed onboard NIC?",
 "Network interface card",[("Sound card","It handles audio."),("Capture card","It records video."),("TPM","It's a security chip.")],
 "A NIC adds or replaces Ethernet connectivity through an expansion slot.")
Q(H,"3.4","What is the purpose of thermal paste between a CPU and its heat sink?",
 "To fill microscopic gaps and improve heat transfer",[("To glue the heat sink permanently","It is not an adhesive."),("To insulate the CPU from heat","It conducts heat."),("To increase CPU voltage","It has no electrical role.")],
 "Thermal compound improves contact between the CPU lid and cooler.")
Q(H,"3.4","A CPU specification lists 8 cores and 16 threads. Which technology provides the additional threads?",
 "Hyper-threading or SMT",[("Overclocking","It raises clock speed."),("Virtualization","It runs multiple OSes."),("Throttling","It reduces speed.")],
 "Simultaneous multithreading lets each core handle two threads.")
Q(H,"3.4","Which BIOS/UEFI setting must be enabled so a hypervisor can run virtual machines efficiently on an Intel CPU?",
 "Intel VT-x",[("Secure Boot","It validates boot loaders."),("Fast Boot","It speeds startup."),("Wake-on-LAN","It powers on via network.")],
 "Hardware virtualization (VT-x or AMD-V) is required by many hypervisors.")
Q(H,"3.4","Which chip stores encryption keys and supports features like BitLocker and Windows 11 requirements?",
 "TPM",[("CMOS battery","It keeps time."),("Northbridge","It's an older chipset component."),("NIC","It handles networking.")],
 "A Trusted Platform Module securely stores cryptographic keys.")
Q(H,"3.4","A system fails to boot and shows a CMOS checksum error after a power outage. Which component should be replaced first?",
 "CMOS battery",[("Power button","It is rarely the cause."),("CPU fan","It affects temperature."),("Case speaker","It sounds beeps only.")],
 "A dead CMOS battery loses settings, causing checksum errors and date resets.")
Q(H,"3.4","Which BIOS/UEFI feature validates that the operating system loader is signed before it runs?",
 "Secure Boot",[("Hyper-threading","It adds threads."),("Wake-on-LAN","It powers on remotely."),("Boot order","It selects devices.")],
 "Secure Boot helps prevent bootkits by only running trusted loaders.")
Q(H,"3.4","What is the difference between UEFI and legacy BIOS?",
 "UEFI adds large-drive support, a GUI and Secure Boot",[("UEFI is slower than BIOS and text-only","It is the more capable modern firmware."),("UEFI works only with floppy disk drives","It does not."),("UEFI is unable to boot any Windows version","It can.")],
 "UEFI replaces BIOS with GPT support, faster boot and security features.")
Q(H,"3.4","A technician needs to apply a firmware update to the motherboard. Which method is the safest?",
 "Use the vendor's flash utility with a stable power supply",[("Remove the CMOS battery during the update","It could corrupt the process."),("Power off the PC midway","It can brick the board."),("Update while running on a weak UPS","Power loss is risky.")],
 "Interruption during a flash can brick the board, so ensure stable power.")
Q(H,"3.4","Which feature lets a computer be turned on remotely by a special network packet?",
 "Wake-on-LAN",[("Secure Boot","It validates boot loaders."),("Hyper-V","It's a hypervisor."),("Prefetch","It's an OS cache.")],
 "WoL requires BIOS and NIC support and sends a magic packet.")
Q(H,"3.4","What is the main difference between an air cooler and a liquid cooler for a CPU?",
 "Liquid cooling carries heat by coolant to a radiator",[("An air cooler pumps coolant through tubes","It uses a heat sink and fan."),("A liquid cooler works with no pump at all","It uses a pump."),("They are identical in design and function","They differ in design.")],
 "AIO coolers use a pump and radiator to carry heat away from the CPU.")
Q(H,"3.4","A processor is overheating and throttling in a case with poor airflow. Which fix is most effective?",
 "Add case fans and clean the dust filters",[("Add a second keyboard to the workstation","It's unrelated."),("Increase the CPU core voltage setting","It adds heat."),("Disable the antivirus software entirely","It doesn't fix airflow.")],
 "Good airflow brings cool air in and moves hot air out.")
Q(H,"3.4","What does the abbreviation 'LGA' describe in CPU packaging?",
 "Land grid array, with the pins on the socket",[("Low graphics adapter used for basic video","It isn't a graphics term."),("Local gateway address for the subnet","It isn't a network term."),("Large gigabyte array of storage drives","It isn't a storage term.")],
 "In LGA sockets, pins sit in the motherboard socket and the CPU has flat contacts.")
Q(H,"3.4","Which BIOS setting changes the order of devices the computer tries to boot from?",
 "Boot sequence",[("Fan profile","It controls cooling."),("Memory timings","It controls RAM."),("SATA mode","It controls controller mode.")],
 "The boot order determines which drive or media loads the OS first.")
Q(H,"3.4","A user's PC is slow to boot and the BIOS shows SATA mode set to IDE with an NVMe SSD installed. What setting is typically right for modern drives?",
 "AHCI or NVMe mode",[("IDE compatibility","It's legacy and slow."),("Floppy emulation","It's obsolete."),("SCSI mode","It's not for SATA SSDs.")],
 "AHCI enables native command queuing and hot-plug for SATA drives.")
Q(H,"3.4","What is the term for running a CPU at a higher clock speed than the manufacturer rated it for?",
 "Overclocking",[("Throttling","It reduces speed."),("Underclocking","It lowers speed."),("Hibernating","It saves state.")],
 "Overclocking raises frequency and heat and may void the warranty.")
Q(H,"3.4","Which add-on card is used to record or stream video from a console or camera into a PC?",
 "Capture card",[("Sound card","It plays audio."),("Riser card","It reorients slots."),("NIC","It networks.")],
 "A capture card ingests video signals for recording or streaming.")
Q(H,"3.4","Which motherboard connector powers the CPU separately from the main 24-pin connector?",
 "4/8-pin CPU power (EPS12V)",[("Molex 4-pin","It's for legacy peripherals."),("SATA power","It's for drives."),("Floppy connector","It's obsolete.")],
 "The EPS12V connector gives the CPU voltage regulators their power.")
# ===== 3.5 Power supplies =====
Q(H,"3.5","A technician installs a new high-end graphics card and must ensure the power supply can handle it. Which spec is most important?",
 "Total wattage and the PCIe power connectors",[("The colour of the computer case panel","It is cosmetic."),("The brand name printed on the RAM","It doesn't affect PSU rating."),("The diagonal size of the monitor used","It's not a PSU factor.")],
 "The PSU must supply enough wattage and the right connectors for GPUs.")
Q(H,"3.5","What does an 80 PLUS certification on a power supply indicate?",
 "At least 80% efficiency at set loads",[("It delivers exactly 80 watts of output","It rates efficiency, not power."),("It can power up to 80 devices at once","It's unrelated."),("It is rated to last for 80 months","It is not a lifespan rating.")],
 "80 PLUS ratings (Bronze, Silver, Gold, Platinum, Titanium) show energy efficiency.")
Q(H,"3.5","Which connector supplies power to SATA hard drives and optical drives?",
 "15-pin SATA power",[("4-pin Molex","It's legacy but similar use."),("24-pin ATX","It powers the board."),("8-pin EPS","It powers the CPU.")],
 "SATA power connectors are flat 15-pin L-shaped plugs.")
Q(H,"3.5","Which main power connector supplies the motherboard on current ATX power supplies?",
 "24-pin ATX connector",[("6-pin PCIe","It powers graphics cards."),("4-pin floppy","It's obsolete."),("2-pin fan","It's for fans.")],
 "The ATX main connector provides 3.3 V, 5 V and 12 V rails to the board.")
Q(H,"3.5","What does a modular power supply allow?",
 "Cables can be attached only as needed to reduce clutter",[("The PSU to work on 12 V only","It still uses mains input."),("The PSU to be water-cooled","It isn't about cooling."),("The PSU to be used without a case","It's unrelated.")],
 "Modular PSUs have detachable cables for neater, better-airflow builds.")
Q(H,"3.5","A technician must set the voltage selector on a power supply before use in another country. What are the two common settings?",
 "115 V and 230 V",[("5 V and 12 V","These are DC rails."),("3.3 V and 5 V","These are DC rails."),("24 V and 48 V","These are other uses.")],
 "Some PSUs include an input voltage switch; wrong settings can damage the unit.")
Q(H,"3.5","Which device provides short-term battery power to a computer during a blackout and conditions the incoming power?",
 "UPS",[("Surge protector","It doesn't have a battery."),("Power strip","It only extends outlets."),("Inverter fan","It cools only.")],
 "An uninterruptible power supply gives time to shut down safely.")
Q(H,"3.5","What does a surge protector do?",
 "Diverts voltage spikes away from equipment",[("Provides battery backup during an outage","That is a UPS."),("Increases the wattage available to a PC","It doesn't boost power."),("Converts incoming AC mains power to DC","That's the PSU.")],
 "Surge protectors clamp over-voltage but do not keep equipment running in an outage.")
Q(H,"3.5","A PC randomly shuts down under heavy load, and the PSU is old. What is the most likely cause?",
 "The aging PSU cannot hold stable power under load",[("A bad keyboard connected over USB","It's unrelated."),("An outdated monitor with a weak backlight","It's unrelated."),("A full recycle bin on the desktop","It's unrelated.")],
 "Degraded capacitors reduce capacity and cause shutdowns during load spikes.")
Q(H,"3.5","Which tool should a technician use to check the output voltages from an ATX power supply?",
 "Multimeter or PSU tester",[("Cable tester","It tests network cable."),("Loopback plug","It tests ports."),("Tone generator","It traces cables.")],
 "A PSU tester or multimeter verifies the rails.")
Q(H,"3.5","Which voltage rail do most modern CPUs and GPUs draw the majority of their power from?",
 "+12 V",[("+3.3 V","It powers some logic."),("+5 V","It powers drives."),("-12 V","It's rarely used.")],
 "Modern PCs concentrate load on the 12 V rail.")
Q(H,"3.5","A technician wants to open the power supply to replace a failed fan. What is the best practice?",
 "Do not open it; replace the entire PSU",[("Open it while plugged in","It is dangerous."),("Touch the capacitors with a screwdriver","It risks shock."),("Wear a wrist strap while opening it","A strap does not remove stored charge.")],
 "PSUs contain capacitors that store lethal charge even when unplugged.")
# ===== 3.6 Printers and MFDs =====
Q(H,"3.6","A print shop needs fast, high-volume monochrome printing with low cost per page. Which type is the best match?",
 "Laser printer",[("Inkjet printer","It costs more per page for volume."),("Thermal printer","It's for receipts."),("Dot-matrix printer","It is noisy and low-quality.")],
 "Laser printers use toner and are cost-effective for high volume.")
Q(H,"3.6","Which printer type uses heat-sensitive paper and is common for receipts?",
 "Thermal printer",[("Laser","It uses toner."),("Inkjet","It uses liquid ink."),("Impact","It uses pins and a ribbon.")],
 "Direct thermal printers need no ink, only specially coated paper.")
Q(H,"3.6","Which printer type creates multipart carbon-copy forms by striking a ribbon?",
 "Impact (dot-matrix)",[("Laser","It doesn't strike."),("Inkjet","It sprays ink."),("Thermal","It heats.")],
 "Impact printers are used for multipart forms.")
Q(H,"3.6","What are the steps in the laser printing process in the correct order?",
 "Processing, charging, exposing, developing, transferring, fusing, cleaning",[("Charging, fusing, exposing, developing, cleaning","It's out of order."),("Developing, charging, fusing, transferring","It's out of order."),("Cleaning, transferring, fusing, exposing","It's out of order.")],
 "Remember: Processing, Charging, Exposing, Developing, Transferring, Fusing, Cleaning.")
Q(H,"3.6","In a laser printer, which component bonds toner to paper using heat and pressure?",
 "Fuser assembly",[("Transfer roller","It moves toner to paper."),("Imaging drum","It holds the image."),("Pickup roller","It feeds paper.")],
 "The fuser melts toner onto the page.")
Q(H,"3.6","A user wants to scan, copy, print and fax from one device. Which device type is this?",
 "Multifunction device (MFD)",[("Plotter","It prints large drawings."),("Label printer","It prints labels."),("Print server","It manages queues.")],
 "An MFD combines several office functions.")
Q(H,"3.6","Which port or protocol is most commonly used to connect a modern network printer to a LAN?",
 "Ethernet or Wi-Fi",[("PS/2","It's a keyboard port."),("Parallel only","It's legacy."),("VGA","It's a display port.")],
 "Network printers use Ethernet or wireless connections with IP addresses.")
Q(H,"3.6","What is the purpose of installing a printer driver?",
 "It lets the OS use the printer's features",[("It supplies electrical power to the printer","Drivers are software."),("It increases the toner capacity of the unit","It doesn't change hardware."),("It cleans the print head on a schedule","That's maintenance.")],
 "Drivers translate print jobs into commands the printer understands.")
Q(H,"3.6","A user wants to share a locally attached printer with colleagues. What option should be enabled in Windows?",
 "Printer sharing",[("Remote assistance","It shares the desktop."),("Airplane mode","It disables radios."),("Safe mode","It's a boot option.")],
 "Sharing lets others connect to the printer through the host computer.")
Q(H,"3.6","Which page description language is commonly used by laser printers for professional output?",
 "PostScript or PCL",[("HTML","It's markup."),("SQL","It's a database language."),("Bash","It's a shell.")],
 "PCL and PostScript describe pages for printing.")
Q(H,"3.6","A company wants users to print only after authenticating at the device. Which feature provides this?",
 "Secure print or badge release",[("Duplex printing","It prints both sides."),("Collation","It orders pages."),("Draft mode","It reduces quality.")],
 "Pull-printing holds jobs until the user authenticates at the printer.")
Q(H,"3.6","Which print setting prints on both sides of the paper and saves paper?",
 "Duplex",[("Collate","It orders copies."),("Landscape","It rotates the page."),("Draft","It lowers quality.")],
 "Duplex printing uses both sides of each sheet.")
Q(H,"3.6","Which printer type uses a build plate and filament to create physical objects?",
 "3D printer",[("Laser printer","It prints on paper."),("Thermal printer","It heats paper."),("Plotter","It draws lines.")],
 "FDM 3D printers extrude melted plastic layer by layer.")
# ===== 3.7 Printer consumables and maintenance =====
Q(H,"3.7","A laser printer produces vertical streaks down every page. What should the technician check first?",
 "The toner cartridge and drum for damage",[("The monitor cable","It's unrelated."),("The DNS server","It's unrelated."),("The Wi-Fi channel","It's unrelated.")],
 "Streaks usually come from a damaged drum, dirty corona wire or toner issue.")
Q(H,"3.7","Which consumable should be replaced when an inkjet printer produces blank lines through text?",
 "The print head, after a cleaning cycle fails",[("The fuser assembly inside the printer","It is for laser printers."),("The imaging drum and charge corona","It is for laser printers."),("The pickup roller that feeds the paper","It feeds paper.")],
 "Clogged nozzles need cleaning or replacement.")
Q(H,"3.7","Which part of an inkjet printer moves the print head back and forth across the page?",
 "Carriage and belt assembly",[("Fuser assembly","It belongs in a laser printer."),("Transfer roller","It belongs in a laser printer."),("Corona wire","It belongs in a laser printer.")],
 "The carriage belt moves the head across the paper.")
Q(H,"3.7","Which maintenance kit is usually replaced after a set page count in a laser printer?",
 "Fuser, roller and transfer kit",[("Keyboard","It's not part of printers."),("Network cable","It isn't a kit."),("USB hub","It isn't a kit.")],
 "Maintenance kits replace parts that wear out with use.")
Q(H,"3.7","What should a technician do when disposing of used toner cartridges?",
 "Recycle them through a vendor program",[("Burn them in an open fire pit outside","This is hazardous."),("Throw them into a nearby stream or river","It harms the environment."),("Refill them with water before disposal","This is unsafe.")],
 "Toner and cartridges should be recycled according to regulations.")
Q(H,"3.7","Which tool is most appropriate to remove loose toner from inside a laser printer without spreading it?",
 "A toner vacuum with a HEPA filter",[("A standard household vacuum","It can spread fine toner dust."),("Compressed air","It disperses toner in the air."),("A damp cloth only","It smears toner.")],
 "Regular vacuums can pass toner dust through the filter; use ESD-safe toner vacuums.")
Q(H,"3.7","What is the purpose of calibrating a colour printer?",
 "To align colours and heads for accurate output",[("To reduce interference on the Wi-Fi channel","It's unrelated."),("To increase the paper tray capacity","It's unrelated."),("To raise the lifetime page count total","It's unrelated.")],
 "Calibration adjusts colour accuracy and head alignment.")
Q(H,"3.7","After installing a new toner cartridge, the printer still shows a 'toner low' message. What is a likely fix?",
 "Remove the seal tape and reset the counter",[("Replace the network interface card now","It's unrelated."),("Replace the monitor on the workstation","It's unrelated."),("Reinstall the operating system entirely","It's unnecessary.")],
 "Packaging tape or a stuck sensor tab can trigger a false low-toner message.")
