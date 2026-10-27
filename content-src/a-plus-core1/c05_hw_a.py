from qlib import Q
H="A1-HW"
# ===== 3.1 Cables and connectors =====
Q(H,"3.1","A technician must run Ethernet between two buildings 300 metres apart and wants immunity to electrical interference. Which cable type is best?",
 "Single-mode fibre",[("Cat 6 UTP","It is limited to 100 metres."),("Coaxial RG-6","It suffers signal loss and is not Ethernet."),("Cat 5e STP","It is limited to 100 metres.")],
 "Fibre carries light, so it is immune to EMI and reaches far beyond twisted-pair limits.")
Q(H,"3.1","What is the maximum length of a twisted-pair Ethernet segment for 1000BASE-T?",
 "100 metres",[("55 metres","Cat 6 at 10G can reach 55 m."),("185 metres","This is 10BASE2 coax."),("500 metres","This is 10BASE5 thicknet.")],
 "Copper Ethernet segments are limited to 100 m (328 ft).")
Q(H,"3.1","Which connector type is commonly used for Ethernet over twisted pair?",
 "RJ45",[("RJ11","It has fewer pins and is for phones."),("BNC","It's used with coaxial cable."),("F-type","It's used for cable TV coax.")],
 "RJ45 is the 8-pin modular connector for Ethernet.")
Q(H,"3.1","Which connector is used for cable television and broadband modems over coax?",
 "F-type",[("RJ45","It's for Ethernet."),("LC","It's for fibre."),("DB-9","It's a serial connector.")],
 "F-type connectors screw on to RG-6 coaxial cable.")
Q(H,"3.1","Which fibre connector is a small push-pull design commonly used in dense switches and SFP modules?",
 "LC",[("ST","It's a bayonet style."),("SC","It's a larger square push-pull."),("BNC","It's a coax connector.")],
 "LC is a small-form-factor connector that fits SFP modules.")
Q(H,"3.1","Which fibre connector uses a bayonet-style twist to lock into place?",
 "ST",[("LC","It's push-pull."),("SC","It's push-pull."),("RJ45","It's for copper.")],
 "ST connectors use a quarter-turn bayonet lock.")
Q(H,"3.1","Which video connector carries both digital audio and video over a single cable and is common on TVs and monitors?",
 "HDMI",[("VGA","It's analogue and carries video only."),("DVI-A","It's analogue video."),("RCA composite","It's analogue video.")],
 "HDMI carries digital video and audio.")
Q(H,"3.1","Which video connector is an analogue, 15-pin blue connector found on legacy monitors and projectors?",
 "VGA",[("HDMI","It's digital."),("DisplayPort","It's digital."),("DVI-D","It's digital.")],
 "VGA (DE-15) carries analogue video signals only.")
Q(H,"3.1","A user wants to drive a 4K monitor at a high refresh rate from a workstation. Which connector supports this and also allows daisy-chaining monitors?",
 "DisplayPort",[("VGA","It cannot carry 4K well."),("DVI-A","It is analogue and limited."),("S-Video","It is a legacy standard-definition connector.")],
 "DisplayPort supports high resolutions, high refresh rates and multi-stream transport.")
Q(H,"3.1","What is the key difference between DVI-D and DVI-I?",
 "DVI-I carries analogue and digital; DVI-D is digital only",[("DVI-D adds audio that DVI-I lacks entirely","DVI carries no audio."),("DVI-I is built only for fibre-optic links","DVI is a copper connector."),("DVI-D is analogue only and DVI-I is digital","DVI-D is digital only.")],
 "DVI-I supports both, DVI-A analogue only, and DVI-D digital only.")
Q(H,"3.1","Which cable type is used to connect a SATA hard drive to a motherboard?",
 "SATA data cable (7-pin)",[("Molex 4-pin","It carries power."),("IDE ribbon 40-pin","It's older parallel ATA."),("RJ45","It's a network connector.")],
 "SATA uses a thin 7-pin data cable plus a separate power connector.")
Q(H,"3.1","Which connector standard has a pin on one side to identify the keyed orientation and is used for external hard drives, with speeds up to 10 Gbps for USB 3.2 Gen 2?",
 "USB-C",[("Mini-USB","It's older and slower."),("PS/2","It's a legacy keyboard connector."),("DB-25","It's a parallel port.")],
 "USB-C supports high speed, power delivery and alternate modes.")
Q(H,"3.1","Which legacy port was commonly used for older mice and keyboards and uses a 6-pin mini-DIN connector?",
 "PS/2",[("USB-A","It's flat and rectangular."),("RJ11","It's a phone connector."),("DB-9","It's a serial port.")],
 "PS/2 is purple for keyboards and green for mice.")
Q(H,"3.1","Which cable should be used to connect a laptop to a Cisco switch console port?",
 "Rollover (console) cable",[("Straight-through","It's for standard Ethernet."),("Crossover","It links like devices."),("Coaxial","It carries TV signals.")],
 "A rollover cable reverses pin order to reach the console port.")
Q(H,"3.1","What is the maximum length of a USB 2.0 cable per segment according to specification?",
 "5 metres",[("1 metre","Cables can be longer."),("10 metres","It exceeds the spec."),("30 metres","It exceeds the spec.")],
 "USB 2.0 allows 5 m per segment, and USB 3.x cables are typically shorter.")
Q(H,"3.1","A thunderbolt dock is attached to a laptop. Which connector shape does Thunderbolt 4 use?",
 "USB-C",[("Mini DisplayPort","Thunderbolt 1 and 2 used it."),("RJ45","It's network."),("HDMI","It's video.")],
 "Thunderbolt 3 and 4 use USB-C, offering 40 Gbps.")
Q(H,"3.1","Which of the following is a benefit of shielded twisted pair (STP) cable?",
 "Reduced electromagnetic interference",[("Longer range than fibre","Fibre travels farther."),("Lower cost than UTP","STP is more expensive."),("No need for grounding","Shielding generally requires proper grounding.")],
 "Shielding blocks EMI from motors, lights and other cables.")
Q(H,"3.1","Plenum-rated cable is required when running network cabling through air-handling spaces. Why?",
 "It produces less smoke and toxic fumes in a fire",[("It carries data faster","Speed is unaffected."),("It is waterproof","It is not waterproof."),("It does not need termination","All cables need termination.")],
 "Plenum cables use fire-retardant jackets that limit toxic smoke.")
Q(H,"3.1","Which cable type is used for the 40-pin connection to legacy hard drives and optical drives?",
 "IDE/PATA ribbon cable",[("SATA","It uses 7 pins."),("SCSI-3 only","It's a different standard."),("USB-C","It's a modern external connector.")],
 "PATA (IDE) used wide 40-pin ribbons.")
# ===== 3.2 RAM =====
Q(H,"3.2","A desktop motherboard has four DIMM slots, and the technician wants maximum bandwidth by using matched pairs. Which memory feature does this enable?",
 "Dual-channel memory",[("Parity checking","It detects errors."),("Virtual memory","It uses disk."),("ECC","It corrects errors.")],
 "Populating matching modules in the correct slots allows dual-channel operation.")
Q(H,"3.2","Which memory type detects and corrects single-bit errors and is common in servers?",
 "ECC RAM",[("Non-ECC RAM","It has no correction."),("SODIMM only","It's a form factor."),("Virtual RAM","It's disk-based.")],
 "Error-correcting code memory fixes single-bit errors and detects double-bit errors.")
Q(H,"3.2","A technician installs DDR5 memory in a motherboard with DDR4 slots. What happens?",
 "It will not fit because the key notches differ",[("It works but only at half of its rated speed","They are incompatible."),("It works after the voltage is reduced","They are incompatible."),("The BIOS converts it to DDR4 on the fly","Hardware cannot convert it.")],
 "Each DDR generation has a different key notch so incompatible modules can't be inserted.")
Q(H,"3.2","Which RAM specification describes how many cycles per second the memory runs, for example 3200 MT/s?",
 "Speed (transfer rate)",[("Capacity","It's the total amount."),("Form factor","It's the physical shape."),("Latency only","It's the delay measure.")],
 "Speed or data rate affects bandwidth, and latency timings affect responsiveness.")
Q(H,"3.2","A user wants to run several virtual machines and keeps running out of memory. What is the most direct upgrade?",
 "Install more RAM",[("Install a larger monitor","It doesn't help memory."),("Replace the keyboard","It's unrelated."),("Add a second Wi-Fi card","It doesn't help memory.")],
 "VMs consume RAM from the host, so more capacity prevents swapping.")
Q(H,"3.2","How does registered (buffered) RAM differ from unbuffered RAM?",
 "It adds a register that steadies large memory counts",[("It runs faster than every unbuffered module","Registers add a slight delay."),("It is cheaper than unbuffered memory","It costs more."),("It fits any desktop motherboard made","It requires platform support.")],
 "Registered DIMMs are used in servers to support more modules reliably.")
Q(H,"3.2","A PC shows 8 GB installed but only 3.5 GB usable. What is the most likely reason?",
 "A 32-bit operating system is installed",[("The memory is ECC","ECC doesn't limit capacity."),("The hard drive is full","It's unrelated."),("The BIOS has no password","It's unrelated.")],
 "32-bit versions of Windows can address roughly 4 GB, minus reserved hardware space.")
Q(H,"3.2","A technician is selecting RAM for a laptop with SODIMM slots that supports DDR5. What additional spec must match?",
 "The DDR generation the board supports",[("The version of the printer driver","It's unrelated."),("The Ethernet cable category used","It's unrelated."),("The monitor refresh rate setting","It's unrelated.")],
 "RAM must match the supported DDR type and a compatible speed and voltage.")
Q(H,"3.2","What does 'single-sided' vs 'double-sided' RAM refer to?",
 "Whether memory chips are on one or both sides of the module",[("Whether it supports one or two operating systems","It's unrelated."),("Whether it supports Wi-Fi","It's unrelated."),("The number of CPU cores supported","It's unrelated.")],
 "Double-sided modules have chips on both faces, which can affect compatibility.")
Q(H,"3.2","Which technology allows extra RAM to be built into the CPU package or die to speed up access to frequently used data?",
 "Cache",[("Virtual memory","It's disk-based."),("Page file","It's disk-based."),("BIOS shadowing","It's an old feature.")],
 "L1, L2 and L3 caches provide very fast on-chip memory.")
# ===== 3.3 Storage =====
Q(H,"3.3","A user wants the fastest possible storage for a workstation with an available M.2 slot that supports PCIe. Which drive type should be purchased?",
 "NVMe SSD",[("5400 rpm HDD","It's slow."),("SATA SSD","It's limited by the SATA interface."),("Optical drive","It's slow and removable.")],
 "NVMe drives use PCIe lanes and far outperform SATA devices.")
Q(H,"3.3","Which storage type has moving platters and read/write heads?",
 "Hard disk drive",[("Solid-state drive","It has no moving parts."),("NVMe","It's solid state."),("Flash drive","It's solid state.")],
 "HDDs use spinning platters and are mechanical.")
Q(H,"3.3","A technician wants to combine four drives so data is striped with distributed parity and the array survives one drive failure. Which RAID level is it?",
 "RAID 5",[("RAID 0","It has no redundancy."),("RAID 1","It mirrors two drives."),("RAID 10","It mirrors then stripes.")],
 "RAID 5 requires three or more drives and survives a single drive failure.")
Q(H,"3.3","What is the minimum number of drives for RAID 1?",
 "2",[("1","A single drive can't mirror."),("3","This is for RAID 5."),("4","This is for RAID 10.")],
 "RAID 1 mirrors data across two drives.")
Q(H,"3.3","Which RAID level provides the best performance but no fault tolerance?",
 "RAID 0",[("RAID 1","It mirrors."),("RAID 5","It uses parity."),("RAID 6","It uses double parity.")],
 "RAID 0 stripes data across drives; a single failure loses everything.")
Q(H,"3.3","A video editor needs both speed and redundancy with four drives. Which RAID level combines striped mirrors?",
 "RAID 10",[("RAID 0","It has no redundancy."),("RAID 5","It uses parity."),("RAID 1","It uses a single mirror.")],
 "RAID 10 stripes across mirrored pairs; it needs at least four drives.")
Q(H,"3.3","Which drive form factor is common in desktops and measures 3.5 inches?",
 "Standard HDD",[("M.2 2280","It's a small flat module."),("mSATA","It's a small card."),("2.5-inch mobile drive","It's smaller.")],
 "Desktop mechanical drives are typically 3.5 inches wide.")
Q(H,"3.3","A SATA III drive is connected to a SATA II port. What will happen?",
 "It works at the slower SATA II speed",[("It will not work","SATA is backward compatible."),("It will run faster","The port limits speed."),("It will be damaged","The standards are compatible.")],
 "SATA is backward and forward compatible, but the link negotiates the lowest common speed.")
Q(H,"3.3","Which drive technology uses NAND flash memory, has no moving parts and is resistant to shock?",
 "SSD",[("HDD","It has moving parts."),("Tape","It's sequential magnetic media."),("Optical","It uses discs.")],
 "SSDs are faster, silent and shock-resistant.")
Q(H,"3.3","What does S.M.A.R.T. provide for a storage drive?",
 "Self-monitoring data that predicts failure",[("Automatic backup of the drive contents","It doesn't copy data."),("Full-disk encryption for the drive","It's unrelated."),("A faster sequential read speed","It's a health feature.")],
 "SMART attributes report error counts and temperatures to help predict drive failure.")
Q(H,"3.3","A technician wants a hybrid storage solution that pairs a small SSD with a large HDD in a single drive. What is it called?",
 "SSHD",[("NVMe","It's an interface."),("RAID 0","It's striping."),("DVD-RW","It's an optical disc.")],
 "A solid-state hybrid drive caches frequently used data in flash.")
Q(H,"3.3","Which type of optical media can hold about 25 GB on a single layer?",
 "Blu-ray",[("CD-R","It holds about 700 MB."),("DVD-R","It holds 4.7 GB."),("DVD-RW dual layer","It holds about 8.5 GB.")],
 "A single-layer Blu-ray disc holds 25 GB.")
Q(H,"3.3","Which interface provides the highest theoretical throughput for internal storage?",
 "PCIe via NVMe",[("PATA","It's old and slow."),("SATA III","It's limited to 6 Gbps."),("USB 2.0","It's limited to 480 Mbps.")],
 "NVMe over PCIe offers multiple gigabytes per second.")
Q(H,"3.3","A user is prompted that a drive has high 'reallocated sector' counts. What should be done?",
 "Back up the data now and replace the drive",[("Ignore the warning and keep working","It signals impending failure."),("Defragment the drive to fix the sectors","It doesn't fix hardware issues."),("Install more RAM in the computer","It's unrelated.")],
 "Growing reallocated sectors indicate media failure.")
Q(H,"3.3","A technician is asked about a 2.5-inch SSD that must be installed in a 3.5-inch bay. What accessory is needed?",
 "A drive bay adapter or bracket",[("A Molex splitter","It only splits power."),("An ECC module","It's memory."),("A PoE injector","It's a network device.")],
 "A bracket adapts the smaller drive to fit the larger bay.")
Q(H,"3.3","What is the main function of the TRIM command for SSDs?",
 "It tells the SSD which blocks are free to erase",[("It defragments the drive's files for speed","SSDs shouldn't be defragmented."),("It encrypts the drive's contents at rest","It's unrelated."),("It speeds up the case fan when hot","It's unrelated.")],
 "TRIM helps maintain SSD performance and wear levelling.")
Q(H,"3.3","Which storage medium is commonly used for long-term, high-capacity backups and is accessed sequentially?",
 "Magnetic tape",[("NVMe SSD","It's random access."),("RAM","It's volatile."),("SD card","It's a small flash card.")],
 "Tape offers low cost per GB for archival backup.")
Q(H,"3.3","Which RAID level can survive two simultaneous drive failures using dual parity?",
 "RAID 6",[("RAID 0","No redundancy."),("RAID 1","Survives one failure in a pair."),("RAID 5","Survives only one failure.")],
 "RAID 6 stores two parity blocks and needs at least four drives.")
Q(H,"3.3","What is a benefit of a hot-swappable drive in a server?",
 "It can be replaced without powering down",[("It's cheaper","It isn't necessarily cheaper."),("It doesn't need a backplane","It usually uses one."),("It never fails","All drives can fail.")],
 "Hot-swap bays allow replacement while the system runs.")
Q(H,"3.3","Which physical size is the common 'gumstick' SSD format typically 22 mm wide and 80 mm long?",
 "M.2 2280",[("2.5-inch","It's a drive with a case."),("3.5-inch","It's a large HDD."),("PCIe x16","It's a full slot.")],
 "M.2 2280 means 22 mm × 80 mm.")
