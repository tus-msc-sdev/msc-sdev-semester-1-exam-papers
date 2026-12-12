# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Lecture#5.1_Container Design and Packaging][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                             |                     |
| **Author**       | OpenAI                                                      |                     |
| **Created**      | Sep 24, 2026 - 13:14:46                                     |                     |
| **Modification** | Sep 24, 2026 - 13:14:46                                     |                     |
|                  |                                                             |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=967951>
[o-link]: <../original/027-lecture-5-1-container-design-and-packaging-m-r967951.pdf>
[i-link]: <../md-png/027-lecture-5-1-container-design-and-packaging-m-r967951.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture #5 Containerised Deployment

![Stacks of coloured shipping containers beside a truck at sunset](images/lecture-5-1-container-design-m-r967951/page02-1.jpeg)

![Docker logo: a whale carrying containers](images/lecture-5-1-container-design-m-r967951/page02-2.png)

![Podman logo: three seals](images/lecture-5-1-container-design-m-r967951/page02-3.png)

---

## Learning Outcomes

By the end of this lecture you should be able to:

- Explain the deployment problem containerisation addresses
- Distinguish a container image from a running container
- Compare containers with virtual machines at a conceptual level
- Identify what belongs inside a container and what should remain external
- Discuss benefits, limitations and security trade-offs
- Relate Docker vocabulary to the underlying container concepts

---

## From Cloud Deployment to Packaging

We solved “where does it run?” — now we ask “what exactly are we deploying?”

```mermaid
flowchart LR
    B["⏮️ <b>BEFORE</b><br/>Host, OS, runtime and application<br/>were prepared directly on EC2."]
    N["📦 <b>NOW</b><br/>Package the application and its runtime<br/>assumptions into a repeatable unit."]
    W["🎯 <b>WHY</b><br/>Launch, test and replace application<br/>instances more consistently."]
    B ==> N ==> W

    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef n fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef w fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class B b
    class N n
    class W w
```

**The problem is not just infrastructure — it is repeatable application delivery.**

---

## The Deployment Problem

A running service is more than a JAR file

```mermaid
mindmap
  root((🚀 Running<br/>service))
    📦 APPLICATION
      code
      artifact
      startup command
    ☕ RUNTIME
      language runtime
      libraries
      OS user space
    🌍 ENVIRONMENT
      configuration
      network
      external dependencies
```

**A deployment unit must describe the application and the conditions it expects.**

---

## “Works on My Machine”

A symptom of hidden environmental assumptions

- Different Java/runtime versions
- Missing operating-system packages or tools
- Different environment variables or configuration files
- Different network names, ports or routes
- Different assumptions about files and permissions

> [!WARNING]
> **HIDDEN ASSUMPTION:** If the deployment depends on something undocumented, it may fail when the environment changes.

**Containerisation makes more of the runtime environment explicit.**

![Meme: a girl smiling in front of a burning house, captioned "Works on my machine, your problem now"](images/lecture-5-1-container-design-m-r967951/page06-1.jpeg)

---

## Understanding the Challenge

Every software has its own set of pre-requisite dependencies which much be present before the installation. This leads to many sets of challenges depending on the operating system used.

```mermaid
flowchart TB
    A["📥 Download the installer"] ==> B["▶️ Run the installer"] ==> C["❌ Error Message During Installation"]
    C ==> D["🔧 Troubleshoot the Issue"] ==> E["🔁 Re-Run the Installer"] ==> F["❌ Get another error"]
    F -. "and round again" .-> C

    classDef ok fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef err fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:3px
    classDef fix fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class A,B ok
    class C,F err
    class D,E fix
    linkStyle 5 stroke:#dc2626,stroke-width:2px
```

---

## The Challenge

```mermaid
block-beta
    columns 4
    T1["🧱 <b>Multiplicity of Stacks</b> — Do services and apps interact appropriately?"]:4
    S1["🌐 Static website<br/>nginx 1.5 + modsecurity<br/>+ openssl + bootstrap 2"] S2["👤 User DB<br/>postgresql + pgv8 + v8"] S3["📬 Queue<br/>Redis + redis-sentinel"] S4["📊 Analytics DB<br/>hadoop + hive + thrift<br/>+ OpenJDK"]
    S5["⚙️ Background workers<br/>Python 3.0 + celery + pyredis + libcurl<br/>+ ffmpeg + libopencv + nodejs + phantomjs"]:2 S6["🖥️ Web frontend<br/>Ruby + Rails + sass<br/>+ Unicorn"] S7["🔌 API endpoint<br/>Python 2.7 + Flask + pyredis + celery<br/>+ psycopg + postgresql-client"]
    X["✖ every stack has to work in every environment ✖"]:4
    H1["💻 Development VM"] H2["🧪 QA server"] H3["☁️ Public Cloud"] H4["🛟 Disaster recovery"]
    H5["🗄️ Production Cluster"] H6["🏭 Production Servers"] H7["🏢 Customer Data Center"] H8["🧑‍💻 Contributor's laptop"]
    T2["🖧 <b>Multiplicity of hardware environments</b> — Can I migrate smoothly and quickly?"]:4

    classDef title fill:#1e3a8a,stroke:#1e3a8a,color:#ffffff
    classDef s fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef h fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef x fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:3px
    class T1,T2 title
    class S1,S2,S3,S4,S5,S6,S7 s
    class H1,H2,H3,H4,H5,H6,H7,H8 h
    class X x
```

---

## What Would a Good Deployment Unit Need?

The target is repeatability, not magic

- **Portable:** can move between environments with fewer surprises
- **Repeatable:** can be rebuilt and rerun consistently
- **Versioned:** the exact deployment unit can be identified
- **Isolated:** reduces interference between applications
- **Disposable:** instances can be replaced rather than manually repaired

---

## Shipping Solution Intermodal Container

```mermaid
flowchart TB
    G["📦🚗🛢️🎹 <b>Multiplicity of Goods</b><br/>crates, a car, servers, barrels, sacks, a piano ...<br/><i>Do I worry about how goods interact<br/>(e.g. coffee beans next to spices)?</i>"]
    C[["🟦 <b>Standard container</b><br/>A standard container that is loaded with virtually any goods,<br/>and stays sealed until it reaches final delivery."]]
    T["🚚🚆🏗️🚢 <b>Multiplicity of transport</b><br/>truck, train, forklift, crane, ship ...<br/><i>Can I transport quickly and smoothly<br/>(e.g. from boat to train to truck)?</i>"]
    G <==> C <==> T
    N["...in between, can be loaded and unloaded, stacked,<br/>transported efficiently over long distances, and<br/>transferred from one mode of transport to another"]
    C -.- N

    classDef g fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#2563eb,stroke:#1e3a8a,color:#ffffff,stroke-width:3px
    classDef t fill:#e5e7eb,stroke:#374151,color:#111827,stroke-width:2px
    classDef n fill:#1f2937,stroke:#111827,color:#f9fafb
    class G g
    class C c
    class T t
    class N n
```

![Storage container sizes: 10-foot, 20-foot and 40-foot containers](images/lecture-5-1-container-design-m-r967951/page10-2.jpeg)

![A container ship loaded with stacked containers](images/lecture-5-1-container-design-m-r967951/page10-3.jpeg)

---

## Standardised Packaging

A brief analogy: the value of a common shape

| 🔴 **BEFORE** | 🟢 **AFTER** |
|---|---|
| Every workload may need special handling, special instructions and local knowledge. | A standard package can be moved, started and replaced in a predictable way. |

**Standardisation does not remove design work — it makes the design more visible.**

---

## What Is a Container?

A container is an isolated application process with packaged user-space dependencies

- Runs as a process on a host
- Uses a packaged filesystem and dependencies
- Has isolated views of process, network and filesystem resources
- Shares the host kernel rather than booting a separate guest OS
- Can be started, stopped and replaced quickly

> [!TIP]
> **CONTAINER MENTAL MODEL:** Not a miniature server. Think: packaged process + isolation boundary.

---

## Docker – A shipping container for code

```mermaid
flowchart TB
    S["🧱 <b>Multiplicity of Stacks</b><br/>Static website · User DB · Web frontend · Queue · Analytics DB<br/><i>Do services and apps interact appropriately?</i>"]
    D[["🐳 <b>Docker container</b><br/>An engine that enables any payload to be encapsulated<br/>as a lightweight, portable, self-sufficient container..."]]
    H["🖧 <b>Multiplicity of hardware environments</b><br/>Development VM · QA server · Customer Data Center ·<br/>Public Cloud · Production Cluster · Contributor's laptop<br/><i>Can I migrate smoothly and quickly?</i>"]
    S <==> D <==> H
    N["...that can be manipulated using standard operations<br/>and run consistently on virtually any hardware platform"]
    D -.- N

    classDef s fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef d fill:#2496ed,stroke:#0b5394,color:#ffffff,stroke-width:3px
    classDef h fill:#e5e7eb,stroke:#374151,color:#111827,stroke-width:2px
    classDef n fill:#1d4ed8,stroke:#1e3a8a,color:#ffffff
    class S s
    class D d
    class H h
    class N n
```

---

## Container ≠ Virtual Machine

They solve some similar problems using different mechanisms

| 🖥️ **VIRTUAL MACHINE** | 📦 **CONTAINER** |
|---|---|
| Application | Application |
| Runtime | Runtime / libraries |
| Guest OS + kernel | Packaged user space |
| Virtual hardware | Shared host kernel |

```mermaid
block-beta
    columns 3
    T["🖥️ <b>VM</b>"]:3
    V1["App A"] V2["App A'"] V3["App B"]
    L1["Bins/Libs"] L2["Bins/Libs"] L3["Bins/Libs"]
    G1["Guest OS"] G2["Guest OS"] G3["Guest OS"]
    HV["Hypervisor (Type 2)"]:3
    HO["Host OS"]:3
    SV["Server"]:3

    classDef t fill:#ffffff,stroke:#ffffff,color:#111827
    classDef app fill:#3b82f6,stroke:#1e40af,color:#ffffff
    classDef libs fill:#f59e0b,stroke:#b45309,color:#111827
    classDef guest fill:#7e22ce,stroke:#581c87,color:#ffffff
    classDef hyp fill:#9ca3af,stroke:#4b5563,color:#111827
    classDef host fill:#6b21a8,stroke:#3b0764,color:#ffffff
    classDef server fill:#1f2937,stroke:#111827,color:#ffffff
    class T t
    class V1,V2,V3 app
    class L1,L2,L3 libs
    class G1,G2,G3 guest
    class HV hyp
    class HO host
    class SV server
```

```mermaid
block-beta
    columns 6
    T["📦 <b>Container</b>"]:6
    C1["App A"] C2["App A'"] C3["App B"] C4["App B'"] C5["App B'"] C6["App B'"]
    L1["Bins/Libs"]:2 L2["Bins/Libs"]:4
    DK["🐳 Docker"]:6
    HO["Host OS"]:6
    SV["Server"]:6

    classDef t fill:#ffffff,stroke:#ffffff,color:#111827
    classDef app fill:#3b82f6,stroke:#1e40af,color:#ffffff
    classDef libs fill:#f59e0b,stroke:#b45309,color:#111827
    classDef docker fill:#16a34a,stroke:#14532d,color:#ffffff
    classDef host fill:#6b21a8,stroke:#3b0764,color:#ffffff
    classDef server fill:#1f2937,stroke:#111827,color:#ffffff
    class T t
    class C1,C2,C3,C4,C5,C6 app
    class L1,L2 libs
    class DK docker
    class HO host
    class SV server
```

Containers are isolated, but share OS and, where appropriate, bins/libraries ...result is significantly faster deployment, much less overhead, easier migration, faster restart

**VMs virtualise a machine; containers isolate processes.**

---

## Where Does the Isolation Come From?

Isolation is a set of boundaries, not a force field

```mermaid
mindmap
  root((🔒 Isolation))
    ⚙️ PROCESS
      What processes can this workload see and manage?
    📁 FILESYSTEM
      What files and directories does it see?
    🌐 NETWORK
      What ports and addresses does it use?
    📏 RESOURCES
      CPU and memory limits can shape how much capacity a container consumes.
```

```mermaid
block-beta
    columns 6
    A["App A"] B["App B"] C["App C"] D["App D"] E["App E"] F["App F"]
    DK["🐳 Docker"]:6
    HOS["Host Operating System"]:6
    INF["Infrastructure"]:6

    classDef app fill:#3b82f6,stroke:#1e40af,color:#ffffff
    classDef docker fill:#2563eb,stroke:#1e3a8a,color:#ffffff
    classDef host fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef infra fill:#14b8a6,stroke:#0f766e,color:#ffffff
    class A,B,C,D,E,F app
    class DK docker
    class HOS host
    class INF infra
```

---

## Why Containers Are Lightweight

They do not carry a complete operating system kernel per application

- No separate guest kernel per application
- Images can share layers and reuse common files
- Startup is process startup rather than machine boot
- Higher density is possible on the same host
- The host kernel remains part of the trust boundary

```mermaid
block-beta
    columns 3
    C1["📦 <b>Container</b><br/>📁 files<br/>NGINX+ · Apache Tomcat · Java"] C2["📦 <b>Container</b><br/>📁 files<br/>🐍 python"] C3["📦 <b>Container</b><br/>🐬 MySQL"]
    U1["🟠 ubuntu"] U2["🟣 CentOS"] U3["🔴 Red Hat"]
    K["🐧 Linux Kernel"]:3

    classDef c fill:#fef9c3,stroke:#ca8a04,color:#713f12,stroke-width:2px
    classDef u fill:#ffffff,stroke:#1e3a8a,color:#1e3a8a,stroke-width:3px
    classDef k fill:#bbf7d0,stroke:#16a34a,color:#14532d,stroke-width:3px
    class C1,C2,C3 c
    class U1,U2,U3 u
    class K k
```

Each container carries its own userland (Ubuntu, CentOS, Red Hat), but all of them share the one Linux kernel.

---

## Why are Docker Containers Lightweight?

| | 🖥️ VMs | 📦 Containers |
|---|---|---|
| **Original App** | App A + Bins/Libs + Guest OS | App A + Bins/Libs (No OS to take up space, resources, or require restart) |
| **Copy of App** | Another App A + Bins/Libs + Guest OS | No OS. Can Share bins/libs |
| **Modified App** | App A' + Bins/Libs + Guest OS | Copy on write capabilities allow us to only save the diffs Between container A and container A' |

Every app, every copy of an app, and every slight modification of the app requires a new virtual server.

---

## Containers vs VMs

```mermaid
flowchart LR
    subgraph DOCKER["🐳 In case of Docker"]
        direction LR
        TD[("Total Memory<br/>16 GB")]
        M1[("Memory<br/>Allotted: 4 GB")] --> A1["4 GB · App 1"]
        M2[("Memory<br/>Allotted: 3 GB")] --> A2["3 GB · App 2"]
        M3[("Memory<br/>Allotted: 10 GB")] --> A3["2 GB · App 3"]
        TD --> M1
        TD --> M2
        TD --> M3
    end
    subgraph VM["🖥️ In case of Virtual Machines"]
        direction LR
        TV[("Total Memory<br/>16 GB")]
        V1["VM 1 · 6 GB<br/>🟦 4 GB used · 🟥 2 GB wasted"]
        V2["VM 2 · 4 GB<br/>🟦 3 GB used · 🟥 1 GB wasted"]
        V3["VM 3 · 6 GB<br/>🟦 2 GB used · 🟥 4 GB wasted"]
        TV --> V1
        TV --> V2
        TV --> V3
    end
    DOCKER ~~~ VM

    classDef total fill:#0c4a6e,stroke:#082f49,color:#ffffff,stroke-width:2px
    classDef allot fill:#0e7490,stroke:#164e63,color:#ffffff
    classDef used fill:#0ea5e9,stroke:#0369a1,color:#ffffff
    classDef vm fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class TD,TV total
    class M1,M2,M3 allot
    class A1,A2,A3 used
    class V1,V2,V3 vm
    style DOCKER fill:#f0f9ff,stroke:#0ea5e9
    style VM fill:#fff7ed,stroke:#ea580c
```

| | 🐳 Docker | 🖥️ Virtual Machines |
|---|---|---|
| 🟦 Memory Used | 9 GB | 9 GB |
| 🟥 Memory wasted | — | 7 GB |
| Result | Only 9 GB memory utilized; 7 GB can be allotted to a new Container | 7 GB of memory is blocked and cannot be allotted to a new VM |

The slide also compares the two on **Size**, **Startup** and **Integration**.

> [!NOTE]
> The slide labels App 3's memory "Allotted: 10 GB" while App 3 uses 2 GB; 4 + 3 + 2 = 9 GB matches the "Memory Used: 9 GB" total, so 2 GB is probably what was meant.

---

## Image vs Running Container

Separate the template from the instance

```mermaid
flowchart LR
    I[/"🖼️ <b>IMAGE</b><br/>Immutable package<br/>Application + dependencies<br/>Versioned artifact"/]
    C(["▶️ <b>CONTAINER</b><br/>Running instance<br/>Has runtime state<br/>Can be stopped/replaced"])
    I ==> C

    classDef i fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class I i
    class C c
```

```mermaid
flowchart LR
    SRC["🌑 <b>eclipse</b><br/>source code"] -- "Build" --> IMG[/"🖼️ <b>Docker Image</b><br/>Apache Tomcat · NGINX+<br/>Java · 📁"/]
    IMG ==> CON(["📦 <b>Docker Container</b><br/>Java · Apache Tomcat · NGINX+<br/>📁 JAR · Environment Variables"])

    classDef src fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef img fill:#cffafe,stroke:#0891b2,color:#164e63,stroke-width:2px
    classDef con fill:#fef08a,stroke:#111827,color:#111827,stroke-width:3px
    class SRC src
    class IMG img
    class CON con
```

**Build images; run containers.**

---

## From Source Code to Running Container

The lifecycle is a chain of transformations

```mermaid
flowchart LR
    S["📝 <b>SOURCE</b><br/>code + tests"]
    A["☕ <b>ARTIFACT</b><br/>JAR / app output"]
    I[/"🖼️ <b>IMAGE</b><br/>packaged runtime"/]
    C(["▶️ <b>CONTAINER</b><br/>running instance"])
    S ==> A ==> I ==> C

    classDef s fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef a fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef i fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#d1fae5,stroke:#059669,color:#064e3b,stroke-width:2px
    class S s
    class A a
    class I i
    class C c
```

**Each step should be repeatable and observable.**

---

## The Image as a Deployment Contract

An image records what the runtime should expect

- Base runtime and required dependencies
- Application artifact and filesystem layout
- Default command or entry point
- Expected port and process behaviour
- Versioned package that can be stored and reused

> [!CAUTION]
> **NOT EVERYTHING BELONGS INSIDE:** Database endpoints, credentials and environment-specific settings should remain configurable outside the image.

---

## Designing a Good Container Image

Smaller, clearer and more predictable is usually better

- Start from a suitable base image
- Install only required runtime dependencies
- Copy only the application files needed at runtime
- Use a clear startup command
- Avoid manual changes inside running containers
- Prefer non-root execution where practical

---

## Containers Are Disposable

Treat running instances as replaceable

| 🔴 **MANUAL REPAIR** | 🟢 **REPLACEABLE INSTANCE** |
|---|---|
| SSH in | Stop failed container |
| Change files | Start a new one |
| Hope it keeps working | Same image, same contract |

**Repeatability matters more than rescuing a single instance.**

---

## What About State?

Important data should outlive a container instance

- Container runtime files are not a reliable database
- Replacing a container should not delete business data
- State belongs in an external service or managed volume
- Backups, permissions and lifecycle must be designed intentionally
- Stateless application containers are easier to scale and replace

---

## Persistence Is an Architectural Decision

Separate the lifecycle of compute from the lifecycle of data

```mermaid
flowchart LR
    A(["📦 <b>APPLICATION CONTAINER</b><br/>Runs code<br/>Can be replaced<br/>Scales horizontally"])
    P[("💾 <b>PERSISTENT DATA</b><br/>Database<br/>Volume<br/>Object storage")]
    A ==> P

    classDef a fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef p fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:3px
    class A a
    class P p
```

**The container should not be the system of record.**

---

## Containers Need Networking

Services communicate through explicit interfaces

- A containerised service still listens on a port
- Ports may be internal, published or routed through another component
- Service names and endpoints replace hard-coded machine addresses
- Network policy still matters for access control
- Troubleshooting still asks: process, port, route, rule, response?

---

## Configuration and Secrets

Same image, different environments

```mermaid
flowchart LR
    I[/"🖼️ <b>IMAGE</b><br/>Same application package"/]
    C{{"⚙️ <b>CONFIG</b><br/>Environment-specific values<br/>Profiles<br/>Service URLs"}}
    R(["▶️ <b>RUNTIME</b><br/>Container starts with<br/>supplied settings"])
    I ==> R
    C ==> R

    classDef i fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef r fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class I i
    class C c
    class R r
```

**Do not hide environment-specific decisions inside the image.**

---

## Isolation Is Not Absolute Security

Containers reduce some risks and introduce others

- Shared kernel means host security still matters
- Images can contain vulnerable or outdated packages
- Overly privileged containers increase risk
- Secrets should not be built into images
- Least privilege still applies to users, files, network and identity

---

## Benefits and Trade-offs

Containerisation is useful because it changes the deployment boundary

| ✅ **BENEFITS** | ⚠️ **TRADE-OFFS** |
|---|---|
| Portability | New concepts |
| Consistency | Image security |
| Fast startup | Networking complexity |
| Efficient density | State management |
| Repeatable delivery | Operational discipline |

**Use containers because they solve a deployment problem — not because they are fashionable.**

---

## Basic Docker functions

- Images can be tagged with, for example, different version numbers
- Images can be pushed to a repository or saved to a file system
- Images can be pulled from the repository
- Images can be used to run containers
- Changes made to containers can be “committed” to images

```mermaid
flowchart LR
    DF[/"📄 Dockerfile"/]
    subgraph PC["💻 My computer"]
        direction LR
        subgraph LOCAL["Local Docker instance"]
            direction TB
            IM[["🖼️ Images"]]
            CT[["⚙️ Containers"]]
        end
        BK[("💾 backup.tar")]
    end
    RG[("🐳 Docker registry")]
    DF == "build" ==> IM
    IM -- "tag" --> IM
    IM == "push" ==> RG
    RG == "pull" ==> IM
    IM -- "save" --> BK
    BK -- "load" --> IM
    IM == "run" ==> CT
    CT -. "commit" .-> IM
    CT -- "stop / start / restart" --> CT

    classDef df fill:#ffffff,stroke:#1e3a8a,color:#1e3a8a,stroke-width:2px
    classDef im fill:#4b5563,stroke:#111827,color:#ffffff,stroke-width:2px
    classDef ct fill:#4b5563,stroke:#111827,color:#ffffff,stroke-width:2px
    classDef bk fill:#dbeafe,stroke:#1e3a8a,color:#1e3a8a,stroke-width:2px
    classDef rg fill:#2496ed,stroke:#0b5394,color:#ffffff,stroke-width:2px
    class DF df
    class IM im
    class CT ct
    class BK bk
    class RG rg
    style PC fill:#f3f4f6,stroke:#6b7280,stroke-dasharray: 5 5
    style LOCAL fill:#e5e7eb,stroke:#6b7280,stroke-dasharray: 5 5
```

---

## Practical Vocabulary

| Term | Meaning |
|---|---|
| 🖼️ **Image** | packaged, versioned deployment artifact |
| ▶️ **Container** | running instance of an image |
| 📄 **Image definition / Dockerfile** | instructions to build the image |
| 🏬 **Registry** | place to store and retrieve images |
| 💾 **Volume** | persistent or shared data location |
| 🌐 **Network** | communication boundary between containers and services |

---

## Back to Product and Coupon

Containerisation changes the packaging boundary, not the architecture by itself

```mermaid
flowchart LR
    P["🛒 <b>PRODUCT</b><br/>Own process<br/>Own image<br/>Own configuration"]
    C["🎟️ <b>COUPON</b><br/>Separate process<br/>Separate image<br/>Separate API"]
    D[("🗄️ <b>DATA</b><br/>External database<br/>Persistent state<br/>Managed separately")]
    P -- "API" --> C
    P --> D
    C --> D

    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class P p
    class C c
    class D d
```

**Containers package services; architecture connects them.**

---

## Key Takeaways

Containerisation is a design choice, not just a command set

- A container is a packaged process with isolation boundaries
- An image is the repeatable artifact; a container is a running instance
- Containers are lightweight because they share the host kernel
- Important state should live outside disposable container instances
- Configuration, networking and security still require deliberate design
- Next: running multiple cooperating services

**Question to carry forward: what assumptions about the host have we removed, and which still remain?**
