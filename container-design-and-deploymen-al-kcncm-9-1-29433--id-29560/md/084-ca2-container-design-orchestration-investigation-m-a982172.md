# Container Design & Deployment Assignment 2

| File             | [![pdf] CA2_Container_Design_Orchestration_Investigation][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                   |                     |
| **Author**       | python-docx                                                       |                     |
| **Created**      | Nov 3, 2026 - 18:35:16                                            |                     |
| **Modification** | Nov 3, 2026 - 18:35:16                                            |                     |
|                  |                                                                   |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/assign/view.php?id=982172>
[o-link]: <../original/084-ca2-container-design-orchestration-investigation-m-a982172.pdf>
[i-link]: <../md-png/084-ca2-container-design-orchestration-investigation-m-a982172.md>

---

Container Design & Deployment - CA2

| File             | [![pdf] CA2_Container_Design_Orchestration_Investigation][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------------------------|---------------------|
| **Author**       | python-docx                                                       |                     |
| **Created**      | Nov 3, 2026 - 18:35:16                                            |                     |
| **Modification** | Nov 3, 2026 - 18:35:16                                            |                     |
|                  |                                                                   |                     |

<!-- Reusable icon and file link references -->

[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/assign/view.php?id=982172>
[o-link]: <../original/042-ca2-container-design-orchestration-investigation-m-a982172.pdf>

---

Assignment 2: Container Design, Multi-Container Deployment & Orchestration Investigation

|                       |                                                                     |
|-----------------------|---------------------------------------------------------------------|
| **Weighting**         | 40% of module                                                       |
| **Core technologies** | Docker / Docker Compose and Kubernetes                              |
| **Deliverables**      | Technical report + engineering evidence screencast (max 12 minutes) |

***Engineering Question: How effectively does your containerised deployment support repeatability, scalability, resilience and safe change, and what limitations remain?***

## 1. Assignment Purpose

This assessment is an engineering investigation rather than a checklist of container and orchestration features. You will design, deploy, test and evaluate a containerised application using Docker Compose as a reproducible multi-container baseline and Kubernetes as the orchestration platform under investigation.

The emphasis is on design decisions, controlled experiments, evidence and critical evaluation. Successful deployment is necessary, but marks are awarded for demonstrating what the architecture does, how it behaves under change and failure, and what limitations remain.

**Note**: This assignment is designed to be completed using a **local laptop-based environment**. A single-node Kubernetes cluster, such as Docker Desktop Kubernetes or Minikube, is sufficient; students are expected to evaluate application behaviour within the available local resources rather than demonstrate physical node-level or cloud infrastructure scaling.

## 2. Scenario

The Product-Coupon application (or another approved microservice application of comparable scope) can be containerised and run as multiple cooperating services. The organisation now wants to understand whether the deployment can support changing workload, service failure, application updates, persistent state, configuration changes and operational visibility.

You are required to design a reproducible multi-container deployment, establish a baseline, move the application to Kubernetes, and experimentally evaluate the behaviour of the system.

## 3. Learning and Engineering Objectives

- Design container images that are repeatable, appropriately scoped and configurable across environments.
- Design a multi-container application with deliberate networking, persistence and configuration boundaries.
- Deploy the same application topology using Docker Compose and Kubernetes.
- Design controlled experiments to evaluate repeatability, scalability, resilience and safe change.
- Use logs, events and monitoring evidence to explain observed behaviour and failures.
- Critically evaluate trade-offs in complexity, portability, security, resilience, cost and operational effort.

## 4. Scope and Constraints

- Docker Compose is used to establish the baseline multi-container application.
- Kubernetes is the primary orchestration platform for the experimental investigation.
- Docker Swarm is not required.
- Persistent business data must not depend on the lifetime of an application container or pod.
- Environment-specific configuration and secrets should remain external to container images.
- Students may use the supplied Product-Coupon application or an approved equivalent with similar multi-service behaviour.
- Helm and a dedicated logging/observability stack are optional extensions; they do not attract marks merely for being installed.
- You are not expected to eliminate every bottleneck, single point of failure or operational limitation. You are expected to identify and evaluate those that remain.

## 5. Investigation Requirements

### A. Container & Application Design

Design the containerised application before orchestrating it. The report should explain the design rather than simply reproduce Docker files and commands.

- Define what belongs in each image and what remains external.
- Use appropriate image versioning and a repeatable build process.
- Explain how services communicate and which ports, if any, are exposed outside the application.
- Explain how persistent data is separated from disposable application instances.
- Explain how environment-specific configuration is supplied.
- Identify at least one relevant security decision, such as non-root execution, least privilege, secret handling or restricted network exposure.

### B. Establish a Docker Compose Baseline

Create a reproducible Docker Compose deployment that describes the application topology. The Compose deployment should provide a working baseline against which the Kubernetes deployment can be discussed and evaluated.

- Define the required services, networks, volumes and configuration.
- Demonstrate that the application can be created from configuration rather than a sequence of manual container changes.
- Verify service-to-service communication and persistence behaviour.
- Record selected baseline observations such as startup behaviour, service availability, response behaviour and container resource usage where useful.

***Baseline question: What problems does Compose solve for this application, and what operational problems remain?***

### C. Design the Kubernetes Deployment

Deploy the same application using Kubernetes. Select and justify the Kubernetes mechanisms needed to meet the operational requirements. You are not required to use every Kubernetes resource type.

- Use suitable workload resources and Services.
- Externalise configuration and secrets appropriately.
- Use persistent storage where required.
- Define health/readiness behaviour where appropriate.
- Use resource requests/limits where they materially support the experiment or design.
- Explain how the Kubernetes deployment differs operationally from the Compose baseline.

### D. Controlled Experiment 1 - Repeatability

Investigate whether the deployment can be destroyed and recreated consistently from versioned configuration.

- Remove and recreate application deployment from the version-controlled deployment definitions.
- Verify that required services recover.
- Verify that persistent business data behaves as intended.
- Record evidence that distinguishes disposable runtime state from persistent state.

### E. Controlled Experiment 2 - Scaling

Apply a repeatable workload to the primary application service under investigation and compare application behaviour using at least two replica configurations, for example one Product replica versus multiple Product replicas.

- Define the workload, duration and relevant test conditions.
- Measure appropriate application and/or infrastructure evidence such as latency, throughput, errors, CPU or request distribution.
- Keep the comparison fair by controlling the workload and changing the capacity variable deliberately.
- Determine whether adding replicas materially improved the observed application behaviour.

### F. Controlled Experiment 3 - Failure & Recovery

Introduce a controlled failure while requests are being made and observe the system response. One controlled application-pod failure is sufficient for this experiment, provided the resulting behavior is measured and interpreted clearly.

- Terminate or otherwise disrupt an application pod in a controlled way.
- Observe client-visible behaviour, Kubernetes events and replacement/recovery behaviour.
- Measure or estimate recovery time using timestamps or equivalent evidence.
- Explain what continued to work, what failed temporarily and why.

### G. Controlled Experiment 4 - Safe Change

Deploy a new version of one service and observe the update process. Then introduce an unsuccessful or intentionally flawed update and investigate the recovery or rollback behavior.

- Identify the version change clearly.
- Observe rollout status and service availability during the change.
- Record evidence of any interruption, failed rollout or recovery.
- Explain how the platform reduces or manages deployment risk.

### H. Observability as Evidence

Use observability to explain at least one behaviour or failure. Evidence may include application logs, container logs, Kubernetes events, resource metrics or an optional logging/monitoring stack.

The purpose is not to prove that a monitoring product was installed. A dedicated logging or monitoring stack is not required.The evidence should help answer a technical question about the behaviour of the application.

## 6. What to Submit

### A. Technical Report

The report should be concise, evidence-led and organised around the engineering investigation rather than around installation steps or screenshots.

| #  | Section                   | Focus                                                                            |
|----|---------------------------|----------------------------------------------------------------------------------|
| 1. | Problem & Architecture    | Operational requirements, architecture and major design decisions.               |
| 2. | Container Design          | Images, configuration, networking, persistent state and security decisions.      |
| 3. | Compose Baseline          | Application topology, reproducibility and observed baseline behaviour.           |
| 4. | Experimental Method       | Workload, measurements, assumptions, controlled variables and experiment design. |
| 5. | Results & Evidence        | Repeatability, scaling, failure/recovery and safe-change evidence.               |
| 6. | Engineering Evaluation    | Answer the engineering question; explain strengths, limitations and trade-offs.  |
| 7. | Production Recommendation | Identify and justify one realistic next improvement.                             |

***Do not structure the report as a screenshot-by-screenshot record of configuration. Screenshots, graphs, logs and code extracts should be included only when they support a technical claim.***

### B. Engineering Evidence Screencast - Maximum 12 Minutes

The screencast should be a concise engineering briefing using selected evidence. It should not replay the full deployment process. Camera On

| Approx. Time | Suggested focus                                                                                |
|--------------|------------------------------------------------------------------------------------------------|
| 0:00-1:30    | Problem, application architecture and key container design choices.                            |
| 1:30-3:00    | Compose baseline: show that the multi-container application is reproducible and working.       |
| 3:00-5:00    | Scaling experiment: selected evidence and interpretation.                                      |
| 5:00-7:00    | Failure/recovery experiment: what failed, what recovered and how quickly.                      |
| 7:00-9:00    | Application update / rollback or recovery evidence.                                            |
| 9:00-12:00   | Critical evaluation: what Kubernetes solved, what limitations remain and the next improvement. |

***The report and screencast are assessed together. Students are not awarded additional marks for repeating the same material in both deliverables.***

## 7. Evidence Expectations

Evidence should allow verification of the claim being made. Configuration screenshots show that a resource exists; experimental evidence shows how the system behaved.

| Weak evidence                   | Stronger evidence                                                                                                                                                |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| "Three replicas were running."  | "Under the same workload, increasing from one to three replicas changed throughput, latency and error behaviour as shown by the recorded measurements."          |
| "Kubernetes restarted the pod." | "The pod was terminated at T0, replacement began at T1, service returned to normal at T2, and the client experienced the following errors during that interval." |
| "The rollout succeeded."        | "During the rollout, old and new versions overlapped; service availability remained measurable and rollout status/events support the conclusion."                |
| "Logging was configured."       | "Logs/events identified the cause of an observed failure and were used to explain the recovery behaviour."                                                       |

## 8. Optional Extensions

Optional extensions can strengthen an investigation when they solve a clearly identified problem, but they do not attract marks simply for being present.

- Helm: use it to improve packaging, configuration management or repeatability, and evaluate whether it materially helped.
- Centralised logging/monitoring: use it to answer an operational question or diagnose a failure.
- Additional security controls: demonstrate and justify a relevant hardening decision.
- Additional resilience experiment: investigate failure of a dependency or another meaningful fault scenario.

## 9. Integrated Assessment Criteria

The report and screencast are assessed together as evidence of one engineering investigation.

| Criterion                             | Weight | What strong work demonstrates                                                                                           |
|---------------------------------------|-------:|-------------------------------------------------------------------------------------------------------------------------|
| Container & application architecture  |    15% | Clear design rationale for images, networking, persistence, configuration, security and service boundaries              |
| Experimental design                   |    15% | Controlled, repeatable experiments with relevant workloads, metrics and clearly stated conditions                       |
| Technical implementation              |    15% | Working Compose and Kubernetes deployments implemented consistently with the stated design                              |
| Results & quality of evidence         |    20% | Relevant measurements, logs, events and comparisons are selected and interpreted rather than merely shown               |
| Critical engineering evaluation       |    25% | Evidence-based conclusions about repeatability, scalability, resilience, safe change, limitations and trade-offs        |
| Communication & professional practice |    10% | Clear report, concise screencast, appropriate visuals/referencing and transparent declaration of external/AI assistance |

## 10. Academic Practice and AI Use

- External sources, examples and adapted configurations must be referenced appropriately.
- Generative AI may be used for guidance where permitted by module/institutional policy, but its use must be declared and you must be responsible for understanding and validating the submitted work.
- You must clearly distinguish your own work from guided material, online examples and AI-generated suggestions.
- Submitted evidence must come from your own deployment and experiments.
- Unexpected or negative results can receive strong marks when the experimental method is sound and the result is interpreted critically.

***Investigation sequence: DESIGN -> BASELINE -> EXPERIMENT -> FAIL -> CHANGE -> OBSERVE -> COMPARE -> EVALUATE***

The objective is not to demonstrate every Kubernetes feature. The objective is to use evidence to explain whether the deployment meets its operational requirements and where it still falls short.
