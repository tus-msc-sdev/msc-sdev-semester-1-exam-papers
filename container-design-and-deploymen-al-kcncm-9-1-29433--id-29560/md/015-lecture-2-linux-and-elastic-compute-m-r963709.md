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

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture #2 Cloud Compute: Linux and AWS EC2

*What does an application need from its compute environment to run reliably?*

![ref1]

Learning Outcomes

- **Explain** the role of Linux in cloud compute environments.
- **Provision and securely access** a Linux virtual machine using AWS EC2.
- **Configure** a Linux host to support application deployment.
- **Use Linux processes, files, permissions and networking concepts** to investigate application behaviour.
- **Diagnose common deployment and connectivity problems** using appropriate Linux and AWS tools.

From Lecture 1: VM → Cloud VM

**VIRTUAL MACHINE ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.003.png)**Virtual CPU

Virtual memory Virtual disk

Guest operating system

**AWS EC2**

infrastructure and ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.004.png)

virtualisation layer.

**YOU MANAGE**

Configuration![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.005.png)

Access

Where Does an EC2 Instance Live?![ref2]

**AWS REGION ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.007.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.008.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.009.png)**Geographic area

**AVAILABILITY ZONE**

Isolated ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.010.png)location within a region

**VPC**

Your virtual ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.011.png)network

**SUBNET** Network segment

**EC2 INSTANCE** Virtual server

**We will use these concepts operationally — not build a full networking course.**

Anatomy of an EC2 Instance

Container Design & Deployment • Lecture 2

**AMI![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.012.png)**

Starting OS/software image

**Network interface ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.013.png)**Connectivity + IP addresses

**Instance type**

CPU + memory capacity![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.014.png)

**Security Group ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.015.png)**Allowed network traffic

**EBS storage** Persistent block storage

**Key pair![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.016.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.017.png)**

SSH authentication

Container Design & Deployment • Lecture 2

AMI vs EC2 Instance


**AMI — TEMPLATE ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.018.png)**Defines a starting software configuration.

Typically includes an operating system and may include pre- installed software.

**INSTANCE — RUNNING SERVER**

A launched virtual server created ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.019.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.020.png) from an AMI.

Multiple instances can be launched from the same AMI.


**Template → launch → running compute**


Instance Type Is an Engineering Decision

**TOO SMALL ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.021.png)**Low cost

But:

CPU/memory pressure Poor response time Instability under load

**APPROPRIATE** Capacity matches workload

Observe: CPU Memory ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.022.png)Latency Throughput

**TOO LARGE** Plenty of capacity

But:![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.023.png)

Idle resources Higher cost Potential waste

**Later: how do we change capacity automatically as demand changes?**

Public vs Private Connectivity

**PUBLIC-FACING RESOURCE PRIVATE RESOURCE![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.024.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.025.png)**

May have a public  Communicates inside the **INTERNET** route/address VPC

External client

Only expose what must be  Does not necessarily need reachable. Internet exposure.

**Design question: which components actually need to be reachable from the Internet?**

Security Groups — Allow Only What Is Needed

**SSH![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.026.png)**

TCP 22

Source:

Your trusted IP/network

Purpose: Administrative access

**APPLICATION**

TCP 8080 (example)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.027.png)

Source:

Appropriate clients / tier

Purpose: Application traffic

**DATABASE**

TCP 3306 (example)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.028.png)

Source: Application tier only

Purpose: Database traffic

**Would you allow SSH from everywhere? Why or why not?**

Secure Remote Access with SSH

ssh -i my-key.pem ec2-user@<public-ip>![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.029.png)

Authentication: key pair

Transport: encrypted SSH connection

Access: controlled by network rules + operating-system permissions

**Two layers must permit access: AWS networking + Linux authentication.**

What is Linux?

- Linux is like any operating system (OS). More specifically, it is the software on the computer that allows the applications on the computer to access and use the computer’s hardware 
- The OS relays instructions from the application to the computers processor (for example). After the processor performs its task, it sends the results back to the application via the operating system. 
- Linux is free and has many different popular distributions. Some of the most widely used are: Ubuntu, Centos, RedHat, Debian. 
- In general, each distribution is specialized towards a different task. Some examples are below 
  - Ubuntu for users looking for a flexible work/home operating system. Also has a server version without GUI 
  - Alpine Linux is a highly minimized distribution build for performance. Only 4-5MB in size. Tiny. 
  - Lubuntu is a much-reduced version of Ubuntu with a very light gui

What Linux Provides to Our Application

**APPLICATION — Java microservice / server process ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.030.png)SHELL + UTILITIES — Commands, scripts, package tools![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.031.png)**

**FILES • USERS • NETWORK • SERVICES — Operating environment ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.032.png)KERNEL — Processes, memory, devices, networking![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.033.png)**

**VIRTUAL HARDWARE — EC2 instance resources![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.034.png)**

Linux Filesystem — What We Actually Need

**/home ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.035.png)**User files

**/tmp ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.036.png)**Temporary files

**/etc** System/application configuration

**/opt ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.037.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.038.png)**Optional/application software

**/var**

Logs and changing data![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.039.png)

**/![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.040.png)**

Root of the filesystem

Linux File System 

![](images/lecture-2-linux-and-elastic-m-r963709/image-001.png)

![](images/lecture-2-linux-and-elastic-m-r963709/image-002.jpeg)

Users, Permissions and sudo

**USER![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.043.png)**

Owns files and processes

Operate as a normal user where possible.

**PERMISSIONS**

Read • write • execute![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.044.png)

Control who can access files and run operations.

**sudo**

Temporarily perform ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.045.png)privileged operations.

Avoid routinely operating as root.

**Security principle: least privilege.**

Processes — This Matters Later

**PROCESS![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.046.png)**

A running instance of a program.

Each process has a PID.

**PID 1**

The first userspace process![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.047.png) in the system.

Remember this concept — it matters again with containers.

**TOOLS** ps

top![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.048.png)

kill systemctl

Services: Is the Application Actually Running?

systemctl status myservice![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.049.png)

journalctl -u myservice

Questions:

- Did the service start?
- Did it crash?
- What did it log?

Installing Software — Package Management

**PACKAGE MANAGER ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.050.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.051.png)**

Downloads software from configured  sudo apt update repositories sudo apt install <package>

sudo apt upgrade

Resolves dependencies

Tracks installed packages and updates

Use the package manager appropriate to the Linux distribution.

Essential Linux Toolkit

**NAVIGATE ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.052.png)**pwd ls  cd

**PROCESSES ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.053.png)**ps top  kill

**FILES**

cat  less  cp mv  ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.054.png)rm

**SERVICES ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.055.png)**systemctl journalctl

**SEARCH** grep find

**NETWORK ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.056.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.057.png)**ip ss curl

**PERMISSIONS** chmod chown sudo

**SOFTWARE ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.058.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.059.png)**apt

**Learn these by using them — not by memorising a command list.**

Pipes and Redirection

cat application.log | grep ERROR![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.060.png)

echo "PORT=8080" > app.env

echo "another line" >> app.env

**Compose small commands to inspect and transform information.**

Networking Diagnostics

**ip![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.061.png)**

What network interfaces and addresses does this host have?

**ss**

Which ports are ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.062.png)listening?

Which process is bound to them?

**curl**

Can I reach the ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.063.png)application?

Test locally before testing remotely.

**Local success + remote failure usually points you toward networking or access controls.**

Bash — From Commands to Automation

#!/bin/bash![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.064.png)

sudo apt update

sudo apt install -y <package>

- configure application
- start service

**If we repeat a manual configuration, ask whether it should be automated.**

Troubleshooting Workflow

The application is not reachable.

**1 Is the instance reachable?![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.065.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.066.png)**

**2 Is the application process running?**

**3 Is it listening on the expected port?**

**4 Does curl work locally?**

**5 Do AWS network rules permit remote access?**

Container Design & Deployment • Lecture 2

Scenario: Browser Says “Connection Timed Out”

- The application never started.
- The application crashed after startup.
- It is listening on the wrong port.
- It is bound only to localhost.
- The Security Group blocks the port.
- You are using the wrong address or route.

**What evidence would distinguish between these possibilities?**


Design Challenge — Configure the Host

**MICROSERVICE REQUIREMENTS ![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.067.png)**Java service

Moderate CPU demand

~2 GB memory expected Internet-facing API

Listens on TCP 8080

Requires remote administration

- What AMI would you choose?
- What instance capacity is appropriate?
- What storage is required?
- What network access is necessary?
- What should the Security Group allow?
- Which choices affect cost, security and performance?

Practical Challenge

**PROVISION![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.068.png)![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.069.png)**

Launch a Linux EC2 instance

Choose an appropriate AMI/type

Configure access

**OPERATE** Connect with SSH Navigate Linux Install software Inspect processes/services

**VERIFY**

Check network state Test![](Aspose.Words.ceae9673-8e92-474a-bdbf-c23fb289dcf2.070.png) with curl

Collect evidence that the host is ready

**Goal: a repeatable, secure compute environment ready for application deployment.**

Key Takeaways

- EC2 gives us virtual compute; we still make important operating-system, network, security and capacity decisions.
- Linux provides the processes, filesystem, permissions, services and networking environment in which our application runs.
- Secure access and least privilege matter from the beginning.
- Troubleshooting should isolate the problem using evidence from the application, operating system and cloud network layers.
- Repeatable configuration is the first step toward automation.

**Next: Deploying and Testing a Cloud Microservice**

---
