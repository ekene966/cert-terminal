from qlib import Q
M="A1-Mobile"
# ===== 1.1 Laptop hardware and components =====
Q(M,"1.1","A technician must upgrade the memory in a thin laptop. The service manual shows a small rectangular module with a notch, not a full-size desktop stick. Which RAM form factor does the laptop use?",
 "SODIMM",[("DIMM","Full-size DIMMs are used in desktops and servers."),("RIMM","RIMM is an obsolete Rambus module type."),("SIMM","SIMMs are a very old 30- or 72-pin format.")],
 "Laptops use small outline DIMMs (SODIMM), which are roughly half the length of a desktop DIMM.")
Q(M,"1.1","A user wants more storage in an ultrabook that has a single narrow, keyed slot where the SSD sits flat and is held by one screw. What is the most likely drive form factor?",
 "M.2",[("3.5-inch SATA","This is a desktop drive too large for the slot."),("mSATA to IDE","IDE is obsolete and not found in modern laptops."),("PCIe full-height card","This is an expansion card for desktops.")],
 "M.2 drives are small flat modules secured with a single screw, common in thin laptops.")
Q(M,"1.1","Which laptop component converts DC power from the battery into the higher voltage needed to light the backlight of an older LCD panel?",
 "Inverter",[("Digitizer","The digitizer reads touch input."),("Ambient light sensor","It only measures room brightness."),("Video card","It creates the image but does not drive the backlight lamp.")],
 "Older CCFL-backlit LCDs need an inverter. If it fails, the image is faintly visible but very dark.")
Q(M,"1.1","A laptop's Wi-Fi card needs replacing. After removing the bottom panel, where is the wireless card normally installed?",
 "In a mini-PCIe or M.2 slot on the motherboard",[("In a USB-A port on the side","Internal cards do not occupy external ports."),("Soldered to the CPU package","Cards are modular and removable."),("Inside the battery compartment","The battery bay holds only the battery.")],
 "Laptop wireless adapters are small cards in M.2 or mini-PCIe slots, with antenna leads attached.")
Q(M,"1.1","While replacing a laptop keyboard, a technician finds a thin ribbon cable with a small latch at the connector. What should be done before pulling the cable?",
 "Lift the retaining latch on the ZIF connector",[("Pull the cable straight out firmly","Force can tear the ribbon or break the latch."),("Heat the connector with a hot-air tool","Heat is not needed and can warp the connector."),("Cut the cable and splice a new one","Ribbons are replaced whole, not spliced.")],
 "Ribbon cables sit in zero-insertion-force (ZIF) connectors that lock with a small flip-up latch.")
Q(M,"1.1","A laptop battery is swollen and pushing the trackpad upward. What is the correct action?",
 "Stop using it, unplug it and recycle the battery safely",[("Charge it fully to reset the cells and flatten it","Charging a swollen battery raises fire risk."),("Press the case flat and keep using the laptop","Pressure can puncture the cell."),("Put it in the freezer overnight to shrink it","Freezing does not repair a damaged lithium cell.")],
 "A swollen lithium-ion battery is a fire hazard. Remove it carefully and dispose of it as hazardous e-waste.")
Q(M,"1.1","A laptop has an integrated webcam that shows a black image only in one application, while the camera light turns on. Where should the technician look first?",
 "The app's camera permission settings",[("Replace the entire motherboard immediately","This is far too drastic for one application."),("Replace the internal Wi-Fi card","The webcam is unrelated to the wireless card."),("Reseat the SODIMM memory module","RAM does not control one app's camera access.")],
 "When the camera works elsewhere, the cause is usually app permissions or a driver rather than hardware.")
Q(M,"1.1","A user complains that a laptop's fan runs constantly and the case is hot. Compressed air blown into the vents releases a cloud of dust. Which component was most likely restricted?",
 "Heat sink and fan airflow path",[("Digitizer","The digitizer is part of the display."),("Inverter","The inverter feeds the display backlight."),("Smart card reader","This reads cards and does not affect cooling.")],
 "Dust clogs the heat sink fins and fan, reducing cooling and forcing the fan to run at high speed.")
Q(M,"1.1","Which laptop upgrade is generally a customer-replaceable unit and often reachable through a single access panel on the bottom?",
 "SODIMM and storage drive",[("Soldered CPU","Most laptop CPUs are soldered or require full disassembly."),("Integrated GPU","It is part of the CPU or board."),("Display hinge assembly","This is a complex repair involving the whole chassis.")],
 "Many laptops expose the RAM and storage behind a service panel, while the CPU is usually soldered.")
Q(M,"1.1","A laptop does not recognize a newly installed SSD in an M.2 slot, although the drive works in another machine. Which setting should be checked?",
 "Whether the slot supports the drive's SATA or NVMe type",[("The size of the printer queue on the network","The print queue has no link to drive detection."),("The refresh rate set for the laptop screen","Display settings do not affect drive detection."),("The Wi-Fi band selection in the router","The wireless band has nothing to do with storage.")],
 "M.2 slots may support SATA, NVMe or both. A mismatch means the drive is not seen.")
Q(M,"1.1","What is a key reason to disconnect the battery before replacing internal laptop components such as RAM?",
 "To remove all power and avoid shorts on the board",[("To reset the BIOS password on the laptop","Removing the battery does not clear passwords on modern systems."),("To speed up the RAM installation process","This has no effect on speed."),("To fully discharge the LCD panel","The display does not need discharging.")],
 "Even when powered off, a connected battery supplies standby power. Disconnect it before working inside.")
Q(M,"1.1","A technician replaces the keyboard of a laptop and finds several screws of different lengths. What practice prevents damage during reassembly?",
 "Map or label screws by location as they are removed",[("Use the longest screws everywhere","Long screws can crack the case or reach components."),("Discard the extra screws","The wrong count leaves parts loose."),("Glue the keyboard in place","Adhesive makes later service difficult.")],
 "Keeping screws organized by location prevents cracked chassis and short circuits.")
Q(M,"1.1","Which feature lets a laptop enable or disable its radios, such as Wi-Fi and Bluetooth, with a single key or switch?",
 "Airplane mode",[("Safe mode","Safe mode is an OS startup option."),("Sleep mode","Sleep reduces power but keeps radios behaviour unchanged."),("Presentation mode","This changes display and power behaviour.")],
 "Airplane mode quickly turns off all wireless transmitters, and the key combination is often a function key.")
Q(M,"1.1","A technician is asked to replace a laptop's CMOS battery, which keeps losing the date and time. What type of battery is typically used?",
 "CR2032 coin cell",[("18650 lithium-ion pack","This is a large rechargeable cell for main battery packs."),("AA alkaline","A laptop board does not use AA batteries."),("9-volt","This size is far too large.")],
 "The CMOS/RTC battery is normally a small CR2032 lithium coin cell.")
Q(M,"1.1","A user's laptop trackpad has stopped responding after a keyboard replacement. What is the most likely cause?",
 "The trackpad ribbon cable was not fully seated or the latch is open",[("The BIOS needs a password","A password does not disable the trackpad."),("The hard drive is full","Storage space does not affect the trackpad hardware."),("The power plan is set to high performance","Power plans do not turn off the pointing device.")],
 "Keyboard and trackpad often share a ribbon connector. A loose cable after a repair is the usual cause.")
Q(M,"1.1","Which laptop component stores a user's fingerprint template and verification to support Windows Hello?",
 "TPM-backed fingerprint reader",[("The optical drive in the media bay","It reads discs."),("The ambient light sensor near the webcam","It measures light only."),("The inverter behind the display","It powers the backlight.")],
 "Biometric readers feed Windows Hello, with credentials protected by the TPM.")
Q(M,"1.1","A technician needs to replace a laptop's system board. What should be done to the old board's component data before disposal if it contained a user's drive?",
 "Remove the drive and sanitize or destroy it separately",[("Nothing, because the board erases itself","Boards do not erase attached storage."),("Run a disk defragmentation","Defragmenting does not remove data."),("Format the drive with quick format","A quick format leaves recoverable data.")],
 "Storage should be removed and securely wiped or destroyed according to policy.")
Q(M,"1.1","Which laptop part is described as a transparent layer over the display that senses touch and pen input?",
 "Digitizer",[("Inverter","It supplies backlight power."),("Backlight","It lights the panel only."),("Bezel","It is the plastic frame around the screen.")],
 "The digitizer detects touch or stylus input and is separate from the LCD itself.")
Q(M,"1.1","An employee's laptop shows 'Battery not charging, plugged in' even with a new battery. The charger light is lit. What should be tested next?",
 "The AC adapter wattage and its DC output",[("The configured display resolution setting","Resolution does not affect charging."),("The installed web browser version number","Browsers do not control charging."),("The Wi-Fi channel used at home","This is unrelated to the power circuit.")],
 "An adapter that is underrated or failing may power the laptop but not charge the battery.")
Q(M,"1.1","A laptop is being set up for dual-boot testing. The technician wants to prevent unauthorized boot from USB. Which firmware setting helps?",
 "Block external boot and set a firmware password",[("Increase the RAM speed in the firmware menu","This does not affect boot control."),("Disable the touchscreen in Device Manager","This does not control boot sources."),("Set the screen brightness to maximum level","This has no security value.")],
 "UEFI settings can restrict boot devices and protect configuration with a password.")
# ===== 1.2 Display components =====
Q(M,"1.2","A graphic designer needs a laptop display with wide viewing angles and accurate colour from any position. Which panel technology best fits?",
 "IPS",[("TN","TN panels are fast but have poor colour at an angle."),("VGA","VGA is a connector type, not a panel technology."),("CRT","CRT is an obsolete tube display.")],
 "In-plane switching (IPS) panels provide the best colour consistency and viewing angles of the common LCD types.")
Q(M,"1.2","Which display technology uses no backlight because each pixel emits its own light, giving deep blacks?",
 "OLED",[("IPS","IPS panels require a backlight."),("TN","TN panels also need a backlight."),("VA","VA panels use a backlight too.")],
 "OLED pixels are self-emissive, so true black is achieved by switching pixels off.")
Q(M,"1.2","A tablet screen no longer registers touches near its edges, but the image looks normal. Which component is the most likely cause?",
 "Digitizer",[("Inverter","Tablets do not use CCFL inverters, and the image is normal."),("GPU","A faulty GPU would affect the image."),("RAM","Memory faults cause crashes, not edge-only touch loss.")],
 "A normal image with failed touch regions points to the digitizer.")
Q(M,"1.2","A laptop's display is very dim, but shining a flashlight at the screen reveals a faint image. Which component should be checked on an older laptop?",
 "Backlight or inverter",[("Digitizer","The digitizer handles touch."),("Keyboard ribbon","This is unrelated to the display."),("Battery calibration","Calibration affects the charge gauge, not backlight failure.")],
 "A faint image visible under a flashlight is the classic symptom of a failed backlight or inverter.")
Q(M,"1.2","A user complains that the laptop display flickers when the lid is moved. Which part is most likely failing?",
 "The display cable running through the hinge",[("The SODIMM memory module","RAM faults do not depend on lid movement."),("The Wi-Fi antenna wire in the lid","Antenna wires affect signal, not the image."),("The optical drive in the base","It has no role in the display path.")],
 "The video cable is flexed through the hinge and can wear out, causing flicker or a blank panel.")
Q(M,"1.2","Which term describes the number of times per second a display redraws the image?",
 "Refresh rate",[("Resolution","Resolution is the pixel count."),("Aspect ratio","Aspect ratio is width to height."),("Colour depth","This is the number of colours per pixel.")],
 "Refresh rate is measured in hertz (Hz). Higher rates look smoother.")
Q(M,"1.2","A technician wants to protect the Wi-Fi antenna wires when replacing a laptop display. Where do these wires usually run?",
 "Through the hinges and around the bezel",[("Under the keyboard deck only","They must reach the lid to get signal."),("Inside the battery pack casing","The battery holds only cells."),("Along the outside of the power cord","The power cord is external.")],
 "Antenna leads run from the Wi-Fi card, through the hinge, and around the display for best reception.")
Q(M,"1.2","A hospital wants laptop screens that are readable at any angle in bright rooms and that resist glare. Which pairing is the best match?",
 "IPS panel with an anti-glare coating",[("TN panel with a glossy finish","TN has narrow viewing angles and gloss increases glare."),("CRT with a hood","CRTs are obsolete."),("Monochrome LCD","Monochrome would not meet general use needs.")],
 "IPS gives wide angles, and a matte anti-glare finish reduces reflections.")
Q(M,"1.2","Which feature allows a convertible laptop's display to rotate and detect which orientation it is in?",
 "Accelerometer and gyroscope",[("Barometer","It measures air pressure."),("Magnetometer only","It senses magnetic fields but does not detect tilt alone."),("Proximity sensor","It detects nearby objects.")],
 "Accelerometers and gyroscopes sense tilt and rotation for auto-rotate.")
Q(M,"1.2","A user connects a laptop to a projector, but the display only appears on the laptop. Which key combination or setting should be used?",
 "Function key to cycle display modes, or Win+P",[("Press Ctrl+Alt+Delete","This opens the security screen."),("Hold the power button for 10 seconds","This forces shutdown."),("Reinstall the BIOS","This is unnecessary.")],
 "Win+P (or a Fn display key) switches between duplicate, extend and external-only modes.")
Q(M,"1.2","What is the main benefit of an OLED display on a battery-powered tablet showing a dark interface?",
 "Black pixels are off, which saves power",[("It requires an inverter for brightness","OLED uses no inverter."),("It needs constant backlighting","OLED has no backlight."),("It has a lower contrast ratio than LCD","OLED has very high contrast.")],
 "OLED pixels showing black draw almost no power, helping battery life in dark mode.")
Q(M,"1.2","A customer has a cracked tablet screen, but the touch still works and the image is clear. What type of repair is most appropriate?",
 "Replace the cracked glass or screen assembly",[("Replace the whole motherboard","The board is working."),("Replace the internal battery","The battery is not damaged."),("Re-flash the device firmware","Firmware does not fix cracked glass.")],
 "A cracked outer layer needs a screen or glass replacement; the rest of the device can work normally.")
Q(M,"1.2","A technician must explain the difference between a digitizer and a screen. Which is correct?",
 "The screen displays the image; the digitizer senses touch",[("They are the same part","They have different jobs."),("The digitizer produces the light","The backlight or OLED produces light."),("The screen senses touch; the digitizer displays the image","The roles are swapped.")],
 "On many devices the touch layer is bonded to the display but is a separate function.")
Q(M,"1.2","Which setting reduces eye strain by lowering blue light emission in the evening on a mobile device?",
 "Night mode or blue-light filter",[("Airplane mode","It disables radios."),("Developer options","These are for debugging."),("Rotation lock","This only fixes orientation.")],
 "Night shift or blue-light filters shift the display colour temperature to warmer tones.")
# ===== 1.3 Accessories and ports =====
Q(M,"1.3","A user wants to connect a laptop to an external monitor, wired keyboard, and Ethernet through a single cable. Which accessory fits best?",
 "USB-C or Thunderbolt docking station",[("Serial null-modem cable","This offers only a serial connection."),("Parallel cable","It is an obsolete printer connection."),("Bluetooth mouse","This is a single peripheral.")],
 "Docks over USB-C/Thunderbolt provide video, networking, USB and charging through one connection.")
Q(M,"1.3","Which port supports data transfer, video output and power delivery over the same reversible connector on modern laptops?",
 "USB-C",[("USB-A","It is not reversible and carries no video."),("Mini-DIN","It is a legacy port."),("RJ-11","It is a telephone connector.")],
 "USB-C is reversible and, depending on the port, can carry data, DisplayPort video and power.")
Q(M,"1.3","Which wireless technology typically has a range of about 10 metres and pairs a headset with a phone?",
 "Bluetooth",[("NFC","NFC works at a few centimetres."),("Cellular LTE","LTE connects to carrier towers."),("Infrared","IR needs line of sight and is rarely used for headsets.")],
 "Bluetooth is a short-range personal area network technology.")
Q(M,"1.3","A user taps a phone on a payment terminal to pay. Which technology makes this possible?",
 "NFC",[("Bluetooth LE","Taps use NFC, not a paired link."),("GPS","GPS provides location."),("Wi-Fi Direct","It needs a network connection.")],
 "Near-field communication works at a few centimetres and powers contactless payment.")
Q(M,"1.3","A smartphone must be connected to a car's hands-free system without any cable. What must happen first?",
 "Pair the devices over Bluetooth",[("Enable NFC on the car's cigarette lighter","The lighter socket has no relation to pairing."),("Flash the phone's BIOS","Phones have no BIOS to flash."),("Install a printer driver","Drivers for printers are irrelevant.")],
 "Bluetooth pairing creates a trusted link, usually with a PIN or confirmation code.")
Q(M,"1.3","Which mobile accessory enables a user to display the phone's screen on a TV wirelessly?",
 "A casting or Miracast receiver",[("A legacy serial port adapter","Serial is not used for video."),("A SIM card tray ejector tool","It is for removing SIM cards."),("A pressure-sensitive stylus","It is an input device.")],
 "Casting or mirroring sends the display wirelessly to compatible receivers.")
Q(M,"1.3","A user's phone does not charge when using a third-party cable, but works with the original. What is the most likely reason?",
 "The cable lacks the needed power wiring",[("The phone's screen has a crack in it","This does not affect charging."),("Wi-Fi is currently switched off","This is unrelated."),("The SIM card is missing from the tray","This does not control charging.")],
 "Low-quality cables may lack the conductors or resistors needed for fast charging.")
Q(M,"1.3","Which accessory allows a tablet to accept handwritten input with pressure sensitivity?",
 "Active stylus",[("Trackball","It is a pointing device."),("Smart card reader","It is for authentication."),("Docking station","It adds ports.")],
 "Active styluses communicate with the digitizer to report pressure and tilt.")
Q(M,"1.3","A salesperson wants to quickly share contact details by touching two phones back to back. Which feature is being used?",
 "NFC",[("Hotspot","Hotspot shares an internet connection."),("MDM","It is device management software."),("Roaming","Roaming is carrier network use abroad.")],
 "NFC enables a short-range tap exchange of small data like contacts.")
Q(M,"1.3","Which port type is used by Apple devices that has a reversible connector and is not USB-C on older iPhones?",
 "Lightning",[("Micro-USB","This is the older Android connector."),("Mini-HDMI","It carries video only."),("FireWire","It is an obsolete high-speed bus.")],
 "Lightning is Apple's proprietary reversible connector used before USB-C on iPhones.")
Q(M,"1.3","An older Android phone has a small trapezoid-shaped charging port. What is it?",
 "Micro-USB",[("USB-C","It is oval and reversible."),("Lightning","It is Apple's connector."),("Thunderbolt 4","It uses the USB-C shape.")],
 "Micro-USB is non-reversible and trapezoidal. USB-C replaced it on most newer phones.")
Q(M,"1.3","Which accessory should be recommended to a user who wants to type comfortably on a tablet in a coffee shop?",
 "Bluetooth keyboard",[("Serial keyboard","Tablets have no serial ports."),("PS/2 keyboard","Tablets do not have PS/2 ports."),("Kensington cable","It is a physical lock.")],
 "A Bluetooth keyboard pairs wirelessly without cables or ports.")
Q(M,"1.3","What does a Kensington lock protect against?",
 "Physical theft of a laptop",[("Malware infection","Locks are not software."),("Data interception on Wi-Fi","It does not protect wireless traffic."),("Battery failure","It is not related to batteries.")],
 "A cable lock anchors a laptop to a desk through the security slot.")
Q(M,"1.3","A technician is configuring a device that uses a smart card reader. For what purpose is this accessory most commonly used?",
 "Two-factor authentication to log in",[("Increasing the display resolution","It does not affect display."),("Improving Wi-Fi range","Readers have nothing to do with signal."),("Charging the battery faster","Readers do not charge devices.")],
 "Smart cards provide a physical authentication factor, often paired with a PIN.")
Q(M,"1.3","Which wireless technology uses a 2.4 GHz frequency to connect a wireless mouse with a USB dongle?",
 "Proprietary RF",[("NFC","NFC is too short range and doesn't use a dongle this way."),("LTE","LTE is a cellular standard."),("Infrared","IR needs line of sight.")],
 "Many wireless mice use a proprietary 2.4 GHz radio link with a USB receiver.")
# ===== 1.4 Mobile connectivity and application support =====
Q(M,"1.4","A user needs the phone to share its cellular data with a laptop in the field. Which feature should be enabled?",
 "Mobile hotspot (tethering)",[("Airplane mode","It disables radios."),("Screen mirroring","It sends video, not an internet connection."),("Bluetooth pairing with headphones","This does not provide internet access.")],
 "A hotspot makes the phone act as a Wi-Fi access point using its cellular data.")
Q(M,"1.4","An employee's corporate email account must sync to a personal phone while allowing IT to erase company data if the phone is lost. Which tool is used?",
 "Mobile device management (MDM)",[("Remote desktop","It controls a PC, not company data on a phone."),("Disk defragmenter","It optimizes a disk."),("VPN client alone","A VPN secures traffic but cannot wipe a device.")],
 "MDM enforces policies and can remotely wipe corporate data.")
Q(M,"1.4","A user travelling abroad receives an unexpectedly large bill for data. Which setting would have prevented most of the charges?",
 "Disable data roaming",[("Enable airplane mode permanently","This would block all service."),("Disable Bluetooth","Bluetooth is local and free."),("Turn off the screen lock","It has no effect on data usage.")],
 "Data roaming uses another carrier's network and is often billed at a premium.")
Q(M,"1.4","Which protocol is used to download email from a server and keep messages synchronized across multiple devices?",
 "IMAP",[("POP3 with delete on download","POP3 usually downloads and removes mail from the server."),("SMTP","SMTP sends mail."),("FTP","It transfers files.")],
 "IMAP keeps mail on the server and syncs state between devices. SMTP sends outgoing mail.")
Q(M,"1.4","A technician configuring an email client needs a protocol for sending outgoing messages. Which should be selected?",
 "SMTP",[("IMAP","It retrieves mail."),("POP3","It retrieves mail."),("SNMP","It manages network devices.")],
 "SMTP is used by clients and servers to send email.")
Q(M,"1.4","Which cellular standard offers the fastest mobile data speeds among common choices?",
 "5G",[("3G","It is much slower."),("EDGE","It is slower than 3G."),("GSM voice only","It carries calls with little data.")],
 "5G provides higher speeds and lower latency than 4G LTE.")
Q(M,"1.4","A user's phone shows full Wi-Fi bars but cannot load web pages at a hotel. What is the most likely reason?",
 "A captive portal login is required",[("The SIM is damaged","The SIM isn't used for Wi-Fi."),("The battery is old","The battery does not stop browsing."),("NFC is enabled","NFC does not block Wi-Fi.")],
 "Hotels use captive portals that require accepting terms or entering a code before internet access.")
Q(M,"1.4","Which authentication method on a phone relies on unique physical characteristics?",
 "Fingerprint or face recognition",[("A numeric PIN","A PIN is something you know."),("A swipe pattern lock","It's something you know."),("A smart card and reader","It is something you have.")],
 "Biometrics are 'something you are'.")
Q(M,"1.4","A company wants all lost devices to be locatable and wipeable. Which pair of features should be enabled on the phone?",
 "Location services with remote wipe",[("Airplane mode and Bluetooth","Airplane mode would block tracking."),("Developer mode and USB debugging","These weaken security."),("Auto-rotate and NFC","They do not help recover a device.")],
 "Locate and remote-wipe features protect data on lost or stolen devices.")
Q(M,"1.4","What is the purpose of a VPN on a mobile device connected to public Wi-Fi?",
 "Encrypt traffic between the device and the VPN endpoint",[("Increase signal strength","A VPN doesn't change radio strength."),("Remove advertisements from apps","It's not an ad blocker."),("Charge the device faster","It has no link to charging.")],
 "A VPN creates an encrypted tunnel, which protects data on untrusted networks.")
Q(M,"1.4","A user installs an app from an unofficial website on an Android phone by enabling a setting. What is this practice called?",
 "Sideloading",[("Jailbreaking","That removes iOS restrictions."),("Tethering","That shares a connection."),("Sandboxing","This isolates apps.")],
 "Sideloading installs apps outside the official store and increases risk of malware.")
Q(M,"1.4","Which action removes manufacturer restrictions on an iPhone to allow unsigned apps, and increases security risk?",
 "Jailbreaking",[("Rooting","Rooting refers to Android."),("Tethering","It shares data."),("Syncing","It copies data between devices.")],
 "Jailbreaking is the iOS term; rooting is used for Android.")
Q(M,"1.4","A user wants to synchronize photos and contacts between a phone and cloud storage. Which is needed to do so?",
 "A cloud account signed in on the device",[("A serial cable","Serial connections do not sync cloud data."),("A parallel port adapter","Parallel ports are obsolete."),("A rooted device","Syncing does not require rooting.")],
 "Cloud sync requires signing in to the provider account on each device.")
Q(M,"1.4","Which of the following is a PAN (personal area network) technology used to connect a smartwatch to a phone?",
 "Bluetooth LE",[("Ethernet","Ethernet is wired."),("WiMAX","It is a wide-area wireless technology."),("Satellite","It is not a personal-range link.")],
 "Bluetooth Low Energy suits wearables because of its low power draw.")
Q(M,"1.4","An administrator wants to enforce a six-digit passcode and encryption on all enrolled phones. Which solution best accomplishes this?",
 "MDM policy",[("A screen protector","It is a physical accessory."),("Bluetooth pairing","It doesn't enforce passcode rules."),("A hotspot","It shares connectivity.")],
 "MDM can push configuration profiles that enforce passcodes and encryption.")
Q(M,"1.4","A mobile user cannot send email from a configured account but can receive. Which setting is likely wrong?",
 "The outgoing SMTP server settings or port",[("The incoming IMAP folder name","Receiving works so IMAP is fine."),("The screen brightness","It is unrelated."),("The NFC chip","NFC does not handle email.")],
 "Receiving works, so the fault lies with the outgoing (SMTP) server, port or authentication.")
