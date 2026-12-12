# Exam_Revision#4_Horizontal Scaling

| File             | [![pdf] Exam_Revision#4_Horizontal Scaling][o-link] | [![moodle]][m-link] |
|------------------|-----------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                     |                     |
| **Author**       | OpenAI                                              |                     |
| **Created**      | Nov 19, 2026 - 13:14:12                             |                     |
| **Modification** | Nov 19, 2026 - 13:14:12                             |                     |
|                  |                                                     |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=988264>
[o-link]: <../original/088-exam-revision-4-horizontal-scaling-m-r988264.pdf>
[i-link]: <../md-png/088-exam-revision-4-horizontal-scaling-m-r988264.md>

---

## Exam Revision Tutorial (AWS, ALB and Auto-Scaling)

Does Horizontal Scaling Actually Improve the Application?

> [!IMPORTANT]
> **Baseline → controlled workload → measure → scale → repeat → compare → find the bottleneck**

AWS • ALB • EC2 Auto Scaling • Product / Coupon / RDS

---

## Start with the architecture

Product is the tier being changed; Coupon and RDS remain shared dependencies

```mermaid
flowchart LR
    C(["💻 Client"])
    A{{"⚖️ Public<br/>ALB"}}
    P1["🛒 Product #1"]
    P2["🛒 Product #2"]
    CP["🎟️ Coupon<br/>EC2"]
    R[("🗄️ RDS")]
    C ==> A
    A --> P1 & P2
    P1 --> CP
    P2 --> CP
    CP --> R
    P1 --> R
    P2 --> R

    classDef c fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef a fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef cp fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef r fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class C c
    class A a
    class P1,P2 p
    class CP cp
    class R r
```

> [!NOTE]
> Scaling Product changes only one part of the end-to-end request path.

**A tier can scale while the whole application plateaus.**

---

## Establish a baseline before scaling

If we do not measure one instance, we cannot evaluate two

| 🔵 **Define the workload** | 🟢 **Measure the application** | 🟡 **Measure the architecture** |
|---|---|---|
| Same request or request mix | Response time | Product CPU / resources |
| Known duration | Throughput | ALB target health |
| Known concurrency / user count | Error rate | Coupon behaviour |
| Same application version | | RDS behaviour |

> [!TIP]
> Baseline → change one thing → repeat the same test → compare

---

## Load testing is an experiment

Generate demand to reveal behaviour — not simply to make CPU high

```mermaid
flowchart LR
    D["📝 <b>1. DEFINE</b><br/>What request?<br/>How many users?<br/>How long?"]
    O["👀 <b>2. OBSERVE</b><br/>Latency • throughput • errors<br/>CPU • target health"]
    I["🧠 <b>3. INTERPRET</b><br/>Where did saturation occur?<br/>What evidence supports that?"]
    D ==> O ==> I

    classDef d fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef o fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef i fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class D d
    class O o
    class I i
```

> [!WARNING]
> A stress tool creates load; engineering begins when we interpret the evidence.

---

## Metrics to collect

Use both client-visible and infrastructure evidence

| Metric / observation | Why it is useful |
|---|---|
| 📈 Throughput | Shows how much useful work the application completes |
| ⏱️ Response time | Shows whether requests complete faster under the same demand |
| ❌ Error rate | Shows whether added capacity reduces failures/timeouts |
| 🧮 Product CPU / resources | Shows whether the Product tier is under pressure |
| ⚖️ ALB target health / distribution | Confirms multiple Product instances are healthy and serving |
| 🗄️ Coupon / RDS behaviour | Shows whether the bottleneck moves downstream |

---

## Response time

Did requests become faster under the same workload?

```mermaid
flowchart LR
    A["🐢 <b>1 Product</b><br/>650 ms average"]
    B["🐇 <b>3 Products</b><br/>320 ms average"]
    A ==> B

    classDef a fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class A a
    class B b
```

> [!NOTE]
> **Interpret carefully**
>
> - Lower latency is evidence of improvement only if the workload and test conditions are comparable.
> - Average alone can hide slow-tail behaviour; percentile latency is even stronger evidence if available.
> - If latency stops improving while Product CPU falls, look downstream.

---

## Throughput

How much work can the system complete over time?

```mermaid
flowchart LR
    A["<b>1 Product</b><br/>100 requests/sec"]
    B["🚀 <b>2 Products</b><br/>175 requests/sec"]
    A ==> B

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class A a
    class B b
```

> [!TIP]
> Scaling does not have to double throughput to be useful — but the improvement should be measurable.

**Ask: by how much did useful capacity increase?**

---

## Error rate

More throughput is not useful if failures rise

| Deployment | Throughput | Response time | Errors |
|---|---|---|---|
| 1 Product | 100 req/s | 800 ms | 8% |
| 2 Products | 170 req/s | 430 ms | 2% |

> [!NOTE]
> The combination of higher throughput, lower response time and fewer errors is much stronger evidence than "two EC2 instances are running."

---

## Product CPU and ALB target health

Use infrastructure evidence to explain what happened

| 🔵 **Product CPU** | 🟢 **ALB observations** |
|---|---|
| High baseline CPU may suggest Product is constrained. | Are all Product targets healthy? |
| After scale-out, lower per-instance CPU suggests pressure has been distributed. | Are requests reaching multiple instances? |
| CPU alone does not prove end-to-end improvement. | Is one instance receiving most traffic? |
| | A running instance that is not a healthy target adds no useful capacity. |

> [!CAUTION]
> 2 EC2 instances running ≠ 2 EC2 instances serving correctly

---

## Make the comparison fair and repeatable

Change the Product instance count — keep the rest controlled

| Keep constant | Why |
|---|---|
| Request type / mix | Avoid changing the work being performed |
| Test duration | Make totals and rates comparable |
| Concurrency / user count | Apply equivalent demand |
| Application version / config | Avoid introducing a second change |
| Coupon and RDS setup | Keep downstream capacity comparable |

> [!NOTE]
> Independent variable: number of Product instances

---

## Compare the evidence

Do not judge scaling from one metric

| Metric | 1 Product | Multiple Product | Interpretation |
|---|---|---|---|
| Throughput | | | Did useful capacity increase? |
| Response time | | | Did requests become faster? |
| Error rate | | | Did reliability under load improve? |
| Product CPU | | | Was pressure distributed? |
| Healthy targets | | | Were all instances serving? |
| Coupon / RDS | | | Did pressure move downstream? |

---

## Does scaling Product scale the whole system?

A tier can improve while the end-to-end system plateaus

```mermaid
flowchart LR
    P["🛒 <b>Product CPU</b><br/>95% → 45%"]
    T["📈 <b>Throughput</b><br/>100 → 120 req/s"]
    C["🎟️ <b>Coupon CPU</b><br/>55% → 97%"]
    P ==> T ==> C

    classDef p fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    classDef t fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef c fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    class P p
    class T t
    class C c
```

> [!NOTE]
> **Interpretation**
>
> - Product pressure fell, so Product scaling had an effect.
> - End-to-end throughput improved only slightly.
> - Coupon became highly utilised: the bottleneck likely moved downstream.

---

## Revision scenario

Interpret the evidence, not just the configuration

| Measure | 1 Product | 3 Product |
|---|---|---|
| Throughput | 120 req/s | 145 req/s |
| Response time | 650 ms | 590 ms |
| Product CPU | 94% | 38% |
| Coupon CPU | 52% | 96% |
| Errors | 5% | 4% |

### Questions to answer

- Did Product scaling reduce Product pressure?
- Did application throughput scale proportionally?
- Which component now looks constrained?
- What would you investigate next?

> [!CAUTION]
> **Likely conclusion:** Product is no longer the main bottleneck; Coupon now limits the system.

---

## Horizontal scaling versus Auto Scaling

Do not confuse the capacity change with the automation mechanism

| ↔️ **Horizontal scaling** | 🤖 **Auto Scaling Group** |
|---|---|
| Add or remove Product instances. | Automates minimum, desired and maximum capacity. |
| Question: does extra Product capacity improve behaviour? | Launch template creates repeatable Product instances. |
| Can be tested manually first. | Scaling policy decides when desired capacity changes. |

> [!NOTE]
> Auto Scaling manages Product capacity; the ALB manages request distribution.

---

## Scaling has a timeline

New capacity cannot serve traffic instantly

```mermaid
flowchart LR
    A["📈 1. Load rises"] ==> B["🤖 2. Policy acts"] ==> C["🖥️ 3. Instance<br/>boots"] ==> D["💓 4. Health<br/>check passes"] ==> E["⚖️ 5. ALB routes<br/>traffic"]

    classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef green fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class A,C,E blue
    class B,D green
```

> [!WARNING]
> Measure scaling latency as well as the final steady state: what happened to latency and errors while capacity was being added?

---

## CloudWatch — evidence for the scaling story

Connect the scaling event to workload and outcome

| ⏮️ **Before** | ⏯️ **During** | ⏭️ **After** |
|---|---|---|
| CPU / request level | Metric crosses target | New steady state |
| Latency / errors | Scaling activity | Did latency recover? |
| Healthy targets | Instance launch | Did throughput improve? |
| Desired capacity | Health transition | What did it cost? |

> [!CAUTION]
> A screenshot of "three instances" is not enough.

---

## Weak answer versus strong answer

Show the difference between describing AWS and designing an experiment

| ❌ **Weak answer** | ✅ **Strong answer** |
|---|---|
| "Create an Auto Scaling Group." | Establish a single-instance baseline. |
| "Add more EC2 instances." | Apply the same defined workload before and after scale-out. |
| "Monitor CPU." | Compare throughput, response time, errors, Product CPU and ALB health. |
| "See whether performance improves." | Inspect Coupon and RDS to determine whether the bottleneck moved. |

---

## Final revision message

```mermaid
flowchart LR
    B["📏 BASELINE"] ==> M["📊 MEASURE"] ==> S["↔️ SCALE"] ==> R["🔁 REPEAT"] ==> C["⚖️ COMPARE"]

    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef m fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    classDef s fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef r fill:#ede9fe,stroke:#7c3aed,color:#5b21b6,stroke-width:2px
    classDef c fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    class B b
    class M m
    class S s
    class R r
    class C c
```

**Then ask: did Product improve — and what is the next bottleneck?**

> [!IMPORTANT]
> The conclusion must be evidence-based and architecture-specific — not "Auto Scaling is better".
