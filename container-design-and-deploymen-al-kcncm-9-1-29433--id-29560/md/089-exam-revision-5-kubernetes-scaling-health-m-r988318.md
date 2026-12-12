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

## Kubernetes Exam Revis ion

Scaling, Resilience and Health Management

Revis ion mindset: explain behaviour, limitations and dependencies -not jus t Kubernetes features .

## Scaling &amp; resilience

Five significant improvements, limitations or dependencies

- Capacity
- Availability
- Recovery
- State
- Dependencies / resources

## Health management

Four significant mechanisms or considerations

- Readiness
- Liveness
- Startup
- Meaningful checks / timing

Exam pattern: identify → explain platform behaviour → explain application consequence

## From 1 Product Pod to 4 replicas

## A Deployment changes desired state - it does not guarantee four-times performance

![Image](images/exam-revision-5-kubernetes-m-r988318/image-001.png)

Deployment desired state replicas: 4

ReplicaSet works to keep four matching Pods running.

4 Pods do not automatically mean 4× performance, 4× resilience or a scalable whole system.

## Replicas serve two different goals

## Capacity and resilience are related, but they are not the same property

## Capacity

More replicas can process more concurrent work - if Product is the bottleneck and traffic reaches all usable replicas.

## Resilience

More than one healthy replica can allow Product to continue serving when one Pod fails.

## Improvement 1 -Request-processing capacity

More replicas can handle more concurrent work -but only if Product is limiting the system

![Image](images/exam-revision-5-kubernetes-m-r988318/image-002.png)

- Parallelism can increase useful capacity.
- Improvement does not need to be exactly 4×.
- If Product is not the bottleneck, extra replicas may add little.
- Judge with workload evidence: throughput, latency and errors.

## Dependency 1 -A Service must distribute traffic

Four Pods add no useful capacity if requests do not reach them

![Image](images/exam-revision-5-kubernetes-m-r988318/image-003.png)

4 Pods running ≠ 4 Pods receiving traffic. Labels , selectors and readiness determine usable capacity.

## Improvement 2 -Availability

Multiple replicas reduce dependence on one Product Pod

## Single replica

Pod fails ↓ Product temporarily unavailable

![Image](images/exam-revision-5-kubernetes-m-r988318/image-004.png)

1

Better s tatement: "Product-tier availability can improve" -not " the whole application is now highly available."

## Four replicas

One Pod fails ↓ Other healthy Pods may continue s erving

## Improvement 3 -Desired-state recovery

Kubernetes replaces missing replicas, but recovery still takes time

![Image](images/exam-revision-5-kubernetes-m-r988318/image-005.png)

- ReplicaSet detects the replica count is below desired state.
- A new Pod must be scheduled, started and become Ready.
- Capacity may be reduced during that interval.
- Recovery should be evaluated from both platform and client perspective.

## Limitation 1 -Application state

## Horizontal scaling works best when replicas are interchangeable

## Problem

If Pod 1 stores important session or application state locally, Pod 3 may not have it.

## Request 1

- → Product Pod 1

## Request 2

- → Product Pod 3

## Better design

Externalise important shared or persistent state so any suitable replica can handle the next request.

Key question: can any Product replica correctly handle the next request?

Limitation 2 -Downstream dependencies can become the bottleneck Scaling Product does not automatically scale Coupon or the database

![Image](images/exam-revision-5-kubernetes-m-r988318/image-006.png)

Product CPU can fall while throughput plateaus because Coupon or the database now limits the s ys tem.

## Limitation 3 -Node capacity and resource intent

## More Pods do not create more physical CPU or memory

## Worker node

4 CPU cores 8 GiB RAM

Pod 1 Pod 2 Pod 3 Pod 4

## What to evaluate

- Requests influence scheduling
- Limits bound runtime usage
- Pods can contend on one node
- More replicas may produce diminishing returns
- Single-node clusters do not add physical capacity

Reques ts expres s scheduling intent. L imits establish runtime boundaries .

## Issues and Effect

| Issue             | Explanation                                                                     |
| ----------------- | ------------------------------------------------------------------------------- |
| Request capacity  | More replicas may process more concurrent work if Product is the bottleneck.    |
| Availability      | Other healthy replicas may continue serving when one Pod fails.                 |
| Failure recovery  | Deployment/ReplicaSet restores the desired replica count.                       |
| Application state | Pod-local state can make replicas non-interchangeable.                          |
| Dependencies      | Coupon/database may become the next bottleneck or failure point.                |
| Alternatives      | Service distribution, readiness, node capacity, requests/limits are also valid. |

## Running is not the same as healthy

Kubernetes needs application signals to make safe decisions

## RUNNING

The container process exists.

This does not prove the application has finished starting or can serve reques ts .

## L IVE

The application is healthy enough to keep running.

If liveness repeatedly fails, Kubernetes may restart it.

## READY

The application can safely receive traffic.

If readiness fails, the Pod should not receive Service traffic.

Running = proces s exis ts · L ive = should not be res tarted · Ready = can receive traffic

## Why users can receive startup errors

## A process may be Running while the application is still initialising

![Image](images/exam-revision-5-kubernetes-m-r988318/image-007.png)

## Without readiness

Traffic may reach the new Pod before startup is complete → users see errors.

## Health mechanism 1 -Readiness probe

Question: should this Pod receive traffic now?

## Readines s fails

Pod keeps running No Service traffic

![Image](images/exam-revision-5-kubernetes-m-r988318/image-008.png)

←

## Application recovers

Startup finishes or dependency returns

- Protects users from half-started instances.
- Useful during startup, rolling updates and temporary dependency issues.
- Failure changes traffic routing -not necessarily the container lifecycle.

![Image](images/exam-revision-5-kubernetes-m-r988318/image-008.png)

## Readines s passes

Pod added back to Service endpoints

←

## Health mechanism 2 - Liveness probe

Question: is the application stuck and should it be restarted?

## Examples of liveness failure

- Deadlock
- Application becomes unresponsive
- Process exists but useful work is impossible
- Health endpoint repeatedly fails

## Kubernetes response

Repeated liveness failure can trigger a container restart.

This is appropriate when restart is likely to recover the application.

Do not use liveness for every dependency problem - repeated restarts can make an outage worse.

## Health mechanism 3 -Startup probe

Protect slow-starting applications from premature liveness failure

## Without startup probe

```
App starts slowly ↓ Liveness begins too soon ↓ Probe fails ↓ Container restarts ↓ Possible restart loop
```

## With startup probe

```
Startup probe allows initialisation time ↓ Startup succeeds ↓ Normal liveness/readiness behaviour takes over
```

## Health mechanism 4 -Meaningful checks and sensible timing

A probe is only useful if it reflects real application behaviour

## Weak health design

- "Process exists" only
- Liveness fails because DB is briefly unavailable
- Thresholds are too aggressive
- Every replica restarts together
- Traffic may arrive before useful startup completes

## Probe settings

- initialDelaySeconds
- periodSeconds
- timeoutSeconds
- failureThreshold
- successThreshold

## Better health design

- Readiness reflects ability to serve
- Liveness reflects need for restart
- Startup allows realistic initialisation
- Thresholds reflect measured behaviour

## Readiness makes rolling updates safer

New versions should receive traffic only after they are usable

![Image](images/exam-revision-5-kubernetes-m-r988318/image-009.png)

## Why it matters

A new Pod can be Running but still initialising. Readiness keeps it out of Service traffic until it can safely handle requests.

## Revision scenario -Four Product Pods

Which Pods should receive traffic, and which should be restarted?

| Pod       | Running | Ready | L ivenes s    | Expected behaviour               |
| --------- | ------- | ----- | ------------- | -------------------------------- |
| Product-1 | Yes     | Yes   | Pas s         | Receives traffic                 |
| Product-2 | Yes     | Yes   | Pas s         | Receives traffic                 |
| Product-3 | Yes     | No    | Pas s         | Keep running; no Service traffic |
| Product-4 | Yes     | No    | Repeated fail | No traffic; restart may occur    |

Ready controls traffic. Liveness controls res tart. Running alone is not enough.

## Running vs. Healthy

| Mechanism / cons ideration | What to explain                                                                          |
| -------------------------- | ---------------------------------------------------------------------------------------- |
| Readiness probe            | Failed readiness removes the Pod from Service traffic until it is usable again.          |
| Liveness probe             | Repeated failure can restart a stuck or unresponsive application.                        |
| Startup probe              | Gives slow applications time to initialise before normal liveness checking.              |
| Meaningful checks / timing | Health endpoints and thresholds must reflect useful behaviour and avoid false reactions. |

Overall point: Running confirms process s tate -not readiness , health or safe rollout behaviour.

## Scaling creates replicas; health management determines which replicas are safe to use

## Scaling

Deployment wants 4 replicas

- Capacity potential
- Failure tolerance
- Replacement of missing Pods

![Image](images/exam-revision-5-kubernetes-m-r988318/image-010.png)

1

![Image](images/exam-revision-5-kubernetes-m-r988318/image-011.png)

Four replicas help only when Kubernetes can identify which replicas are actually usable.

## Health signals

Readiness Liveness Startup Meaningful thresholds

## Usable service

Only suitable Pods receive traffic; stuck Pods can recover through restart.

## Final revision message

Two sentences to keep in mind

Four replicas improve the Product tier only if traffic is dis tributed, replicas are usable, s tate is handled correctly, resources exis t and dependencies do not become the next bottleneck.

Running only means the proces s exis ts ; readiness controls traffic, liveness controls res tart, s tartup protects initialisation, and probe des ign mus t reflect useful application behaviour.

Kubernetes manages des ired s tate and acts on health s ignals -but the application s till needs sound des ign.

## Revision sources

Based on the module Kubernetes lecture sequence

## Lectures used

- 7.1 Orchestration and Kubernetes Foundations
- 7.2 Kubernetes Workloads and Desired State
- 7.3 Kubernetes Services, Configuration and State
- 7.4 Kubernetes Scaling, Updates and Resilience

Exam focus: scaling/resilience and health management.
