# Masters of Science in

| File             | [![pdf] Lecture#5.2 Designing Container Images][o-link] | [![moodle]][m-link] |
|------------------|---------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                         |                     |
| **Author**       | OpenAI                                                  |                     |
| **Created**      | Sep 24, 2026 - 21:22:20                                 |                     |
| **Modification** | Sep 24, 2026 - 21:22:20                                 |                     |
|                  |                                                         |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=968663>
[o-link]: <../original/028-lecture-5-2-designing-container-images-m-r968663.pdf>
[i-link]: <../md-png/028-lecture-5-2-designing-container-images-m-r968663.md>

---

Software Design –Cloud Native

Container Design andDeployment Dr. Mary Giblin (Mary.Giblin@tus.ie)

---

Lecture #5.2 Designing Container Images

What makes an image reliable enough to deploy?

![image](images/lecture-5-2-designing-m-r968663/page02-1.jpeg)

![image](images/lecture-5-2-designing-m-r968663/page02-2.jpeg)

---

## Where this fits

From concept and runtime practice to image design

Concept

Practice

Image design

State + network

Multi-container

Persist and connect

Why containers exist

Run and observe containers

Build a repeatable artifact

Coordinate services

Today we ask: what exactly goes into the image, and what should stay outside?

---

## Learning outcomes

By the end of this session you should be able to:

Explain why image design affects deployment repeatability

Describe how layers and build cache influence rebuilds and distribution

Use a Dockerfile as a reproducible image definition

Distinguish build-time instructions from runtime behaviour

Identify what belongs inside an image and what should remain configuration

Discuss image tags, registries, health checks and common design mistakes

---

## The image design question

An image is more than a packaging format

A reliable image reduces hidden host assumptions — it does not remove all design work.

```mermaid
flowchart LR
    n0["Image design answers<br/>What runtime, files, startup command, version and assumptions are packaged together?"]
    n1["Question<br/>Can another environment run exactly what we tested?"]
    n1 --> n0
```

---

## The image as a deployment contract

The image records what the runtime should expect

**Same image, different environment-specific configuration.**

```mermaid
flowchart LR
    n0["Inside the contract<br/>• base runtime<br/>• application artifact<br/>• required files<br/>• filesystem layout<br/>• default command<br/>• expected process/port"]
    n1["Outside the contract<br/>• database endpoint<br/>• credentials/secrets<br/>• environment profile<br/>• runtime scale<br/>• external services<br/>• deployment policy"]
    n0 --> n1
```

---

## What belongs inside the image?

Package the stable runtime assumptions

Application artifact or compiled output Language/runtime dependencies needed to start the application

Design principle: include only what is required to run the workload. Minimal operating-system user-space tools required at runtime Directory structure and file permissions expected by the process

```
FROM eclipse-temurin:17-jre
WORKDIR /app
COPY coupon.jar app.jar
ENTRYPOINT ["java","-jar","app.jar"]
```

Startup command or entry point

---

## What should stay outside the image?

Keep environment-specific decisions configurable

Secrets and passwords

Why?

Database hostnames and environment-specific service URLs

If a database password or production URL is baked into the image, changing the environment requires rebuilding the image and risks leaking sensitive values.

Values that differ between development, test and production

Business data that must survive replacement

Operational policies such as number of replicas

Image = repeatable package Configuration = runtime decision

---

## Images are layered

Each instruction contributes to a reusable stack

**Application files**

**Dependencies**

**Runtime**

**Base filesystem**

**Lower layers can be shared by many images and containers.**

**Upper layers change more often as the application changes.**

---

## Why layers matter

Layering affects speed, size and repeatability

**Build cache**

Unchanged layers do not need to be rebuilt

**Distribution**

Only missing layers need to be pulled

**Storage**

Shared files are not duplicated unnecessarily

**Traceability**

Image history records build steps

**Design**

Instruction order changes rebuild behaviour

---

## Layer ordering is a design decision

Put stable work before frequently changing work

```
# Better cache behaviour
COPY pom.xml .
RUN mvn dependency:go-offline
```

```
# Poor cache behaviour
COPY . .
RUN mvn package
COPY src ./src
RUN mvn package
```

Copying everything too early can invalidate the cache.

Stable dependency steps can be reused across builds.

The design goal is faster, more predictable rebuilds — not just a successful build.

---

## Dockerfile as image definition

Image construction should be reproducible, not manual

A Dockerfile is the build recipe for the image.

```mermaid
flowchart LR
    n0["Manual container changes<br/>Run container<br/>Install/change files<br/>Commit result<br/>Hope the steps are remembered"]
    n1["Dockerfile<br/>Declare base image<br/>Copy files<br/>Install dependencies<br/>Define startup behaviour<br/>Rebuild consistently"]
    n0 --> n1
```

---

## Build-time vs runtime behaviour

Some instructions create the image; others define what happens when it runs

Build-time

Runtime

CMD ENTRYPOINT EXPOSE HEALTHCHECK

FROM RUN COPY ADD WORKDIR

These influence how containers created from the image behave.

These shape the filesystem and metadata of the image.

Question to ask: is this step needed while building the image, or when starting the container?

---

## Choosing a base image

The base image is inherited risk and capability

Compatibility with the application runtime

Size and startup implications

Do not choose a base image casually: every image inherits its assumptions.

Patch and vulnerability history

Included tools and libraries

```
FROM eclipse-temurin:17-jre
# Java runtime only, not a full build toolchain
```

Support, provenance and trust

---

## Copy only what the runtime needs

The build context can accidentally include too much

```
# Good runtime-focused copy
COPY target/couponservice.jar app.jar
```

```
# Risky: copies local clutter too
COPY . .
```

Use .dockerignore to exclude target folders, credentials, logs, IDE files and temporary content.

Smaller image

Less accidental leakage

Faster build context transfer

Clearer runtime contents

---

## Define the main runtime process

A container should have a clear purpose

```
ENTRYPOINT ["java","-jar"]
CMD ["app.jar"]
```

A clear startup command makes the container easier to run, inspect and replace.

```mermaid
flowchart LR
    n0["ENTRYPOINT<br/>The fixed command the container exists to run."]
    n1["CMD<br/>Default arguments or command that can be overridden."]
    n0 --> n1
```

---

## Ports: document vs publish

EXPOSE documents intent; publishing makes a port reachable

**A containerised service still needs explicit network reachability.**

```mermaid
flowchart LR
    n0["Inside the image<br/>EXPOSE 9091<br/>Documents the expected container port."]
    n1["At runtime<br/>docker run -p 9091:9091 image<br/>Publishes host traffic to the container port."]
    n0 --> n1
```

---

## Health checks: running is not enough

A process can exist while the application is unusable

```
HEALTHCHECK --interval=30s --timeout=3s \
CMD curl -f http://localhost:9091/health || exit 1
```

Health checks are design decisions: too shallow misses failure; too deep may overreact to dependencies.

```mermaid
flowchart LR
    n0["Without health check<br/>Runtime can tell whether the process is running."]
    n1["With health check<br/>Runtime can also observe whether the application responds."]
    n0 --> n1
```

---

## Design for smaller, safer images

Minimal does not mean mysterious

Use a runtime base when build tools are not needed at runtime

Goal: reduce attack surface

Remove unnecessary packages and temporary files

without making the image impossible to operate or

Avoid embedding credentials or private files

debug.

Run as a non-root user where practical

Keep base images updated and intentionally chosen

---

## Tags and versioning

Tags identify what image we intend to run

```
coupon:latest       # ambiguous over time
coupon:1.0.0        # clearer release identity
coupon:2026-09-24   # traceable build/date
registry.example.com/course/coupon:1.0.0
```

A tag is not a deployment guarantee by itself —use a versioning convention your team can explain.

Trace which build was deployed

Rollback to a known image

Avoid accidental changes hidden behind latest

Communicate release intent

---

## Registries distribute images

A registry makes the tested image available elsewhere

Distribution is part of the software supply chain: trust, provenance and access control matter.

```mermaid
flowchart LR
    n0["Build<br/>Create image from definition"]
    n1["Tag<br/>Name/version the image"]
    n2["Push<br/>Upload image layers"]
    n3["Registry<br/>Store and share"]
    n4["Pull + Run<br/>Deploy elsewhere"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
```

---

## Apply it: Coupon Service image

Use the design questions, not just the commands

**Inside image**

**Runtime config**

**Outside lifecycle**

Java runtime Coupon JAR Working directory Startup command Expected port

Database endpoint Credentials/secrets Spring profile Port mapping Environment values

RDS / database Volumes if needed Backups Network policy Scaling decision

**Containers package services; architecture connects and protects them.**

---

## Common image design mistakes

Most problems come from hidden assumptions

**Baking secrets into images**

**Manual fixes inside containers**

Leaks credentials and blocks reuse

Not repeatable or reviewable

**Using latest everywhere**

**No clear startup command**

Hard to reproduce what actually ran

Harder to operate consistently

**Copying the whole project**

**Ignoring health and observability**

Bloats images and may leak files

Failures become harder to diagnose

---

## Key takeaways

Container image design is deployment design

An image is the repeatable artifact used to create containers

Layers affect build speed, transfer and storage efficiency

A Dockerfile makes image creation reproducible

Runtime configuration and secrets should stay outside the image

Tags and registries support traceability and distribution

A good image has a clear process, expected port and health behaviour

Next question: how do state and networking change when containers need to cooperate?
