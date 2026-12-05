# COMP09004-29490 Computer and Cloud Security: Summer Examinations 2024/2025: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Aug 1, 2025 - 14:27            |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cybersecurity/MSc%20in%20Software%20Design%20with%20Cyber%20Security%202024-2025%20Sem%202/Summer/COMP09004-29490%20-%20Computer%20and%20Cloud%20Security.pdf>
[p-link]: <../pdf/2024-2025-computer-and-cloud-security-comp09004-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2024-2025-computer-and-cloud-security-comp09004-paper.md>
[q-link]: <2024-2025-computer-and-cloud-security-comp09004-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 3 Hours

**Instructions:** Answer 4 questions. All questions carry equal marks.

## Question 1 [25 Marks]

### Question 1.a [8 Marks]

Explain the following FOUR cybersecurity terms:

- Threat
- Attack
- Vulnerability
- Exploit

### Answer 1.a

| Term              | Meaning                                                                                                        | Example                                                                           |
|-------------------|----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| **Threat**        | Any potential cause of harm to an asset: a person, event or circumstance that *could* exploit a weakness       | A ransomware gang, a disgruntled insider, a flood                                 |
| **Vulnerability** | A weakness in a system, process or control that a threat could use                                             | An unpatched web server, a default password, a misconfigured S3 bucket            |
| **Exploit**       | The specific code, tool or technique that takes advantage of a vulnerability                                   | A script that triggers a buffer overflow to run code (e.g. EternalBlue for SMBv1) |
| **Attack**        | The actual attempt by a threat actor to compromise an asset, often by using an exploit against a vulnerability | Running EternalBlue against an unpatched server to install WannaCry               |

The four link together: a **threat** uses an **exploit** against a **vulnerability**, and doing so is an **attack**. Risk is roughly threat × vulnerability × impact.

### Question 1.b [8 Marks]

Explain the principle of least privilege and TWO reasons why it is important to implement in an organisation.

### Answer 1.b

The **principle of least privilege (PoLP)** says every user, process and system should have only the minimum access rights needed to do its job, for the minimum time, and nothing more. Example: a payroll clerk can read and update salary records but can't change server configuration; a web application's database account can only read and write its own tables, not drop them.

Two reasons it matters:

1. **It limits the damage of a compromise (blast radius).** If an account or program is phished, infected or misused, the attacker only gets what that account could do. Malware running as a normal user can't install a rootkit; a stolen developer token can't delete production. It also blocks lateral movement and privilege escalation.
2. **It reduces insider risk and mistakes, and supports compliance.** Users can't accidentally delete or leak data they never needed, and access is easier to audit and justify for standards such as GDPR, ISO 27001 and PCI DSS (need-to-know, separation of duties).

It's put into practice with role-based access, separate admin accounts, just-in-time elevation and regular access reviews.

### Question 1.c [9 Marks]

Explain your understanding of the following repositories available to the public:

- Exploit Database (EDB).
- National Vulnerability Database (NVD).
- CVE website.

### Answer 1.c

| Repository                                | What it is                                                                                                                                                                                                          | How it's used                                                                                                                                                  |
|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Exploit Database (EDB)**                | A public archive, maintained by Offensive Security, of published exploits and proof-of-concept code, linked to the vulnerabilities (and CVE IDs) they target. Searchable offline with `searchsploit` in Kali Linux. | Penetration testers find working exploits for a discovered vulnerability; defenders see whether a public exploit exists, which raises the urgency of patching. |
| **National Vulnerability Database (NVD)** | The US government's (NIST) repository of vulnerability data. It takes every CVE and **enriches** it: CVSS severity scores, affected products (CPE), weakness type (CWE), references and patches.                    | Vulnerability scanners and patch management use it to rank vulnerabilities by severity and find which products are affected.                                   |
| **CVE website**                           | The Common Vulnerabilities and Exposures list run by MITRE (cve.org). It assigns each publicly known vulnerability a unique identifier, e.g. `CVE-2021-44228` (Log4Shell), with a short description.                | Gives everyone one common name for a vulnerability, so vendors, scanners, advisories and databases (including NVD and EDB) can refer to the same thing.        |

In short: **CVE names** the vulnerability, **NVD scores and describes** it, and **EDB shows how it can be exploited**.

## Question 2 [25 Marks]

### Question 2.a [6 Marks]

Explain your understanding of physical access control and logical access control with an example of each.

### Answer 2.a

- **Physical access control** restricts who can enter physical places or touch physical assets: buildings, server rooms, data centres, cabinets. Example: a data centre door that needs a swipe card plus a fingerprint, with CCTV and a mantrap so only one person passes at a time.
- **Logical access control** restricts access to systems, networks and data through software. Example: logging in to the company VPN with a username, password and MFA code, after which file permissions decide which folders the user can open.

Both are needed: a strong password doesn't help if anyone can walk into the server room and remove the disks, and a locked room doesn't help if the server is reachable from the internet with a default password.

### Question 2.b [7 Marks]

Explain what is meant by an access control model.

### Answer 2.b

An **access control model** is a formal framework that defines **how** access decisions are made: how subjects (users, processes) are granted permissions on objects (files, records, devices), who sets those permissions, and the rules the system enforces. It's the policy logic sitting behind the identification, authentication, authorization and accountability steps.

Each model answers "who decides, and on what basis?":

| Model                  | Basis for the decision                                         | Who controls it                      |
|------------------------|----------------------------------------------------------------|--------------------------------------|
| DAC (Discretionary)    | The object's owner grants access (e.g. file permissions, ACLs) | The owner                            |
| MAC (Mandatory)        | Security labels on subjects and objects                        | The system or security administrator |
| RBAC (Role-based)      | The user's role or job function                                | Administrators assign roles          |
| RuBAC (Rule-based)     | Global rules (time, location, IP)                              | Administrators set rules             |
| ABAC (Attribute-based) | Attributes of user, resource and environment                   | Policies combining attributes        |

Choosing a model means trading flexibility (DAC) against central control and assurance (MAC), with RBAC and ABAC in between for most organisations.

### Question 2.c [12 Marks]

Identify and explain with an example each of the following access control terms.

- RuBAC
- RBAC
- MAC

### Answer 2.c

| Term                                  | Explanation                                                                                                                                                                                                                                           | Example                                                                                                                                                                  |
|---------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **RuBAC (Rule-Based Access Control)** | Access is decided by **system-wide rules** set by an administrator, applied to everyone regardless of identity or role. Rules often use conditions such as time, location, IP address or protocol.                                                    | A firewall rule "allow TCP 443 from anywhere, deny all other inbound"; a rule that staff accounts can log in only Monday to Friday 08:00 to 18:00.                       |
| **RBAC (Role-Based Access Control)**  | Permissions are attached to **roles** that match job functions; users get permissions only by being assigned roles. Adding or moving staff means changing their roles, not individual permissions. Supports least privilege and separation of duties. | In a hospital system, the *Nurse* role can view and update patient charts, the *Doctor* role can also prescribe, and the *Receptionist* role can only book appointments. |
| **MAC (Mandatory Access Control)**    | The system enforces access by comparing a **security label (classification)** on each object with the **clearance** of each subject; users, even owners, can't change it. Typical rules (Bell-LaPadula): no read up, no write down.                   | Military systems with Top Secret, Secret and Confidential levels: a user cleared for Secret can't open Top Secret files; SELinux labels on Linux processes and files.    |

```mermaid
flowchart LR
    U["User: Mary"] -->|assigned| R["Role: Nurse"] -->|has| P["Permission: update chart"] --> O[("Patient records")]
```

## Question 3 [25 Marks]

### Question 3.a [6 Marks]

Explain the following THREE kernel architectures:

- Monolithic.
- Microkernel.
- Hybrid.

### Answer 3.a

| Architecture    | How it works                                                                                                                                                            | Strengths                                                                           | Weaknesses                                                                                                                |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Monolithic**  | The whole OS (scheduling, memory management, file systems, drivers, networking) runs as one large program in kernel mode                                                | Fast: components call each other directly                                           | A bug or malicious driver anywhere can crash or compromise the whole kernel; large attack surface. Example: Linux, MS-DOS |
| **Microkernel** | Only the minimum (IPC, basic scheduling, memory management) runs in kernel mode; drivers, file systems and network stacks run as user-mode services talking by messages | Small trusted core; a failed driver can be restarted; better isolation and security | Slower because of message passing and mode switches. Example: MINIX 3, QNX, seL4                                          |
| **Hybrid**      | A microkernel-style design, but some services (e.g. graphics, file systems) run in kernel space for performance                                                         | Balance of speed and modularity                                                     | Gains some monolithic risks back. Example: Windows NT family, macOS (XNU)                                                 |

```mermaid
flowchart TB
    subgraph Mono["Monolithic"]
        M1["Apps (user mode)"] --> M2["Kernel: scheduler, memory, FS, drivers, network"]
    end
    subgraph Micro["Microkernel"]
        U1["Apps"] --> U2["User-mode servers: FS, drivers, network"] --> U3["Microkernel: IPC, scheduling, memory"]
    end
    subgraph Hyb["Hybrid"]
        H1["Apps"] --> H2["Some user-mode services"] --> H3["Kernel with microkernel core + FS, graphics in kernel"]
    end
```

### Question 3.b [6 Marks]

Explain the following elements of the hardware root-of-trust (HRoT).

- Trusted Platform Module (TPM).
- Secure Boot.
- Hardware Security Module (HSM).

### Answer 3.b

A **hardware root of trust** is a component trusted by design, built into hardware, that everything else's security is measured from.

- **Trusted Platform Module (TPM):** a tamper-resistant chip on the motherboard (TPM 2.0 is required for Windows 11). It securely generates and stores keys, and holds **Platform Configuration Registers (PCRs)** that record hashes of each boot component (**measured boot**). Keys can be "sealed" so they are released only if the measurements match, which is how BitLocker unlocks the disk only on an untampered machine. It also supports remote attestation.
- **Secure Boot:** a UEFI firmware feature that checks the digital signature of each piece of boot code (bootloader, OS loader, drivers) against trusted keys stored in firmware (db, dbx, KEK, PK) and refuses to run anything unsigned or revoked. It stops bootkits replacing the bootloader.
- **Hardware Security Module (HSM):** a dedicated, certified (FIPS 140-2/3) tamper-resistant device, usually a network appliance or PCIe card, or a cloud service (AWS CloudHSM, Azure Dedicated HSM), that generates, stores and uses cryptographic keys at high speed so the keys never leave it. Used by banks, certificate authorities and payment systems for signing, PKI and payment PINs.

The TPM protects **one machine's** boot and keys; an HSM protects **an organisation's** high-value keys.

### Question 3.c [13 Marks]

Illustrate the secure windows boot process against threats such as rootkit and bootkit.

### Answer 3.c

**Rootkits** hide malware inside the OS (often the kernel or drivers); **bootkits** infect the boot chain (MBR, VBR, bootloader) so they run *before* the OS and its anti-malware can start. Windows defends the whole chain from power-on to login, each stage verifying the next:

```mermaid
flowchart TB
    P["Power on: UEFI firmware (hardware root of trust)"] --> SB["1. Secure Boot: firmware verifies the signed Windows Boot Manager; unsigned/revoked loaders refused"]
    SB --> TB["2. Trusted Boot: Windows bootloader verifies the kernel's signature; kernel verifies every boot driver and startup component"]
    TB --> ELAM["3. Early Launch Anti-Malware (ELAM): signed anti-malware driver loads first and classifies each boot-start driver as good, bad or unknown"]
    ELAM --> MB["4. Measured Boot: each component's hash is recorded in the TPM's PCRs"]
    MB --> RA["5. Remote attestation: a health service (e.g. Intune/Device Health Attestation) checks the TPM log and decides whether the device may access the network"]
    RA --> OS["Windows starts; BitLocker key released only if the measurements match"]
```

| Stage                   | Threat it stops                                                                                                                                      |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Secure Boot** (UEFI)  | Bootkits that replace or patch the bootloader: unsigned code is never executed                                                                       |
| **Trusted Boot**        | Rootkits that tamper with the kernel or boot drivers: Windows won't load a component whose signature fails and tries to repair it                    |
| **ELAM**                | Malicious boot-start drivers: anti-malware runs before third-party drivers and can stop bad ones from initialising                                   |
| **Measured Boot + TPM** | Stealthy tampering that slips past the checks: the measurements are recorded in hardware the malware can't rewrite, so a remote server can detect it |
| **Remote attestation**  | Compromised devices joining the network: untrusted machines are quarantined                                                                          |

Together with **BitLocker** (sealed to TPM measurements) and **HVCI/virtualisation-based security**, this means a rootkit or bootkit either can't load, is detected by anti-malware before it acts, or is reported by the TPM measurements.

## Question 4 [25 Marks]

### Question 4.a [4 Marks]

Explain your understanding of cloud computing vs cloud security.

### Answer 4.a

- **Cloud computing** is the on-demand delivery of computing resources (servers, storage, databases, networking, software) over the internet, self-service, elastic and paid for as used, in service models (IaaS, PaaS, SaaS) and deployment models (public, private, hybrid, community).
- **Cloud security** is the set of policies, controls, technologies and procedures that protect those cloud-hosted data, applications and infrastructure: identity and access management, encryption, network security, monitoring, compliance.
- The key difference is **responsibility**: under the **shared responsibility model**, the provider secures the cloud itself (data centres, hardware, hypervisor), and the customer secures what they put in the cloud (data, identities, configuration, and the OS and applications in IaaS). Cloud computing is the *service*; cloud security is how both parties *protect* it.

### Question 4.b [9 Marks]

Identify and explain THREE common cloud computing security risks.

### Answer 4.b

| Risk                                                   | Explanation                                                                                                                                                                                                                   | Mitigation                                                                                                                                       |
|--------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| **Misconfiguration**                                   | The most common cause of cloud breaches: public storage buckets, open security groups (SSH open to `0.0.0.0/0`), default settings, unencrypted databases. Cloud resources are created quickly, often by many teams.           | Cloud security posture management (CSPM) tools, infrastructure as code with policy checks, least-privilege defaults, regular audits.             |
| **Insecure identities and access (account hijacking)** | Stolen or weak credentials, leaked access keys in code repositories, over-privileged accounts, no MFA. An attacker with an admin key controls everything.                                                                     | MFA everywhere, least privilege IAM roles, short-lived credentials, secrets management, key rotation, monitoring of unusual logins.              |
| **Data breaches and data loss**                        | Sensitive data exposed through the risks above, insecure APIs or malicious insiders; data also lost through accidental deletion or ransomware; and data residency or compliance problems (GDPR) when stored in other regions. | Encryption at rest and in transit with customer-managed keys, classification, DLP, backups and versioning, choosing regions to meet regulations. |

(Other acceptable risks: insecure interfaces and APIs, insider threats, shared technology/multi-tenancy vulnerabilities, denial of service, vendor lock-in, lack of visibility.)

### Question 4.c [12 Marks]

Illustrate and explain how the AAA model works with the IAM framework in the cloud environment.

### Answer 4.c

**AAA** stands for:

- **Authentication:** proving who you are (password, MFA, certificates, federated SSO).
- **Authorization:** deciding what an authenticated identity may do (roles, policies, permissions).
- **Accounting (auditing):** recording what was done, by whom and when (logs, audit trails), for monitoring, billing and forensics.

**IAM (Identity and Access Management)** in the cloud is the framework that implements AAA: identities (users, groups, roles, service accounts), credentials, policies and logs. For example, in AWS: IAM users or federated identities through IAM Identity Center for authentication, IAM policies attached to roles for authorization, and CloudTrail for accounting. Azure uses Entra ID, Azure RBAC and Activity Logs.

```mermaid
sequenceDiagram
    participant U as User / application
    participant IdP as IAM: identity provider
    participant PE as IAM: policy engine
    participant R as Cloud resource (e.g. S3 bucket)
    participant L as Audit log (e.g. CloudTrail)
    U->>IdP: 1. Authenticate (password + MFA / SSO)
    IdP-->>U: temporary credentials / token
    U->>R: 2. Request: s3:GetObject reports/q1.pdf
    R->>PE: 3. Authorize: is this identity allowed this action on this resource?
    PE-->>R: allow (policy permits) or deny (default deny)
    R-->>U: object or AccessDenied
    R->>L: 4. Account: record who, what, when, from where, result
```

- Policies follow **default deny** and least privilege; temporary role credentials avoid long-lived keys.
- Accounting feeds monitoring and alerts (e.g. unusual API calls), compliance reports and incident investigation.

## Question 5 [25 Marks]

### Question 5.a [5 Marks]

Explain your understanding virtualization.

### Answer 5.a

**Virtualization** is creating software-based (virtual) versions of physical resources (servers, storage, networks) so that one physical machine can run several isolated **virtual machines**, each with its own operating system and applications, as if it were separate hardware. A **hypervisor** sits between the hardware and the VMs, sharing out CPU, memory, storage and network and keeping the VMs isolated. Type 1 (bare-metal) hypervisors run directly on the hardware (VMware ESXi, Hyper-V, KVM); type 2 (hosted) hypervisors run on top of a host OS (VirtualBox, VMware Workstation). It's the technology underneath cloud computing (IaaS).

### Question 5.b [8 Marks]

Identify and explain TWO benefits that virtualization provides to an organization.

### Answer 5.b

1. **Cost savings through server consolidation.** Physical servers typically run at 10 to 15% utilisation. Running many VMs on fewer hosts raises utilisation, and cuts spending on hardware, power, cooling, rack space and maintenance.
2. **Business continuity and faster recovery.** A VM is just files, so it can be snapshotted, backed up, replicated to another site and restarted elsewhere; live migration (vMotion) moves running VMs off failing hosts without downtime; disaster recovery becomes much quicker and cheaper.

(Others: rapid provisioning of new servers in minutes, isolation for testing and security, running legacy OSes, flexibility and scalability.)

### Question 5.c [12 Marks]

Identify and explain in the missing elements of the Virtualization Components marked X and Y in the diagram. Describe THREE challenges that virtualization can address.

```mermaid
block-beta
    columns 5
    VM1["Virtual Machine<br>Apps<br>OS<br>Virtual HSW"] VM2["Virtual Machine<br>Apps<br>OS<br>Virtual HSW"] VS["Virtual Storage"] X["X"] Y["Y"]
    VN["Virtual Network"]:3 X2[" "] Y2[" "]
    VMM["Virtual Machine Monitor (VMM)"]:5
    HV["Hypervisor"]:5
    HOST["Host (physical machine)"]:5
```

Notes on the diagram:

- On the paper, boxes X and Y are each one tall box, reaching from the top row down to the Virtual Machine Monitor, beside Virtual Storage and Virtual Network.
- The two Virtual Machine boxes each stack Apps, OS and Virtual HSW from top to bottom.

### Answer 5.c

The paper doesn't name X and Y. The components this standard diagram shows beside virtual storage and the virtual network, sitting on the VMM, are:

- **X: Virtual firewall / virtual security appliance.** Security controls implemented in software inside the virtual environment: filtering and inspecting traffic between VMs (east-west traffic), which a physical firewall at the edge never sees, plus virtual IDS/IPS and micro-segmentation.
- **Y: Virtualization management (management console / orchestration).** The central software (e.g. VMware vCenter, Hyper-V Manager, SCVMM) used to create, configure, monitor, migrate and secure VMs and allocate resources across hosts.

Three challenges virtualization can address:

1. **Under-used, sprawling hardware:** consolidation onto fewer hosts reduces cost, power and space.
2. **Downtime and disaster recovery:** snapshots, replication, high availability and live migration keep services running and allow fast recovery.
3. **Slow provisioning and inflexibility:** new servers from templates in minutes, resources resized on demand, and isolated environments for development, testing and security analysis (e.g. running suspicious malware in a sandboxed VM).

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

Requirements for this paper:

1. Print in Colour
