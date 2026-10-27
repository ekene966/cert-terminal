from qlib import Q
N="A1-Net"
# ===== 2.1 Ports and protocols =====
Q(N,"2.1","A technician must allow secure remote command-line access through a firewall. Which port should be opened?",
 "TCP 22",[("TCP 23","Port 23 is Telnet, which is unencrypted."),("TCP 25","Port 25 carries SMTP mail."),("TCP 110","Port 110 is POP3 mail retrieval.")],
 "SSH uses TCP port 22 and encrypts the session, unlike Telnet.")
Q(N,"2.1","A user can browse to http sites but not to https sites through a locked-down firewall. Which port is probably blocked?",
 "TCP 443",[("TCP 80","Port 80 is working for http."),("TCP 53","Port 53 handles name lookups."),("TCP 3389","Port 3389 is Remote Desktop.")],
 "HTTPS uses TCP 443. HTTP on TCP 80 works, so the block is on 443.")
Q(N,"2.1","Which protocol and port pair is used to resolve a hostname to an IP address?",
 "DNS on port 53",[("DHCP on port 67","DHCP assigns addresses."),("SNMP on port 161","SNMP monitors devices."),("LDAP on port 389","LDAP queries directory services.")],
 "DNS translates names to addresses and listens on port 53 (UDP for most queries, TCP for large responses).")
Q(N,"2.1","Which transport protocol would be best for a live video call where speed matters more than guaranteed delivery?",
 "UDP",[("TCP","TCP adds delay through retransmission."),("ICMP","ICMP carries control messages."),("ARP","ARP maps addresses on the local network.")],
 "UDP has no retransmission or handshake, which suits real-time voice and video.")
Q(N,"2.1","A workstation needs to retrieve email from a server and delete it locally after download. Which protocol and port is the traditional choice?",
 "POP3 on TCP 110",[("IMAP on TCP 143","IMAP keeps messages on the server."),("SMTP on TCP 25","SMTP sends mail."),("HTTPS on TCP 443","HTTPS carries web traffic.")],
 "POP3 uses TCP 110 (995 with TLS) and typically downloads messages from the server.")
Q(N,"2.1","A technician wants to transfer files securely using a protocol based on SSH. Which should be used?",
 "SFTP",[("FTP","FTP sends credentials in clear text."),("TFTP","TFTP has no authentication."),("Telnet","Telnet is an unencrypted terminal protocol.")],
 "SFTP runs over SSH on port 22 and encrypts both commands and data.")
Q(N,"2.1","Which protocol lets a client request an IP address, mask, gateway and DNS server automatically?",
 "DHCP",[("DNS","DNS resolves names."),("NTP","NTP synchronizes clocks."),("SNMP","SNMP monitors and manages devices.")],
 "DHCP leases configuration to hosts and uses UDP ports 67 (server) and 68 (client).")
Q(N,"2.1","What port does Remote Desktop Protocol (RDP) use by default?",
 "TCP 3389",[("TCP 22","This is SSH."),("TCP 445","This is SMB file sharing."),("TCP 5900","This is VNC.")],
 "RDP listens on TCP 3389 by default.")
Q(N,"2.1","A file server is shared to Windows clients with no extra software. Which protocol and port are used?",
 "SMB on TCP 445",[("NFS on TCP 111","NFS is common on UNIX and Linux."),("AFP on TCP 548","AFP is the legacy Apple protocol."),("LDAP on TCP 389","LDAP provides directory lookups.")],
 "Windows file and printer sharing uses SMB over TCP 445.")
Q(N,"2.1","Which protocol is used by network management tools to poll switches and routers for status information?",
 "SNMP",[("SMTP","SMTP sends mail."),("SSH","SSH provides remote shell access."),("NTP","NTP synchronizes time.")],
 "SNMP uses UDP 161 for polling and 162 for traps.")
Q(N,"2.1","An administrator needs a protocol that keeps clocks on all servers synchronized. Which one fits?",
 "NTP",[("SNMP","SNMP manages devices."),("SMTP","SMTP delivers mail."),("LDAP","LDAP queries directories.")],
 "NTP uses UDP port 123 to synchronize time.")
Q(N,"2.1","Which protocol is used to look up users and resources in a directory such as Active Directory?",
 "LDAP",[("DHCP","DHCP leases addresses."),("SNMP","SNMP monitors devices."),("TFTP","TFTP moves small files.")],
 "LDAP uses TCP/UDP 389, and LDAPS uses 636 for encrypted queries.")
Q(N,"2.1","Which statement correctly describes the difference between TCP and UDP?",
 "TCP is connection-oriented; UDP is connectionless",[("TCP is connectionless; UDP is connection-oriented","The descriptions are reversed."),("Both guarantee delivery with acknowledgements","UDP provides no acknowledgements."),("Both use the three-way handshake","Only TCP uses a handshake.")],
 "TCP provides reliability with sequencing and acknowledgement, while UDP is a lightweight best-effort transport.")
Q(N,"2.1","A VoIP phone system is plagued by choppy audio when retransmissions are used. Which transport is normally chosen for the voice stream?",
 "UDP",[("TCP","Retransmission would increase delay."),("FTP","FTP is a file transfer application."),("SMB","SMB is a file sharing protocol.")],
 "Voice traffic uses UDP via RTP to avoid delays from retransmitted packets.")
Q(N,"2.1","Which port would a technician need to allow for an unencrypted web server's traffic?",
 "TCP 80",[("TCP 443","443 carries encrypted web traffic."),("TCP 25","25 carries SMTP."),("TCP 21","21 is the FTP control port.")],
 "HTTP uses TCP 80.")
Q(N,"2.1","Which of these is an unencrypted protocol that should be replaced by SSH in modern networks?",
 "Telnet",[("HTTPS","It's encrypted with TLS."),("SFTP","It runs over SSH."),("RDP with NLA","It provides encryption and authentication.")],
 "Telnet (TCP 23) sends everything, including passwords, in clear text.")
Q(N,"2.1","What does the FTP control connection use as its default port?",
 "TCP 21",[("TCP 20","Port 20 carries data in active mode."),("TCP 22","This is SSH."),("TCP 69","TFTP uses UDP 69.")],
 "FTP commands go over TCP 21, with data over TCP 20 in active mode.")
Q(N,"2.1","Which protocol would a mail client use to send a message to its mail server?",
 "SMTP",[("POP3","It receives mail."),("IMAP","It also receives mail."),("SNMP","It manages network devices.")],
 "SMTP sends mail, using port 25 between servers and 587 for client submission.")
Q(N,"2.1","A technician sees a device using UDP port 69. What type of transfer is it most likely doing?",
 "A TFTP transfer of a configuration or firmware file",[("Encrypted web browsing over HTTPS","This uses TCP 443."),("A Remote Desktop session to a PC","This uses TCP 3389."),("An encrypted secure shell login","This uses TCP 22.")],
 "TFTP uses UDP 69 and is commonly used for booting devices and device configuration files with no authentication.")
Q(N,"2.1","Which protocol is responsible for sending error and test messages such as those used by ping?",
 "ICMP",[("TCP","It's a transport protocol."),("UDP","It's a transport protocol."),("ARP","It resolves local addresses.")],
 "ICMP carries control messages and echo requests for ping and traceroute.")
# ===== 2.2 Networking hardware =====
Q(N,"2.2","A small office needs to connect twenty wired computers on one local network and forward frames only to the correct port. Which device should be used?",
 "Managed or unmanaged switch",[("Hub","A hub repeats frames to every port."),("Modem","A modem links to an ISP medium."),("Repeater","It only regenerates signals.")],
 "A switch learns MAC addresses and forwards frames only to the destination port.")
Q(N,"2.2","Which device connects different networks and makes forwarding decisions based on IP addresses?",
 "Router",[("Switch","A basic switch uses MAC addresses."),("Hub","It forwards without intelligence."),("Patch panel","It's passive wiring.")],
 "Routers operate at layer 3 and connect separate IP networks.")
Q(N,"2.2","Which device would be used to provide wireless access for a conference room using the existing wired network?",
 "Access point",[("Patch panel","It's a passive termination point."),("Hub","It repeats wired frames."),("Modem","It connects to the ISP.")],
 "An access point bridges wireless clients to the wired LAN.")
Q(N,"2.2","A security guard's camera and an IP phone need power over the same Ethernet cable that carries data. What technology provides this?",
 "Power over Ethernet (PoE)",[("Power line adapter","It sends data over electrical wiring."),("Battery backup","It does not carry data."),("Surge protector","It does not supply power to devices.")],
 "PoE (802.3af/at/bt) delivers power and data over twisted pair.")
Q(N,"2.2","Which device is a passive connection point where horizontal cabling is terminated in a wiring closet?",
 "Patch panel",[("Switch","It is active."),("Firewall","It filters traffic."),("Router","It forwards traffic between networks.")],
 "Patch panels terminate cables and let technicians connect to switches with short patch cords.")
Q(N,"2.2","A company needs to inspect traffic and block unauthorized connections at the network edge. Which device best does this?",
 "Firewall",[("Hub","It does not filter."),("Repeater","It boosts signal only."),("Unmanaged switch","It lacks inspection features.")],
 "Firewalls filter traffic based on rules, and next-generation models can inspect applications.")
Q(N,"2.2","Which device converts the signal from an ISP's cable or fiber line into a form the LAN equipment can use?",
 "Modem or ONT",[("Patch panel","It is passive."),("Switch","It connects LAN hosts."),("Repeater","It only extends signals.")],
 "A cable modem or optical network terminal (ONT) terminates the ISP's medium.")
Q(N,"2.2","Which device works on a single collision domain and repeats incoming frames out every other port?",
 "Hub",[("Switch","It forwards by MAC address."),("Router","It uses IP addresses."),("Firewall","It filters traffic.")],
 "Hubs are legacy layer-1 devices that broadcast everything everywhere.")
Q(N,"2.2","A technician has run out of switch ports at a remote desk. A single cable can feed a small device that has several ports. What should be installed?",
 "A small desktop switch",[("A modem","It connects to an ISP."),("A patch panel","It terminates wiring only."),("A firewall","It does not add ports efficiently.")],
 "A desktop switch extends the number of ports from a single uplink.")
Q(N,"2.2","Which type of switch allows a technician to configure VLANs and port mirroring?",
 "Managed switch",[("Unmanaged switch","It has no configuration."),("Hub","It has no intelligence."),("Media converter","It translates media only.")],
 "Managed switches support VLANs, QoS, SNMP and monitoring.")
Q(N,"2.2","A bridge connects two network segments. At which OSI layer does it operate?",
 "Data link",[("Physical","Repeaters work here."),("Network","Routers work here."),("Application","Gateways and proxies can work here.")],
 "Bridges and switches operate at layer 2, using MAC addresses.")
Q(N,"2.2","A network engineer needs to extend a Wi-Fi network into a dead spot without running new cable. Which device is appropriate?",
 "A wireless range extender or mesh node",[("A patch panel","It cannot extend signals."),("An ONT","It terminates fiber."),("A hub","It does not create Wi-Fi.")],
 "Extenders or mesh nodes rebroadcast the network to extend coverage.")
Q(N,"2.2","Which device allows a Wi-Fi network to be managed centrally with a single configuration across many access points?",
 "Wireless LAN controller",[("Patch panel","It's passive."),("Modem","It connects to the ISP."),("Hub","It's a legacy repeater.")],
 "A controller applies configuration and manages roaming across many access points.")
Q(N,"2.2","Which of the following would convert a fiber connection into twisted-pair copper Ethernet?",
 "Media converter",[("Patch panel","It just terminates cables."),("Hub","It repeats frames."),("PoE injector","It adds power only.")],
 "A media converter translates signal types, such as fiber to copper.")
Q(N,"2.2","Which device injects power onto an Ethernet cable when a switch does not support PoE?",
 "PoE injector",[("Media converter","It changes media type."),("Patch panel","It is passive."),("Repeater","It just boosts signal.")],
 "A PoE injector sits between a non-PoE switch and the powered device.")
# ===== 2.3 Wireless =====
Q(N,"2.3","A technician needs a wireless standard that operates on both 2.4 GHz and 5 GHz bands and supports speeds in the hundreds of megabits. Which is the best fit?",
 "802.11n (Wi-Fi 4)",[("802.11b","It's 2.4 GHz only at 11 Mbps."),("802.11a","It's 5 GHz only at 54 Mbps."),("802.11g","It's 2.4 GHz only at 54 Mbps.")],
 "802.11n supports both bands and uses MIMO to reach up to 600 Mbps.")
Q(N,"2.3","Which Wi-Fi generation introduces OFDMA and works in the 2.4, 5 and 6 GHz bands when using the E variant?",
 "Wi-Fi 6/6E (802.11ax)",[("Wi-Fi 4 (802.11n)","It has no 6 GHz support."),("Wi-Fi 5 (802.11ac)","It is 5 GHz only."),("802.11g","It's an older 2.4 GHz standard.")],
 "802.11ax (Wi-Fi 6) adds OFDMA, and 6E extends it to the 6 GHz band.")
Q(N,"2.3","Which 2.4 GHz channels are non-overlapping in North America?",
 "1, 6 and 11",[("1, 2 and 3","They overlap."),("2, 7 and 12","These overlap with the common set."),("3, 8 and 13","These overlap and 13 is not permitted in the US.")],
 "Only channels 1, 6 and 11 avoid overlap on 2.4 GHz.")
Q(N,"2.3","Why might a user in an apartment building see better performance after moving a laptop to the 5 GHz band?",
 "There is less interference and more non-overlapping channels",[("5 GHz has a longer range than 2.4 GHz","5 GHz signals travel a shorter distance."),("5 GHz always uses encryption","Encryption is separate from the band."),("5 GHz uses less power","Power use is not the reason.")],
 "5 GHz has many more non-overlapping channels and fewer interfering devices, though range is shorter.")
Q(N,"2.3","Which technology allows an access point to send multiple data streams using several antennas at once?",
 "MIMO",[("PoE","It carries power."),("NAT","It translates addresses."),("QoS","It prioritizes traffic.")],
 "Multiple-input multiple-output (MIMO) uses several antennas to increase throughput.")
Q(N,"2.3","A user cannot connect to a Wi-Fi network that does not broadcast its name. What must be entered manually?",
 "The SSID",[("The MAC address of the router","Joining requires the network name."),("The gateway IP address","It's unnecessary for joining."),("The DNS suffix","DNS suffixes aren't needed to join.")],
 "A hidden SSID requires entering the exact name and security settings.")
Q(N,"2.3","Which wireless technology is used by contactless payment cards at a distance of a few centimetres?",
 "NFC",[("Bluetooth","It has a range of metres."),("Wi-Fi","It has a range of tens of metres."),("Zigbee","It is a low-power mesh protocol.")],
 "NFC is a very short range technology based on RFID.")
Q(N,"2.3","Which frequency is used by Bluetooth and often interferes with Wi-Fi and microwave ovens?",
 "2.4 GHz",[("5 GHz","Bluetooth does not use 5 GHz."),("900 MHz","It's used by other devices."),("60 GHz","It's used by short-range WiGig.")],
 "Bluetooth shares the crowded 2.4 GHz ISM band.")
Q(N,"2.3","What is the main advantage of using 802.11ac over 802.11n in a dense office?",
 "Higher speeds on the 5 GHz band with wider channels",[("It operates only on 2.4 GHz","802.11ac is 5 GHz only."),("It needs no antennas","Antennas are required."),("It removes the need for security","Security is still needed.")],
 "Wi-Fi 5 (802.11ac) offers wider channels and multi-user MIMO on 5 GHz.")
Q(N,"2.3","A wireless survey shows two neighbouring access points both on channel 6 causing slow performance. What is the best first fix?",
 "Move one access point to a non-overlapping channel",[("Raise the transmit power on both units","This increases interference."),("Disable WPA2 security on the network","This leaves the network exposed."),("Replace the patch cables to the APs","Cables are not the cause.")],
 "Co-channel interference is reduced by moving access points to different channels.")
Q(N,"2.3","Which wireless standard operates only in the 5 GHz band and was released before Wi-Fi 6?",
 "802.11ac",[("802.11b","It's 2.4 GHz only."),("802.11g","It's 2.4 GHz only."),("802.11ax","It's newer than ac.")],
 "802.11ac (Wi-Fi 5) operates in the 5 GHz band only.")
Q(N,"2.3","What technology is used to identify inventory tags from several metres away without line of sight?",
 "RFID",[("NFC","It works at only a few centimetres."),("Infrared","It needs line of sight."),("Ethernet","It is a wired standard.")],
 "RFID tags can be read at a distance by radio, and some are passive with no battery.")
Q(N,"2.3","Which Wi-Fi standard introduced channel bonding of 20 MHz channels up to 40 MHz and MIMO?",
 "802.11n",[("802.11a","It lacks MIMO."),("802.11b","It uses 11 Mbps DSSS."),("802.11g","It uses 20 MHz channels only.")],
 "802.11n added MIMO and 40 MHz channel bonding.")
Q(N,"2.3","Which type of antenna is best for covering a wide area equally in all horizontal directions?",
 "Omnidirectional",[("Directional (Yagi)","It focuses in one direction."),("Parabolic dish","It sends a narrow beam."),("Patch","It covers a limited wedge.")],
 "Omnidirectional antennas radiate in a 360° horizontal pattern.")
Q(N,"2.3","A technician needs to link two buildings with a narrow point-to-point wireless beam. Which antenna is the best choice?",
 "Directional",[("Omnidirectional","It scatters the signal."),("Integrated laptop antenna","It's low gain."),("Rubber duck","It's a short omnidirectional antenna.")],
 "Directional antennas focus energy to extend range in one direction.")
