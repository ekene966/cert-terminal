from qlib import Q
C="A1-Cloud"
# ===== 4.1 Cloud-computing concepts =====
Q(C,"4.1","A company wants to rent virtual servers, storage and networking while managing the operating systems itself. Which cloud service model is this?",
 "Infrastructure as a Service (IaaS)",[("Software as a Service (SaaS)","The provider manages the entire application."),("Platform as a Service (PaaS)","The provider manages the OS and runtime."),("Desktop as a Service (DaaS)","The provider delivers virtual desktops.")],
 "In IaaS the customer manages the OS, middleware and applications on provider infrastructure.")
Q(C,"4.1","A development team wants to deploy code without managing servers or operating system patches. Which service model fits best?",
 "Platform as a Service (PaaS)",[("Infrastructure as a Service (IaaS)","The customer still manages the OS."),("Software as a Service (SaaS)","The customer does not deploy code."),("On-premises hosting","The company manages everything itself.")],
 "PaaS provides a managed platform on which developers deploy applications.")
Q(C,"4.1","Employees use a web-based email and office suite that the vendor updates and hosts. Which service model is this?",
 "Software as a Service (SaaS)",[("Infrastructure as a Service (IaaS)","The customer would manage the servers."),("Platform as a Service (PaaS)","The customer would deploy code."),("Private cloud hosting","This is a deployment model, not a service.")],
 "SaaS delivers complete applications over the Internet.")
Q(C,"4.1","A bank wants a cloud that is used by only one organization and hosted in its own data centre. Which deployment model is this?",
 "Private cloud",[("Public cloud","It is shared among many customers."),("Community cloud","It is shared by several related organizations."),("Hybrid cloud","It combines more than one model.")],
 "A private cloud is dedicated to a single organization.")
Q(C,"4.1","A retailer keeps customer databases on-premises but bursts into a provider's servers during holiday sales. Which deployment model is this?",
 "Hybrid cloud",[("Public cloud only","Part of the workload stays on-premises."),("Private cloud only","Part of the workload goes to a provider."),("Community cloud","It is shared by a group with common needs.")],
 "A hybrid cloud mixes private and public resources.")
Q(C,"4.1","Several universities share a cloud environment built for research with common compliance needs. Which model is this?",
 "Community cloud",[("Public cloud","It serves the general public."),("Private cloud","It serves one organization."),("Hybrid cloud","It mixes public and private.")],
 "Community clouds are shared by organizations with similar requirements.")
Q(C,"4.1","A start-up wants to pay only for the compute it consumes each month and not purchase hardware. Which cloud characteristic is described?",
 "Metered utilization",[("Resource pooling","Resources are shared among tenants."),("High availability","It relates to uptime."),("Shared storage","It describes a storage design.")],
 "Cloud billing is measured per use, similar to a utility.")
Q(C,"4.1","A web store's cloud servers automatically increase during a flash sale and shrink afterwards. What is this called?",
 "Rapid elasticity",[("Metered billing","It describes cost tracking."),("Synchronization","It keeps data consistent."),("Resource pooling","It shares resources between tenants.")],
 "Elasticity adds and removes resources automatically as demand changes.")
Q(C,"4.1","Which cloud concept means multiple customers use the same underlying physical resources while their data stays logically separated?",
 "Multitenancy and resource pooling",[("Dedicated hosting","One customer owns the hardware."),("Disaster recovery","It restores services after failure."),("Data synchronization","It keeps copies consistent.")],
 "Providers pool resources and serve many tenants with isolation between them.")
Q(C,"4.1","What does high availability in a cloud service aim to provide?",
 "Minimal downtime through redundant systems",[("Lower hardware cost only","Cost is not the main goal."),("Faster data entry by staff","It is not about user speed."),("Local-only access to data","Availability is about uptime.")],
 "HA designs use redundancy and failover to keep services running.")
Q(C,"4.1","A company stores files in the cloud so that changes made on a laptop appear on a phone. Which cloud capability enables this?",
 "File synchronization",[("Hypervisor passthrough","It relates to virtualization."),("Load balancing","It spreads traffic across servers."),("Dynamic routing","It relates to network paths.")],
 "Sync keeps copies of files consistent across devices.")
Q(C,"4.1","Which cloud model lets a company deliver virtual desktops from a provider to remote employees?",
 "Desktop as a Service (DaaS)",[("Platform as a Service","It offers a development platform."),("Backup as a Service","It offers off-site backups."),("Storage as a Service","It offers capacity only.")],
 "DaaS hosts desktop environments in the cloud and streams them to users.")
Q(C,"4.1","A company moves its email to a provider's cloud. Which responsibility stays with the company?",
 "Managing user accounts and data classification",[("Patching the physical servers","The provider handles hardware."),("Cooling the data centre","The provider handles facilities."),("Replacing failed disk drives","The provider handles hardware.")],
 "Under shared responsibility the customer controls identities, data and configuration.")
Q(C,"4.1","Which statement about the shared responsibility model is correct for IaaS?",
 "The provider secures the hardware; the customer secures the OS and data",[("The provider secures everything the customer runs","The customer has responsibilities."),("The customer secures the physical data centre","The provider does this."),("Neither party has any security duties at all","Both do.")],
 "In IaaS the line sits at the hypervisor; the customer secures what runs above it.")
Q(C,"4.1","A company needs to meet a regulation requiring data to remain in a specific country. Which cloud feature helps?",
 "Choosing a region located in that country",[("Increasing the size of the virtual machine","It does not control location."),("Using a larger monitor for the admin console","It is unrelated."),("Enabling auto-scaling for the web tier","It does not control location.")],
 "Providers let customers pin data to regions to meet residency rules.")
Q(C,"4.1","What is an advantage of cloud-based backups compared with local-only backups?",
 "Data is stored off-site, protecting against local disasters",[("Backups never need to be tested","All backups need testing."),("They remove the need for passwords","Security is still needed."),("They are always faster to restore","Restores depend on bandwidth.")],
 "Off-site copies survive fire, theft and other local events.")
Q(C,"4.1","Which cloud service model would a company most likely choose to run a customer relationship management (CRM) application with no infrastructure to manage?",
 "SaaS",[("IaaS","It requires OS management."),("PaaS","It requires deploying code."),("DaaS","It delivers desktops.")],
 "CRM tools such as hosted suites are delivered as SaaS.")
Q(C,"4.1","What is a drawback of relying on a public cloud provider for critical systems?",
 "Dependence on provider uptime and Internet connectivity",[("Hardware must be purchased upfront","Upfront hardware is a private-cloud trait."),("The company controls the physical facilities","The provider does."),("Capacity cannot be increased","Capacity is easily increased.")],
 "Outages at the provider or the network link can affect service access.")
Q(C,"4.1","Which concept describes a provider's ability to move workloads automatically between hosts when one fails?",
 "Failover",[("Tethering","It shares a connection."),("Jailbreaking","It removes OS limits."),("Spooling","It queues print jobs.")],
 "Failover transfers workload to a standby resource to maintain availability.")
Q(C,"4.1","Which term describes an on-demand ability to provision storage, servers and networks without human interaction from the provider?",
 "On-demand self-service",[("Metered utilization","It tracks usage."),("Rapid elasticity","It scales resources."),("Broad network access","It concerns reachability.")],
 "NIST lists on-demand self-service as an essential cloud characteristic.")
Q(C,"4.1","A technician is asked to define 'cloud bursting'. Which is correct?",
 "Using public cloud capacity when private resources are exhausted",[("Deleting data after a retention period","This is data lifecycle management."),("Moving a VM between two local hosts","This is VM migration."),("Boosting Wi-Fi power temporarily","This is a wireless setting.")],
 "Cloud bursting extends a private cloud into a public cloud during peaks.")
Q(C,"4.1","Which is an example of Platform as a Service?",
 "A managed environment for deploying web apps without managing servers",[("Online word-processing software","This is SaaS."),("A virtual machine running a self-managed Linux server","This is IaaS."),("A hosted virtual desktop for employees","This is DaaS.")],
 "PaaS abstracts servers so developers focus on code and data.")
Q(C,"4.1","A company stores static website files on a provider's service that charges by the gigabyte per month. Which cloud service is this?",
 "Object or file storage service",[("Virtual desktop service","It delivers desktops."),("Identity federation service","It manages sign-in trust."),("Print-queue service","It manages jobs.")],
 "Cloud storage services charge on capacity and requests.")
# ===== 4.2 Client-side virtualization =====
Q(C,"4.2","A technician wants to test software on several operating systems using one laptop without extra hardware. Which technology should be used?",
 "Client-side virtualization (a hypervisor)",[("A RAID 5 array of three drives","It protects data on disks."),("Dual-channel RAM in matched pairs","It speeds memory access."),("PoE injection at the network switch","It powers network devices.")],
 "Virtual machines let one host run multiple guest operating systems.")
Q(C,"4.2","Which type of hypervisor runs directly on the hardware with no host operating system underneath?",
 "Type 1 (bare-metal)",[("Type 2 (hosted)","It runs on top of an OS."),("Emulator","It imitates a different architecture."),("Container engine","It shares the host kernel.")],
 "Type 1 hypervisors such as ESXi and Hyper-V Server run on bare metal.")
Q(C,"4.2","A student installs VirtualBox on a Windows PC to run Linux. Which hypervisor type is VirtualBox?",
 "Type 2 (hosted)",[("Type 1 (bare-metal)","It would run without an OS."),("Container runtime","It shares the host kernel."),("Firmware hypervisor","It would be in the firmware.")],
 "Type 2 hypervisors run as applications on a host OS.")
Q(C,"4.2","A tester wants to try suspicious software in an isolated environment that can be discarded afterwards. Which concept is best?",
 "Sandbox",[("Docking station","It adds ports."),("RAID array","It protects data."),("Patch panel","It terminates cables.")],
 "Sandboxes isolate untrusted programs from the production system.")
Q(C,"4.2","A VM is running slowly on a laptop with 4 GB of RAM. The VM has been assigned 3.5 GB. What is the most likely problem?",
 "The host has too little memory left for its own operating system",[("The VM has too much disk space","Disk size doesn't slow it."),("The VM is using the wrong keyboard layout","This doesn't affect speed."),("The VM is using NAT networking","This doesn't affect memory.")],
 "Over-allocating RAM to a guest starves the host.")
Q(C,"4.2","A virtualization host will not start a VM and reports that hardware virtualization is not available. What should be checked?",
 "That VT-x or AMD-V is on in UEFI",[("The size of the printer queue on the host","It is unrelated."),("The Wi-Fi channel used by the laptop","It is unrelated."),("The monitor resolution set in Windows","It is unrelated.")],
 "CPU virtualization extensions must be on in firmware.")
Q(C,"4.2","Which VM networking mode lets the guest appear as a separate device on the physical network with its own IP address?",
 "Bridged",[("NAT","The guest shares the host's address."),("Host-only","The guest only talks to the host."),("Internal","The guest talks to other VMs only.")],
 "Bridged mode connects the virtual NIC directly to the physical network.")
Q(C,"4.2","A VM needs Internet access, but should not be reachable from other devices on the LAN. Which VM network mode is best?",
 "NAT",[("Bridged","The VM is exposed on the LAN."),("Host-only","No Internet access."),("Promiscuous","This is a monitoring mode.")],
 "NAT hides the guest behind the host's address.")
Q(C,"4.2","What does a snapshot of a VM allow a technician to do?",
 "Return the VM to a saved state",[("Increase the CPU clock speed","Snapshots don't change speed."),("Replace the hypervisor","They don't do this."),("Convert it to a physical machine","They don't do this.")],
 "Snapshots save the state of a VM's disk and memory for rollback.")
Q(C,"4.2","A developer wants to run a lightweight, isolated application environment that shares the host's kernel. Which technology is this?",
 "Container",[("Type 1 hypervisor","It runs full guest OSes."),("Emulator for a different CPU","It imitates hardware."),("Network switch","It forwards frames.")],
 "Containers package an app and dependencies using the host kernel.")
Q(C,"4.2","What is the term for software that imitates a different hardware platform so legacy software can run on a modern system?",
 "Emulator",[("Hypervisor","It shares real hardware."),("Container","It shares the host kernel."),("Bootloader","It starts an OS.")],
 "Emulators mimic hardware; hypervisors share real CPU instructions.")
Q(C,"4.2","Which host resources must be considered when planning several VMs on a workstation?",
 "CPU cores, RAM, storage and network capacity",[("The monitor size and screen resolution only","It doesn't govern VM capacity."),("The printer ink levels and paper supply","They are unrelated."),("The keyboard layout and the mouse type","It doesn't matter.")],
 "Guests share the host's resources; plan so none are starved.")
Q(C,"4.2","A user needs to run a legacy application that only works on Windows 7. Which approach is most secure?",
 "Run it inside an isolated VM without Internet access",[("Install Windows 7 on the main PC network","This exposes the system."),("Disable all security on the host","This increases risk."),("Run it on a domain controller","This is unsafe.")],
 "Isolating legacy OSes in VMs limits exposure to attacks.")
Q(C,"4.2","What is a requirement for a guest operating system license in a virtual machine?",
 "A valid license for the guest OS must be held",[("None, since virtual systems are free","Guest OS licences still apply."),("Only the hypervisor needs a licence","The guest needs one too."),("Licences are not needed for testing","Terms usually still apply.")],
 "Each guest OS installation must comply with licensing terms.")
Q(C,"4.2","A technician exports a VM as an OVA file. What is the main purpose?",
 "To move a whole VM between hypervisors",[("To patch the BIOS of the host machine","It is unrelated."),("To back up the files on a phone","It is unrelated."),("To burn a bootable installation DVD","It is unrelated.")],
 "OVA is a standard package format for virtual appliances.")
Q(C,"4.2","Which program feature would allow a user to quickly copy text between the host and a VM?",
 "Guest additions or integration tools",[("Port forwarding configured on the router","It handles network traffic."),("The BIOS overclocking menu options","It changes CPU speed."),("A USB-to-serial adapter on the host","It connects serial devices.")],
 "Integration tools enable shared clipboards, drivers and folders.")
Q(C,"4.2","A technician is told a VM disk file is 'thin provisioned'. What does that mean?",
 "It uses only the physical space that data needs",[("It is encrypted automatically on creation","Provisioning isn't encryption."),("It can run only on solid-state drives","Provisioning isn't tied to SSDs."),("It can never be expanded after creation","It can grow as needed.")],
 "Thin disks grow on demand, saving storage but needing monitoring.")
