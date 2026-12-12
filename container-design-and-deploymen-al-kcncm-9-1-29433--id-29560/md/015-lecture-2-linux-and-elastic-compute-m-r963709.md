# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Lecture#2: Linux and Elastic Compute][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                       |                     |
| **Author**       | mgiblin                                               |                     |
| **Created**      | Sep 17, 2026 - 09:53:47                               |                     |
| **Modification** | Sep 17, 2026 - 09:53:47                               |                     |
|                  |                                                       |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=963709>
[o-link]: <../original/015-lecture-2-linux-and-elastic-compute-m-r963709.pdf>
[i-link]: <../md-png/015-lecture-2-linux-and-elastic-compute-m-r963709.md>

---

**Masters of Science in Software Design – Cloud Native**

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture #2 Cloud Compute: Linux and AWS EC2

*What does an application need from its compute environment to run reliably?*

---

## Learning Outcomes

- **Explain** the role of Linux in cloud compute environments.
- **Provision and securely access** a Linux virtual machine using AWS EC2.
- **Configure** a Linux host to support application deployment.
- **Use Linux processes, files, permissions and networking concepts** to investigate application behaviour.
- **Diagnose common deployment and connectivity problems** using appropriate Linux and AWS tools.

---

## From Lecture 1: VM → Cloud VM

```mermaid
flowchart LR
    VM["💻 <b>VIRTUAL MACHINE</b><br/>Virtual CPU<br/>Virtual memory<br/>Virtual disk<br/>Guest operating system"]
    EC2["🟧 <b>AWS EC2</b><br/>AWS provisions and<br/>operates the physical<br/>infrastructure and<br/>virtualisation layer."]
    YOU["🧑‍💻 <b>YOU MANAGE</b><br/>Operating system<br/>Applications<br/>Configuration<br/>Access"]
    VM ==> EC2 ==> YOU

    classDef vm fill:#f1f5f9,stroke:#64748b,color:#0f172a,stroke-width:2px
    classDef ec2 fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef you fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class VM vm
    class EC2 ec2
    class YOU you
```

---

## Where Does an EC2 Instance Live?

```mermaid
flowchart LR
    subgraph R["🌍 AWS REGION — Geographic area"]
        subgraph AZ["🏢 AVAILABILITY ZONE — Isolated location within a region"]
            subgraph VPC["🔒 VPC — Your virtual network"]
                subgraph SN["SUBNET — Network segment"]
                    EC2["🟧 <b>EC2 INSTANCE</b><br/>Virtual server"]
                end
            end
        end
    end

    classDef ec2 fill:#ea580c,stroke:#9a3412,color:#ffffff,stroke-width:2px
    class EC2 ec2
    style R fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f
    style AZ fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#1e3a8a
    style VPC fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d
    style SN fill:#f1f5f9,stroke:#64748b,stroke-width:2px,color:#0f172a
```

**We will use these concepts operationally — not build a full networking course.**

---

## Anatomy of an EC2 Instance

```mermaid
flowchart TB
    EC2(("🟧<br/><b>EC2<br/>instance</b>"))
    AMI["💿 <b>AMI</b><br/>Starting OS/software image"]
    IT["⚙️ <b>Instance type</b><br/>CPU + memory capacity"]
    EBS["🗄️ <b>EBS storage</b><br/>Persistent block storage"]
    NI["🔌 <b>Network interface</b><br/>Connectivity + IP addresses"]
    SG["🛡️ <b>Security Group</b><br/>Allowed network traffic"]
    KP["🔑 <b>Key pair</b><br/>SSH authentication"]
    AMI & IT & EBS --- EC2 --- NI & SG & KP

    classDef ec2 fill:#ea580c,stroke:#9a3412,color:#ffffff,stroke-width:3px
    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef d fill:#f1f5f9,stroke:#64748b,color:#0f172a
    classDef e fill:#ffe4e6,stroke:#e11d48,color:#881337
    classDef f fill:#e0e7ff,stroke:#4f46e5,color:#312e81
    class EC2 ec2
    class AMI a
    class IT b
    class EBS c
    class NI d
    class SG e
    class KP f
```

---

## AMI vs EC2 Instance

```mermaid
flowchart LR
    AMI["💿 <b>AMI — TEMPLATE</b><br/>Defines a starting software<br/>configuration.<br/><br/>Typically includes an operating<br/>system and may include<br/>pre-installed software."]
    I1["🟧 <b>INSTANCE — RUNNING SERVER</b><br/>A launched virtual server<br/>created from an AMI."]
    I2["🟧 Instance 2"]
    I3["🟧 Instance 3"]
    AMI == "launch" ==> I1
    AMI -. "Multiple instances can be<br/>launched from the same AMI." .-> I2 & I3

    classDef ami fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef inst fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef more fill:#f0fdf4,stroke:#86efac,color:#166534,stroke-dasharray:4 3
    class AMI ami
    class I1 inst
    class I2,I3 more
```

**Template → launch → running compute**

---

## Instance Type Is an Engineering Decision

| 🔻 **TOO SMALL** | ✅ **APPROPRIATE** | 🔺 **TOO LARGE** |
|---|---|---|
| Low cost | Capacity matches workload | Plenty of capacity |
| **But:** CPU/memory pressure, Poor response time, Instability under load | **Observe:** CPU, Memory, Latency, Throughput | **But:** Idle resources, Higher cost, Potential waste |

**Later: how do we change capacity automatically as demand changes?**

---

## Public vs Private Connectivity

```mermaid
flowchart LR
    NET(["🌐 <b>INTERNET</b><br/>External client"])
    subgraph VPC["VPC"]
        direction LR
        PUB["<b>PUBLIC-FACING RESOURCE</b><br/>May have a public route/address<br/><br/>Only expose what must be reachable."]
        PRI["<b>PRIVATE RESOURCE</b><br/>Communicates inside the VPC<br/><br/>Does not necessarily need<br/>Internet exposure."]
        PUB <--> PRI
    end
    NET <--> PUB
    NET x-. "no route" .-x PRI

    classDef net fill:#f1f5f9,stroke:#64748b,color:#0f172a,stroke-width:2px
    classDef pub fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef pri fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class NET net
    class PUB pub
    class PRI pri
    style VPC fill:#fafafa,stroke:#94a3b8,stroke-dasharray:6 4
```

**Design question: which components actually need to be reachable from the Internet?**

---

## Security Groups — Allow Only What Is Needed

| Rule            | Port               | Source                      | Purpose                |
|-----------------|--------------------|-----------------------------|------------------------|
| **SSH**         | TCP 22             | Your trusted IP/network     | Administrative access  |
| **APPLICATION** | TCP 8080 (example) | Appropriate clients / tier  | Application traffic    |
| **DATABASE**    | TCP 3306 (example) | Application tier only       | Database traffic       |

```mermaid
flowchart LR
    ADMIN["🧑‍💻 Your trusted<br/>IP/network"] -- "SSH · TCP 22" --> APP
    CLIENT["🌐 Clients"] -- "TCP 8080" --> APP["⚙️ Application tier"]
    APP -- "TCP 3306" --> DB[("🗄️ Database")]

    classDef admin fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef client fill:#f1f5f9,stroke:#64748b,color:#0f172a
    classDef app fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef db fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class ADMIN admin
    class CLIENT client
    class APP app
    class DB db
```

**Would you allow SSH from everywhere? Why or why not?**

---

## Secure Remote Access with SSH

```bash
ssh -i my-key.pem ec2-user@<public-ip>
```

```text
Authentication: key pair
Transport: encrypted SSH connection
Access: controlled by network rules + operating-system permissions
```

**Two layers must permit access: AWS networking + Linux authentication.**

---

## What is Linux?

- Linux is like any operating system (OS). More specifically, it is the software on the computer that allows the applications on the computer to access and use the computer’s hardware
- The OS relays instructions from the application to the computers processor (for example). After the processor performs its task, it sends the results back to the application via the operating system.
- Linux is free and has many different popular distributions. Some of the most widely used are: Ubuntu, Centos, RedHat, Debian.
- In general, each distribution is specialized towards a different task. Some examples are below
  - Ubuntu for users looking for a flexible work/home operating system. Also has a server version without GUI
  - Alpine Linux is a highly minimized distribution build for performance. Only 4-5MB in size. Tiny.
  - Lubuntu is a much-reduced version of Ubuntu with a very light gui

---

## What Linux Provides to Our Application

```mermaid
flowchart TB
    A["<b>APPLICATION</b> — Java microservice / server process"]
    S["<b>SHELL + UTILITIES</b> — Commands, scripts, package tools"]
    F["<b>FILES • USERS • NETWORK • SERVICES</b> — Operating environment"]
    K["<b>KERNEL</b> — Processes, memory, devices, networking"]
    H["<b>VIRTUAL HARDWARE</b> — EC2 instance resources"]
    A --- S --- F --- K --- H

    classDef a fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef s fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef f fill:#f1f5f9,stroke:#64748b,color:#0f172a,stroke-width:2px
    classDef k fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef h fill:#ffe4e6,stroke:#e11d48,color:#881337,stroke-width:2px
    class A a
    class S s
    class F f
    class K k
    class H h
```

---

## Linux Filesystem — What We Actually Need

| Directory | What it holds                     |
|-----------|-----------------------------------|
| `/`       | Root of the filesystem            |
| `/home`   | User files                        |
| `/etc`    | System/application configuration  |
| `/var`    | Logs and changing data            |
| `/tmp`    | Temporary files                   |
| `/opt`    | Optional/application software     |

---

## Linux File System

```mermaid
flowchart TB
    ROOT["/"]
    ROOT --> BIN["bin"] & BOOT["boot"] & DEV["dev"] & ETC["etc"] & HOME["home"] & RT["root"] & VAR["var"]
    BOOT --> GRUB["grub2"]
    ETC --> SKEL["skel"] & DNF["dnf"]
    HOME --> NEO["neo"]
    NEO --> VID["Videos"] & MUS["Music"]
    VAR --> SPOOL["spool"] & LOG["log"]
    SPOOL --> MAIL["mail"]

    classDef mount fill:#a8a283,stroke:#57534e,color:#ffffff,stroke-width:2px
    classDef dir fill:#0ea5e9,stroke:#0369a1,color:#ffffff
    class ROOT,BOOT,VAR mount
    class BIN,DEV,ETC,HOME,RT,GRUB,SKEL,DNF,NEO,VID,MUS,SPOOL,LOG,MAIL dir
```

The grey directories (`/`, `boot` and `var`) are mount points: the slide links them to the disk partitions `sda1`, `sda2` and `sda3`.

```console
[ec2-user@ip-172-31-90-34 ~]$ pwd
/home/ec2-user
[ec2-user@ip-172-31-90-34 ~]$ cd /
[ec2-user@ip-172-31-90-34 /]$ pwd
/
[ec2-user@ip-172-31-90-34 /]$ ls
bin  boot  dev  etc  home  lib  lib64  local  media  mnt  opt  proc  root  run  sbin  srv  sys  tmp  usr  var
[ec2-user@ip-172-31-90-34 /]$ cd /home/ec2-user/
[ec2-user@ip-172-31-90-34 ~]$ ls
[ec2-user@ip-172-31-90-34 ~]$
```

---

## Users, Permissions and sudo

```mermaid
flowchart LR
    U["👤 <b>USER</b><br/>Owns files and processes<br/><br/>Operate as a normal<br/>user where possible."]
    P["🔐 <b>PERMISSIONS</b><br/>Read • write • execute<br/><br/>Control who can access<br/>files and run operations."]
    S["⚡ <b>sudo</b><br/>Temporarily perform<br/>privileged operations.<br/><br/>Avoid routinely<br/>operating as root."]
    U --> P --> S

    classDef u fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef s fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class U u
    class P p
    class S s
```

**Security principle: least privilege.**

---

## Processes — This Matters Later

| ⚙️ **PROCESS** | 1️⃣ **PID 1** | 🧰 **TOOLS** |
|---|---|---|
| A running instance of a program.<br/><br/>Each process has a PID. | The first userspace process in the system.<br/><br/>Remember this concept — it matters again with containers. | `ps`<br/>`top`<br/>`kill`<br/>`systemctl` |

---

## Services: Is the Application Actually Running?

```bash
systemctl status myservice
journalctl -u myservice
```

Questions:

- Did the service start?
- Did it crash?
- What did it log?

---

## Installing Software — Package Management

**PACKAGE MANAGER**

- Downloads software from configured repositories
- Resolves dependencies
- Tracks installed packages and updates

```bash
sudo apt update
sudo apt install <package>
sudo apt upgrade
```

Use the package manager appropriate to the Linux distribution.

---

## Essential Linux Toolkit

| Area            | Commands                          |
|-----------------|-----------------------------------|
| **NAVIGATE**    | `pwd` `ls` `cd`                   |
| **FILES**       | `cat` `less` `cp` `mv` `rm`       |
| **SEARCH**      | `grep` `find`                     |
| **PERMISSIONS** | `chmod` `chown` `sudo`            |
| **PROCESSES**   | `ps` `top` `kill`                 |
| **SERVICES**    | `systemctl` `journalctl`          |
| **NETWORK**     | `ip` `ss` `curl`                  |
| **SOFTWARE**    | `apt`                             |

**Learn these by using them — not by memorising a command list.**

---

## Pipes and Redirection

```bash
cat application.log | grep ERROR

echo "PORT=8080" > app.env

echo "another line" >> app.env
```

**Compose small commands to inspect and transform information.**

---

## Networking Diagnostics

| Tool   | Question it answers                                                                  |
|--------|--------------------------------------------------------------------------------------|
| `ip`   | What network interfaces and addresses does this host have?                           |
| `ss`   | Which ports are listening? Which process is bound to them?                           |
| `curl` | Can I reach the application? Test locally before testing remotely.                   |

**Local success + remote failure usually points you toward networking or access controls.**

---

## Bash — From Commands to Automation

```bash
#!/bin/bash
sudo apt update
sudo apt install -y <package>
# configure application
# start service
```

**If we repeat a manual configuration, ask whether it should be automated.**

---

## Troubleshooting Workflow

The application is not reachable.

```mermaid
flowchart TB
    S1["<b>1</b> · Is the instance reachable?"]
    S2["<b>2</b> · Is the application process running?"]
    S3["<b>3</b> · Is it listening on the expected port?"]
    S4["<b>4</b> · Does curl work locally?"]
    S5["<b>5</b> · Do AWS network rules permit remote access?"]
    S1 --> S2 --> S3 --> S4 --> S5

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#e0e7ff,stroke:#4f46e5,color:#312e81,stroke-width:2px
    classDef c fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef d fill:#fae8ff,stroke:#c026d3,color:#701a75,stroke-width:2px
    classDef e fill:#ffe4e6,stroke:#e11d48,color:#881337,stroke-width:2px
    class S1 a
    class S2 b
    class S3 c
    class S4 d
    class S5 e
```

---

## Scenario: Browser Says “Connection Timed Out”

- The application never started.
- The application crashed after startup.
- It is listening on the wrong port.
- It is bound only to localhost.
- The Security Group blocks the port.
- You are using the wrong address or route.

**What evidence would distinguish between these possibilities?**

---

## Design Challenge — Configure the Host

> [!NOTE]
> **MICROSERVICE REQUIREMENTS**
> Java service · Moderate CPU demand · ~2 GB memory expected · Internet-facing API · Listens on TCP 8080 · Requires remote administration

- What AMI would you choose?
- What instance capacity is appropriate?
- What storage is required?
- What network access is necessary?
- What should the Security Group allow?
- Which choices affect cost, security and performance?

---

## Practical Challenge

```mermaid
flowchart LR
    P["🚀 <b>PROVISION</b><br/>Launch a Linux EC2 instance<br/>Choose an appropriate AMI/type<br/>Configure access"]
    O["🛠️ <b>OPERATE</b><br/>Connect with SSH<br/>Navigate Linux<br/>Install software<br/>Inspect processes/services"]
    V["✅ <b>VERIFY</b><br/>Check network state<br/>Test with curl<br/>Collect evidence that<br/>the host is ready"]
    P ==> O ==> V

    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef o fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef v fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class P p
    class O o
    class V v
```

**Goal: a repeatable, secure compute environment ready for application deployment.**

---

## Key Takeaways

- EC2 gives us virtual compute; we still make important operating-system, network, security and capacity decisions.
- Linux provides the processes, filesystem, permissions, services and networking environment in which our application runs.
- Secure access and least privilege matter from the beginning.
- Troubleshooting should isolate the problem using evidence from the application, operating system and cloud network layers.
- Repeatable configuration is the first step toward automation.

**Next: Deploying and Testing a Cloud Microservice**
