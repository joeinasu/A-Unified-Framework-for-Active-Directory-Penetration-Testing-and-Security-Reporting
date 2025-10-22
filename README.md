This project details an AD Security framework, a modular and automatable offensive-defensive security framework for Active Directory evaluation. The tool performs in two modes: Recon Mode allows passive enumeration of a target, while the Full Engagement Mode enables the exploitation of targets. The application is written in Python and PowerShell and simulates adversarial behavior across multi-protocol attacks (SMB, LDAP, Kerberos (AS-REP roasting, Kerberoasting), FTP.). A real-time PowerShell detector runs on the domain controller to monitor and alert for behaviors that warrant attention, such as port scanning and unauthorized access attempts. A frontend based on Flask allows simpler interactions with the user while enabling users to run tests and view summarised structured JSON/HTML-result data. The project provides a comprehensive approach for enterprise labs, SOC training, and pentesting using a red-blue team methodology that offers an integrative solution for offensive security automation and effective defensive readiness.
The primary aim of this project is to design and implement an automated Active Directory penetration testing and detection framework that performs enumeration, attack simulation, and real-time defensive monitoring within a controlled environment.
Scope:
●	Offensive Automation: Python-based modules to automate enumeration and exploitation against AD services such as SMB, LDAP, Kerberos, and FTP.
●	Defensive Monitoring: PowerShell-based scripts deployed on the Domain Controller to detect reconnaissance, port scanning, brute-force attempts, Kerberos/LDAP abuse, and other suspicious behaviors.
●	Execution Modes: Dual modes—Recon Mode (passive, low-noise) and Full Engagement Mode (active exploitation)—allowing flexibility based on engagement requirements.
●	Web Interface: A Flask-based UI to simplify execution, enable user-friendly configuration, and present results in structured JSON and HTML formats.
●	Evaluation and Testing: Practical validation of both offensive and defensive components in a simulated lab environment, demonstrating accuracy, performance, and usability.
The scope is intentionally limited to a controlled lab setup rather than live enterprise environments to ensure ethical and safe experimentation.
Unlike most existing research which focuses on either enumeration, exploitation, or isolated detection mechanisms, this project proposes a unified, end-to-end framework that integrates automated AD enumeration, multi-vector attack simulation, real-time detection, and reporting into a single tool. The unique aspects include:
●	Modular Integration of Offensive and Defensive Capabilities: This project seamlessly incorporates offensive enumeration and attack tools (e.g., Kerbrute, BloodHound, CrackMapExec) with defensive components (e.g., honeypot SPNs, event log parsing, alert triggers), offering a red-blue team hybrid toolkit.
●	Real-Time Detection Based on AD Object Traps: It introduces honeypot AD objects (e.g., decoy SPNs, fake privileged accounts) to proactively catch attackers in the enumeration phase—before they exploit anything.
●	Automated, Actionable Reporting: Unlike other studies that stop at detection, this tool auto-generates structured PDF/HTML reports that include findings, affected objects, and remediation steps, making it practically useful for SOC teams and administrators.
●	Customizable Execution Modes: The framework supports Recon-only Mode and Full Engagement Mode, catering to different roles (e.g., auditors vs. red teamers).
This project focuses on offensive automation, the framework produced for this project was designed as a modular and extensible Python based automation tool to evaluate Active Directory (AD) environments with a number of specific scripts that work collectively to conduct reconnaissance, enumeration, and exploitation of observable AD services such as SMB, LDAP, Kerberos and FTP.
The framework has two modes of operation:
●	Recon Mode: A low-noise, stealth-focused reconnaissance process that extracts sensitive AD metadata without performing active exploitation.
●	Full Engagement Mode: A comprehensive enumeration and attack sequence that includes recon mode activities plus advanced exploitation and vulnerability assessments.
Key Features of the Offensive Framework
Feature	Recon Mode	Full Engagement Mode
Service Port Scanning	No	Yes
FTP Password Spray & Anonymous Login	No	Yes
SMB Enumeration & EternalBlue Scan	No	Yes
LDAP Anonymous Bind & Schema Discovery	Yes	Yes
Kerberos User Enumeration & ASREPRoast	Yes	Yes
AD Enumeration related to user account management, computer & domain management, audit policy management, privilege & trust management	Yes	Yes
Vulnerability Reporting	Yes	Yes

The offensive framework serves as an integrated platform for testing real-world Active Directory attack vectors in both stealth and aggressive modes. Its modular design, clean integration with a Flask UI, and support for multiple attack techniques makes it highly adaptable for enterprise-grade red teaming and security evaluations.
To complement the offensive automation system, a Defensive Framework was developed using the PowerShell scripts to detect and alert administrators for ongoing Active Directory (AD) enumeration and exploitation attempts. These scripts are tailored to monitor common attack vectors across SMB, LDAP, Kerberos, and FTP protocols. These detectors are lightweight, modular, and intended to be executed directly on the Domain Controller (DC) with elevated (Administrator) privileges.
The defensive framework was designed with the following objectives:
●	Real-Time Monitoring: Continuously observe logon events, protocol-level requests, and system logs.
●	Protocol-Specific Detection: Tailored scripts for each AD-related service (e.g., SMB, LDAP, FTP).
●	Minimal Overhead: Efficient looping scripts without high CPU or memory usage.
●	Admin Visibility: Use of on-screen alerts and log files for visibility and evidence gathering.
●	Manual & Automated Use: Scripts can run interactively or as scheduled background tasks on the DC
Script Name	Attack Surface Monitored	Detection Capabilities
Detect-PortScan.ps1	All AD Ports	Detects active port scanning by monitoring NetStat and connection attempts.
Detect-FTP.ps1	Port 21 / FTP	Detects anonymous login attempts and high-frequency login failures (password spraying).
Detect-SMB-Live.ps1	Port 445 / SMB	Detects null session attempts, share enumeration, and EternalBlue probing.
Detect-LDAP.ps1	Port 389 / LDAP	Monitors for anonymous binds and enumeration spikes via WMI logs and Event IDs.
packet-sniffer.ps1	Raw packet inspection (optional use)	Lightweight sniffer for deeper analysis during SMB and Kerberos attacks.
Each script runs in a loop and raises alerts upon observing suspicious behaviors. The use of WMI queries, Get-WinEvent, and custom log parsing enables protocol-aware detection.
All PowerShell scripts are designed to run continuously until they are manually stopped. This makes them suitable for real-time monitoring during the red team engagements. Example execution:
powershell.exe -ExecutionPolicy Bypass -File .\Detect-SMB-Live.ps1
Each script prints warnings on screen and writes suspicious events to a local log file (./alerts.log) for forensic review.
The defensive framework demonstrates the real-time monitoring for AD-centric attacks that can be achieved without commercial SIEM solutions. These custom PowerShell scripts act as effective host-based intrusion detectors, tailored to the specific enumeration and attack behaviors used by the offensive Python framework. Together, they create a complete red vs. blue engagement cycle aligning with the project’s goal of Active Directory enumeration, exploitation, and defense.
 Execution Modes: Recon Mode vs Full Engagement Mode
To ensure controlled and context-appropriate operation, the offensive framework was designed with two distinct execution modes: the Recon Mode and Full Engagement Mode. This modularity enables ethical use in both passive reconnaissance scenarios and deeper penetration testing environments. Main purpose of Dual Modes are:
●	Recon Mode this is ideal for low-noise environment scanning or red team initial recon.
●	Full Engagement Mode this enables in-depth enumeration and controlled exploitation to simulate realistic adversarial behavior.
Recon Mode – Passive Discovery
Recon Mode is the default mode of operation. It avoids any actions that would typically trigger defenses or logs, making it suitable for stealth assessments and early reconnaissance phases.
Key Capabilities:
●	Port Scanning – Identify open AD-related ports (FTP, SMB, LDAP, Kerberos, etc.)
●	Service Fingerprinting – Determine operating system and AD version.
●	Account Enumeration – Discover users vulnerable to Kerberoasting, AS-REP roasting, or users with weak passwords.
●	Policy Audit – Retrieve group policy configurations, password policies, and group memberships.
●	LDAP Anonymous Bind Check – Validates if anonymous queries are permitted.
Full Engagement Mode – Active Exploitation
Full Engagement Mode builds on Recon Mode by adding active attack surfaces. It simulates realistic post-exploitation behaviors and helps in evaluating the strength of defenses.
Key Capabilities:
●	FTP Password Spraying – Brute-force using a list of common usernames and passwords.
●	SMB Anonymous Logon & Share Enumeration – Tests for null sessions and vulnerable shares.
●	RID Brute Forcing – Extracts users/groups by exploiting predictable RID sequences.
●	EternalBlue Vulnerability Check – Uses Nmap NSE to detect MS17-010 vulnerabilities.
●	AS-REP & SPN-based Attacks – Extracts TGTs for offline brute force.
●	Privilege Escalation Enumeration – Identifies high-risk accounts, weak policy rights, and lateral movement opportunities.
A Flask Web UI acts as the front-end controller. Users can toggle between the two modes using a checkbox or button, and the selected mode is passed as a flag to the Python backend which alters the behavior of execution accordingly.

Offensive Framework – Python Based
Component	Description
Python 3.x	Core scripting language for automation and modular attack implementation.
Impacket	Used for Kerberos, SMB, and NTLM-based enumeration (e.g., AS-REP, SPN).
Nmap (via subprocess)	For service scanning and vulnerability probing (e.g., EternalBlue).
LDAP3	For LDAP queries and GPO/policy extraction.
smbprotocol / smbclient	SMB enumeration and RID brute-forcing.
Flask	Lightweight web framework for UI and backend integration.

Defensive Framework – PowerShell Based
Component	Description
PowerShell 5.x+	Built-in Windows scripting language used for detection scripts.
Get-WinEvent / WMI	Core event log readers to detect anonymous binds, logon failures, etc.
Custom Event Correlators	Written to track high-frequency logins (sprays), port scans, null sessions.

Communication & UI Layer
Tool / Framework	Role
HTML + Bootstrap	Clean, responsive UI for entering domain details and selecting mode.
JavaScript + jQuery	Basic input validation and dynamic interaction with Flask backend.
Flask Routing	Passes UI input to back-end attack engine (ADcheck wrapper).
argparse patching	Original CLI-based code was wrapped to accept Flask-passed arguments.

Testing Environment
Tool / Platform	Purpose
Windows Server 2016 VM	Acts as Domain Controller (pezz.local).
Kali Linux	Used for executing offensive Python scripts.
PowerShell (Admin)	For launching detection scripts on the DC.

Evaluation Strategy
The evaluation strategy for the project was meticulously designed to assess both the offensive capabilities and defensive detection mechanisms of the developed Active Directory (AD) Attack and Detection Automation Framework. Given the dual nature of the system—comprising Python-based offensive scripts and PowerShell-based detection modules—the evaluation was bifurcated into two core components.
The following scenarios were executed:
Mode	Scenario
Recon Mode	Safe, passive scanning of AD misconfigurations and vulnerable accounts.
Full Engagement	Includes active exploitation such as Kerberoasting, AS-REP Roasting.
UI Input Testing	Submitting user data via Flask UI and validating output rendering.
Concurrent Execution	Running detection scripts simultaneously with offensive operations.
Output Validation	Cross-verifying HTML/JSON reports with console-based logs.

Each module and script was evaluated using the following metrics:
Metric	Description
Detection Accuracy	Ability of PowerShell scripts to identify specific attacks in real time.
Script Success Rate	Success in enumerating and exploiting AD misconfigurations.
Output Completeness	Inclusion of all required fields in console and HTML/JSON reports.
Execution Time	Time taken by each module to complete (used for optimization insights).
User Interface Responsiveness	Delay between input submission and visible output.
False Positives/Negatives	Instances where detection failed or misclassified normal behavior.
This evaluation strategy ensures comprehensive coverage of all functional aspects of the system and establishes a strong foundation for the subsequent analysis of outcomes. The following sections deliver the deeper offensive observations and defensive detections, along with a tabular summary of key results.

Offensive Capabilities Achieved
The ADCheck framework successfully demonstrated a comprehensive suite of offensive capabilities tailored for Active Directory (AD) security assessments. Implemented in Python, the system automated a wide spectrum of enumeration and exploitation techniques that are frequently used by red teams and adversaries alike. In both Recon Mode and Full Engagement Mode, the following offensive objectives were achieved:
●	User & Group Enumeration: The tool effectively identified privileged accounts, Kerberoast/ASREProast vulnerable users, inactive accounts, and administrative group memberships.
●	GPO Analysis: Extracted and analyzed linked Group Policy Objects (GPOs), including weak policy configurations and write permissions on sensitive GPO folders.
●	Service and Trust Abuse: Identified delegation-enabled accounts, vulnerable service permissions, and privilege escalation vectors such as unconstrained delegation and SeBackupPrivilege.
●	Port and Service Enumeration: Detected critical exposed services including SMB, LDAP, FTP, and RPC on Domain Controllers.
●	Brute-force Attack Simulation: The Full Engagement Mode incorporated password spraying attempts against FTP and SMB services using realistic credentials, replicating external threat behavior.
●	Kerberos & Password Policy Enumeration: Extracted detailed Kerberos configurations and password policies that could influence lateral movement or ticket-granting attack feasibility.
Overall, the offensive modules provided deep visibility into the attack surface of the AD domain, emulating multiple stages of the MITRE ATT&CK framework such as Discovery, Credential Access, and Lateral Movement.

Defensive Responses Triggered
In parallelly with offensive operations, the PowerShell-based defensive scripts were designed to operate on the Domain Controller to detect live attack patterns in the real-time. These detection modules proved effective in flagging suspicious activity, offering defenders actionable telemetry without relying on complex SIEM setups.
Key responses included:
●	Port Scan Detection: The packet-sniffer.ps1 script accurately detected SYN scan bursts from the attacking machine, displaying port and timestamp data with clarity.
●	FTP Abuse Monitoring: Detect-FTP.ps1 identified multiple login failures during brute-force attempts, providing early indicators of compromise on open FTP ports.
●	SMB Exploitation Alerts: Detect-SMB-Live.ps1 monitored unusual access attempts to administrative shares and scanned for potential MS17-010 (EternalBlue) behavior.
●	LDAP Reconnaissance Flagging: Detect-LDAP.ps1 monitored for anonymous binds and enumerated queries which typically precede targeted AD attacks.
●	Sniffer-Based Packet Analysis: Offered a broader view of packet-level anomalies, including malformed packets or buffer issues—particularly useful for forensic analysis.
These detection components collectively enhanced visibility into the AD environment and confirmed the effectiveness of lightweight, script-based threat detection.


Through the design and implementation of the AD security framework, this project successfully achieved its goal of creating a lightweight, modular, and automated toolkit capable of:
●	Performing both passive and active assessments of Active Directory configurations and exposures via selectable Recon Mode and Full Engagement Mode.

●	Executing multi-protocol attacks and misconfiguration checks across SMB, FTP, LDAP, and Kerberos, including:

○	AS-REP roasting

○	Kerberoasting

○	Password spraying

○	Anonymous login abuse

○	EternalBlue vulnerability check

●	Running real-time PowerShell-based detection modules, that enables the live alerting for suspicious behaviors such as port scanning, packet sniffing, unauthorized SMB probes, and LDAP enumeration.

●	Presenting the results through a user-friendly Flask-based frontend, it completes with JSON-formatted outputs and actionable summaries.

●	Simulating a red-blue environment, facilitating the educational use and blue-team readiness testing in lab settings.

This hybrid approach of integrating the offensive emulation with defensive scripting controlled through an accessible UI demonstrates a novel contribution to the realm of Active Directory security automation.
