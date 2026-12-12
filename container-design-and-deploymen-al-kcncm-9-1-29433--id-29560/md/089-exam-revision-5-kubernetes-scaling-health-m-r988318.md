# Exam_Revision#5_Kubernetes_Scaling_Health

| File             | [![pdf] Exam_Revision#5_Kubernetes_Scaling_Health][o-link] | [![moodle]][m-link] |
|------------------|------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                            |                     |
| **Author**       | OpenAI                                                     |                     |
| **Created**      | Nov 19, 2026 - 15:09:44                                    |                     |
| **Modification** | Nov 19, 2026 - 15:09:44                                    |                     |
|                  |                                                            |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=988318>
[o-link]: <../original/089-exam-revision-5-kubernetes-scaling-health-m-r988318.pdf>
[i-link]: <../md-png/089-exam-revision-5-kubernetes-scaling-health-m-r988318.md>

---

## Kubernetes Exam Revision

Scaling, Resilience and Health Management

> [!IMPORTANT]
> **Revision mindset:** explain behaviour, limitations and dependencies — not just Kubernetes features.

---

## Scaling & resilience and health management

| 🟢 **Scaling & resilience** | 🔵 **Health management** |
|---|---|
| *Five significant improvements, limitations or dependencies* | *Four significant mechanisms or considerations* |
| Capacity | Readiness |
| Availability | Liveness |
| Recovery | Startup |
| State | Meaningful checks / timing |
| Dependencies / resources | |

> [!TIP]
> **Exam pattern:** identify → explain platform behaviour → explain application consequence

---

## From 1 Product Pod to 4 replicas

A Deployment changes desired state — it does not guarantee four-times performance

```mermaid
flowchart LR
    ONE["🔷 <b>1 Product Pod</b><br/>Single running instance"]
    subgraph FOUR["🔁 Four replicas"]
        direction TB
        P1["<b>Pod 1</b><br/>Product"]
        P2["<b>Pod 2</b><br/>Product"]
        P3["<b>Pod 3</b><br/>Product"]
        P4["<b>Pod 4</b><br/>Product"]
    end
    D[/"📋 <b>Deployment desired state</b><br/>replicas: 4<br/><br/>ReplicaSet works to keep four<br/>matching Pods running."/]
    ONE ==> FOUR
    D -.-> FOUR

    classDef one fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    classDef pod fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    class ONE one
    class P1,P2,P3,P4 pod
    class D d
    style FOUR fill:#f0fdf4,stroke:#16a34a,stroke-width:1px
```

> [!CAUTION]
> 4 Pods do not automatically mean 4× performance, 4× resilience or a scalable whole system.

---

## Replicas serve two different goals

Capacity and resilience are related, but they are not the same property

| 📈 **Capacity** | 🛡️ **Resilience** |
|---|---|
| More replicas can process more concurrent work — if Product is the bottleneck and traffic reaches all usable replicas. | More than one healthy replica can allow Product to continue serving when one Pod fails. |

---

## Improvement 1 — Request-processing capacity

More replicas can handle more concurrent work — but only if Product is limiting the system

```mermaid
flowchart LR
    A["🔷 <b>1 Product Pod</b><br/>100 requests/sec"]
    B["🔷🔷🔷🔷 <b>4 Product Pods</b><br/>Potentially higher useful throughput"]
    A ==> B

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class A a
    class B b
```

- Parallelism can increase useful capacity.
- Improvement does not need to be exactly 4×.
- If Product is not the bottleneck, extra replicas may add little.
- Judge with workload evidence: throughput, latency and errors.

---

## Dependency 1 — A Service must distribute traffic

Four Pods add no useful capacity if requests do not reach them

```mermaid
flowchart LR
    C(["💻 <b>Client</b><br/>Requests"])
    S{{"🌐 <b>Product Service</b><br/>Stable endpoint<br/>selects Ready Pods"}}
    P1["✅ <b>Pod 1</b><br/>Ready"]
    P2["✅ <b>Pod 2</b><br/>Ready"]
    P3["✅ <b>Pod 3</b><br/>Ready"]
    P4["⛔ <b>Pod 4</b><br/>Not Ready"]
    C ==> S
    S --> P1 & P2 & P3
    S ~~~ P4

    classDef c fill:#ede9fe,stroke:#7c3aed,color:#5b21b6,stroke-width:2px
    classDef s fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef ok fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    classDef no fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    class C c
    class S s
    class P1,P2,P3 ok
    class P4 no
```

> [!NOTE]
> 4 Pods running ≠ 4 Pods receiving traffic. Labels, selectors and readiness determine usable capacity.

---

## Improvement 2 — Availability

Multiple replicas reduce dependence on one Product Pod

```mermaid
flowchart LR
    subgraph S1["❌ Single replica"]
        direction TB
        A1["Pod fails"] --> A2["Product temporarily unavailable"]
    end
    subgraph S4["✅ Four replicas"]
        direction TB
        B1["One Pod fails"] --> B2["Other healthy Pods may continue serving"]
    end
    S1 ==> S4

    classDef bad fill:#ffffff,stroke:#dc2626,color:#991b1b
    classDef good fill:#ffffff,stroke:#16a34a,color:#166534
    class A1,A2 bad
    class B1,B2 good
    style S1 fill:#fee2e2,stroke:#dc2626,stroke-width:2px
    style S4 fill:#dcfce7,stroke:#16a34a,stroke-width:2px
```

> [!TIP]
> **Better statement:** "Product-tier availability can improve" — not "the whole application is now highly available."

---

## Improvement 3 — Desired-state recovery

Kubernetes replaces missing replicas, but recovery still takes time

```mermaid
flowchart LR
    D["📋 <b>Desired</b><br/>4 Pods"]
    F["💥 <b>Failure</b><br/>1 Pod deleted"]
    O["👀 <b>Observed</b><br/>3 remain"]
    A["⚙️ <b>Action</b><br/>Replacement<br/>created"]
    R["✅ <b>Result</b><br/>Back toward 4"]
    D ==> F ==> O ==> A ==> R

    classDef d fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef f fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    classDef o fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef a fill:#ede9fe,stroke:#7c3aed,color:#5b21b6,stroke-width:2px
    classDef r fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class D d
    class F f
    class O o
    class A a
    class R r
```

- ReplicaSet detects the replica count is below desired state.
- A new Pod must be scheduled, started and become Ready.
- Capacity may be reduced during that interval.
- Recovery should be evaluated from both platform and client perspective.

---

## Limitation 1 — Application state

Horizontal scaling works best when replicas are interchangeable

| 🔵 **Requests** | 🔴 **Problem** | 🟢 **Better design** |
|---|---|---|
| **Request 1** → Product Pod 1 | If Pod 1 stores important session or application state locally, Pod 3 may not have it. | Externalise important shared or persistent state so any suitable replica can handle the next request. |
| **Request 2** → Product Pod 3 | | |

> [!IMPORTANT]
> **Key question:** can any Product replica correctly handle the next request?

---

## Limitation 2 — Downstream dependencies can become the bottleneck

Scaling Product does not automatically scale Coupon or the database

```mermaid
flowchart LR
    subgraph P["🛒 Product replicas"]
        direction TB
        P1["Product 1"]
        P2["Product 2"]
        P3["Product 3/4"]
    end
    C["🎟️ <b>Coupon Service</b><br/>Shared dependency"]
    D[("🗄️ <b>Database</b><br/>Shared dependency")]
    P ==> C ==> D

    classDef p fill:#dcfce7,stroke:#16a34a,color:#166534
    classDef c fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef d fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    class P1,P2,P3 p
    class C c
    class D d
    style P fill:#f0fdf4,stroke:#16a34a,stroke-width:1px
```

> [!NOTE]
> Product CPU can fall while throughput plateaus because Coupon or the database now limits the system.

---

## Limitation 3 — Node capacity and resource intent

More Pods do not create more physical CPU or memory

```mermaid
block-beta
  columns 2
  wn["🖥️ Worker node · 4 CPU cores · 8 GiB RAM"]:2
  p1["Pod 1"] p2["Pod 2"]
  p3["Pod 3"] p4["Pod 4"]

  classDef node fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef pod fill:#ffffff,stroke:#2563eb,color:#1e3a8a
  class wn node
  class p1,p2,p3,p4 pod
```

### What to evaluate

- Requests influence scheduling
- Limits bound runtime usage
- Pods can contend on one node
- More replicas may produce diminishing returns
- Single-node clusters do not add physical capacity

> [!NOTE]
> Requests express scheduling intent. Limits establish runtime boundaries.

---

## Issues and Effect

| Issue | Explanation |
|---|---|
| 📈 Request capacity | More replicas may process more concurrent work if Product is the bottleneck. |
| 🛡️ Availability | Other healthy replicas may continue serving when one Pod fails. |
| 🔁 Failure recovery | Deployment/ReplicaSet restores the desired replica count. |
| 💾 Application state | Pod-local state can make replicas non-interchangeable. |
| 🔗 Dependencies | Coupon/database may become the next bottleneck or failure point. |
| 🔀 Alternatives | Service distribution, readiness, node capacity, requests/limits are also valid. |

---

## Running is not the same as healthy

Kubernetes needs application signals to make safe decisions

| 🔵 **RUNNING** | 🟢 **LIVE** | 🟡 **READY** |
|---|---|---|
| The container process exists. | The application is healthy enough to keep running. | The application can safely receive traffic. |
| This does not prove the application has finished starting or can serve requests. | If liveness repeatedly fails, Kubernetes may restart it. | If readiness fails, the Pod should not receive Service traffic. |

> [!TIP]
> Running = process exists • Live = should not be restarted • Ready = can receive traffic

---

## Why users can receive startup errors

A process may be Running while the application is still initialising

```mermaid
flowchart LR
    A["▶️ <b>Container<br/>starts</b>"]
    B["📝 <b>Load config</b>"]
    C["🗄️ <b>Connect to DB</b>"]
    D["🔥 <b>Warm caches</b>"]
    E(["✅ <b>Ready</b>"])
    A ==> B ==> C ==> D ==> E

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef w fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef r fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class A a
    class B,C,D w
    class E r
```

> [!CAUTION]
> **Without readiness:** traffic may reach the new Pod before startup is complete → users see errors.

---

## Health mechanism 1 — Readiness probe

Question: should this Pod receive traffic now?

```mermaid
flowchart LR
    F["🚦 <b>Readiness fails</b><br/>Pod keeps running<br/>No Service traffic"]
    R["🔧 <b>Application recovers</b><br/>Startup finishes or<br/>dependency returns"]
    P["✅ <b>Readiness passes</b><br/>Pod added back to<br/>Service endpoints"]
    F ==> R ==> P

    classDef f fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    classDef r fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class F f
    class R r
    class P p
```

- Protects users from half-started instances.
- Useful during startup, rolling updates and temporary dependency issues.
- Failure changes traffic routing — not necessarily the container lifecycle.

---

## Health mechanism 2 — Liveness probe

Question: is the application stuck and should it be restarted?

| 🔴 **Examples of liveness failure** | 🟢 **Kubernetes response** |
|---|---|
| Deadlock | Repeated liveness failure can trigger a container restart. |
| Application becomes unresponsive | This is appropriate when restart is likely to recover the application. |
| Process exists but useful work is impossible | |
| Health endpoint repeatedly fails | |

> [!WARNING]
> Do not use liveness for every dependency problem — repeated restarts can make an outage worse.

---

## Health mechanism 3 — Startup probe

Protect slow-starting applications from premature liveness failure

```mermaid
flowchart LR
    subgraph W["❌ Without startup probe"]
        direction TB
        W1["App starts slowly"] --> W2["Liveness begins too soon"] --> W3["Probe fails"] --> W4["Container restarts"] --> W5["🔁 Possible restart loop"]
    end
    subgraph S["✅ With startup probe"]
        direction TB
        S1["Startup probe allows<br/>initialisation time"] --> S2["Startup succeeds"] --> S3["Normal liveness/readiness<br/>behaviour takes over"]
    end
    W ~~~ S

    classDef bad fill:#ffffff,stroke:#dc2626,color:#991b1b
    classDef good fill:#ffffff,stroke:#16a34a,color:#166534
    class W1,W2,W3,W4,W5 bad
    class S1,S2,S3 good
    style W fill:#fee2e2,stroke:#dc2626,stroke-width:2px
    style S fill:#dcfce7,stroke:#16a34a,stroke-width:2px
```

---

## Health mechanism 4 — Meaningful checks and sensible timing

A probe is only useful if it reflects real application behaviour

| 🔴 **Weak health design** | 🟡 **Probe settings** | 🟢 **Better health design** |
|---|---|---|
| "Process exists" only | `initialDelaySeconds` | Readiness reflects ability to serve |
| Liveness fails because DB is briefly unavailable | `periodSeconds` | Liveness reflects need for restart |
| Thresholds are too aggressive | `timeoutSeconds` | Startup allows realistic initialisation |
| Every replica restarts together | `failureThreshold` | Thresholds reflect measured behaviour |
| Traffic may arrive before useful startup completes | `successThreshold` | |

---

## Readiness makes rolling updates safer

New versions should receive traffic only after they are usable

```mermaid
flowchart LR
    A["🔷 <b>v1 serving</b>"]
    B["🆕 <b>Create v2</b>"]
    C["▶️ <b>v2 Running</b>"]
    D["✅ <b>v2 Ready</b>"]
    E["🗑️ <b>Retire v1</b>"]
    A ==> B ==> C ==> D ==> E

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#ede9fe,stroke:#7c3aed,color:#5b21b6,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef d fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    classDef e fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    class A a
    class B b
    class C c
    class D d
    class E e
```

> [!NOTE]
> **Why it matters:** a new Pod can be Running but still initialising. Readiness keeps it out of Service traffic until it can safely handle requests.

---

## Revision scenario — Four Product Pods

Which Pods should receive traffic, and which should be restarted?

| Pod | Running | Ready | Liveness | Expected behaviour |
|---|---|---|---|---|
| Product-1 | Yes | Yes | Pass | ✅ Receives traffic |
| Product-2 | Yes | Yes | Pass | ✅ Receives traffic |
| Product-3 | Yes | No | Pass | 🟡 Keep running; no Service traffic |
| Product-4 | Yes | No | Repeated fail | 🔴 No traffic; restart may occur |

> [!TIP]
> Ready controls traffic. Liveness controls restart. Running alone is not enough.

---

## Running vs. Healthy

| Mechanism / consideration | What to explain |
|---|---|
| 🚦 Readiness probe | Failed readiness removes the Pod from Service traffic until it is usable again. |
| 💓 Liveness probe | Repeated failure can restart a stuck or unresponsive application. |
| ⏳ Startup probe | Gives slow applications time to initialise before normal liveness checking. |
| 🎯 Meaningful checks / timing | Health endpoints and thresholds must reflect useful behaviour and avoid false reactions. |

> [!NOTE]
> **Overall point:** Running confirms process state — not readiness, health or safe rollout behaviour.

---

## Scaling creates replicas; health management determines which replicas are safe to use

```mermaid
flowchart LR
    S["📈 <b>Scaling</b><br/>Deployment wants 4 replicas<br/><br/>• Capacity potential<br/>• Failure tolerance<br/>• Replacement of missing Pods"]
    H["💓 <b>Health signals</b><br/>Readiness<br/>Liveness<br/>Startup<br/>Meaningful thresholds"]
    U(["✅ <b>Usable service</b><br/>Only suitable Pods receive traffic;<br/>stuck Pods can recover through restart."])
    S ==> H ==> U

    classDef s fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    classDef h fill:#ede9fe,stroke:#7c3aed,color:#5b21b6,stroke-width:2px
    classDef u fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class S s
    class H h
    class U u
```

> [!IMPORTANT]
> Four replicas help only when Kubernetes can identify which replicas are actually usable.

---

## Final revision message

Two sentences to keep in mind

> [!TIP]
> Four replicas improve the Product tier only if traffic is distributed, replicas are usable, state is handled correctly, resources exist and dependencies do not become the next bottleneck.

> [!NOTE]
> Running only means the process exists; readiness controls traffic, liveness controls restart, startup protects initialisation, and probe design must reflect useful application behaviour.

**Kubernetes manages desired state and acts on health signals — but the application still needs sound design.**

---

## Revision sources

Based on the module Kubernetes lecture sequence

### Lectures used

- 7.1 Orchestration and Kubernetes Foundations
- 7.2 Kubernetes Workloads and Desired State
- 7.3 Kubernetes Services, Configuration and State
- 7.4 Kubernetes Scaling, Updates and Resilience

Exam focus: scaling/resilience and health management.
