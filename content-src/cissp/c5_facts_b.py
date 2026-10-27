from qlib import Q,Facts
from topics import stems
def T(dom,obj,txt):
    fwd,back=stems(obj)
    pairs=[tuple(x.strip() for x in l.split("|",1)) for l in txt.strip().split("\n") if "|" in l]
    Facts(dom,obj,pairs,fwd,back,why="{a}: {b}.")
H="CS-Arch";N="CS-Net"
T(H,"3.1","""Threat modeling in design|Identify threats early in the process
Least privilege design|Grant only required rights
Defense in depth design|Use multiple layers of controls
Secure defaults|Safe configuration out of the box
Fail securely|Failure results in safe state
Separation of duties design|Split critical functions
Keep it simple|Reduces errors and attack surface
Zero trust design|Verify explicitly every request
Privacy by design|Embed privacy in architecture
Shared responsibility|Provider and customer split duties
Trust but verify|Check even trusted systems
Secure design review|Evaluate architecture before build
Single point of failure design|Remove with redundancy
Abstraction|Hiding complexity behind interfaces
Layering|Separating functions into levels
Data hiding|Restricting access to internal data
Process isolation|Separate memory spaces for processes
Hardware segmentation|Memory divided in hardware
Modularity|Building from independent components
Resilience|Ability to withstand and recover""")
T(H,"3.2","""Bell-LaPadula|Confidentiality model with no read up
Biba|Integrity model with no read down
Clark-Wilson|Integrity model using well-formed transactions
Brewer and Nash|Chinese wall model preventing conflicts of interest
Take-Grant|Model using rights transfer between subjects
Graham-Denning|Model defining secure creation and deletion of subjects
Lattice model|Ordered levels of access labels
State machine model|System moves through secure states
Noninterference model|High actions do not affect low observations
Information flow model|Controls how data moves between levels
Simple security property|No read up
Star property|No write down
Strong star property|Read and write only at the same level
Simple integrity axiom|No read down
Star integrity axiom|No write up
Access control matrix|Table of subjects, objects and rights
Reference monitor|Concept mediating every access
Security kernel|Implements the reference monitor
Trusted computing base|All protection mechanisms of a system
Harrison-Ruzzo-Ullman|Model of rights changes with commands
Orange Book|Trusted Computer System Evaluation Criteria
Common Criteria|International evaluation standard ISO 15408
Evaluation assurance level|Rating of tested depth, from 1 to 7
Protection profile|Customer-defined security requirements
Security target|Vendor statement of what a product claims""")
T(H,"3.3","""Mandatory access control|Labels set by the system and not users
Discretionary access control|Owner decides access
Role-based access control|Access based on job role
Attribute-based access control|Access from attributes and policy
Rule-based access control|Access from global rules
Risk-based access control|Access adapts to risk context
Security requirements|Drive which controls are selected
Control baseline|Standard set of controls
Compensating control selection|Substitute when requirement is impractical
Control overlays|Adjustments for specific environments
Certification|Technical evaluation of a system
Accreditation|Management's formal acceptance of risk
Authorization to operate|Formal approval to run a system
Trusted platform needs|Hardware-based trust requirements
Compartmented security mode|Access needs clearance and need to know per compartment
Dedicated security mode|All users cleared for all data
System high mode|All users cleared for highest level
Multilevel security mode|Users cleared for different levels
Labels|Classification markings on objects
Clearance|Subject's authorization level""")
T(H,"3.4","""Memory protection|Prevents processes from touching each other's memory
Virtualization|Multiple virtual machines on one host
Hypervisor type 1|Runs directly on hardware
Hypervisor type 2|Runs on top of a host operating system
Trusted Platform Module|Chip storing keys and platform measurements
Secure boot|Verifies bootloader signatures
Measured boot|Records boot measurements in the TPM
Hardware security module|Dedicated device for key operations
Secure enclave|Isolated area for sensitive computation
Trusted execution environment|Protected processor region for code and data
Encryption support|Hardware acceleration for ciphers
Address space layout randomization|Randomizes memory locations
Data execution prevention|Marks memory non-executable
Interrupts|Signals demanding processor attention
Ring model|Privilege levels with kernel in ring 0
Kernel mode|Privileged processor operation
User mode|Restricted processor operation
Fault tolerance|Continued operation despite failures
Bus encryption|Protects data between components
Firmware|Low-level software stored in hardware
BIOS and UEFI|Initial system firmware
Self-encrypting drive|Disk that encrypts in hardware
Containers|Lightweight isolation sharing the kernel
Sandboxing|Running code in restricted environment""")
T(H,"3.5","""SCADA|Supervisory control of industrial processes
Industrial control system|Operational technology controlling physical processes
Programmable logic controller|Controller for industrial equipment
Internet of Things|Connected embedded devices
Embedded system|Computer built into a larger device
Cloud shared responsibility|Provider secures infrastructure, customer secures data
Software as a service|Provider runs the application
Platform as a service|Provider runs the platform
Infrastructure as a service|Customer manages operating systems
Microservices|Small independently deployed services
Serverless|Code runs without managed servers
Edge computing|Processing near the data source
High-performance computing|Clustered systems for heavy workloads
Distributed system|Components coordinated over a network
Cross-site scripting|Injects script into pages viewed by others
SQL injection|Alters queries through input
Race condition|Outcome depends on timing
Covert channel|Hidden path for leaking information
Time-of-check to time-of-use|State changes between check and use
Maintenance hook|Developer backdoor
Inference|Deducing sensitive data from allowed queries
Aggregation|Combining low-level data to gain sensitive insight
Side-channel attack|Uses physical leakage such as timing or power
Virtual machine escape|Breaking out of a guest into the host
Cloud misconfiguration|Common cause of exposed data""")
T(H,"3.6","""Symmetric encryption|One shared key for both operations
Asymmetric encryption|Public and private key pair
AES|Block cipher with 128-bit blocks
DES|Obsolete cipher with 56-bit key
3DES|Applies DES three times
RSA|Asymmetric algorithm based on factoring
Elliptic curve cryptography|Short keys with strong security
Diffie-Hellman|Key agreement over an open channel
SHA-256|Hash producing a 256-bit digest
MD5|Broken 128-bit hash
HMAC|Hash-based message authentication code
Digital signature|Provides integrity, authentication and nonrepudiation
Public key infrastructure|Manages certificates and trust
Certificate authority|Issues and signs certificates
Registration authority|Verifies identity for certificate requests
Certificate revocation list|List of revoked certificates
OCSP|Real-time certificate status check
X.509|Certificate standard
Key escrow|Third-party holding of keys
Key rotation|Replacing keys periodically
Stream cipher|Encrypts bit by bit
Block cipher|Encrypts fixed-size blocks
Initialization vector|Random value that randomizes encryption
Salt|Random value added before hashing
One-time pad|Unbreakable if key is random and used once
Steganography|Hiding data inside other data
Perfect forward secrecy|Past sessions stay safe if long-term keys leak
Hybrid cryptosystem|Asymmetric for key exchange, symmetric for data
Quantum-resistant cryptography|Algorithms secure against quantum computers
Key length|Determines brute-force effort
Hashing|One-way fixed-length digest
Avalanche effect|Small input change alters output greatly
Collision|Two inputs with the same hash
Work factor|Effort required to break a cipher
Kerckhoffs's principle|Security rests on the key, not secrecy of algorithm
ECB mode|Same plaintext gives same ciphertext
CBC mode|Chains blocks using the previous ciphertext
GCM mode|Provides encryption with authentication
Trust anchor|Root certificate trusted by default
Web of trust|Peers vouch for each other's keys
Homomorphic encryption|Computes on encrypted data""")
T(H,"3.7","""Brute force|Trying every possible key
Dictionary attack|Trying common words
Rainbow table|Precomputed hash lookups
Known plaintext|Attacker has plaintext and ciphertext pairs
Chosen plaintext|Attacker picks plaintext to encrypt
Chosen ciphertext|Attacker picks ciphertext to decrypt
Ciphertext-only|Attacker has only encrypted data
Frequency analysis|Uses letter patterns against simple ciphers
Birthday attack|Finds hash collisions efficiently
Man-in-the-middle|Intercepts and alters communication
Replay attack|Reuses captured valid data
Meet-in-the-middle|Attacks double encryption
Differential cryptanalysis|Studies how input differences affect output
Linear cryptanalysis|Uses linear approximations of ciphers
Side channel|Exploits implementation leakage
Timing attack|Measures operation time to infer secrets
Downgrade attack|Forces weaker protocol use
Pass the hash|Uses captured hash to authenticate
Social engineering cryptanalysis|Gets keys from people
Implementation attack|Targets flaws in the code of a cipher
Fault injection|Induces errors to reveal secrets
Algebraic attack|Solves equations describing cipher
Related-key attack|Uses keys with known relationships
Ransomware key management|Often a weakness for victims""")
T(H,"3.8","""CPTED|Crime prevention through environmental design
Natural surveillance|Layout allowing observation
Natural access control|Guides movement with design
Territorial reinforcement|Makes ownership of space clear
Site selection|Choose location considering threats
Visibility|Facility should not advertise its function
Natural disasters|Floods, quakes and storms in site planning
Crime rates|Considered when choosing a location
Proximity to emergency services|Affects response times
Utilities|Power and water for the site
Redundant utilities|Multiple power and network feeds
Facility layout|Placing sensitive areas in the interior
Data center location|Avoid basements and top floors
Crowding of equipment|Needs space for cooling and access
Environmental threats|Heat, humidity and dust
Neighboring tenants|Shared spaces create risk
Zoning|Land use rules for the site
Wiring closet placement|Secured and not publicly accessible
Fire ratings of walls|Slow the spread of flames
Heating and cooling|Maintain safe operating temperature""")
T(H,"3.9","""Bollards|Posts stopping vehicles
Fence height of eight feet|Deters determined intruders with barbed wire
Mantrap|Two-door vestibule controlling entry
Turnstile|Allows one person at a time
Badge reader|Electronic door access
Biometric door lock|Entry based on a physical trait
CCTV|Video surveillance
Security guard|Human response and judgment
Guard dog|Deterrent and detection
Lighting|Deters intruders and aids surveillance
Door lock types|Key, combination, electronic
Tailgating|Following someone through a door
Piggybacking|Entering with permission of an authorized user
Visitor log|Records visitors and escorts
Intrusion detection sensor|Raises an alarm on forced entry
Motion detector|Senses movement
Glass break sensor|Detects shattering glass
Fire suppression wet pipe|Water always in the pipes
Fire suppression dry pipe|Water enters after a trigger
Clean agent suppression|Gas that is safe for equipment
Class A fire|Combustibles such as wood
Class B fire|Flammable liquids
Class C fire|Electrical equipment
Class D fire|Combustible metals
Class K fire|Cooking oils
HVAC for data center|Controls heat and humidity
Humidity range|Too low causes static, too high causes corrosion
Uninterruptible power supply|Battery bridge during outage
Generator|Long-term backup power
Surge protector|Defends against voltage spikes
Faraday cage|Blocks electromagnetic signals
Emanation security|Prevents leaking electromagnetic signals
TEMPEST|Standard for shielding against emanations
Cable shielding|Reduces interference and eavesdropping
Secure room|Hardened space for sensitive work
Equipment room|Housing for network gear
Media storage facility|Protected off-site location
Evacuation plan|Defines safe exit routes
Perimeter defense|Outermost layer of physical security""")
T(H,"3.10","""System lifecycle|Initiation, development, operation and retirement
Requirements phase|Define what the system must do
Design phase|Plan the architecture
Development phase|Build the system
Testing phase|Verify requirements are met
Deployment phase|Release to production
Operations and maintenance|Run and update the system
Disposal phase|Retire and sanitize the system
Configuration management|Control changes to baselines
Change control|Approve and track changes
Security requirements traceability|Link controls to requirements
Risk management framework|NIST process to categorize, select, implement and monitor
Categorize step|Determine system impact level
Authorize step|Decision to operate
Monitor step|Continuous watching of control effectiveness
Verification|Are we building the product right
Validation|Are we building the right product
Waterfall|Sequential phases
Agile|Iterative development
Decommissioning|Safely removing a system from service""")
T(N,"4.1","""OSI layer 1|Physical bits on the medium
OSI layer 2|Data link, frames and MAC addresses
OSI layer 3|Network, packets and IP routing
OSI layer 4|Transport, segments with TCP and UDP
OSI layer 5|Session, dialogs between hosts
OSI layer 6|Presentation, formats and encryption
OSI layer 7|Application, user-facing protocols
TCP|Reliable connection-oriented transport
UDP|Connectionless low-overhead transport
IPv4|32-bit addressing
IPv6|128-bit addressing
IPsec|Protects traffic at the network layer
Segmentation|Dividing a network into isolated zones
DMZ|Network zone between internet and internal network
Microsegmentation|Fine-grained isolation of workloads
VLAN|Logical Layer 2 separation
Software-defined networking|Separates control plane from data plane
Zero trust network|No implicit trust by location
Converged protocols|Storage and voice carried over IP such as iSCSI and VoIP
Content distribution network|Distributed servers closer to users
Wireless 802.11|Wi-Fi standard family
Network access control|Checks device posture before connecting
Out-of-band management|Separate channel for administration
Defense in depth network|Layered firewalls and monitoring
Transmission media|Copper, fiber or wireless
Fiber optic|Immune to electrical interference
Coaxial cable|Single copper core with shield
Unshielded twisted pair|Common LAN cable type
Cross-talk|Signal bleed between wires
Attenuation|Signal loss over distance""")
T(N,"4.2","""Firewall|Filters traffic by rules
Stateful firewall|Tracks connection state
Next-generation firewall|Adds application awareness and intrusion prevention
Web application firewall|Protects web apps from attacks like injection
Intrusion detection system|Alerts on suspicious activity
Intrusion prevention system|Blocks suspicious activity inline
Proxy server|Intermediary for client requests
Reverse proxy|Fronts servers for incoming requests
Network switch|Forwards frames by MAC address
Router|Forwards packets between networks
Port security|Limits MAC addresses per switch port
802.1X|Port-based network authentication
Honeypot network|Decoy for observing attackers
Network access control device|Enforces posture on connection
Endpoint detection and response|Monitors and responds on endpoints
Jump server|Controlled gateway for administration
Wireless access point|Provides Wi-Fi access
WPA3|Current Wi-Fi security protocol
WPA2|Uses AES-CCMP
WEP|Broken Wi-Fi encryption
Rogue access point|Unauthorized wireless device
Evil twin|Fake access point imitating a real one
Bastion host|Hardened host exposed to untrusted networks
Network load balancer|Distributes traffic across servers
Hardware security for devices|Disable unused ports and services
Spanning tree|Prevents Layer 2 loops
ARP spoofing|Falsifies address mappings
MAC flooding|Overwhelms switch table
DNSSEC|Adds signatures to DNS records
Email security gateway|Filters spam and malicious mail""")
T(N,"4.3","""VPN|Encrypted tunnel over untrusted network
IPsec tunnel mode|Encrypts the entire original packet
IPsec transport mode|Encrypts only the payload
AH|IPsec header giving integrity without encryption
ESP|IPsec protocol giving confidentiality and integrity
IKE|Negotiates IPsec security associations
TLS|Secures application traffic
HTTPS|HTTP over TLS
SSH|Encrypted remote administration
SFTP|File transfer over SSH
Secure shell tunneling|Forward ports through SSH
L2TP|Tunneling often paired with IPsec
PPTP|Weak legacy tunneling protocol
SSL VPN|Browser-based remote access over TLS
Split tunneling|Only some traffic goes through VPN
Full tunneling|All traffic goes through VPN
S/MIME|Email signing and encryption using certificates
PGP|Email encryption using web of trust
DNS over HTTPS|Encrypts DNS queries in HTTPS
Multimedia collaboration security|Protect conferencing and chat
Virtual desktop infrastructure|Remote desktops hosted centrally
Remote access gateway|Entry point for remote users
Voice over IP security|Encrypt with SRTP and secure signaling
SRTP|Encrypted real-time voice and video
Kerberos|Ticket-based network authentication
RADIUS|Centralized authentication for network access
TACACS+|Cisco AAA protocol separating functions
Diameter|Successor to RADIUS
SD-WAN|Software-managed wide area connectivity
Secure access service edge|Combines networking and security in the cloud""")
