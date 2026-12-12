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

**Container Design and Deployment**  

Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture #4 Designing for Scalability and Resilience

**One instance works.**

**What happens when demand rises—or the instance fails?**

---

## From Lecture #3: One Instance Is Running

The deployment works. That creates the next engineering problem.

### DEPLOYED

- Product Service
- EC2 + Java + configuration
- Verified with curl/Postman

### LOAD

- What happens when request volume increases?
- Where does latency rise?

### FAILURE

- What happens if the Product instance stops?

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
    A["<b>CLIENT</b><br/>Postman / load test"]
    B["<b>PRODUCT EC2</b><br/>Java service<br/>TCP 8080"]
    C["<b>COUPON EC2</b><br/>Java service<br/>TCP 8080"]
    D["<b>RDS MYSQL</b><br/>productDb + couponDb"]

    classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d

    class A blue
    class B green
    class C yellow
    class D red

    A-->B-->C-->D
    B-->D
```

**We will scale Product first. Coupon and RDS remain shared dependencies.**

---

## Need for Scaling – Upfront Capacity Investment

![Description](images/lecture-4-scalability-and-m-r965975/image-001.jpeg)

---

## Actual Demand vs. Fixed Capacity

![Description](images/lecture-4-scalability-and-m-r965975/image-002.jpeg)

---

## Problem 1 : Wasted Capacity

![Description](images/lecture-4-scalability-and-m-r965975/image-003.jpeg)

---

## Problem 2 : Lost Customers

![Description](images/lecture-4-scalability-and-m-r965975/image-004.jpeg)

---

## Four Terms We Need

```mermaid
flowchart TD
  A["<b>VERTICAL SCALING</b><br/>Give one instance more CPU or memory.<br/>Scale up / down."]
  B["<b>HORIZONTAL SCALING</b><br/>Add or remove instances.<br/>Scale out / in."]
  C["<b>ELASTICITY</b><br/>Adjust capacity as demand changes."]
  D["<b>RESILIENCE</b><br/>Continue service when components fail."]
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B green
  class C yellow
  class D red
```

**Scalability, elasticity and resilience are related—but they are not the same property.**

---

## Scale Up or Scale Out?

```mermaid
flowchart TD
  A["<b>SCALE UP</b><br/>Larger EC2 instance<br/><br/>+ Simple topology<br/>+ No load balancer required<br/>− Finite upper limit<br/>− Restart/change may be required<br/>− One instance can remain a failure point"]
  B["<b>SCALE OUT</b><br/>More Product instances<br/><br/>+ Adds parallel capacity<br/>+ Supports failure tolerance<br/>+ Capacity can change dynamically<br/>− Requires traffic distribution<br/>− Requires consistent instances"]
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  class A blue
  class B green
```

**Our CA1 experiment focuses on horizontal scaling.**

---

## What is AWS Auto Scaling?

- AWS Auto Scaling allows us to scale our EC2 capacity out or down automatically according to load patterns.

![Description](images/lecture-4-scalability-and-m-r965975/image-005.jpeg)

---

## Candidates for Auto Scaling

- Applications which have
  - Predictable bursts of load
  - A pattern in spikes and lows
  - Seasonal trends

![Description](images/lecture-4-scalability-and-m-r965975/image-006.png)

---

- Applications which have
  - Unpredictable bursts of load
  - No specific pattern
  - Highly elastic, unexpected and scalable demands

![Description](images/lecture-4-scalability-and-m-r965975/image-007.png)

---

- Applications which have
  - Constantly growing
  - Successful and growing fast
  - Complex lead time for deployment

![Description](images/lecture-4-scalability-and-m-r965975/image-008.png)

---

## Establish a Baseline Before Scaling

If we do not measure one instance, we cannot evaluate two.

```mermaid
flowchart TD
  A["<b>WORKLOAD</b><br/>Known request<br/>Known duration<br/>Known concurrency"]
  B["<b>APPLICATION</b><br/>Response time<br/>Throughput<br/>Error rate"]
  C["<b>INSTANCE</b><br/>CPU<br/>Memory*<br/>Network"]
  D["<b>DEPENDENCIES</b><br/>Coupon latency<br/>DB behaviour"]
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B green
  class C yellow
  class D red
```

\*EC2 does not publish memory utilisation by default; an agent or application metric is required.

**Baseline → change one thing → repeat the same test → compare.**

---

## Load Testing Is an Experiment

Generate demand to reveal behaviour—not simply to make CPU high.

```mermaid
flowchart LR
  A["<b>1. DEFINE</b><br/>What request?<br/>How many users/threads?<br/>How long?"]
  B["<b>2. OBSERVE</b><br/>Latency<br/>Throughput<br/>Errors<br/>CPU / metrics"]
  C["<b>3. INTERPRET</b><br/>Where did saturation occur?<br/>What evidence supports that?"]
  A --> B --> C
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B green
  class C yellow
```

**A stress tool creates load; engineering begins when we interpret the evidence.**

---

## Why Introduce a Load Balancer?

```mermaid
flowchart LR
  A["<b>CLIENT</b><br/>One stable endpoint"]
  B["<b>APPLICATION LOAD BALANCER</b><br/>Receive HTTP traffic<br/>Choose healthy target"]
  C["<b>PRODUCT #1</b><br/>EC2 : 8080"]
  D["<b>PRODUCT #2</b><br/>EC2 : 8080"]
  E["<b>DEPENDENCIES</b><br/>Coupon + RDS"]
  A --> B --> C --> E
  B --> D --> E
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B yellow
  class C green
  class D green
  class E blue
```

**Clients address the ALB; the ALB distributes requests across healthy Product targets.**

---

## Load balancing

![Description](images/lecture-4-scalability-and-m-r965975/image-009.png)
![Description](images/lecture-4-scalability-and-m-r965975/image-010.jpeg)
![Description](images/lecture-4-scalability-and-m-r965975/image-011.png)
![Description](images/lecture-4-scalability-and-m-r965975/image-012.png)
![Description](images/lecture-4-scalability-and-m-r965975/image-013.png)

---

![Description](images/lecture-4-scalability-and-m-r965975/image-014.png)

- Dynamically scaled by AWS

![Description](images/lecture-4-scalability-and-m-r965975/image-015.png)
![Description](images/lecture-4-scalability-and-m-r965975/image-016.png)
![Description](images/lecture-4-scalability-and-m-r965975/image-017.png)

- Layer 4 (TCP) or 7 (HTTP)

---

## Manual Horizontal Scaling — First Experiment

```mermaid
flowchart LR
  A["<b>1 INSTANCE</b><br/>Run baseline load test.<br/>Capture latency, throughput, errors and CPU."]
  B["<b>2 INSTANCES</b><br/>Launch equivalent Product instance.<br/>Register it with target group."]
  C["<b>COMPARE</b><br/>Repeat same test.<br/>Did capacity improve?<br/>By how much?"]
  A --> B --> C
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  class A blue
  class B green
  class C yellow
```

---

## Does Scaling Product Scale the System?

![Description](images/lecture-4-scalability-and-m-r965975/image-018.png)

**ALB** (traffic) → **PRODUCT #1** / **PRODUCT #2** → **COUPON** (single instance) → **RDS** (shared data tier)

**A tier can scale while the end-to-end system plateaus.**

---

## AutoScaling Architecture

![Description](images/lecture-4-scalability-and-m-r965975/image-019.jpeg)

---

![Description](images/lecture-4-scalability-and-m-r965975/image-020.jpeg)

---

## Amazon EC2 Auto Scaling Group

Automate the capacity of the Product tier.

```mermaid
flowchart TD
  A["<b>LAUNCH TEMPLATE</b><br/>How to create a<br/>Product instance"]
  B["<b>AUTO SCALING GROUP</b><br/>Min • desired • max<br/>Health + replacement"]
  C["<b>SCALING POLICY</b><br/>When capacity<br/>should change"]
  D["<b>TARGET GROUP</b><br/>New instances become<br/>ALB targets"]
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B green
  class C yellow
  class D red
```

**Auto Scaling manages capacity; the ALB manages request distribution.**

---

## Launch Template — Define a Repeatable Product Instance

```mermaid
flowchart TD
  A["<b>COMPUTE</b><br/>AMI<br/>Instance type<br/>Key pair if required<br/>Security groups"]
  B["<b>IDENTITY + STORAGE</b><br/>IAM instance profile<br/>EBS settings<br/>Tags"]
  C["<b>BOOTSTRAP</b><br/>User data / startup<br/>Retrieve artifact<br/>Start Product service"]
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B green
  class C yellow
```

**Repeatability is a prerequisite for trustworthy horizontal scaling.**

---

## Minimum, Desired and Maximum Capacity

```mermaid
flowchart TD
  A["<b>MINIMUM</b><br/>Lowest capacity the group<br/>should maintain.<br/><br/>Example: 2 for baseline redundancy."]
  B["<b>DESIRED</b><br/>Capacity the group currently<br/>tries to maintain.<br/><br/>Changes as scaling occurs."]
  C["<b>MAXIMUM</b><br/>Upper boundary for<br/>automated scale-out.<br/><br/>Controls cost and capacity."]
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B green
  class C yellow
```

**Scaling policies operate inside explicit capacity boundaries.**

---

## Scaling Policy — What Signal Should Drive Capacity?

```mermaid
flowchart TD
  A["<b>CPU UTILISATION</b><br/>Simple and visible.<br/>Useful when CPU tracks workload.<br/>Question: does CPU actually<br/>represent demand?"]
  B["<b>REQUESTS PER TARGET</b><br/>Closer to HTTP demand for<br/>an ALB-backed service.<br/>Requires a sensible target value."]
  C["<b>OTHER METRICS</b><br/>Network or custom<br/>application metrics.<br/><br/>Choose a signal that changes<br/>meaningfully with capacity."]
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B green
  class C yellow
```

**The metric is part of the architecture decision—not merely a console setting.**

---

## Target Tracking — Think ‘Thermostat’

```mermaid
flowchart TD
  A["<b>TARGET</b><br/>Example: <br/>keep average CPU<br/>near a chosen value"]
  B["<b>ABOVE TARGET</b><br/>Scale out<br/>Add Product capacity"]
  C["<b>BELOW TARGET</b><br/>Scale in gradually<br/>Remove unneeded capacity"]
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B green
  class C yellow
```

**Target tracking adjusts desired capacity to keep a metric near a chosen target.**

---

## Scaling Has a Timeline

A new instance cannot serve traffic the instant the metric rises.

```mermaid
flowchart LR
  A["<b>1. LOAD RISES</b><br/>Metric changes"]
  B["<b>2. POLICY ACTS</b><br/>Desired capacity<br/>increases"]
  C["<b>3. INSTANCE BOOTS</b><br/>OS + application<br/>startup"]
  D["<b>4. HEALTH CHECK</b><br/>Target becomes<br/>healthy"]
  E["<b>5. TRAFFIC</b><br/>ALB routes<br/>requests"]
  A --> B --> C --> D --> E
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  class A blue
  class B yellow
  class C green
  class D blue
  class E green
```

**Measure scaling latency as well as final capacity.**

---

## CloudWatch — Evidence for the Scaling Story

```mermaid
flowchart LR
  A["<b>BEFORE</b><br/>CPU / requests<br/>Latency / errors<br/>Healthy targets<br/>Desired capacity"]
  B["<b>DURING</b><br/>Metric crosses target<br/>Scaling activity<br/>Instance launch<br/>Health transition"]
  C["<b>AFTER</b><br/>New steady state<br/>Did latency recover?<br/>Did throughput improve?<br/>What did it cost?"]
  A --> B --> C
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B green
  class C yellow
```

**A screenshot of ‘three instances’ is not enough; connect the scaling event to workload and outcome.**

---

## Resilience Is an End-to-End Property

```mermaid
flowchart TD
  A["<b>PRODUCT TIER</b><br/>Multiple instances<br/>ALB health checks<br/>ASG replacement"]
  B["<b>COUPON TIER</b><br/>One instance<br/>Potential single point<br/>of failure"]
  C["<b>DATA TIER</b><br/>RDS configuration matters<br/>Shared dependency / capacity"]
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A green
  class B yellow
  class C red
```

**Making Product resilient does not automatically make the application resilient.**

---

## CA1 — Cloud Scalability & Resilience Challenge

Design → deploy → load test → scale → break → observe → evaluate

```mermaid
flowchart LR
  A["<b>BASELINE</b><br/>Deploy Product<br/>Verify Coupon/RDS<br/>dependencies<br/>Run controlled load test"]
  B["<b>SCALE</b><br/>ALB + target group<br/>Add Product capacity<br/>Repeat test"]
  C["<b>AUTOMATE</b><br/>Launch template<br/>Auto Scaling group<br/>Scaling policy"]
  D["<b>BREAK</b><br/>Remove/terminate a<br/>Product instance<br/>Observe recovery"]
  E["<b>EVALUATE</b><br/>Evidence<br/>Trade-offs<br/>Residual bottlenecks"]
  A --> B --> C --> D --> E
  classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef yellow fill:#fef9c3,stroke:#ca8a04,color:#713f12
  classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  class A blue
  class B green
  class C yellow
  class D red
  class E blue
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

**The answer should be evidence-based and architecture-specific - not ‘Auto Scaling is better’.**

---
