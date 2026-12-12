# Kubernetes Workloads and Desired State

| File             | [![pdf] Lecture#7.2_Kubernetes Workloads and Desired State][o-link] | [![moodle]][m-link] |
|------------------|---------------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                     |                     |
| **Author**       | Mary Giblin                                                         |                     |
| **Created**      | Oct 23, 2026 - 14:29:36                                             |                     |
| **Modification** | Oct 23, 2026 - 14:29:36                                             |                     |
|                  |                                                                     |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=979987>
[o-link]: <../original/050-lecture-7-2-kubernetes-workloads-and-desired-state-m-r979987.pdf>
[i-link]: <../md-png/050-lecture-7-2-kubernetes-workloads-and-desired-state-m-r979987.md>

---

Masters of Science in Software Design – Cloud Native

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Kubernetes Workloads and Desired State

Pods, Deployments, resources, probes and troubleshooting

![Kubernetes logo: a blue ship's wheel above the word kubernetes](images/lecture-7-1-orchestration-and-m-r979968/page02-1.png)

| ❓ **Key question** | 🧵 **Course thread** | 🔎 **Evidence mindset** |
|---|---|---|
| What must the platform manage when containers become a system? | Images + state + networking now become orchestrated workloads. | Observe behaviour, not just configuration. |

---

## Kubernetes Objects

- Kubernetes objects are persistent entities provided by Kubernetes for deploying, maintaining, and scaling applications.
- Kubernetes uses these entities to represent the state of your cluster.
- The objects can describe:
  - What containerized applications are running (and on which nodes)
  - The resources available to those applications
  - The policies around how those applications behave, such as restart policies, upgrades, and fault-tolerance

To work with Kubernetes objects (i.e., to create, modify, or delete them) you'll need to use the Kubernetes API. When you use the kubectl command-line interface, for example, the CLI makes the necessary Kubernetes API calls for you.

---

## Kubernetes Objects: A Simple Mental Model

How the main resources relate — from cluster boundary to running workload and stable access

```mermaid
flowchart LR
    subgraph CL["☸️ CLUSTER — the Kubernetes environment containing worker nodes and resources"]
        subgraph NS["🏷️ NAMESPACE — logical scope for organising and isolating resources"]
            direction LR
            DEP["⚙️ <b>Deployment</b><br/>Declares the desired workload<br/>and manages updates"]
            RS["🔁 <b>ReplicaSet</b><br/>keeps replica count"]
            DEP --> RS
            subgraph PODS["🔷 Pods — smallest deployable unit; runs one or more containers"]
                direction LR
                P1["Pod<br/>app 1"]
                P2["Pod<br/>app 2"]
                P3["Pod<br/>app 3"]
            end
            SVC{{"🌐 <b>Service</b><br/>stable access to<br/>changing Pods"}}
            RS ==> PODS
            SVC -.-> PODS
        end
    end

    classDef dep fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef rs fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef pod fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef svc fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class RS rs
    class DEP dep
    class P1,P2,P3 pod
    class SVC svc
    style CL fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style NS fill:#ffffff,stroke:#0891b2,stroke-width:2px
    style PODS fill:#f8fafc,stroke:#94a3b8,stroke-width:1px
```

*Cluster is the environment; the other items shown are Kubernetes API resources.*

| What each term means | |
|---|---|
| ☸️ **Cluster** | The Kubernetes environment as a whole: control plane plus worker nodes and their resources. |
| 🏷️ **Namespace** | A logical boundary used to organise, scope and separate groups of Kubernetes resources. |
| ⚙️ **Deployment** | A workload controller that declares the desired number of Pods and manages rollout and rollback. |
| 🔁 **ReplicaSet** | Maintains the requested number of matching Pods. Deployments normally manage ReplicaSets for you. |
| 🔷 **Pod** | The smallest deployable Kubernetes unit. A Pod runs one or more tightly coupled containers. |
| 🌐 **Service** | Provides a stable network identity and endpoint for reaching a changing set of Pods. |

> [!TIP]
> **Key idea:** Deployment → ReplicaSet → Pods controls the workload; a Service gives stable access; a Namespace scopes the resources inside the Cluster.

---

## Desired State as a Contract

You declare what should exist; controllers reconcile what does exist

```mermaid
flowchart LR
    S[/"📝 <b>Specification</b><br/>Deployment says:<br/>run 3 replicas of image X"/]
    C{{"🔄 <b>Controller</b><br/>Compares actual state<br/>with declared state"}}
    K[("☸️ <b>Cluster state</b><br/>Pods created, replaced,<br/>updated or removed")]
    S ==> C ==> K

    classDef s fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef k fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class S s
    class C c
    class K k
```

**Desired state is only useful when it can be observed and reconciled.**

---

## Pod: The Smallest Deployable Unit

A Pod provides a shared runtime context for one or more containers

```mermaid
flowchart LR
    subgraph POD["🔷 Pod — shared IP address · shared lifecycle · shared volumes · one scheduling unit"]
        direction LR
        A(["📦 <b>Container A</b><br/>app process"])
        B(["🧩 <b>Container B</b><br/>sidecar/helper"])
        A <-.-> B
    end

    classDef a fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class A a
    class B b
    style POD fill:#dbeafe,stroke:#2563eb,stroke-width:3px
```

**Pod is the object Kubernetes schedules.**

---

## Why Not Manage Pods Directly?

Pods are disposable; controllers provide continuity

```mermaid
flowchart LR
    BP["🔷 <b>Bare Pod</b><br/>Exists, but no higher-level<br/>intent keeps it replaced<br/>after deletion."]
    D["⚙️ <b>Deployment</b><br/>Declares desired workload<br/>and update strategy."]
    R["🔁 <b>ReplicaSet</b><br/>Maintains the number<br/>of Pod replicas."]
    BP ==> D ==> R

    classDef bp fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef d fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef r fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class BP bp
    class D d
    class R r
```

**Create Deployments, inspect Pods.**

---

## Labels and Selectors Connect Objects

Loose coupling lets Services and controllers find the right Pods

```mermaid
flowchart LR
    L["🏷️ <b>Pod labels</b><br/>app=product<br/>version=v1"]
    S{{"🎯 <b>Selector</b><br/>app=product"}}
    V(["🌐 <b>Service</b><br/>routes to matching Pods"])
    L ==> S ==> V

    classDef l fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef s fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef v fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class L l
    class S s
    class V v
```

**Labels are simple, but they are how Kubernetes objects form a system.**

---

## Resource Requests and Limits

Make capacity expectations visible to the scheduler

| 📥 **Request** | 🚧 **Limit** | 📊 **Evidence** |
|---|---|---|
| What this workload expects to need. Used for scheduling. | Upper boundary for usage. Protects the node. | Watch what happens under load. Tune from data. |

```yaml
resources:
  requests: { cpu: "250m", memory: "256Mi" }
  limits:   { cpu: "500m", memory: "512Mi" }
```

---

## Probes: Platform Decisions Need Application Signals

Liveness and readiness answer different questions

| 💓 **Liveness probe** | 🚦 **Readiness probe** | ⏳ **Startup probe** |
|---|---|---|
| Is this container stuck and should it be restarted? | Should this Pod receive traffic now? | Does this app need extra startup time before other probes run? |

> [!WARNING]
> Bad probes can cause outages. Good probes turn application knowledge into safe platform action.

---

## Failure Experiment: Delete a Pod

What should Kubernetes do when actual state changes?

```mermaid
flowchart LR
    B["📋 <b>Before</b><br/>Deployment wants<br/>3 replicas"]
    A["🗑️ <b>Action</b><br/>Delete one Pod<br/>intentionally"]
    O["👀 <b>Observe</b><br/>ReplicaSet detects<br/>only 2 remain"]
    R["✅ <b>Result</b><br/>Replacement Pod<br/>is created"]
    B ==> A ==> O ==> R

    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef a fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef o fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef r fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class B b
    class A a
    class O o
    class R r
```

- Record time to replacement
- Record client-visible effect
- Use events and logs as evidence

---

## Inspecting Workloads

Status explains what Kubernetes is trying to do

```bash
kubectl get deploy,pods
kubectl describe deployment product
kubectl describe pod <pod-name>
kubectl logs <pod-name>
kubectl get events --sort-by=.lastTimestamp
```

> [!TIP]
> **Read status as evidence:** Pending, Running, CrashLoopBackOff and ImagePullBackOff are clues, not just errors.

---

## Product and Coupon as Workloads

Map the course application into Kubernetes objects

```mermaid
flowchart LR
    P["🛒 <b>Product Deployment</b><br/>replicas: 2<br/>image: product:v1"]
    C["🎟️ <b>Coupon Deployment</b><br/>replicas: 1<br/>image: coupon:v1"]
    D[("🗄️ <b>Database</b><br/>managed DB or<br/>stateful storage")]
    P ==> C ==> D

    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class P p
    class C c
    class D d
```

**The architecture is familiar; Kubernetes changes how the desired state is maintained.**

---

## Lecture 7.2 Takeaways

- Pods run containers but should usually be managed by controllers
- Deployments declare the workload and update strategy
- Labels and selectors connect workload objects together
- Requests, limits and probes make operational intent explicit
- Troubleshooting begins with status, events and logs
