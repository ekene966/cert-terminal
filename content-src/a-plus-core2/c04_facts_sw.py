from qlib import Facts
W="A2-SW"
SYM=[
("Windows shows a blue screen with a stop code at random","Failing driver, RAM or hardware fault"),
("Windows cannot find the boot device after a disk change","Wrong boot order or damaged boot configuration"),
("A PC shows Operating system not found","Boot drive not detected or boot sector damaged"),
("The system boots very slowly and the disk is at 100 percent","Too many startup apps, malware or a failing drive"),
("Applications crash with out-of-memory errors","Insufficient RAM or a memory leak"),
("A user profile loads as a temporary profile","Corrupted user profile"),
("Windows Update fails with repeated errors","Corrupted update components or low disk space"),
("A service fails to start after boot","Dependency not running or wrong logon account"),
("A PC cannot reach resources by name after joining the domain","DNS settings pointing to the wrong server"),
("Windows shows a missing DLL error when starting a program","Damaged or missing application files"),
("A PC freezes and the keyboard LED does not respond","Hardware lock-up from overheating or faulty RAM"),
("The Start menu or taskbar stops responding","Corrupted shell components or a stuck explorer process"),
("A user's files show as locked and ransom notes appear","Ransomware infection"),
("The browser homepage changes and pop-ups appear","Browser hijacker or adware"),
("The antivirus is disabled and cannot be started","Malware tampering with security software"),
("Contacts receive spam emails sent from the user's account","Compromised account or malware on the PC"),
("The system shows a fake alert demanding payment to remove viruses","Rogue antivirus (scareware)"),
("Web searches redirect to unfamiliar pages","Browser hijacker or a modified hosts file"),
("A PC runs hot, fans loud and CPU high with nothing open","Cryptominer or runaway process"),
("A firewall alert shows unknown outbound traffic","Malware calling home to a command server"),
("A phone battery drains fast and the device is hot","Rogue app or heavy background use"),
("A phone shows unexpected data usage","App running in background or malware"),
("A phone app crashes right after launch","Outdated app, low storage or corrupted cache"),
("A phone cannot install updates","Insufficient storage or an unstable connection"),
("A phone's unauthorized apps appeared after sideloading","Possible malware from an untrusted source"),
("A phone shows many pop-up ads outside any app","Adware on the device"),
("A phone's performance drops after a jailbreak","Security protections removed and extra background tasks"),
("Mobile apps will not sync email after a password change","Stored credentials are outdated"),
("An iPhone says Not enough storage for updates","Photos and apps filling the device"),
("A phone is unlocked by someone else after many failed PIN tries","Weak PIN or no lockout/wipe policy"),
]
Facts(W,"3.1",SYM,"A technician is told: {a}. What is the most likely cause?","Which symptom best fits this cause: {b}?",why="{a}. Likely cause: {b}.")
MAL7=[("Investigate and verify malware symptoms","Step 1 of the malware removal procedure"),("Quarantine the infected systems","Step 2: isolate the system from the network"),("Disable System Restore in Windows","Step 3: stop restore points from keeping the infection"),("Remediate the infected systems","Step 4: update anti-malware and scan, then remove"),("Schedule scans and run updates","Step 5: keep protection current"),("Enable System Restore and create a restore point","Step 6: re-enable after cleaning"),("Educate the end user","Step 7: prevent recurrence")]
Facts(W,"3.3",MAL7,"In the malware removal procedure, what is '{a}'?","Which step is described as: {b}?",why="{a}: {b}.")
