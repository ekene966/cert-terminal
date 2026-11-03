"""A+ Core 1 scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
M="A1-Mobile";N="A1-Net";H="A1-HW";L="A1-Cloud";T="A1-Trouble"
S(M,"1.2","A user's laptop screen is dim and cannot be brightened, though an external monitor shows a normal picture. Which part is the MOST likely fault?",
 "The display backlight or inverter",["The graphics card driver on the monitor|The external monitor works.","The CMOS battery|It affects clock settings.","The battery charger|It does not affect the screen."],
 "A dim internal screen with a good external display points to the backlight.")
S(M,"1.3","A salesperson's phone must connect to a car's hands-free system. Which technology is MOST appropriate?",
 "Bluetooth",["NFC with a metal tag|NFC works only at a few centimetres.","Infrared|It needs line of sight.","Wired Ethernet|Phones lack Ethernet ports."],
 "Bluetooth pairs mobile devices with accessories over short range.")
S(N,"2.2","A small office needs wireless coverage that reaches a warehouse 100 metres away through a few walls. Which change is BEST?",
 "Add an access point in the warehouse connected by cable",["Raise the Wi-Fi transmit power on a USB adapter|It does not fix coverage for all clients.","Move the router to the floor|Coverage would likely decrease.","Replace the cable with a phone line|This does not extend Wi-Fi."],
 "A second access point cabled to the network extends coverage reliably.")
S(N,"2.3","A user's PC shows an address of 169.254.12.4 and cannot reach the internet. What should the technician check FIRST?",
 "DHCP availability and the cable link",["The DNS server settings|DNS is not used for a self-assigned address.","The router's subnet mask|It does not cause a self-assigned address.","The PC's display driver|It has no effect on addressing."],
 "A 169.254 address means no DHCP lease was received.")
S(N,"2.4","A technician needs to configure a SOHO router so a game console can accept inbound connections from a specific port. Which feature should be used?",
 "Port forwarding",["MAC filtering|It allows or blocks devices.","VLAN tagging|It segments traffic.","Content filtering|It blocks websites."],
 "Port forwarding sends inbound traffic on a port to a chosen internal host.")
S(H,"3.3","A PC powers on but shows no display and beeps in a repeating pattern. What should the technician do FIRST?",
 "Look up the beep code and reseat the RAM",["Replace the keyboard|Keyboards do not cause beep codes.","Reinstall the operating system|It never reaches boot.","Flash the BIOS immediately|This is risky and premature."],
 "POST beep codes identify faults in hardware such as RAM.")
S(H,"3.4","A user needs fast storage for video editing with the highest sequential speeds in a desktop. Which drive is BEST?",
 "An NVMe solid-state drive",["A 5400 RPM hard drive|It is slow.","A USB 2.0 flash drive|It is slow.","A tape drive|It is not for editing."],
 "NVMe SSDs offer far higher throughput than SATA or hard drives.")
S(H,"3.5","A workstation must keep running through a disk failure without downtime. Which RAID level provides redundancy with mirroring?",
 "RAID 1",["RAID 0|It has no redundancy.","JBOD|It has no redundancy.","RAID 0 with a backup tape|The array still fails with the disk."],
 "RAID 1 mirrors data across two drives.")
S(L,"4.1","A company wants software hosted and managed by a provider, accessed through a browser, with no servers to maintain. Which cloud model is this?",
 "Software as a Service",["Infrastructure as a Service|The customer manages servers.","Platform as a Service|The customer manages the application.","Private data centre|It is not provider managed software."],
 "SaaS delivers complete applications over the internet.")
S(T,"5.1","A computer will not turn on, and the power supply fan does not spin. What is the BEST first step?",
 "Check the outlet, cable and supply switch",["Replace the motherboard|This is premature before checking power.","Reinstall the operating system|The PC cannot reach the OS without power.","Update the BIOS|The PC will not power on to update it."],
 "Start with the simplest power path before replacing parts.")
S(T,"5.3","A laser printer produces pages with a repeating mark every 3 inches. What is the MOST likely cause?",
 "A damaged or dirty roller or drum",["An empty paper tray|Pages would not print.","A wrong network address|Printing would fail.","A low-resolution driver|It would not cause repeating marks."],
 "Repeating marks match the circumference of a roller or drum.")
S(T,"5.5","A laptop battery drains in an hour and the laptop becomes very hot. What should the technician do?",
 "Inspect for fan blockage, dust and battery wear",["Increase the screen brightness|It uses more power and heat.","Install more RAM|It does not fix cooling or battery wear.","Reinstall the operating system|It does not fix cooling or battery wear."],
 "Heat and short run time suggest poor cooling or a worn battery.")
