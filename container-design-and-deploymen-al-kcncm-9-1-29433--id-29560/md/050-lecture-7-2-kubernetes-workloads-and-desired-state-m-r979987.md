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

**Key question**  
What must the platform manage when containers become a system?

**Course thread**  
Images + state + networking now become orchestrated workloads.

**Evidence minds et**  
Observe behaviour, not just configuration.

---

## Kubernetes Objects

- Kubernetes objects are persistent entities provided by Kubernetes for deploying, maintaining, and scaling applications.

- Kubernetes uses these entities to represent the state of your cluster.

- The objects can describe:
  - What containerized applications are running (and on which nodes)
  - The resources available to those applications
  - The policies around how those applications behave, such as restart policies, upgrades, and fault-tolerance

To work with Kubernetes objects (i.e., to create, modify, or delete them) you'll need to use the Kubernetes API- When you use the kubectl command-line interface, for example, the CLI makes the necessary Kubernetes API calls for you.

---

## Kubernetes Objects: A Simple Mental Model

How the main resources relate — from cluster boundary to running workload and stable access

RELATIONSHIP

CLUSTER

The Kubernetes environment containing worker nodes and resources.

NAMESPACE

Logical scope for organising and isolating resources

Deployment

Declares the desired workload and manages updates

ReplicaSet
keeps replica count

Pods

Pod
app 1

Pod
app 2

Pod
app 3

Smallest deployable unit; runs one or more containers

Cluster is the environment; the other items shown are Kubernetes API resources.

Service

stable access to changing Pods

Cluster

The Kubernetes environment as a whole: control plane plus worker nodes and their resources.

Namespace

A logical boundary used to organise, scope and separate groups of Kubernetes resources.

Deployment

A workload controller that declares the desired number of Pods and manages rollout and rollback.

ReplicaSet

Maintains the requested number of matching Pods- Deployments normally manage ReplicaSets for you.

Pod

The smallest deployable Kubernetes unit- A Pod runs one or more tightly coupled
containers.

Service

Provides a stable network identity and endpoint for reaching a changing set of
Pods.

Key idea: Deployment → ReplicaSet → Pods controls the workload; a Service gives stable access; a Namespace scopes the resources inside the Cluster.

---

## Desired State as a Contract

You declare what should exist; controllers reconcile what does exist

**Specification**  
Deployment says:  
run 3 replicas of image X

**Controller**  
Compares actual state with declared state

**Cluster state**  
Pods created, replaced, updated or removed

**Desired state is only useful when it can be observed and reconciled.**

---

## Pod: The Smallest Deployable Unit

A Pod provides a shared runtime context for one or more containers

**Pod**  
Shared IP address  
Shared lifecycle  
Shared volumes  
One scheduling unit

**Container A**  
app process

**Container B**  
sidecar/helper

Pod is the object Kubernetes schedules.

---

## Why Not Manage Pods Directly?

Pods are disposable; controllers provide continuity

**Bare Pod**  
Exists, but no higher-level intent keeps it replaced after deletion.

**Deployment**  
Declares desired workload and update strategy.

**ReplicaSet**  
Maintains the number of Pod replicas.

**Create Deployments, inspect Pods.**

---

## Labels and Selectors Connect Objects

Loose coupling lets Services and controllers find the right Pods

**Pod labels**  
app=product  
version=v1

**Selector**  
app=product

**Service**  
routes to matching Pods

**Labels are simple, but they are how Kubernetes objects form a system.**

---

## Resource Requests and Limits

Make capacity expectations visible to the scheduler

**Request**  
What this workload expects to need-  
Used for scheduling.

**Limit**  
Upper boundary for usage-  
Protects the node.

**Evidence**  
Watch what happens under load-  
Tune from data.

```json
resources:
requests: { cpu: "250m", memory: "256Mi" }
limits:   { cpu: "500m", memory: "512Mi" }
```

---

## Probes: Platform Decisions Need Application Signals

Liveness and readiness answer different questions

**Liveness probe**  
Is this container stuck and should it be restarted?

**Readiness probe**  
Should this Pod receive traffic now?

**Startup probe**  
Does this app need extra startup time before other probes run?

**Bad probes can cause outages- Good probes turn application knowledge into safe platform action.**

---

## Failure Experiment: Delete a Pod

What should Kubernetes do when actual state changes?

Before

Deployment wants
3 replicas

Action

Delete one Pod
intentionally

Observe

Result

ReplicaSet detects
only 2 remain

Replacement Pod
is created

Record time to replacement
Record client-visible effect
Use events and logs as evidence

---

## Inspecting Workloads

Status explains what Kubernetes is trying to do

kubectl get deploy,pods  
kubectl describe deployment product  
kubectl describe pod \<pod-name\>  
kubectl logs \<pod-name\>  
kubectl get events --sort-by=.lastTimestamp  

**Read status as evidence**

Pending, Running, CrashLoopBackOff and ImagePullBackOff are clues, not just errors.

---

## Product and Coupon as Workloads

Map the course application into Kubernetes objects

**Product Deployment**  
replicas: 2  
image: product:v1

**Coupon Deployment**  
replicas: 1  
image: coupon:v1

**Database**  
managed DB or stateful storage  

**The architecture is familiar; Kubernetes changes how the desired state is maintained.**

---

## Lecture 7.2 Takeaways

- Pods run containers but should usually be managed by controllers

- Deployments declare the workload and update strategy

- Labels and selectors connect workload objects together

- Requests, limits and probes make operational intent explicit

- Troubleshooting begins with status, events and logs
