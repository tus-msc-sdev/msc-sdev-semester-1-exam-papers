# Lecture#7.4Kubernetes_Scaling_Updates_Resilience

| File             | [![pdf] Lecture#7.4Kubernetes_Scaling_Updates_Resilience][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                   |                     |
| **Author**       | Mary Giblin                                                       |                     |
| **Created**      | Nov 17, 2026 - 19:21:18                                           |                     |
| **Modification** | Nov 17, 2026 - 19:21:18                                           |                     |
|                  |                                                                   |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=987580>
[o-link]: <../original/052-lecture-7-4kubernetes-scaling-updates-resilience-m-r987580.pdf>
[i-link]: <../md-png/052-lecture-7-4kubernetes-scaling-updates-resilience-m-r987580.md>

---

Masters of Science in Software Design – Cloud Native

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Kubernetes Scaling, Updates and Resilience

Capacity, safe change, failure response and evidence

| ❓ **Key question** | 🧵 **Course thread** | 🔎 **Evidence mindset** |
|---|---|---|
| What must the platform manage when containers become a system? | Images + state + networking now become orchestrated workloads. | Observe behaviour, not just configuration. |

---

## Scaling: Capacity and Resilience

Replicas serve two related but different goals

| 📈 **Capacity** | 🛡️ **Resilience** |
|---|---|
| More replicas can serve more concurrent work — if the bottleneck is that tier. | More than one replica can allow service to continue after one Pod fails. |

**Evidence must show what actually improved.**

---

## Manual Scaling

Change the desired number of replicas

```mermaid
flowchart LR
    B["🔢 <b>Before</b><br/>Product replicas: 1"]
    A[/"⌨️ <b>Action</b><br/>kubectl scale deploy/product --replicas=3"/]
    subgraph AF["✅ After — 3 Product Pods behind one Service"]
        direction LR
        S{{"🌐 Service"}}
        P1(["🛒 Product"])
        P2(["🛒 Product"])
        P3(["🛒 Product"])
        S --> P1 & P2 & P3
    end
    B ==> A ==> AF

    classDef b fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef s fill:#ffffff,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef p fill:#bbf7d0,stroke:#16a34a,color:#14532d
    class B b
    class A a
    class S s
    class P1,P2,P3 p
    style AF fill:#dcfce7,stroke:#16a34a,stroke-width:2px
```

```bash
kubectl scale deploy/product --replicas=3
```

> [!TIP]
> Do not stop at "it scaled". Ask what happened to latency, throughput and errors.

---

## Autoscaling Needs Metrics

HPA changes replicas based on observed pressure

```mermaid
flowchart LR
    M["📊 <b>Metric</b><br/>CPU, memory or custom metric"]
    P{{"🎯 <b>Policy</b><br/>Target value and replica limits"}}
    A(["↕️ <b>Action</b><br/>Increase or reduce replicas"])
    M ==> P ==> A

    classDef m fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef p fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef a fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class M m
    class P p
    class A a
```

**Autoscaling is only as meaningful as the metric selected.**

---

## Rolling Updates

Change the running version without replacing everything at once

```mermaid
flowchart LR
    V1["🔷 <b>v1 Pods</b><br/>serve traffic"]
    V2["🆕 <b>Create v2</b><br/>new Pods start"]
    R["🚦 <b>Readiness</b><br/>only ready Pods<br/>receive traffic"]
    X["🗑️ <b>Retire v1</b><br/>old Pods removed"]
    V1 ==> V2 ==> R ==> X

    classDef v1 fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef v2 fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef r fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef x fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class V1 v1
    class V2 v2
    class R r
    class X x
```

**A rollout is a controlled change experiment.**

---

## Rollback: Recovery From a Bad Change

Rollback depends on deployment history and observable failure

```mermaid
flowchart LR
    G(["✅ <b>Good version</b><br/>product:v1<br/>healthy"])
    B(["❌ <b>Bad rollout</b><br/>product:v2<br/>readiness fails"])
    R(["⏪ <b>Rollback</b><br/>return to stable<br/>revision"])
    G ==> B ==> R

    classDef g fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef b fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef r fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class G g
    class B b
    class R r
```

```bash
kubectl rollout undo deployment/product
```

---

## Failure Experiment

Kill work while requests are running and record behaviour

```mermaid
flowchart LR
    W["🔁 <b>Workload active</b><br/>Client sends<br/>repeated requests"]
    F["💥 <b>Failure introduced</b><br/>Delete one Product Pod"]
    P["☸️ <b>Observe platform</b><br/>Replacement Pod,<br/>events, readiness"]
    C["💻 <b>Observe client</b><br/>Errors?<br/>latency?<br/>recovery time?"]
    W ==> F ==> P ==> C

    classDef w fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef f fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef p fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class W w
    class F f
    class P p
    class C c
```

---

## Cost and Sustainability in Scaling

More replicas are not free

| 💸 **Over-provisioning** | 📏 **Right-sizing** | 🧹 **Cleanup** |
|---|---|---|
| Unused replicas consume resources and cost. | Requests and limits should reflect measured need. | Old images, unused volumes and test clusters also matter. |

**Operational efficiency is part of engineering quality.**

---

## What Kubernetes Solves — and What It Cannot

| ✅ **Kubernetes helps with** | 🛠️ **You still design** |
|---|---|
| Replica maintenance | Application health endpoints |
| Traffic to ready Pods | State and backups |
| Controlled rollouts | Security and secrets |
| Failure detection | Capacity tests |
| Scheduling decisions | Dependency resilience |

---

## Lecture 7.4 Takeaways

- Scaling should be evaluated with workload evidence
- Autoscaling requires meaningful metrics and sensible limits
- Rolling updates depend on readiness and observability
- Resilience is demonstrated by controlled failure experiments
- Cost, resource use and remaining bottlenecks must be evaluated
