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

## Orchestration and Kubernetes  Foundations

From multi-container apps to desired-state platforms

Key question

What must the platform
manage when containers
become a system?

Course thread

Evidence mindset

Images + state + networking
now become orchestrated
workloads.

Observe behaviour, not just
configuration.

---

![]()

---

After Compose: What Still Hurts?
Compose describes an app on one Docker host

Compose solves

Still manual

Start related containers
Declare networks and volumes
Recreate a local topology

Where should containers run?
Who restarts failed work?
How are replicas maintained?

Need orchestration

Maintain desired state
Schedule work
Recover and update safely

Key shift: from starting containers to operating workloads.



---

## What is Container Orchestration?

A process of automating the operational effort, including provision, scaling, availability, deployment, networking and lifecycle management of containers to run containerized workloads.

Orchestration is reconciliation, not a one-time command.



---

## Orchestration Is a Control Problem

The platform continuously compares actual state with desired state

Orchestration is reconciliation, not a one-time command.

---

## Kubernetes in One Sentence

A platform for declaring and maintaining containerised application state

Declare

Schedule

Maintain

Describe workloads, services,
configuration and policy as
objects.

Place workloads on available
nodes based on constraints
and resources.

Replace failed work, route
traffic and roll out changes
toward desired state.

Kubernetes manages desired state; your
application still needs sound design.

---

## Kubernetes Cluster Mental Model

Control plane makes decisions; worker nodes run workloads

---

## From Container Concepts to Kubernetes Objects

The same design concerns reappear with new names

---

## Scheduling Needs Resource Intent

The scheduler needs information to make good placement decisions

---

## Running Is Not the Same as Healthy

Kubernetes needs health signals from the application

---

## Kubernetes Is Not Magic

It amplifies good design and exposes weak assumptions

---

## Where This Sequence Goes

Orchestration topics as engineering questions

---

## Lecture 7.1  Takeaways

- Orchestration maintains desired state through a control loop

- Kubernetes separates declared intent from actual cluster state

- Scheduling requires resource and constraint information

- Health signals matter because running is not enough

- Kubernetes does not remove application design responsibilities
