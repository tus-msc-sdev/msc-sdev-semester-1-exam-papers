# Lecture#7.1 Orchestration and Kubernetes Foundation

| File             | [![pdf] Lecture#7.1 Orchestration and Kubernetes Foundation][o-link] | [![moodle]][m-link] |
|------------------|----------------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                      |                     |
| **Author**       | Mary Giblin                                                          |                     |
| **Created**      | Oct 23, 2026 - 10:46:13                                              |                     |
| **Modification** | Oct 23, 2026 - 10:46:13                                              |                     |
|                  |                                                                      |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=979968>
[o-link]: <../original/049-lecture-7-1-orchestration-and-kubernetes-foundation-m-r979968.pdf>
[i-link]: <../md-png/049-lecture-7-1-orchestration-and-kubernetes-foundation-m-r979968.md>

---

Masters of Science in Software Design – Cloud Native

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Orchestration and Kubernetes Foundations

From multi-container apps to desired-state platforms

![Kubernetes logo: a blue ship's wheel above the word kubernetes](images/lecture-7-1-orchestration-and-m-r979968/page02-1.png)

| ❓ **Key question** | 🧵 **Course thread** | 🔎 **Evidence mindset** |
|---|---|---|
| What must the platform manage when containers become a system? | Images + state + networking now become orchestrated workloads. | Observe behaviour, not just configuration. |

---

## Monolithic to Microservices Architecture

```mermaid
flowchart LR
    subgraph MONO["🧱 Monolithic Architecture"]
        direction TB
        UI1["🖥️ User Interface"] --- BL["⚙️ Business Layer"] --- DI[("🗄️ Data Interface")]
    end
    subgraph MICRO["🧩 Microservices Architecture"]
        direction TB
        MUI["🖥️ Microservice UI"]
        MS0["Microservice"]
        MS1["Microservice"] <--> D1[("DB")]
        MS2["Microservice"] <--> D2[("DB")]
        MS3["Microservice"] <--> D3[("DB")]
        MUI --> MS1
        MS0 --> MS2
        MS0 --> MS3
    end
    MONO ==> MICRO

    classDef ui fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef bl fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef di fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-width:2px
    classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef cyan fill:#cffafe,stroke:#0891b2,color:#164e63,stroke-width:2px
    classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef orange fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef db fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    class UI1 ui
    class BL bl
    class DI di
    class MUI red
    class MS0 cyan
    class MS1 green
    class MS2 cyan
    class MS3 orange
    class D1,D2,D3 db
    style MONO fill:#f8fafc,stroke:#64748b,stroke-width:2px
    style MICRO fill:#f8fafc,stroke:#64748b,stroke-width:2px
```

🛒 **amazon** · 🎬 **NETFLIX** · 🎵 **Spotify**

---

## Application Anatomy

```mermaid
flowchart LR
    subgraph APP["🏛️ The application"]
        direction TB
        WS["🌐 Web Server"]
        AS["⚙️ Application Server"]
        DB[("🗄️ Database")]
    end
    subgraph SVC["🧩 ...is really many services"]
        direction TB
        L["🔑 Login Service"]
        PU["📤 Photo Upload"]
        LI["👍 Like Service"]
        CO["💬 Comment Service"]
        PR["👤 Profile Service"]
        LO["📜 Logging Service"]
        PP["🖼️ Photo Processing"]
        FR["🤝 Friend Requests"]
    end
    AS ==> SVC

    classDef dark fill:#0c4a6e,stroke:#082f49,color:#ffffff,stroke-width:2px
    classDef svc fill:#164e63,stroke:#22d3ee,color:#ffffff,stroke-width:2px
    class WS,AS,DB dark
    class L,PU,LI,CO,PR,LO,PP,FR svc
    style APP fill:#ffffff,stroke:#1e3a8a,stroke-width:2px
    style SVC fill:#a5f3fc,stroke:#0891b2,stroke-width:2px
```

---

## Pets vs Cattle

![Pets vs Cattle: a sad-eyed cartoon cat inside an upward arrow labelled Scale Up, versus a herd of dairy cows with milk churns inside a right-pointing arrow labelled Scale Out](images/lecture-7-1-orchestration-and-m-r979968/page05-1.png)

| 🐱 **Pets — Scale Up** | 🐄 **Cattle — Scale Out** |
|---|---|
| One precious server, made bigger | Many identical instances, added or replaced |

---

## Traditional, VM and Container Deployment

```mermaid
block-beta
  columns 9
  space:3 va1["App 1"] va2["App 2"] va3["App 3"] space:3
  space:3 vb1["Bins/Lib"] vb2["Bins/Lib"] vb3["Bins/Lib"] ca1["App 1"] ca2["App 2"] ca3["App 3"]
  space:3 vg1["Guest OS"] vg2["Guest OS"] vg3["Guest OS"] cb1["Bins/Lib"] cb2["Bins/Lib"] cb3["Bins/Lib"]
  ta1["App 1"] ta2["App 2"] ta3["App 3"] vh["Hypervisor"]:3 cr["Container Runtime"]:3
  tos["Operating System"]:3 vos["Operating System"]:3 cos["Operating System"]:3
  tin["Infrastructure"]:3 vin["Infrastructure"]:3 cin["Infrastructure"]:3
  tl["🖥️ Traditional Deployment"]:3 vl["🗄️ Deployment with VMs"]:3 cl["🐳 Container Deployment"]:3

  classDef app fill:#1e3a8a,stroke:#1e3a8a,color:#ffffff
  classDef lib fill:#e0e7ff,stroke:#4f46e5,color:#312e81
  classDef guest fill:#fef3c7,stroke:#d97706,color:#78350f
  classDef layer fill:#99f6e4,stroke:#0d9488,color:#134e4a
  classDef label fill:#ffffff,stroke:#ffffff,color:#0f172a
  class ta1,ta2,ta3,va1,va2,va3,ca1,ca2,ca3 app
  class vb1,vb2,vb3,cb1,cb2,cb3 lib
  class vg1,vg2,vg3 guest
  class tos,tin,vh,vos,vin,cr,cos,cin layer
  class tl,vl,cl label
```

---

## Challenges without container orchestration

```mermaid
flowchart LR
    M["📦📦📦📦<br/>Multiple Services<br/>running inside<br/>containers"]
    C1["👥 Increases the human cost<br/>of running services"]
    C2["💸 Increases the size of bills<br/>from public cloud providers"]
    C3["🧩 Increases the complexity of<br/>running something new in production"]
    C4["📈 Scaling was difficult"]
    C5["🛠️ Setting up services manually"]
    C6["🚑 Manual work of fixing<br/>if a node crashes"]
    M -.-> C1 & C2 & C3 & C4 & C5 & C6

    classDef m fill:#ccfbf1,stroke:#0f766e,color:#134e4a,stroke-width:2px
    classDef c fill:#f1f5f9,stroke:#475569,color:#0f172a,stroke-width:1px,stroke-dasharray: 4 3
    class M m
    class C1,C2,C3,C4,C5,C6 c
```

### After Compose: What Still Hurts?

Compose describes an app on one Docker host

| ✅ **Compose solves** | 🛠️ **Still manual** | ☸️ **Need orchestration** |
|---|---|---|
| Start related containers | Where should containers run? | Maintain desired state |
| Declare networks and volumes | Who restarts failed work? | Schedule work |
| Recreate a local topology | How are replicas maintained? | Recover and update safely |

**Key shift: from starting containers to operating workloads.**

---

## What is Container Orchestration?

A process of automating the operational effort, including provision, scaling, availability, deployment, networking and lifecycle management of containers to run containerized workloads.

### How does Container Orchestration Work?

```mermaid
flowchart TB
    T(["👩‍💻 DevOps Teams"])
    F[/"📄 Configuration File (YAML or JSON)"/]
    P{{"☸️ Container Orchestration Platform"}}
    subgraph C["📦 Containers"]
        direction LR
        S["📅 Schedules"] --> H["🎯 Identifies Perfect Host"] --> D["🚀 Deploys"] --> L["♻️ Manages Lifecycle"]
        L -.-> S
    end
    T -- "Set configurations" --> F
    F -- "Gives the stored information" --> P
    P ==> C

    classDef team fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-width:2px
    classDef file fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e,stroke-width:2px
    classDef plat fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef step fill:#ffffff,stroke:#64748b,color:#0f172a
    class T team
    class F file
    class P plat
    class S,H,D,L step
    style C fill:#ccfbf1,stroke:#0f766e,stroke-width:3px
```

**Orchestration is reconciliation, not a one-time command.**

---

## Orchestration Is a Control Problem

The platform continuously compares actual state with desired state

```mermaid
flowchart LR
    DS["📋 <b>Desired state</b><br/>• 3 Product replicas<br/>• 1 Coupon service<br/>• Healthy endpoints"]
    OB["🔍 <b>Observe</b><br/>• What is running?<br/>• What is healthy?<br/>• What changed?"]
    AC["⚙️ <b>Act</b><br/>• Create<br/>• Replace<br/>• Reschedule<br/>• Route"]
    AS[("🖥️ <b>Actual state</b><br/>Pods, nodes, events,<br/>health, resources")]
    DS ==> OB ==> AC ==> AS
    AS == "🔁 Reconciliation loop" ==> DS

    classDef ds fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef ob fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef ac fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef as fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class DS ds
    class OB ob
    class AC ac
    class AS as
```

**Orchestration is reconciliation, not a one-time command.**

---

## Kubernetes in One Sentence

A platform for declaring and maintaining containerised application state

| 📝 **Declare** | 📅 **Schedule** | 🔧 **Maintain** |
|---|---|---|
| Describe workloads, services, configuration and policy as objects. | Place workloads on available nodes based on constraints and resources. | Replace failed work, route traffic and roll out changes toward desired state. |

> [!IMPORTANT]
> Kubernetes manages desired state; your application still needs sound design.

---

## Kubernetes Cluster Mental Model

Control plane makes decisions; worker nodes run workloads

```mermaid
flowchart LR
    subgraph CP["⚙️ Control Plane"]
        direction TB
        API["🗄️ <b>API Server</b><br/>Entry point for kubectl<br/>and other clients."]
        SCH["📅 <b>Scheduler</b><br/>Chooses which worker node<br/>should run a new Pod."]
        CTL["🔄 <b>Controllers</b><br/>Continuously compare actual state<br/>with desired state and take<br/>corrective action."]
        ETCD[("🛢️ <b>etcd</b><br/>Stores cluster state<br/>and configuration.")]
    end
    subgraph WA["🖥️ Worker Node A"]
        direction TB
        KA["⚙️ kubelet"] --- RA["📦 container runtime"] --- PA["🧊 Pods / workloads"]
    end
    subgraph WB["🖥️ Worker Node B"]
        direction TB
        KB["⚙️ kubelet"] --- RB["📦 container runtime"] --- PB["🧊 Pods / workloads"]
    end
    K["👥 <b>kubectl / API clients</b><br/>Users and tools submit<br/>desired state."]
    K == "Submit desired state<br/>(via kubectl / API)" ==> CP
    CP <== "→ schedule / manage workloads<br/>← status / health" ==> WA
    CP <== "→ schedule / manage workloads<br/>← status / health" ==> WB

    classDef cp fill:#ffffff,stroke:#7c3aed,color:#2e1065,stroke-width:1px
    classDef wn fill:#ffffff,stroke:#2563eb,color:#1e3a8a
    classDef k fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class API,SCH,CTL,ETCD cp
    class KA,RA,PA,KB,RB,PB wn
    class K k
    style CP fill:#ede9fe,stroke:#7c3aed,stroke-width:2px
    style WA fill:#dbeafe,stroke:#2563eb,stroke-width:2px
    style WB fill:#dbeafe,stroke:#2563eb,stroke-width:2px
```

> [!TIP]
> **Control plane role: it does not run the application itself.** It stores intent, decides placement, monitors the cluster, and works to keep actual state aligned with desired state.

**The control plane is the brain of the cluster:** it receives intent, makes decisions, and coordinates the workers.

---

## From Container Concepts to Kubernetes Objects

The same design concerns reappear with new names

| What we already know | | Kubernetes concept |
|---|---|---|
| 📦 **Container image** — a packaged application and its dependencies. | → | 📄 **Image used by a Pod / Deployment** — same image, now scheduled by Kubernetes across the cluster. |
| 🧊 **Running container** — a single running instance of an image. | → | 🔷 **Pod** — Pod runs one or more containers. |
| 📚 **Replicated workload** — multiple instances for high availability and scale. | → | 🔄 **Deployment** — keeps the desired number of replicas running. |
| 🔗 **Network endpoint** — a way to reach a container (for example, a port). | → | 🌐 **Service** — provides stable access to Pods (e.g. a stable IP or DNS name). |
| 🛢️ **Persistent data** — data that outlives a container. | → | 💾 **PVC / PersistentVolume** — storage survives Pod replacement. |
| ⚙️ **Runtime configuration** — configuration separate from the image (e.g. env vars). | → | 📝 **ConfigMap / Secret** — configuration supplied separately from the image. |

### A simple mental model

```mermaid
flowchart TB
    DEP["⚙️ <b>Deployment</b><br/>Keeps the desired number<br/>of Pods running."]
    subgraph PODS["🔷 Pods — run one or more containers"]
        IMG["📦 <b>Container image</b><br/>Application and dependencies.<br/><i>Pods run images.</i>"]
    end
    SVC["🌐 <b>Service</b><br/>Provides stable access to Pods<br/>(e.g. ClusterIP or DNS)."]
    CM["📝 <b>ConfigMap / Secret</b><br/>Provides configuration<br/>(e.g. environment variables, files)."]
    PVC[("💾 <b>PVC / PersistentVolume</b><br/>Provides persistent storage<br/>for Pods (e.g. a data volume).")]
    DEP == "manages" ==> PODS
    SVC -- "stable access" --> PODS
    CM -- "configuration" --> PODS
    PVC -- "persistent storage" --> PODS

    classDef dep fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef img fill:#ffffff,stroke:#2563eb,color:#1e3a8a
    classDef svc fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef cm fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-width:2px
    classDef pvc fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class DEP dep
    class IMG img
    class SVC svc
    class CM cm
    class PVC pvc
    style PODS fill:#dbeafe,stroke:#2563eb,stroke-width:2px
    linkStyle 1 stroke:#d97706,stroke-width:2px
    linkStyle 2 stroke:#0d9488,stroke-width:2px
    linkStyle 3 stroke:#2563eb,stroke-width:2px
```

> [!TIP]
> **Key idea: container concepts still matter;** Kubernetes adds cluster-level management objects.

---

## Scheduling Needs Resource Intent

The scheduler needs information to make good placement decisions

### 1. Without resource intent

Kubernetes knows the image, but not how much CPU or memory it needs.

```mermaid
block-beta
  columns 3
  wn["🖥️ Worker node · 4 CPU · 8 GiB RAM"]:3
  a["Pod A"] b["Pod B"] c["Pod C"]
  d["Pod D"] e["Pod E"] f["Pod F"]

  classDef node fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  classDef blue fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef purple fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
  classDef yellow fill:#fef3c7,stroke:#d97706,color:#78350f
  classDef teal fill:#ccfbf1,stroke:#0d9488,color:#134e4a
  class wn node
  class a red
  class b blue
  class c green
  class d purple
  class e yellow
  class f teal
```

> [!WARNING]
> Pods may all be scheduled, but they can compete for resources, leading to poor performance or instability.

### 2. Requests

Specify the minimum CPU and memory needed for scheduling.

```yaml
resources:
  requests:
    cpu: "250m"       # 0.25 CPU
    memory: "256Mi"
```

**Used by the scheduler to decide placement**

```mermaid
block-beta
  columns 3
  wn["🖥️ Worker node · 4 CPU · 8 GiB RAM"]:3
  p["🛒 Product Pod<br/>500m CPU<br/>512 MiB"] c["🎟️ Coupon Pod<br/>250m CPU<br/>256 MiB"] x["⛔ Not enough capacity<br/>for another Pod<br/>requesting 1 CPU"]

  classDef node fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef p fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
  classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef x fill:#ffffff,stroke:#94a3b8,color:#334155,stroke-dasharray: 5 4
  class wn node
  class p p
  class c c
  class x x
```

### 3. Limits

Set an upper boundary on resource usage at runtime.

```yaml
resources:
  limits:
    cpu: "500m"       # 0.5 CPU
    memory: "512Mi"
```

**Enforced while the container is running**

| | |
|---|---|
| 🧮 **CPU limit** | If the container uses more CPU than the limit, it can be throttled (slowed down). |
| 🧠 **Memory limit** | If the container uses more memory than the limit, it may be terminated (Out of Memory). |

### Why this matters

Resource settings influence more than just scheduling.

| 📅 Scheduling | ⏱️ Performance | 🛡️ Resilience | ↔️ Scaling | 💰 Cost | ✅ Reliability |
|---|---|---|---|---|---|
| Requests influence where Pods can run. | Reduces contention between workloads. | Prevents one workload from destabilising others. | Resource metrics can inform autoscaling. | Avoid over-requesting or under-requesting resources. | Unrealistic limits can cause throttling or memory termination. |

> [!IMPORTANT]
> **Requests** express scheduling intent. **Limits** establish runtime boundaries. Both affect reliability, scalability and cost.

---

## Running Is Not the Same as Healthy

Kubernetes needs health signals from the application

```mermaid
flowchart LR
    R["1️⃣ <b>Running</b><br/>The container process<br/>is started and exists.<br/><br/>📦▶️ Container process<br/>is running"]
    L["2️⃣ <b>Live</b><br/>The application is healthy<br/>and should not be restarted.<br/><br/>💓 Liveness probe<br/>e.g. /actuator/health"]
    Y["3️⃣ <b>Ready</b><br/>The application is ready<br/>to receive traffic.<br/><br/>👥 Readiness probe<br/>e.g. /actuator/health<br/>+ dependency checks"]
    R ==> L ==> Y

    classDef r fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef l fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef y fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class R r
    class L l
    class Y y
```

| | 1️⃣ Running | 2️⃣ Live | 3️⃣ Ready |
|---|---|---|---|
| **What this means** | The container has started. The main process is running. Kubernetes keeps the container alive. This does not mean the application is working correctly. | Kubernetes checks if the application is alive and healthy (liveness probe). If the check fails, the container is restarted. Prevents stuck or broken processes from continuing to run. | Kubernetes checks if the application can handle traffic (readiness probe). If the check fails, the Pod is removed from Service endpoints. Prevents traffic being sent to a pod that is starting up or has a dependency issue (e.g. no DB). |
| ⚠️ **Example failure reasons** | Process has crashed · Application is stuck · Infinite loop | *Liveness probe fails:* Deadlock or unresponsive · Health endpoint returns error · Process is running but not functioning | *Readiness probe fails:* Database not available · External service not reachable · Still starting up · Application initialising |

> [!TIP]
> **Running** means the process exists. **Live** means it should not be restarted. **Ready** means it can receive traffic.

---

## Kubernetes Is Not Magic

It amplifies good design and exposes weak assumptions

| | |
|---|---|
| 🖼️ **Images** — still need to be well designed. | Kubernetes will run the container you give it. |
| 📝 **Configuration** — still needs to be externalised. | Use ConfigMaps, Secrets and environment variables. |
| 🛢️ **State** — still needs deliberate ownership. | Use persistent storage and plan for data lifecycle. |
| 💓 **Health checks** — must reflect useful behaviour. | Liveness and readiness probes need to check what really matters. |
| 🔗 **Dependencies** — can still be bottlenecks. | External services (databases, APIs, etc.) must be considered and designed for resilience. |

> [!CAUTION]
> **If the application cannot start reliably in one container, Kubernetes will not fix it.** Kubernetes will repeatedly try to run the desired state, but it cannot fix an image, configuration or application that always fails.

```mermaid
flowchart LR
    subgraph ONE["Single container (no replicas) — application fails to start"]
        P0["🔷 Pod<br/>📦❌ CrashLoopBackOff"]
    end
    subgraph THREE["Multiple replicas (desired state = 3) — one instance fails, others keep running"]
        direction LR
        P1["🔷 Pod<br/>📦✅ Running"]
        P2["🔷 Pod<br/>📦❌ CrashLoopBackOff"]
        P3["🔷 Pod<br/>📦✅ Running"]
    end
    ONE ~~~ THREE

    classDef bad fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef good fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class P0,P2 bad
    class P1,P3 good
    style ONE fill:#fff1f2,stroke:#dc2626,stroke-width:2px
    style THREE fill:#f0fdf4,stroke:#16a34a,stroke-width:2px
```

| ❌ Single container | ✅ Multiple replicas |
|---|---|
| Kubernetes will keep restarting this container, but it cannot fix a broken image or misconfiguration. | Kubernetes maintains the desired state and replaces failed instances. Kubernetes provides the mechanisms for high availability, but the application must be designed to work correctly when replicated. |

> [!IMPORTANT]
> **Kubernetes provides the platform, not the application logic.** Reliable systems come from good images, configuration, state management, health checks and resilient dependencies.

---

## Where This Sequence Goes

Orchestration topics as engineering questions

```mermaid
flowchart LR
    A["❓ <b>7.1 Foundations</b><br/>Why orchestration?"]
    B["🧊 <b>7.2 Workloads</b><br/>Pods, Deployments,<br/>resources, probes"]
    C["🔗 <b>7.3 Services</b><br/>Networking, config,<br/>secrets, state"]
    D["⚙️ <b>7.4 Operations</b><br/>Scaling, updates,<br/>resilience"]
    E["🛡️ <b>7.5 Operate</b><br/>Observe, secure,<br/>optimise"]
    A ==> B ==> C ==> D ==> E

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef d fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef e fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    class A a
    class B b
    class C c
    class D d
    class E e
```

> [!TIP]
> The through-line is evidence: what does the platform do, and what remains your responsibility?

---

## Lecture 7.1 Takeaways

- Orchestration maintains desired state through a control loop
- Kubernetes separates declared intent from actual cluster state
- Scheduling requires resource and constraint information
- Health signals matter because running is not enough
- Kubernetes does not remove application design responsibilities
