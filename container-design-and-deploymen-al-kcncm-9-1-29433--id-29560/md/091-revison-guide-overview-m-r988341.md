# Revison Guide Overview

| File             | [![pdf] Revison Guide Overview][o-link] | [![moodle]][m-link] |
|------------------|-----------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]         |                     |
| **Author**       | python-docx                             |                     |
| **Created**      | Nov 19, 2026 - 16:42:59                 |                     |
| **Modification** | Nov 19, 2026 - 16:42:59                 |                     |
|                  |                                         |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=988341>
[o-link]: <../original/091-revison-guide-overview-m-r988341.pdf>
[i-link]: <../md-png/091-revison-guide-overview-m-r988341.md>

---

## Container Design and Deployment

## Exam Revision Study Guide

Topics to study from Lectures 1 to 7.4

Exam mindset: identify the design choice, explain the behaviour it causes, and evaluate the consequence using evidence.

| Important                                   |
| ------------------------------------------- |
| Also revise the Choi et al. paper/tutorial. |

## Section A - Cloud Foundations and AWS Deployment

## Lecture 1 - Introduction to Cloud Fundamentals

## Be able to explain / evaluate

- Compare VM and container trade-offs rather than treating one as universally better.
- Explain why elastic/on-demand capacity addresses the fixed-capacity problem.
- Relate cloud, DevOps and containers to cloud-native delivery.

## Lecture 2 - Cloud Compute: Linux and AWS EC2

## Be able to explain / evaluate

- Diagnose a connection timeout using evidence rather than guessing.
- Explain why local success plus remote failure points toward networking/access controls.
- Explain why repeatable host configuration is a first step toward automation.

## Lecture 3 - Deploying and Testing a Cloud Microservice

## Be able to explain / evaluate

- Explain why a JAR alone is not a complete deployment.
- Follow a layered diagnosis: instance -&gt; process -&gt; port -&gt; local request -&gt; dependency -&gt; AWS rules.
- Identify which assumptions belong to the application and which belong to the environment.

## Lecture 4 - Designing for Scalability and Resilience

- Design a controlled investigation: baseline -&gt; measure -&gt; scale -&gt; repeat -&gt; compare -&gt; interpret.
- Explain why CPU alone is not enough; combine client-visible and infrastructure evidence.
- Decide whether Product is still the bottleneck from the pattern of metrics.
- Explain why a screenshot showing extra EC2 instances is not evidence that the application scaled well.

## Section B - Container Design, Images, State and Networking

## Lecture 5.1 - Containerised Deployment / Packaging and Runtime

## Core idea

Containerisation reduces environmental drift but does not automatically fix poor configuration, state, networking or dependency design.

## Be able to explain / evaluate

- Explain how the deployment unit changes from a configured VM to a repeatable image/container and critically evaluate benefits/limitations.
- Identify environment assumptions that cause a deployment to work locally but fail elsewhere, then give a mitigation for each.
- Explain why changing files inside a running container creates drift and non-repeatable deployments; change source/config, rebuild/version and redeploy instead.

## Lecture 5.2 - Designing Container Images

## Core idea

Exam-specific extension: understand the supplied Maven Dockerfiles well enough to explain `pom.xml`, Maven/Maven Wrapper use, dependency resolution, multi-stage builds and copying only the built JAR into the runtime stage.

## Be able to explain / evaluate

- Read a Dockerfile line by line and identify what exists in the image at each stage.
- Explain why copying dependency descriptors first improves cache reuse.
- Explain why broad copy operations before dependency/build steps can force expensive rebuilds.
- Explain why mutable tags such as `latest` weaken reproducibility.
- Evaluate whether the final image contains build tools/source code that are unnecessary at runtime.

## Lecture 5.3 - Container State and Persistence

## Be able to explain / evaluate

- Explain why compute lifetime and data lifetime should often be separated.
- Choose between writable layer, volume, bind mount and external service based on the data requirement.
- Explain why Pod/container-local state can undermine horizontal scaling when replicas must be interchangeable.

## Lecture 5.4 - Container Networking Fundamentals

## Be able to explain / evaluate

- Explain why `http://localhost:9091` fails when Coupon is in another container.
- Explain the difference between application listening and external reachability.
- Relate service names to the same design idea as using an ALB endpoint instead of one EC2 IP.

## Section C - Multi-Container Applications with Docker Compose

## Be able to explain / evaluate

- Explain how Compose improves repeatability over manual `docker run` commands.
- Explain why `depends\_on`/dependency order does not by itself prove a dependency is ready to serve.
- Diagnose errors caused by wrong service names, wrong ports, missing volumes or premature dependency use.
- Explain why Compose is a bridge to orchestration: it makes application topology explicit but remains primarily a single-host tool.

## Section D - Kubernetes and Orchestration

## Lecture 7.1 - Orchestration and Kubernetes Foundations

## Be able to explain / evaluate

- Explain desired-state reconciliation rather than describing Kubernetes as a one-time command runner.
- Distinguish what the platform manages from what remains an application-design responsibility.
- Use the mental model "Running = process exists; Live = should not be restarted; Ready = can receive traffic".

## Lecture 7.2 - Kubernetes Workloads and Desired State

## Be able to explain / evaluate

- Explain why four replicas can improve capacity/availability but do not guarantee 4x performance or whole-system resilience.
- Discuss Service traffic distribution, replaceable replicas, state, dependencies, resource limits and node capacity.
- Distinguish readiness (traffic decision), liveness (restart decision) and startup (initialisation protection).

## Lecture 7.3 - Kubernetes Services, Configuration and State

## Be able to explain / evaluate

- Explain why scaling Product only helps if the Service can route to usable/Ready replicas.
- Explain why hard-coded Pod IPs are fragile.
- Explain why readiness protects clients from half-started applications and temporary dependency problems.
- Explain why persistent state must not depend on one Pod remaining alive.

## Lecture 7.4 - Kubernetes Scaling, Updates and Resilience

## Be able to explain / evaluate

- Provide five significant improvements/limitations/dependencies and explain the consequence of each.
- Explain how health signals improve startup and rolling-update behaviour.
- Evaluate resilience using controlled failure evidence rather than assuming extra replicas are sufficient.
