# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Lecture#4 Scalability and Resilience][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                       |                     |
| **Author**       | mgiblin                                               |                     |
| **Created**      | Sep 21, 2026 - 20:01:40                               |                     |
| **Modification** | Sep 21, 2026 - 20:01:40                               |                     |
|                  |                                                       |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=965975>
[o-link]: <../original/024-lecture-4-scalability-and-resilience-m-r965975.pdf>
[i-link]: <../md-png/024-lecture-4-scalability-and-resilience-m-r965975.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture #4 Designing for Scalability and Resilience

**One instance works.**  
**What happens when demand rises—or the instance fails?**

---

## From Lecture #3: One Instance Is Running

The deployment works. That creates the next engineering problem.

```mermaid
flowchart LR
    D(["✅ <b>DEPLOYED</b><br/>Product Service<br/>EC2 + Java + configuration<br/>Verified with curl/Postman"])
    L(["📈 <b>LOAD</b><br/>What happens when<br/>request volume increases?<br/>Where does latency rise?"])
    F(["💥 <b>FAILURE</b><br/>What happens if the<br/>Product instance stops?"])
    D === L === F

    classDef d fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef l fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef f fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class D d
    class L l
    class F f
```

**A successful single-instance deployment is a baseline—not a scalable architecture.**

---

## Learning Outcomes

- Explain the difference between vertical scaling, horizontal scaling, elasticity and resilience.
- Design a Product-service tier using an Application Load Balancer and multiple EC2 instances.
- Configure and interpret target groups, health checks and security boundaries.
- Use an EC2 Auto Scaling group and launch template to add or remove Product capacity.
- Collect evidence from load tests and CloudWatch to evaluate scaling behaviour and failure recovery.
- Critically evaluate whether scaling one tier improves the end-to-end system.

---

## Baseline Architecture — Before Scaling

Product is client-facing; Coupon and the database are dependencies.

```mermaid
flowchart LR
    A["💻 <b>CLIENT</b><br/>Postman /<br/>load test"]
    B["🟢 <b>PRODUCT EC2</b><br/>Java service<br/>TCP 8080"]
    C["🎟️ <b>COUPON EC2</b><br/>Java service<br/>TCP 8080"]
    D[("🗄️ <b>RDS MYSQL</b><br/>productdb + coupondb")]
    A ==> B --> C --> D
    B --> D

    classDef client fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef prod fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:3px
    classDef coup fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef db fill:#e0e7ff,stroke:#4f46e5,color:#312e81,stroke-width:2px
    class A client
    class B prod
    class C coup
    class D db
```

**We will scale Product first. Coupon and RDS remain shared dependencies.**

---

## Need for Scaling – Upfront Capacity Investment

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#2b4a9a, #9ca3af"}}}}%%
xychart-beta
    title "Large upfront investment, then another large upfront investment"
    x-axis "Time" 1 --> 24
    y-axis "Capacity" 0 --> 100
    line [32, 32, 32, 32, 32, 32, 32, 32, 52, 52, 52, 52, 52, 52, 52, 52, 72, 72, 72, 72, 72, 72, 72, 72]
    line [12, 15, 17, 20, 22, 25, 27, 30, 32, 35, 37, 40, 42, 45, 47, 50, 52, 55, 57, 60, 62, 65, 67, 70]
```

🟦 **Fixed capacity** (bought in large steps) · ⬜ **Prediction** (dashed on the slide) — *Source: AWS*

---

## Actual Demand vs. Fixed Capacity

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#2b4a9a, #e02020"}}}}%%
xychart-beta
    title "Actual demand vs. fixed capacity"
    x-axis "Time" 1 --> 24
    y-axis "Capacity" 0 --> 100
    line [32, 32, 32, 32, 32, 32, 32, 32, 52, 52, 52, 52, 52, 52, 52, 52, 72, 72, 72, 72, 72, 72, 72, 72]
    line [16, 24, 19, 27, 23, 17, 21, 26, 30, 40, 42, 52, 50, 48, 56, 62, 72, 85, 93, 96, 92, 84, 64, 66]
```

🟦 **Fixed capacity** · 🟥 **Actual demand** — *Source: AWS*

---

## Problem 1 : Wasted Capacity

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#9ca3af, #e02020"}}}}%%
xychart-beta
    title "Problem 1: Wasted Capacity"
    x-axis "Time" 1 --> 24
    y-axis "Capacity" 0 --> 100
    bar [32, 32, 32, 32, 32, 32, 32, 32, 52, 52, 52, 52, 52, 52, 52, 52, 72, 72, 72, 72, 72, 72, 72, 72]
    line [16, 24, 19, 27, 23, 17, 21, 26, 30, 40, 42, 52, 50, 48, 56, 62, 72, 85, 93, 96, 92, 84, 64, 66]
```

⬛ **Fixed capacity** (the grey above the red line is paid for but unused) · 🟥 **Actual demand** — *Source: AWS*

---

## Problem 2 : Lost Customers

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#e02020, #2b4a9a"}}}}%%
xychart-beta
    title "Problem 2: Unexpected spikes"
    x-axis "Time" 1 --> 24
    y-axis "Capacity" 0 --> 100
    bar [16, 24, 19, 27, 23, 17, 21, 26, 30, 40, 42, 52, 50, 48, 56, 62, 72, 85, 93, 96, 92, 84, 64, 66]
    line [32, 32, 32, 32, 32, 32, 32, 32, 52, 52, 52, 52, 52, 52, 52, 52, 72, 72, 72, 72, 72, 72, 72, 72]
```

🟥 **Actual demand** (the red above the blue line is demand that cannot be served) · 🟦 **Fixed capacity** — *Source: AWS*

---

## Four Terms We Need

```mermaid
flowchart LR
    V(["⬆️ <b>VERTICAL SCALING</b><br/>Give one instance<br/>more CPU or memory.<br/><i>Scale up / down.</i>"])
    H(["↔️ <b>HORIZONTAL SCALING</b><br/>Add or remove<br/>instances.<br/><i>Scale out / in.</i>"])
    E(["🎈 <b>ELASTICITY</b><br/>Adjust capacity as<br/>demand changes."])
    R(["🛡️ <b>RESILIENCE</b><br/>Continue service when<br/>components fail."])
    V ~~~ H ~~~ E ~~~ R

    classDef v fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef h fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef e fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef r fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class V v
    class H h
    class E e
    class R r
```

**Scalability, elasticity and resilience are related—but they are not the same property.**

---

## Scale Up or Scale Out?

| ⬆️ **SCALE UP** — Larger EC2 instance | ↔️ **SCALE OUT** — More Product instances |
|---|---|
| ✅ Simple topology | ✅ Adds parallel capacity |
| ✅ No load balancer required | ✅ Supports failure tolerance |
| ❌ Finite upper limit | ✅ Capacity can change dynamically |
| ❌ Restart/change may be required | ❌ Requires traffic distribution |
| ❌ One instance can remain a failure point | ❌ Requires consistent instances |

**Our CA1 experiment focuses on horizontal scaling.**

---

## What is AWS Auto Scaling?

- AWS Auto Scaling allows us to scale our EC2 capacity out or down automatically according to load patterns.

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#e02020, #f0a030"}}}}%%
xychart-beta
    title "We can closely align our infrastructure with our load requirements and save costs"
    x-axis "Time" 1 --> 24
    y-axis "Capacity" 0 --> 100
    line [16, 24, 19, 27, 23, 17, 21, 26, 30, 40, 42, 52, 50, 48, 56, 62, 72, 85, 93, 96, 92, 84, 64, 66]
    line [20, 28, 23, 31, 27, 21, 25, 30, 34, 44, 46, 56, 54, 52, 60, 66, 76, 89, 97, 99, 96, 88, 68, 70]
```

🟥 **Actual demand** · 🟧 **Virtualized Infrastructure** (follows just above demand) — *Source: AWS*

---

## Candidates for Auto Scaling

- Applications which have
  - Predictable bursts of load
  - A pattern in spikes and lows
  - Seasonal trends

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#8db33a"}}}}%%
xychart-beta
    title "1 Predictable Bursts"
    x-axis "Time" 1 --> 20
    y-axis "Compute" 0 --> 10
    line [3, 3, 3, 7, 7, 7, 3, 3, 3, 3, 3, 3, 7, 7, 7, 3, 3, 3, 3, 3]
```

---

## Candidates for Auto Scaling (continued)

- Applications which have
  - Unpredictable bursts of load
  - No specific pattern
  - Highly elastic, unexpected and scalable demands

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#8db33a"}}}}%%
xychart-beta
    title "2 Un Predictable Bursts"
    x-axis "Time" 1 --> 20
    y-axis "Compute" 0 --> 10
    line [1, 1, 1, 1, 5, 1, 7, 2, 2, 9, 4, 4, 6, 2, 1, 2, 10, 1, 1, 1]
```

---

## Candidates for Auto Scaling (more)

- Applications which have
  - Constantly growing
  - Successful and growing fast
  - Complex lead time for deployment

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#8db33a"}}}}%%
xychart-beta
    title "3 Constantly Growing"
    x-axis "Time" 1 --> 20
    y-axis "Compute" 0 --> 10
    line [0.5, 0.6, 0.8, 1, 1.3, 1.7, 2.2, 2.9, 3.8, 5, 6.2, 7, 7.6, 8.1, 8.5, 8.8, 9.1, 9.3, 9.5, 9.7]
```

---

## Establish a Baseline Before Scaling

If we do not measure one instance, we cannot evaluate two.

```mermaid
mindmap
  root((📏 Baseline))
    🧪 WORKLOAD
      Known request
      Known duration
      Known concurrency
    ⚙️ APPLICATION
      Response time
      Throughput
      Error rate
    🖥️ INSTANCE
      CPU
      Memory*
      Network
    🔗 DEPENDENCIES
      Coupon latency
      DB behaviour
```

\*EC2 does not publish memory utilisation by default; an agent or application metric is required.

**Baseline → change one thing → repeat the same test → compare.**

---

## Load Testing Is an Experiment

Generate demand to reveal behaviour—not simply to make CPU high.

```mermaid
flowchart LR
    A["📝 <b>1. DEFINE</b><br/>What request?<br/>How many users/threads?<br/>How long?"]
    B["👀 <b>2. OBSERVE</b><br/>Latency<br/>Throughput<br/>Errors<br/>CPU / metrics"]
    C["🧠 <b>3. INTERPRET</b><br/>Where did saturation occur?<br/>What evidence supports that?"]
    A ==> B ==> C

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class A a
    class B b
    class C c
```

**A stress tool creates load; engineering begins when we interpret the evidence.**

---

## Why Introduce a Load Balancer?

```mermaid
flowchart LR
    A["💻 <b>CLIENT</b><br/>One stable endpoint"]
    B{{"⚖️ <b>APPLICATION<br/>LOAD BALANCER</b><br/>Receive HTTP traffic<br/>Choose healthy target"}}
    C["🟢 <b>PRODUCT #1</b><br/>EC2 : 8080"]
    D["🟢 <b>PRODUCT #2</b><br/>EC2 : 8080"]
    E[("🔗 <b>DEPENDENCIES</b><br/>Coupon + RDS")]
    A ==> B
    B --> C --> E
    B --> D --> E

    classDef client fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef alb fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:3px
    classDef prod fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef dep fill:#e0e7ff,stroke:#4f46e5,color:#312e81,stroke-width:2px
    class A client
    class B alb
    class C,D prod
    class E dep
```

**Clients address the ALB; the ALB distributes requests across healthy Product targets.**

---

## Load balancing

One EC2 instance serves every user until demand outgrows it, and then requests fail. An Elastic Load Balancer (ELB) spreads users across several instances.

```mermaid
flowchart LR
    subgraph BEFORE["Before: one instance"]
        direction LR
        U1["👥 Users"] -- "✖ overloaded" --x E1["🟧 EC2 Instance"]
    end
    subgraph AFTER["After: a load balancer"]
        direction LR
        U2["👥 Users"] ==> LB{{"🟪 ELB"}}
        LB --> I1["🟧 EC2"]
        LB --> I2["🟧 EC2"]
        LB --> I3["🟧 EC2"]
    end
    BEFORE ==> AFTER

    classDef users fill:#f3f4f6,stroke:#374151,color:#111827,stroke-width:2px
    classDef ec2 fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef elb fill:#8b5cf6,stroke:#5b21b6,color:#ffffff,stroke-width:2px
    class U1,U2 users
    class E1,I1,I2,I3 ec2
    class LB elb
    style BEFORE fill:#fef2f2,stroke:#dc2626
    style AFTER fill:#f5f3ff,stroke:#7c3aed
```

---

## Load balancing (types)

- Dynamically scaled by AWS
- Layer 4 (TCP) or 7 (HTTP)

| Type | What it is for | Level |
|---|---|---|
| 🟪 **Application Load Balancer** | Flexible feature set for your web applications running the HTTP or HTTPS protocols | Operates at the request level |
| 🟪 **Network Load Balancer** | Ultra-high performance while maintaining very low latencies | — |
| 🟪 **Classic Load Balancer** | Used for applications that were built in the existing EC2 Classic environment | Operates at both the connection and request level |

---

## Manual Horizontal Scaling — First Experiment

```mermaid
flowchart LR
    A["1️⃣ <b>1 INSTANCE</b><br/>Run baseline load test.<br/>Capture latency, throughput,<br/>errors and CPU."]
    B["2️⃣ <b>2 INSTANCES</b><br/>Launch equivalent Product instance.<br/>Register it with target group."]
    C{{"⚖️ <b>COMPARE</b><br/>Repeat same test.<br/>Did capacity improve?<br/>By how much?"}}
    A ==> B ==> C

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class A a
    class B b
    class C c
```

---

## Does Scaling Product Scale the System?

### Product and Coupon Microservices (Scaled Product)

```mermaid
flowchart LR
    CL["👥 <b>Client</b>"]
    ALB{{"⚖️ <b>Application<br/>Load Balancer</b><br/>(ALB)"}}
    subgraph PS["Product Service (multiple instances)"]
        direction TB
        P1["📦 <b>Product #1</b><br/>EC2 instance"]
        P2["📦 <b>Product #2</b><br/>EC2 instance"]
    end
    CS["🎟️ <b>Coupon Service</b><br/>Single instance<br/>(EC2)"]
    DB[("🗄️ <b>RDS Database</b><br/>Shared data tier")]
    CL == "HTTP/HTTPS traffic" ==> ALB
    ALB --> P1
    ALB --> P2
    P1 -- "API (Coupon code)" --> CS
    P2 -- "API (Coupon code)" --> CS
    CS <-- "Coupon data" --> DB
    P1 -. "Product data" .-> DB
    P2 -. "Product data" .-> DB

    classDef client fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef alb fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef prod fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef coup fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef db fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class CL client
    class ALB alb
    class P1,P2 prod
    class CS coup
    class DB db
    style PS fill:#f0fdf4,stroke:#16a34a,stroke-dasharray: 5 5
```

**A tier can scale while the end-to-end system plateaus.**

---

## AutoScaling Architecture

```mermaid
flowchart LR
    W["🌐 Web users"] ==> ELB["⚖️ Elastic Load<br/>Balancer"]
    subgraph ASG["🟩 Auto Scaling Group"]
        direction TB
        I1["EC2 Instance"]
        DOTS["…"]
        I2["EC2 Instance"]
        I1 ~~~ DOTS ~~~ I2
    end
    ELB ==> ASG
    ASG -- "metrics" --> CW["📊 Amazon CloudWatch"]
    subgraph RULES["Scaling rules"]
        direction TB
        UP["⏫ Scale Up Rule"]
        DOWN["⏬ Scale Down Rule"]
        PRE["📅 Predefined Scaling Activity"]
    end
    CW --> UP
    CW --> DOWN
    RULES -. "Scale Up / Scale Down" .-> ASG

    classDef users fill:#f3f4f6,stroke:#374151,color:#111827,stroke-width:2px
    classDef elb fill:#e5e7eb,stroke:#6b7280,color:#111827,stroke-width:2px
    classDef ec2 fill:#c7d2fe,stroke:#4338ca,color:#1e1b4b,stroke-width:2px
    classDef cw fill:#d1d5db,stroke:#4b5563,color:#111827,stroke-width:2px
    classDef rule fill:#67e8f9,stroke:#0891b2,color:#083344,stroke-width:2px
    classDef pre fill:#f9fafb,stroke:#6b7280,color:#111827,stroke-width:2px
    class W users
    class ELB elb
    class I1,I2,DOTS ec2
    class CW cw
    class UP,DOWN rule
    class PRE pre
    style RULES fill:#f0f9ff,stroke:#0891b2
    style ASG fill:#a3c94a,stroke:#65a30d,stroke-width:2px,color:#1a2e05
```

**Key Concepts:**

- Launch Config
- Auto Scaling Group
- Trigger
- Policy
- Alarm

---

## AutoScaling Architecture (metrics)

| Metric | Meaning |
|---|---|
| 🟩 **CPUUtilization** | The percentage of allocated EC2 compute units that are currently in use on the instance |
| 🟩 **AutoScalingGroupName** | Filters and responds with data that we request about all the Amazon EC2 instance part of the Auto scaling group |
| 🟩 **Latency** | Time taken between a request and the corresponding response as seen by the AWS Elastic Load Balancer |
| 🟩 **RequestCount** | The number (sum) of requests processed by the AWS Elastic Load Balancer |
| 🟩 **HealthyHostCount** | The number (average) of healthy instances behind the AWS Elastic Load balancer |
| 🟩 **unHealthyHostCount** | The number (average) of unhealthy instances behind the AWS Elastic Load Balancer |

---

## Amazon EC2 Auto Scaling Group

Automate the capacity of the Product tier.

```mermaid
flowchart LR
    LT[/"📄 <b>LAUNCH TEMPLATE</b><br/>How to create a<br/>Product instance"/]
    ASG(["🔁 <b>AUTO SCALING GROUP</b><br/>Min • desired • max<br/>Health + replacement"])
    SP{{"🎚️ <b>SCALING POLICY</b><br/>When capacity<br/>should change"}}
    TG[("🎯 <b>TARGET GROUP</b><br/>New instances become<br/>ALB targets")]
    LT ==> ASG ==> TG
    SP -.-> ASG

    classDef lt fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef asg fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:3px
    classDef sp fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef tg fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class LT lt
    class ASG asg
    class SP sp
    class TG tg
```

**Auto Scaling manages capacity; the ALB manages request distribution.**

---

## Launch Template — Define a Repeatable Product Instance

```mermaid
mindmap
  root((📄 Launch<br/>Template))
    🖥️ COMPUTE
      AMI
      Instance type
      Key pair if required
      Security groups
    🔐 IDENTITY + STORAGE
      IAM instance profile
      EBS settings
      Tags
    🚀 BOOTSTRAP
      User data / startup
      Retrieve artifact
      Start Product service
```

**Repeatability is a prerequisite for trustworthy horizontal scaling.**

---

## Minimum, Desired and Maximum Capacity

```mermaid
flowchart LR
    MIN["🔻 <b>MINIMUM</b><br/>Lowest capacity the group<br/>should maintain.<br/><br/><i>Example: 2 for baseline redundancy.</i>"]
    DES(["🎯 <b>DESIRED</b><br/>Capacity the group currently<br/>tries to maintain.<br/><br/><i>Changes as scaling occurs.</i>"])
    MAX["🔺 <b>MAXIMUM</b><br/>Upper boundary for<br/>automated scale-out.<br/><br/><i>Controls cost and capacity.</i>"]
    MIN -- "≤" --- DES -- "≤" --- MAX

    classDef min fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef des fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:3px
    classDef max fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class MIN min
    class DES des
    class MAX max
```

**Scaling policies operate inside explicit capacity boundaries.**

---

## Scaling Policy — What Signal Should Drive Capacity?

| 🧮 **CPU UTILISATION** | 🌐 **REQUESTS PER TARGET** | 📊 **OTHER METRICS** |
|---|---|---|
| Simple and visible. | Closer to HTTP demand for an ALB-backed service. | Network or custom application metrics. |
| Useful when CPU tracks workload. | Requires a sensible target value. | Choose a signal that changes meaningfully with capacity. |
| Question: does CPU actually represent demand? | | |

**The metric is part of the architecture decision—not merely a console setting.**

---

## Target Tracking — Think ‘Thermostat’

```mermaid
flowchart LR
    T(("🌡️ <b>TARGET</b><br/>Example:<br/>keep average CPU<br/>near a chosen value"))
    A["🔥 <b>ABOVE TARGET</b><br/>Scale out<br/>Add Product capacity"]
    B["❄️ <b>BELOW TARGET</b><br/>Scale in gradually<br/>Remove unneeded capacity"]
    A == "back towards target" ==> T
    B == "back towards target" ==> T

    classDef t fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:3px
    classDef a fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef b fill:#cffafe,stroke:#0891b2,color:#164e63,stroke-width:2px
    class T t
    class A a
    class B b
```

**Target tracking adjusts desired capacity to keep a metric near a chosen target.**

---

## Scaling Has a Timeline

A new instance cannot serve traffic the instant the metric rises.

```mermaid
timeline
    1. LOAD RISES : metric changes
    2. POLICY ACTS : desired capacity increases
    3. INSTANCE BOOTS : OS + application startup
    4. HEALTH CHECK : target becomes healthy
    5. TRAFFIC : ALB routes requests
```

**Measure scaling latency as well as final capacity.**

---

## CloudWatch — Evidence for the Scaling Story

```mermaid
flowchart LR
    A["⏮️ <b>BEFORE</b><br/>CPU / requests<br/>Latency / errors<br/>Healthy targets<br/>Desired capacity"]
    B["⏯️ <b>DURING</b><br/>Metric crosses target<br/>Scaling activity<br/>Instance launch<br/>Health transition"]
    C["⏭️ <b>AFTER</b><br/>New steady state<br/>Did latency recover?<br/>Did throughput improve?<br/>What did it cost?"]
    A ==> B ==> C

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class A a
    class B b
    class C c
```

**A screenshot of ‘three instances’ is not enough; connect the scaling event to workload and outcome.**

---

## Resilience Is an End-to-End Property

```mermaid
flowchart LR
    P["🟢 <b>PRODUCT TIER</b><br/>Multiple instances<br/>ALB health checks<br/>ASG replacement"]
    C["⚠️ <b>COUPON TIER</b><br/>One instance<br/>Potential single point<br/>of failure"]
    D[("🗄️ <b>DATA TIER</b><br/>RDS configuration matters<br/>Shared dependency / capacity")]
    P --> C --> D

    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:3px,stroke-dasharray: 6 4
    classDef d fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class P p
    class C c
    class D d
```

**Making Product resilient does not automatically make the application resilient.**

---

## CA1 — Cloud Scalability & Resilience Challenge

Design → deploy → load test → scale → break → observe → evaluate

```mermaid
flowchart LR
    A["📏 <b>BASELINE</b><br/>Deploy Product<br/>Verify Coupon/RDS<br/>dependencies<br/>Run controlled<br/>load test"]
    B["↔️ <b>SCALE</b><br/>ALB + target group<br/>Add Product capacity<br/>Repeat test"]
    C["🤖 <b>AUTOMATE</b><br/>Launch template<br/>Auto Scaling group<br/>Scaling policy"]
    D["💥 <b>BREAK</b><br/>Remove/terminate a<br/>Product instance<br/>Observe recovery"]
    E["⚖️ <b>EVALUATE</b><br/>Evidence<br/>Trade-offs<br/>Residual bottlenecks"]
    A ==> B ==> C ==> D ==> E

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef d fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef e fill:#e0e7ff,stroke:#4f46e5,color:#312e81,stroke-width:2px
    class A a
    class B b
    class C c
    class D d
    class E e
```

**The deliverable is an engineering argument supported by measurements.**

---

## Key Takeaways

- Horizontal scaling requires repeatable instances and a mechanism to distribute traffic.
- An Application Load Balancer routes requests to healthy Product targets.
- An Auto Scaling group manages Product capacity within defined minimum and maximum bounds.
- Scaling policies should be driven by meaningful workload evidence.
- Scaling one tier can expose bottlenecks or single points of failure elsewhere.
- Scalability and resilience must be demonstrated through measurement and failure testing.

**Next: container design — can we package the workload more consistently than a full VM?**

---

## Engineering Evaluation — What do you conclude?

- Did horizontal scaling improve throughput, latency or error behaviour under the same workload?
- How evenly was traffic distributed across healthy Product targets?
- What happened when one Product instance failed?
- How long did automated scale-out take, and what happened while capacity was being added?
- Did Coupon or the database become a bottleneck or resilience concern?
- What security, cost and operational-complexity trade-offs were introduced?

**The answer should be evidence-based and architecture-specific—not ‘Auto Scaling is better’.**
