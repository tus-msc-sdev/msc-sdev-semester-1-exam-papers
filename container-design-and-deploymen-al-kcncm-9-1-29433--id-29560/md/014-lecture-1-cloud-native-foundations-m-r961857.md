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

**Masters of Science in Software Design – Cloud Native**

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

## Our Own Cloud

```mermaid
flowchart LR
    OWN(("☁️<br/><b>Our Own Cloud</b>"))
    NC(["No Capital"])
    LM(["Low Maintenance"])
    subgraph P["Public cloud providers"]
        direction TB
        AWS["AWS"] ~~~ AZ["AZURE"] ~~~ GCP["GCP"]
        OR["Oracle"] ~~~ IBM["IBM"] ~~~ ALI["Alibaba"]
    end
    OWN ==> NC & LM
    NC & LM ==> P

    classDef own fill:#1e1b4b,stroke:#818cf8,color:#e0e7ff,stroke-width:3px
    classDef win fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef aws fill:#ff9900,stroke:#b45309,color:#ffffff
    classDef azure fill:#0078d4,stroke:#1e3a8a,color:#ffffff
    classDef gcp fill:#34a853,stroke:#166534,color:#ffffff
    classDef oracle fill:#c74634,stroke:#7f1d1d,color:#ffffff
    classDef ibm fill:#1f70c1,stroke:#1e3a8a,color:#ffffff
    classDef ali fill:#ff6a00,stroke:#9a3412,color:#ffffff
    class OWN own
    class NC,LM win
    class AWS aws
    class AZ azure
    class GCP gcp
    class OR oracle
    class IBM ibm
    class ALI ali
    style P fill:#f8fafc,stroke:#64748b,stroke-width:2px
```

---

## The Problem

Imagine it is 2005...

```mermaid
flowchart LR
    A["<b>Normal demand</b><br/>1,000 users"]
    B["<b>Peak demand</b><br/>10,000 users"]
    C["<b>Peak frequency</b><br/>~5% of the year"]
    Q{{"<b>How much capacity<br/>should we buy?</b>"}}
    AVG["Buy for average<br/>→ struggle at peak"]
    PEAK["Buy for peak<br/>→ idle capacity"]
    A & B & C --> Q
    Q --> AVG & PEAK

    classDef normal fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef peak fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef freq fill:#fce7f3,stroke:#db2777,color:#831843
    classDef q fill:#1e3a8a,stroke:#1e3a8a,color:#ffffff
    classDef bad fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    class A normal
    class B peak
    class C freq
    class Q q
    class AVG,PEAK bad
```

**How much capacity should we buy?**  
Buy for average → struggle at peak | Buy for peak → idle capacity

---

## From Hardware Purchase to Compute Rental

```mermaid
flowchart LR
    T["<b>Traditional infrastructure</b><br/>Purchase servers<br/>Provision for expected peak<br/>Capital expenditure (CapEx)<br/>Long procurement cycles"]
    C["<b>Cloud model</b><br/>Rent computing capacity<br/>Provision on demand<br/>Operational expenditure (OpEx)<br/>Elastic capacity"]
    T == "🏭 → ☁️" ==> C

    classDef old fill:#f5f0e8,stroke:#a8a29e,color:#44403c,stroke-width:2px
    classDef cloud fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e,stroke-width:2px
    class T old
    class C cloud
```

**What if computing capacity could be treated as a utility?**

---

## Cloud Computing — Core Characteristics

```mermaid
flowchart TB
    CC(("☁️ <b>Cloud<br/>computing</b>"))
    A["<b>On-demand</b><br/>Provision resources<br/>when needed."]
    B["<b>Elastic</b><br/>Increase or decrease<br/>capacity."]
    C["<b>Measured</b><br/>Usage can be monitored<br/>and charged."]
    D["<b>Network accessible</b><br/>Resources are available<br/>over networks."]
    E["<b>Resource pooled</b><br/>Infrastructure is<br/>shared efficiently."]
    CC --- A & B & C & D & E

    classDef cc fill:#0ea5e9,stroke:#0369a1,color:#ffffff,stroke-width:3px
    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef c fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef d fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    classDef e fill:#ffe4e6,stroke:#e11d48,color:#881337
    class CC cc
    class A a
    class B b
    class C c
    class D d
    class E e
```

---

## Introducing Cloud

```mermaid
flowchart LR
    subgraph CLOUD["☁️ CLOUD COMPUTING"]
        direction TB
        PUB(["Public Cloud"])
        PRI(["Private Cloud"])
        HYB(["Hybrid Cloud"])
    end
    IOT((IOT)) --- CLOUD
    MOB((Mobile/Tab<br/>Client)) --- CLOUD
    BC((BlockChain)) --- CLOUD
    WEB((Web Application/<br/>Microservice)) --- CLOUD
    CLOUD --- AI((AI/ML))
    CLOUD --- DESK((Desktop/Laptop<br/>Client))
    CLOUD --- BD((Big Data))
    CLOUD --- SRV((Servers))
    CLOUD --- STO((Storage))
    CLOUD --- DB((Databases))

    classDef mod fill:#ffffff,stroke:#0f172a,color:#0f172a,stroke-width:2px
    classDef kind fill:#ffffff,stroke:#0e7490,color:#0e7490,font-weight:bold
    class IOT,MOB,BC,WEB,AI,DESK,BD,SRV,STO,DB mod
    class PUB,PRI,HYB kind
    style CLOUD fill:#22d3ee,stroke:#0e7490,stroke-width:3px,color:#083344
```

*Cloud Computing software and hardware modules*

---

## Service Models — Who Manages What?

```mermaid
flowchart LR
    A["<b>On-Prem</b><br/>You manage<br/>everything"]
    B["<b>IaaS</b><br/>Provider: hardware +<br/>virtualisation<br/>You: OS upward"]
    C["<b>PaaS</b><br/>Provider: platform<br/>+ runtime<br/>You: application + data"]
    D["<b>SaaS</b><br/>Provider manages<br/>the service"]
    A --> B --> C --> D

    classDef onprem fill:#f5ede8,stroke:#a16207,color:#422006
    classDef iaas fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef paas fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef saas fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    class A onprem
    class B iaas
    class C paas
    class D saas
    linkStyle default stroke:#64748b,stroke-width:2px
```

**Engineering trade-off: control ↔ operational responsibility**

---

## Introducing Cloud – Reference Architecture

*Cloud Classifications – Reference Architecture*

| Hosted on         | Infrastructure (IaaS)                 | Container (CaaS)                 | Application (PaaS)                     | Function (FaaS)                                   | Software (SaaS)                    | Database (DaaS)                   |
|-------------------|---------------------------------------|----------------------------------|----------------------------------------|---------------------------------------------------|------------------------------------|-----------------------------------|
| **Private Cloud** | vSphere, OpenStack, Azure Stack VMs   | Kubernetes, Tanzu TKG, Docker DC | Cloud Foundry, Tanzu TAS, OpenShift    | Iron.io, OpenWhisk, OpenFaas                      | BYO Custom Software                | MySQL, PostGresSQL, Oracle        |
| **Public Cloud**  | AWS EC2, GCE, Azure                   | AKS, EKS, GKE                    | Google App Engine, Heroku, Tanzu TAS   | AWS Lambda, Google Function, Azure Function       | Google Drive, SalesForce, SAP ERP  | AWS RDS, Google BigQuery          |

---

## From Physical Servers to Virtualisation

```mermaid
flowchart LR
    P["🖥️ <b>PHYSICAL SERVER</b><br/>CPU<br/>Memory<br/>Storage<br/>Network<br/><br/><i>Hardware is the<br/>computing resource.</i>"]
    H["⚙️ <b>HYPERVISOR</b><br/>Abstracts physical<br/>hardware<br/><br/><i>Allows multiple isolated<br/>virtual machines to<br/>share one host.</i>"]
    subgraph VMS["💻 VIRTUAL MACHINES"]
        direction TB
        V1["VM 1"] ~~~ V2["VM 2"] ~~~ V3["VM 3"]
    end
    P ==> H ==> VMS
    NOTE["Each has its own guest OS."]
    VMS -.- NOTE

    classDef phys fill:#f5ede8,stroke:#a16207,color:#422006,stroke-width:2px
    classDef hyp fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef vm fill:#bbf7d0,stroke:#16a34a,color:#14532d
    classDef note fill:#ffffff,stroke:#94a3b8,color:#334155,stroke-dasharray:4 3
    class P phys
    class H hyp
    class V1,V2,V3 vm
    class NOTE note
    style VMS fill:#f0fdf4,stroke:#16a34a,stroke-width:2px
```

---

## Physical Machine

- In computing, the term physical machine refers to computer hardware.
- This is some kind of computing device with a processor, memory and some form of disk storage space.
- When we refer to a physical machine, we usually mean a server or a laptop or a desktop PC. But is can also refer to many devices e.g. Raspberry PI, Arduino or mobile devices.

![Server racks and a desktop PC](images/lecture-1-cloud-native-m-r961857/image-001.png) ![A Raspberry Pi, a mini PC and a circuit board](images/lecture-1-cloud-native-m-r961857/image-002.png)

---

## Virtual Machine Architecture

```mermaid
flowchart TB
    subgraph A["(a) No virtualisation"]
        direction TB
        AP["processes"] --> AK["kernel"] --> AH["hardware"]
    end
    subgraph B["(b) Virtual machines"]
        direction TB
        subgraph VM1["VM1"]
            P1["processes"] --> K1["kernel"]
        end
        subgraph VM2["VM2"]
            P2["processes"] --> K2["kernel"]
        end
        subgraph VM3["VM3"]
            P3["processes"] --> K3["kernel"]
        end
        VMI["virtual-machine implementation"]
        BH["hardware"]
        K1 & K2 & K3 --> VMI --> BH
    end
    PI{{"programming<br/>interface"}}
    AK -.- PI -.- VMI

    classDef proc fill:#ffffff,stroke:#64748b,color:#0f172a
    classDef kern fill:#bae6fd,stroke:#0284c7,color:#0c4a6e
    classDef hw fill:#d4d4d8,stroke:#52525b,color:#18181b
    classDef pi fill:#fef3c7,stroke:#d97706,color:#78350f
    class AP,P1,P2,P3 proc
    class AK,K1,K2,K3,VMI kern
    class AH,BH hw
    class PI pi
    style A fill:#fff7ed,stroke:#ea580c,stroke-width:2px
    style B fill:#fff7ed,stroke:#ea580c,stroke-width:2px
    style VM1 fill:#f0f9ff,stroke:#0284c7
    style VM2 fill:#f0f9ff,stroke:#0284c7
    style VM3 fill:#f0f9ff,stroke:#0284c7
```

---

## Types of virtual machine

- There are two types of virtual machines:
  - System Virtual Machines (also termed full virtualization VMs or hardware virtual machine) provide a substitute for a real machine. They provide functionality needed to execute entire operating systems (OS). E.g VMWare, VirtualBox
  - Process Virtual Machines or Application virtual machine provides a platform independent programming environment that abstracts away details of the underlying hardware from software or application runtime. E.g. JVM or .NET Framework
- In this course we will be referring to “System Virtual Machines” unless otherwise stated.

---

## Virtual Machines 2: Hypervisors

- Virtual machines run on pieces of virtualization software called hypervisors. There are two types of hypervisors.
  - Type 1: Runs directly on the physical machine hardware. Also called a bare-metal hypervisor. Considered more efficient than type 2 hypervisors and more secure. E.g. Hyper-V, VMWare
  - Type 2: Typically installed on top of an existing OS, and its is called a hosted hypervisor because it relies on the host machines pre-existing OS to manage calls to the hardware E.g. Virtualbox

```mermaid
flowchart BT
    subgraph T1["Type 1 (bare metal)"]
        direction BT
        H1["Hardware"] --> HV1["Type 1 Hypervisor"]
        HV1 --> G1a["Guest1"] & G1b["Guest2"]
    end
    subgraph T2["Type 2 (hosted)"]
        direction BT
        H2["Hardware"] --> OS2["Guest OS"] --> HV2["Type 2 Hypervisor"]
        HV2 --> G2a["Guest1"] & G2b["Guest2"]
    end
    T1 ~~~ T2

    classDef hw fill:#ea6c1f,stroke:#9a3412,color:#ffffff
    classDef hyp fill:#e6b82e,stroke:#a16207,color:#ffffff
    classDef os fill:#8c8456,stroke:#57534e,color:#ffffff
    classDef guest fill:#84b829,stroke:#4d7c0f,color:#ffffff
    class H1,H2 hw
    class HV1,HV2 hyp
    class OS2 os
    class G1a,G1b,G2a,G2b guest
    style T1 fill:#fffbeb,stroke:#a16207,stroke-width:2px
    style T2 fill:#fffbeb,stroke:#a16207,stroke-width:2px
```

> [!NOTE]
> The slide labels the layer under a Type 2 hypervisor "Guest OS"; it is the host's own operating system.

---

## Three Revolutions

```mermaid
flowchart LR
    C["☁️ <b>CLOUD</b><br/>Where applications run<br/><br/>Shared, on-demand,<br/>measured computing"]
    D["🔁 <b>DEVOPS</b><br/>How applications are<br/>delivered and operated<br/><br/>Collaboration •<br/>automation •<br/>measurement"]
    K["📦 <b>CONTAINERS</b><br/>How applications are<br/>packaged<br/><br/>Portable • repeatable •<br/>lightweight"]
    CN(["<b>Together → CLOUD NATIVE</b>"])
    C & D & K ==> CN

    classDef cloud fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef devops fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef cont fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef cn fill:#1e3a8a,stroke:#1e3a8a,color:#ffffff,font-weight:bold
    class C cloud
    class D devops
    class K cont
    class CN cn
```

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
  - Applications that rely of VMs crash if the uinderlying VM has issues.
  - Customers receiving a delivered application must run the same environment as the VM in which the application was developed/tested.
  - Dynamic resizing VM resources can be difficult and often result in downtime.
  - Typically VMs are not designed for the optimization of use of disk space and other related resources.

---

## Cloud Native ≠ “Runs in the Cloud”

**Cloud-native systems are designed to exploit cloud capabilities.**

```mermaid
flowchart TB
    CN(("<b>Cloud<br/>native</b>"))
    A["🤖 <b>AUTOMATABLE</b><br/>Repeatable delivery<br/>and operations"]
    S["📈 <b>SCALABLE</b><br/>Respond to changing<br/>demand"]
    R["🛡️ <b>RESILIENT</b><br/>Recover from failure"]
    O["🔭 <b>OBSERVABLE</b><br/>Understand system<br/>behaviour"]
    D["🚀 <b>RAPIDLY DEPLOYABLE</b><br/>Change safely and<br/>frequently"]
    CN --- A & S & R & O & D

    classDef cn fill:#1e3a8a,stroke:#1e3a8a,color:#ffffff,stroke-width:3px
    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef s fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef r fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef o fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    classDef d fill:#ffedd5,stroke:#ea580c,color:#7c2d12
    class CN cn
    class A a
    class S s
    class R r
    class O o
    class D d
```

---

## The Monolith

Back a decade, all the applications used to be deployed as a Single unit where all functionality deployed together inside a single server. We call this architecture approach as **Monolithic**.

```mermaid
flowchart TB
    subgraph SS["A SINGLE SERVER"]
        direction TB
        UI["Presentation Layer (UI)"]
        BL["Business Logic Layer"]
        DA["Data Access Layer"]
        UI --- BL --- DA
    end
    DB[("Supporting DB")]
    SS --> DB

    classDef layer fill:#000000,stroke:#000000,color:#ffffff
    classDef db fill:#ffffff,stroke:#b91c1c,color:#b91c1c,stroke-width:2px
    class UI,BL,DA layer
    class DB db
    style SS fill:#f4a9a0,stroke:#000000,stroke-width:3px,stroke-dasharray:8 4,color:#b91c1c
```

| Pros                                                              | Cons                                                              |
|-------------------------------------------------------------------|-------------------------------------------------------------------|
| Simpler development and deployment for smaller teams and applications | Difficult to adopt new technologies                           |
| Fewer cross-cutting concerns                                      | Limited agility                                                   |
| Better performance due to no network latency                      | Single code base and difficult to maintain                        |
|                                                                   | Not Fault tolerance                                               |
|                                                                   | Tiny update and feature development always need a full deployment |

We have various forms of Monolithic with the names like **Single-Process Monolith**, **Modular Monolith**, **Distributed Monolith**.

---

## The Monolith: Teams and Delivery

```mermaid
flowchart LR
    T1["👥 Accounts Dev Team"]
    T2["👥 Loans Dev Team"]
    T3["👥 Cards Dev Team"]
    T4["👥 UI/UX Dev Team"]
    GH["🐙 <b>github</b><br/>Single Code repo"]
    J["🤵 <b>Jenkins</b><br/>CI/CD"]
    subgraph AS["Application/Web Server (Tomcat, Jboss, Weblogic, Websphere)"]
        direction TB
        UI["UI"] --- MVC["Spring MVC"] --- JPA["Spring Data JPA/ORM"]
        EAR["Single EAR/WAR deployed"]
    end
    DB[("Supporting DB")]
    T1 & T2 & T3 & T4 --> GH --> J --> AS --> DB

    classDef team fill:#fff1f2,stroke:#e11d48,color:#9f1239
    classDef gh fill:#24292f,stroke:#000000,color:#ffffff
    classDef jk fill:#d33833,stroke:#7f1d1d,color:#ffffff
    classDef layer fill:#000000,stroke:#000000,color:#ffffff
    classDef note fill:#f4a9a0,stroke:#f4a9a0,color:#000000
    classDef db fill:#ffffff,stroke:#b91c1c,color:#b91c1c,stroke-width:2px
    class T1,T2,T3,T4 team
    class GH gh
    class J jk
    class UI,MVC,JPA layer
    class EAR note
    class DB db
    style AS fill:#f4a9a0,stroke:#000000,stroke-width:3px,stroke-dasharray:8 4,color:#b91c1c
```

In a monolithic approach, developers work with a single code base, which is then packaged as a unified unit, such as an EAR/WAR file, and deployed onto a single web/application server. Additionally, the entire application is supported by a single database.

---

## The SOA (Service Oriented Architecture)

SOA emerged as an approach to combat the challenges of large, monolithic applications. It is an architectural style that focuses on organizing software systems as a collection of loosely coupled, interoperable services. It provides a way to design and develop large-scale applications by decomposing them into smaller, modular services that can be independently developed, deployed, and managed.

```mermaid
flowchart TB
    subgraph S1["SERVER 1"]
        UI["Presentation Layer (UI)"]
    end
    ESB["Enterprise Service Bus (ESB)<br/><i>Middleware</i>"]
    subgraph S2["SERVER 2"]
        direction LR
        AC["Accounts Service"] ~~~ CA["Cards Service"] ~~~ LO["Loans Service"]
    end
    DB[("Supporting DB")]
    UI --> ESB --> S2 --> DB

    classDef layer fill:#000000,stroke:#000000,color:#ffffff
    classDef esb fill:#1f2937,stroke:#f59e0b,color:#fef3c7,stroke-width:2px
    classDef db fill:#ffffff,stroke:#b91c1c,color:#b91c1c,stroke-width:2px
    class UI,AC,CA,LO layer
    class ESB esb
    class DB db
    style S1 fill:#f4a9a0,stroke:#000000,stroke-width:3px,stroke-dasharray:8 4,color:#b91c1c
    style S2 fill:#f4a9a0,stroke:#000000,stroke-width:3px,stroke-dasharray:8 4,color:#b91c1c
```

| Pros                       | Cons                                                              |
|----------------------------|-------------------------------------------------------------------|
| Reusability of services    | Complex management due to communication protocols (e.g., SOAP)    |
| Better maintainability     | High investment costs due to vendor in middleware                 |
| Higher reliability         | Extra overload                                                    |
| Parallel development       |                                                                   |

---

## The SOA: Teams and Delivery

```mermaid
flowchart LR
    UX["👥 UI/UX Dev Team"]
    T1["👥 Accounts Dev Team"]
    T2["👥 Loans Dev Team"]
    T3["👥 Cards Dev Team"]
    GH1["🐙 <b>github</b><br/>UI Code repo"]
    GH2["🐙 <b>github</b><br/>Backend Services repo"]
    J1["🤵 Jenkins"]
    J2["🤵 Jenkins"]
    subgraph UIS[" "]
        UIC["UI Code"]
    end
    ESB["Enterprise Service Bus"]
    subgraph APP["App/Web Server"]
        direction TB
        RS["REST/SOAP Services"] --- JPA["Spring Data JPA/ORM"]
    end
    DB[("Supporting DB")]
    UX --> GH1 --> J1 --> UIS
    T1 & T2 & T3 --> GH2 --> J2 --> APP
    UIS --> ESB --> APP --> DB

    classDef team fill:#fff1f2,stroke:#e11d48,color:#9f1239
    classDef gh fill:#24292f,stroke:#000000,color:#ffffff
    classDef jk fill:#d33833,stroke:#7f1d1d,color:#ffffff
    classDef layer fill:#000000,stroke:#000000,color:#ffffff
    classDef db fill:#ffffff,stroke:#b91c1c,color:#b91c1c,stroke-width:2px
    class UX,T1,T2,T3 team
    class GH1,GH2 gh
    class J1,J2 jk
    class UIC,ESB,RS,JPA layer
    class DB db
    style UIS fill:#f4a9a0,stroke:#000000,stroke-width:3px,stroke-dasharray:8 4
    style APP fill:#f4a9a0,stroke:#000000,stroke-width:3px,stroke-dasharray:8 4,color:#b91c1c
```

---

## Microservices architecture

```mermaid
flowchart LR
    subgraph MS["Microservices"]
        direction TB
        M1[["Microservice-1"]]
        M2[["Microservice-2"]]
        M3[["Microservice-3"]]
    end
    D1[("Database")]
    D2[("Database")]
    D3[("Database")]
    M1 --> D1
    M2 --> D2
    M3 --> D3

    classDef svc fill:#f0fdf4,stroke:#65a30d,color:#14532d,stroke-width:2px
    classDef db fill:#fff7ed,stroke:#c2410c,color:#7c2d12,stroke-width:2px
    class M1,M2,M3 svc
    class D1,D2,D3 db
    style MS fill:#ffffff,stroke:#65a30d,stroke-dasharray:4 3
```

Each microservice owns its own database.

---

## Microservices architecture: Pros and Cons

Microservices are independently releasable services that are modeled around a business domain. A service encapsulates functionality and makes it accessible to other services via networks—you construct a more complex system from these building blocks. One microservice might represent Accounts, another Cards, and yet another Loans, but together they might constitute an entire bank system.

```mermaid
flowchart TB
    subgraph S1["SERVER 1"]
        direction TB
        UI["Presentation Layer (UI)"]
        subgraph MS["Multiple Microservices deployed in separate servers/containers"]
            direction LR
            M1["💼"] ~~~ M2["💼"] ~~~ M3["💼"]
            M4["💼"] ~~~ M5["💼"] ~~~ M6["💼"]
        end
        UI --> MS
    end
    D1[("DB")] ~~~ D2[("DB")] ~~~ D3[("DB")] ~~~ D4[("DB")]
    MS --> D1 & D2 & D3 & D4
    NOTE["Multiple Supporting DBs.<br/>Typically each DB for a service"]
    D4 -.- NOTE

    classDef layer fill:#000000,stroke:#000000,color:#ffffff
    classDef svc fill:#1f2937,stroke:#000000,color:#ffffff
    classDef db fill:#ffffff,stroke:#b91c1c,color:#b91c1c,stroke-width:2px
    classDef note fill:#fff1f2,stroke:#b91c1c,color:#b91c1c
    class UI layer
    class M1,M2,M3,M4,M5,M6 svc
    class D1,D2,D3,D4 db
    class NOTE note
    style S1 fill:#f4a9a0,stroke:#000000,stroke-width:3px,stroke-dasharray:8 4,color:#b91c1c
    style MS fill:#fde2de,stroke:#b91c1c,color:#b91c1c
```

| Pros                                 | Cons                    |
|--------------------------------------|-------------------------|
| Easy to develop, test, and deploy    | Complexity              |
| Increased agility                    | Infrastructure overhead |
| Ability to scale horizontally        | Security concerns       |
| Parallel development                 |                         |
| Modeled Around a Business Domain     |                         |

---

## Microservices architecture: Teams and Delivery

```mermaid
flowchart LR
    UX["👥 UI/UX Dev Team"] --> G0["🐙 github<br/>UI Code repo"] --> J0["🤵 Jenkins"] --> WEB["UI Web App"]
    T1["👥 Accounts Dev Team"] --> G1["🐙 github<br/>Accounts Code repo"] --> J1["🤵 Jenkins"] --> C1["🐳 Accounts microservice<br/>in Docker container"]
    T2["👥 Loans Dev Team"] --> G2["🐙 github<br/>Loans Code repo"] --> J2["🤵 Jenkins"] --> C2["🐳 Loans microservice<br/>in Docker container"]
    T3["👥 Cards Dev Team"] --> G3["🐙 github<br/>Cards Code repo"] --> J3["🤵 Jenkins"] --> C3["🐳 Cards microservice<br/>in Docker container"]
    C1 --> D1[("Accounts DB")]
    C2 --> D2[("Loans DB")]
    C3 --> D3[("Cards DB")]
    WEB -. "Invokes all the backend logic<br/>through REST API calls/Async calls" .-> C1 & C2 & C3

    classDef team fill:#fff1f2,stroke:#e11d48,color:#9f1239
    classDef gh fill:#24292f,stroke:#000000,color:#ffffff
    classDef jk fill:#d33833,stroke:#7f1d1d,color:#ffffff
    classDef web fill:#000000,stroke:#000000,color:#ffffff
    classDef dock fill:#2496ed,stroke:#1e3a8a,color:#ffffff
    classDef db fill:#ffffff,stroke:#b91c1c,color:#b91c1c,stroke-width:2px
    class UX,T1,T2,T3 team
    class G0,G1,G2,G3 gh
    class J0,J1,J2,J3 jk
    class WEB web
    class C1,C2,C3 dock
    class D1,D2,D3 db
```

---

## Monolithic vs SOA vs Microservices

```mermaid
flowchart LR
    subgraph MONO["MONOLITHIC"]
        direction TB
        MU["Presentation Layer (UI)"] --- MB["Business Logic Layer"] --- MD["Data Access Layer"]
        MDB[("Supporting DB")]
        MD --> MDB
    end
    subgraph SOA["SOA"]
        direction TB
        SU["SERVER 1<br/>Presentation Layer (UI)"] -- "Middleware" --> SE["Enterprise Service Bus (ESB)"]
        SE --> SS["SERVER 2<br/>Accounts Service · Cards Service · Loans Service"]
        SDB[("Supporting DB")]
        SS --> SDB
    end
    subgraph MIC["MICROSERVICES"]
        direction TB
        XU["SERVER 1<br/>Presentation Layer (UI)"] --> XS["💼 💼 💼<br/>💼 💼 💼<br/>Multiple Microservices deployed in<br/>separate servers/containers"]
        XS --> XD1[("DB")] & XD2[("DB")] & XD3[("DB")]
    end
    MONO ~~~ SOA ~~~ MIC

    classDef layer fill:#000000,stroke:#000000,color:#ffffff
    classDef db fill:#ffffff,stroke:#b91c1c,color:#b91c1c,stroke-width:2px
    class MU,MB,MD,SU,SE,SS,XU,XS layer
    class MDB,SDB,XD1,XD2,XD3 db
    style MONO fill:#c5dca0,stroke:#000000,stroke-width:3px,stroke-dasharray:8 4,color:#b91c1c
    style SOA fill:#fdf6df,stroke:#000000,stroke-width:3px,stroke-dasharray:8 4,color:#b91c1c
    style MIC fill:#f4a9a0,stroke:#000000,stroke-width:3px,stroke-dasharray:8 4,color:#b91c1c
```

Microservices: multiple supporting DBs, typically each DB for a service.

---

## Monolithic vs SOA vs Microservices: Granularity

```mermaid
flowchart LR
    M["<b>MONOLITHIC</b><br/><br/>⬜<br/><br/><b>SINGLE UNIT</b>"]
    S["<b>SOA</b><br/><br/>🔵 🔵<br/>🔵 🔵<br/><br/><b>COARSE-GRAINED</b>"]
    X["<b>MICROSERVICES</b><br/><br/>🔹🔹🔹🔹<br/>🔹🔹🔹🔹<br/>🔹🔹🔹🔹<br/>🔹🔹🔹🔹<br/><br/><b>FINE-GRAINED</b>"]
    M ==> S ==> X

    classDef box fill:#f4a9a0,stroke:#000000,color:#000000,stroke-width:3px
    class M,S,X box
```

---

## Monolithic vs Microservices

| Monolith                   | Microservices                        |
|----------------------------|--------------------------------------|
| Single deployment unit     | Multiple independent deployment units |
| Simpler deployment         | More complex deployment              |
| Simple local communication | Network communication                |
| Easier transactions        | Distributed data challenges          |
| Scale whole application    | Scale services independently         |
| Easier initial operations  | Greater operational complexity       |

---

## Definition of a Microservice

![A question mark made of technology icons](images/lecture-1-cloud-native-m-r961857/image-014.jpeg)

> “Microservices is an approach to developing a single application as a suite of small services, each running in its own process and communicating with lightweight mechanisms, built around business capabilities and independently deployable by fully automated deployment machinery.”
>
> \- From Article by James Lewis and Martin Fowler’s

---

## Why Microservices Fit Cloud Native

```mermaid
flowchart TB
    MC(("<b>Microservices<br/>Characteristics</b>"))
    A(["Small in size"])
    B(["Messaging enabled"])
    C(["Independently deployable"])
    D(["Autonomously developed"])
    E(["Bounded by contexts"])
    F(["Decentralized"])
    G(["Language agnostic"])
    MC --- A & B & C & D & E & F & G

    classDef mc fill:#ffffff,stroke:#cbd5e1,color:#0f172a,stroke-width:6px
    classDef a fill:#e07b1f,stroke:#9a3412,color:#ffffff
    classDef b fill:#6b2fbf,stroke:#3b0764,color:#ffffff
    classDef c fill:#9b1fb0,stroke:#581c87,color:#ffffff
    classDef d fill:#3f47a8,stroke:#1e1b4b,color:#ffffff
    classDef e fill:#6b6b6b,stroke:#262626,color:#ffffff
    classDef f fill:#1fc3c9,stroke:#0e7490,color:#ffffff
    classDef g fill:#2a8fd8,stroke:#1e3a8a,color:#ffffff
    class MC mc
    class A a
    class B b
    class C c
    class D d
    class E e
    class F f
    class G g
```

**But these benefits come at a cost: distributed systems complexity.**

---

## CI/CD Pipelines

```mermaid
flowchart LR
    DEV["💻 <b>Development</b>"] --> CC["&lt;/&gt;<br/>Code Commit"] --> GIT["🔶 git"] --> JK["🤵 Jenkins"]
    subgraph PIPE["Continuous Integration/Delivery"]
        direction LR
        P1(["Commit"]) --> P2(["Build"]) --> P3(["Test"]) --> P4(["Stage"]) --> P5(["Deploy Dev/QA..."])
    end
    JK --> PIPE --> PROD["🗄️ <b>Production</b>"]
    JK -. "feedback" .-> DEV

    classDef dev fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e,stroke-width:2px
    classDef git fill:#f05032,stroke:#9a3412,color:#ffffff
    classDef jk fill:#d33833,stroke:#7f1d1d,color:#ffffff
    classDef step fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-width:2px
    classDef prod fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    class DEV,CC dev
    class GIT git
    class JK jk
    class P1,P2,P3,P4,P5 step
    class PROD prod
    style PIPE fill:#e5e7eb,stroke:#6b7280,stroke-width:4px
```

---

## DevOps and the Delivery Loop

```mermaid
flowchart LR
    A(["💻 CODE"]) --> B(["🔨 BUILD"]) --> C(["🧪 TEST"]) --> D(["📦 PACKAGE"]) --> E(["🚀 DEPLOY"]) --> F(["🔭 OBSERVE"])
    F -. "feedback" .-> A

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef b fill:#e0e7ff,stroke:#4f46e5,color:#312e81
    classDef c fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef d fill:#ffedd5,stroke:#ea580c,color:#7c2d12
    classDef e fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef f fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    class A a
    class B b
    class C c
    class D d
    class E e
    class F f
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

```mermaid
flowchart TB
    subgraph C1["Container 1"]
        M1["Microservice 1"] --- L1["Libraries"]
    end
    subgraph C2["Container 2"]
        M2["Microservice 2"] --- L2["Libraries"]
    end
    subgraph C3["Container 3"]
        M3["Microservice 3"] --- L3["Libraries"]
    end
    DE["Docker Engine"]
    HOS["Host Operating System"]
    IAAS["IAAS (Infrastructure)"]
    C1 & C2 & C3 --> DE --> HOS --> IAAS

    classDef blue fill:#2b97e8,stroke:#1e3a8a,color:#ffffff,stroke-width:2px
    classDef green fill:#8fd14f,stroke:#3f6212,color:#ffffff,stroke-width:2px
    class M1,M2,M3,L1,L2,L3,HOS,IAAS blue
    class DE green
    style C1 fill:#ffffff,stroke:#000000,stroke-width:2px
    style C2 fill:#ffffff,stroke:#000000,stroke-width:2px
    style C3 fill:#ffffff,stroke:#000000,stroke-width:2px
```

---

## Containers 3: VM Comparison

```mermaid
flowchart TB
    subgraph CON["Container"]
        direction TB
        subgraph CC1["Container 1"]
            CM1["Microservice 1"] --- CL1["Libraries"]
        end
        subgraph CC2["Container 2"]
            CM2["Microservice 2"] --- CL2["Libraries"]
        end
        subgraph CC3["Container 3"]
            CM3["Microservice 3"] --- CL3["Libraries"]
        end
        CDE["Docker Engine"]
        CHOS["Host Operating System"]
        CI["IAAS (Infrastructure)"]
        CC1 & CC2 & CC3 --> CDE --> CHOS --> CI
    end
    subgraph VM["Virtual Machines (VM)"]
        direction TB
        subgraph V1["VM 1"]
            VA1["App 1"] --- VL1["Libraries"] --- VG1["Guest OS"]
        end
        subgraph V2["VM 2"]
            VA2["App 2"] --- VL2["Libraries"] --- VG2["Guest OS"]
        end
        subgraph V3["VM 3"]
            VA3["App 3"] --- VL3["Libraries"] --- VG3["Guest OS"]
        end
        VH["Hypervisor"]
        VI["IAAS (Infrastructure)"]
        V1 & V2 & V3 --> VH --> VI
    end

    classDef blue fill:#2b97e8,stroke:#1e3a8a,color:#ffffff
    classDef green fill:#8fd14f,stroke:#3f6212,color:#ffffff
    classDef orange fill:#e8801e,stroke:#9a3412,color:#ffffff
    class CM1,CM2,CM3,CL1,CL2,CL3,CHOS,CI,VA1,VA2,VA3,VL1,VL2,VL3,VH,VI blue
    class CDE green
    class VG1,VG2,VG3 orange
    style CON fill:#f8fafc,stroke:#000000,stroke-width:2px
    style VM fill:#f8fafc,stroke:#000000,stroke-width:2px
```

Each VM carries its own **Guest OS** (orange); containers share the **Host Operating System** through the **Docker Engine** (green).

---

## Virtual Machines vs Containers

| | 🖥️ **VIRTUAL MACHINE** | 📦 **CONTAINER** |
|---|---|---|
| **Contains** | Application<br/>Dependencies<br/>Guest OS | Application<br/>Dependencies<br/>Shared host kernel |
| **Isolation** | Virtualises hardware<br/>Strong isolation | OS-level isolation |
| **Size** | Larger deployment unit | Smaller deployment unit |
| **Startup** | Slower startup | Fast startup |
| **Density** | | High workload density |

**Different abstraction. Different trade-offs.**

---

## Design Question — VM or Container?

```mermaid
flowchart LR
    A["<b>WORKLOAD A</b><br/>Legacy application<br/>Requires a specific OS<br/>Strong isolation requirement<br/>Changes infrequently"]
    Q{{"<b>Which would you choose<br/>— and why?</b>"}}
    B["<b>WORKLOAD B</b><br/>Small REST service<br/>Deploys several times per day<br/>Must scale rapidly<br/>Linux-based"]
    A --- Q --- B

    classDef a fill:#f5e9e9,stroke:#b45309,color:#422006,stroke-width:2px
    classDef b fill:#e6f4ea,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef q fill:#1e3a8a,stroke:#1e3a8a,color:#ffffff
    class A a
    class B b
    class Q q
```

---

## What Containers Solve — and What They Don't

```mermaid
flowchart LR
    H["✅ <b>CONTAINERS HELP WITH</b><br/>Portable packaging<br/>Repeatable environments<br/>Fast startup<br/>Higher density<br/>CI/CD-friendly deployment"]
    N["⚠️ <b>BUT THEY DON'T<br/>AUTOMATICALLY PROVIDE</b><br/>High availability<br/>Multi-host scheduling<br/>Load balancing<br/>Self-healing<br/>Cluster-wide scaling"]
    H ~~~ N

    classDef yes fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef no fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    class H yes
    class N no
```

---

## Architecture Is a Trade-off

| | 🧱 **MONOLITH** | 🧩 **MICROSERVICES** |
|---|---|---|
| **Strengths** | Single deployable unit<br/>Simpler local development<br/>Simpler transactions | Independently deployable services<br/>Independent scaling<br/>Team autonomy |
| **Costs** | As systems grow:<br/>Coupling can increase<br/>Independent scaling is difficult | But introduces:<br/>Network and distributed failures<br/>Observability and data complexity |

**Modern ≠ automatically better. Choose for the problem.**

---

## Containers Create a New Problem

```mermaid
flowchart LR
    A(["3 containers<br/>→ easy"]) ==> B(["30<br/>→ manageable?"]) ==> C(["3,000 across<br/>100 machines → ?"])

    classDef easy fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef mid fill:#fef9c3,stroke:#ca8a04,color:#713f12,stroke-width:2px
    classDef hard fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class A easy
    class B mid
    class C hard
```

- Which machine should run each container?
- What happens when a host fails?
- How do we scale services?
- How do services find each other?
- How do we roll out a new version safely?

**→ Container Orchestration**

---

## Architecture Challenge — 5 Minutes

```mermaid
flowchart LR
    N["🎫 <b>ONLINE TICKETING SYSTEM</b><br/><br/>Normal demand:<br/>500 requests/minute"]
    S["🔥 <b>Tickets go on sale:</b><br/>50,000 requests/minute"]
    N == "× 100" ==> S

    classDef normal fill:#fdf3dc,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef spike fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class N normal
    class S spike
```

- What problems do you anticipate?
- What infrastructure capabilities would you want?
- What should happen when demand returns to normal?
- What evidence would tell you the system is healthy?

---

## The Journey

```mermaid
flowchart LR
    P(["🖥️ PHYSICAL<br/>MACHINES"]) ==> V(["💻 VIRTUAL<br/>MACHINES"]) ==> C(["☁️ CLOUD"]) ==> K(["📦 CONTAINERS"]) ==> O(["☸️ ORCHESTRATION"])

    classDef p fill:#f5ede8,stroke:#a16207,color:#422006,stroke-width:2px
    classDef v fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e,stroke-width:2px
    classDef k fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef o fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    class P p
    class V v
    class C c
    class K k
    class O o
```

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
