# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Lecture#1 Cloud Native Foundations][o-link] | [![moodle]][m-link] |
|------------------|-----------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                     |                     |
| **Author**       | mgiblin                                             |                     |
| **Created**      | Sep 15, 2026 - 19:49:46                             |                     |
| **Modification** | Sep 15, 2026 - 19:49:46                             |                     |
|                  |                                                     |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=961857>
[o-link]: <../original/014-lecture-1-cloud-native-foundations-m-r961857.pdf>
[i-link]: <../md-png/014-lecture-1-cloud-native-foundations-m-r961857.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture #1 Introduction to Cloud Fundamentals

***How did we get from physical servers to cloud-native applications?***

---

## Learning Outcomes

- Explain the fundamental characteristics and service models of cloud computing.
- Analyse how virtualisation enabled modern cloud infrastructure.
- Compare physical machines, virtual machines and containers in terms of architecture, isolation, portability and resource utilisation.
- Explain the principles of cloud-native application design and the roles of containers, automation and orchestration.
- Evaluate when virtual machines or containers may be appropriate for a given workload.

---

☁️ Our Own Cloud  

No Capital  
Low Maintenance  

AWS  
AZURE  
GCP  
Oracle  
IBM  
Alibaba  

---

## The Problem

Imagine it is 2005...

```mermaid
flowchart TD
    A["Normal demand<br/>1,000 users"]
    B["Peak demand<br/>10,000 users"]
    C["Peak frequency<br/>~5% of the year"]
```

**How much capacity should we buy?**  
Buy for average → struggle at peak | Buy for peak → idle capacity  

---

## From Hardware Purchase to Compute Rental

**Traditional infrastructure**  
Purchase servers  
Provision for expected peak  
Capital expenditure (CapEx)  
Long procurement cycles

**Cloud model**  
Rent computing capacity  
Provision on demand  
Operational expenditure (OpEx)  
Elastic capacity  

**What if computing capacity could be treated as a utility?**

---

## Cloud Computing - Core Characteristics

```mermaid
flowchart TD
    A["<b>On-demand</b><br/>Provision resources when needed"]
    B["<b>Elastic</b><br/>Increase or decrease capacity."]
    C["<b>Measured</b><br/>Usage can be monitored and charged."]
```

```mermaid
flowchart TD
    D["<b>Network accessible</b><br/>Resources are available over networks."]
    E["<b>Resource pooled</b><br/>Infrastructure is shared efficiently."]
```

---

## Introducing Cloud

![Description](images/lecture-1-cloud-native-m-r961857/connected-cloud.jpeg)

Cloud Computing software and hardware modules

---

## Service Models — Who Manages What?

```mermaid
flowchart TD
  A["<b>On-Prem</b><br/>You manage everything  "]
  B["<b>IaaS</b><br/>Provider: hardware + virtualisation<br/>You: OS upward"]
  C["<b>PaaS</b><br/>Provider: platform + runtime<br/>You: application + data"]
  D["<b>SaaS</b><br/>Provider manages the service"]
```

**Engineering trade-off: control ↔ operational responsibility**  

---

![Description](images/lecture-1-cloud-native-m-r961857/introducing-cloud.jpeg)

Cloud Classifications – Reference Architecture

---

## From Physical Servers to Virtualisation

Container Design & Deployment • Lecture 1

**PHYSICAL SERVER ![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.019.png)**CPU

Memory

Storage

Network

Hardware is the computing resource.

**HYPERVISOR** Abstracts physical hardware

Allows multiple ![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.020.png)![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.021.png)isolated virtual machines to share one host.

**VIRTUAL**  

**MACHINES![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.022.png)**

VM 3

Each has its own guest OS.

---

## Physical Machine

- In computing, the term physical machine refers to computer hardware.
- This is some kind of computing device with a processor, memory and some form of disk storage space.
- When we refer to a physical machine, we usually mean a server or a laptop or a desktop PC. But is can also refer to many devices e.g. Raspberry PI, Arduino or mobile devices.

![Description](images/lecture-1-cloud-native-m-r961857/image-001.png) ![Description](images/lecture-1-cloud-native-m-r961857/image-002.png)

---

## Virtual Machine Architecture

![Description](images/lecture-1-cloud-native-m-r961857/image-003.jpeg)

---

## Types of virtual machine

- There are two types of virtual machines:
  - System Virtual Machines (also termed full virtualization  VMs or hardware virtual machine) provide a substitute for a real machine. They provide functionality needed to execute entire operating systems (OS). E.g VMWare, VirtualBox
  - Process Virtual Machines or Application virtual machine provides a platform independent programming environment that abstracts away details of the underlying hardware from software or application runtime. E.g. JVM or .NET Framework
- In this course we will be referring to “System Virtual Machines” unless otherwise stated.

---

## Virtual Machines 2: Hypervisors

- Virtual machines run on pieces of virtualization software called hypervisors. There are two types of hypervisors.
  - Type 1: Runs directly on the physical machine hardware. Also called a bare- metal hypervisor. Considered more efficient than type 2 hypervisors and more secure. E.g. Hyper-V, VMWare
  - Type 2: Typically installed on top of an existing OS, and its is called a hosted hypervisor because it relies on the host machines pre-existing OS to manage calls to the hardware E.g. Virtualbox

![Description](images/lecture-1-cloud-native-m-r961857/image-004.jpeg)

---

## Three Revolutions

**CLOUD![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.027.png)**

Where applications run

Shared, on-demand, measured computing

**DEVOPS**  

How applications are ![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.028.png)delivered and operated

Collaboration • automation • measurement

**CONTAINERS** How applications are packaged

Portable • repeatable • ![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.029.png)lightweight

**Together → CLOUD NATIVE**  

---

## Motivations for cloud native applications

- High availability with auto scaling
- Resilient platform/automatic failover on the cloud
- High performance
- Zero downtime
- Reduce capital and operational costs
- Flexibility to achieve modern polyglot applications development technologies
- Managing heterogeneous workloads
- Improve developer productivity
- Enhance operator/DevOps productivity
- Deliver applications and features faster in market to compete
- Automate urgent hardware capacity needs with infrastructure
- Software and hardware quick updates and patching without outage
- Advance security to avoid threats on application and infrastructure
- Reduce hardware and software costs
- Distribute workload on multi and hybrid clusters and manage through a single pane of glass

---

## Virtual Machines Advantages and Disadvantages

- VM advantages
  - Multiple OS environments can exist simultaneously on the same machine, isolated from each other.
  - Virtual machine can offer an instruction set architecture that differs from real computers.
  - Easy maintenance, application provisioning, availability and convenient recovery.
- VM Disadvantages:
  - Applications that rely of VMs crash if the underlying VM has issues.
  - Customers receiving a delivered application must run the same environment as the VM in which the application was developed/tested.
  - Dynamic resizing VM resources can be difficult and often result in downtime.
  - Typically VMs are not designed for the optimization of use of disk space and other related resources.

---

## Cloud Native ≠ “Runs in the Cloud”

**Cloud-native systems are designed to exploit cloud capabilities.**

**AUTOMATABLE ![ref1]![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.031.png)![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.032.png)**Repeatable delivery and operations

**SCALABLE** Respond to changing demand

**RESILIENT** Recover from failure

**OBSERVABLE ![ref1]![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.033.png)**Understand system behaviour

**RAPIDLY DEPLOYABLE** Change safely and frequently

---

## The Monolith

![Description](images/lecture-1-cloud-native-m-r961857/image-005.jpeg)

---

![Description](images/lecture-1-cloud-native-m-r961857/image-006.jpeg)

---

## The SOA (Service Oriented Architecture)

![Description](images/lecture-1-cloud-native-m-r961857/image-007.jpeg)

---

![Description](images/lecture-1-cloud-native-m-r961857/image-008.png)

---

## Microservices architecture

![Description](images/lecture-1-cloud-native-m-r961857/image-009.jpeg)

---

![Description](images/lecture-1-cloud-native-m-r961857/image-010.png)

---

![Description](images/lecture-1-cloud-native-m-r961857/image-011.jpeg)

---

## Monolithic vs SOA vs Microservices

![Description](images/lecture-1-cloud-native-m-r961857/image-012.jpeg)

---

![Description](images/lecture-1-cloud-native-m-r961857/image-013.jpeg)

---

## Monolithic vs Microservices

**Monolith**  

Single deployment unit  
Simpler deployment  
Simple local communication  
Easier transactions  
Scale whole application  
Easier initial operations  

**Microservices**  

Multiple independent deployment units  
More complex deployment  
Network communication  
Distributed data challenges  
Scale services independently  
Greater operational complexity  

---

## Definition of a Microservice

![Description](images/lecture-1-cloud-native-m-r961857/image-014.jpeg)

>"Microservices is an approach to developing a single application as a suite of small services, each running in its own process and communicating
with lightweight mechanisms, built around business capabilities and independently deployable by fully automated deployment machinery."

- From Article by James Lewis and Martin Fowler's

---

## Why Microservices Fit Cloud Native

![Description](images/lecture-1-cloud-native-m-r961857/image-015.jpeg)

**But these benefits come at a cost: distributed systems complexity.**  

---

## CI/CD Pipelines

![Description](images/lecture-1-cloud-native-m-r961857/image-016.png)

---

## DevOps and the Delivery Loop

```mermaid
flowchart LR
    A["CODE"]
    B["BUILD"]
    C[" TEST"]
    D[" PACKAGE"]
    E[" DEPLOY"]
    F["OBSERVE"]
    A-->B-->C-->D-->E-->F
```

**Culture • Automation • Measurement • Sharing**  
Automate everything that can reasonably be automated.

---

## Containers 1

- Containers are often lumped together with Virtual Machines under the virtualization heading. Although they solve many of the same problems that VMs do, they are quite different.
  - Containers sit on top of a physical server and its host OS — typically Linux or Windows. Each container shares the host OS kernel and, usually, the binaries and libraries, too.
  - Sharing OS resources such as libraries significantly reduces the need to reproduce the operating system code, and means that a server can run multiple workloads with a single operating system installation.
  - Containers are thus exceptionally light — they are only megabytes in size and take just seconds to start.
  - Compared to containers, VMs take minutes to run and are an order of magnitude larger than an equivalent container

---

## Containers 2: Architecture

![Description](images/lecture-1-cloud-native-m-r961857/image-017.jpeg)

Containers 3: VM Comparison

![Description](images/lecture-1-cloud-native-m-r961857/image-018.jpeg)

Virtual Machines vs Containers

**VIRTUAL MACHINE ![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.055.png)**Application

Dependencies

Guest OS

---

## Virtualises hardware Strong isolation

Larger deployment unit Slower startup

**CONTAINER** Application Dependencies

Shared host kernel![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.056.png)

OS-level isolation Smaller deployment unit Fast startup

High workload density

**Different abstraction. Different trade-offs.**

---

## Design Question — VM or Container?

**WORKLOAD A![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.057.png)**

Legacy application Requires a specific OS Strong isolation requirement Changes infrequently

**WORKLOAD B**

Small REST service![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.058.png)

Deploys several times per day Must scale rapidly Linux-based

**Which would you choose — and why?**

---

## What Containers Solve — and What They Don't

**CONTAINERS HELP WITH ![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.059.png)**Portable packaging Repeatable environments Fast startup

Higher density CI/CD-friendly deployment

**BUT THEY DON'T AUTOMATICALLY PROVIDE** High availability

Multi-host scheduling![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.060.png)

Load balancing

Self-healing

Cluster-wide scaling

---

## Architecture Is a Trade-off

**MONOLITH![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.061.png)**

Single deployable unit Simpler local development Simpler transactions

As systems grow:

Coupling can increase Independent scaling is difficult

**MICROSERVICES** Independently deployable services

Independent scaling Team![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.062.png) autonomy

But introduces:

Network and distributed failures Observability and data complexity

**Modern ≠ automatically better. Choose for the problem.**

---

## Containers Create a New Problem

**3 containers → easy        30 → manageable?        3,000 across 100 machines → ?**

- Which machine should run each container?
- What happens when a host fails?
- How do we scale services?
- How do services find each other?
- How do we roll out a new version safely?

**→ Container Orchestration**  

---

## Architecture Challenge — 5 Minutes

**ONLINE TICKETING SYSTEM ![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.063.png)**Normal demand:

500 requests/minute

Tickets go on sale: 50,000 requests/minute

- What problems do you anticipate?
- What infrastructure capabilities would you want?
- What should happen when demand returns to normal?
- What evidence would tell you the system is healthy?

---

## The Journey

**PHYSICAL VIRTUAL ![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.064.png)![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.065.png)![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.066.png)![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.067.png)![Description](image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.068.png)**

**CLOUD CONTAINERS ORCHESTRATION MACHINES MACHINES**  

**Each technology solves some problems — and creates new ones.**

The engineering task is to understand the trade-offs and choose appropriately.

---

## Container Orchestration and Kubernetes

- Although containers have many powerful benefits for application deployment, the real power of containers is unlocked when using an orchestration system to manage their life cycles across a cluster of nodes (machines). Container orchestration systems, like Kubernetes allow:
  - Provisioning and deployment of containers
  - Redundancy and availability of containers
  - Scaling up or removing containers to spread application load evenly across host infrastructure
  - Movement of containers from one host to another if there is a shortage of resources in a host, or if a host dies
  - Allocation of resources between containers
  - External exposure of services running in a container with the outside world
  - Load balancing of service discovery between containers
  - Health monitoring of containers and hosts
  - Configuration of an application in relation to the containers running i

---

## Key Takeaways

- Cloud computing changes how infrastructure is provisioned and consumed.
- Virtualisation enables multiple isolated computing environments to share physical hardware.
- Containers provide a smaller, portable application packaging and runtime abstraction.
- Cloud native describes systems designed to exploit automation, scalability, resilience and observability.
- Operating containers at scale creates the need for orchestration.

**Next: deploying and testing a microservice.**

---

[ref1]: image/Aspose.Words.36dedf60-c5a8-47f4-a5c7-872efb880841.030.png
