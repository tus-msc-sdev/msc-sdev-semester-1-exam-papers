# Masters of Science in Software Design – Cloud Native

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

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture #5.2 Designing Container Images

> [!NOTE]
> What makes an image reliable enough to deploy?

![Banner: "Container Design and Deployment" over stacked shipping containers at sunset](images/lecture-5-2-designing-m-r968663/page02-1.jpeg)

![Docker whales carrying containers](images/lecture-5-2-designing-m-r968663/page02-2.jpeg)

---

## Where this fits

From concept and runtime practice to image design

```mermaid
flowchart LR
    A["💡 <b>Concept</b><br/>Why containers exist"]
    B["🏃 <b>Practice</b><br/>Run and observe containers"]
    C["🖼️ <b>Image design</b><br/>Build a repeatable artifact"]
    D["🔗 <b>State + network</b><br/>Persist and connect"]
    E["🧩 <b>Multi-container</b><br/>Coordinate services"]
    A --> B --> C --> D --> E

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:4px
    classDef d fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px
    classDef e fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    class A a
    class B b
    class C c
    class D d
    class E e
```

**Today we ask: what exactly goes into the image, and what should stay outside?**

---

## Learning outcomes

By the end of this session you should be able to:

- Explain why image design affects deployment repeatability
- Describe how layers and build cache influence rebuilds and distribution
- Use a Dockerfile as a reproducible image definition
- Distinguish build-time instructions from runtime behaviour
- Identify what belongs inside an image and what should remain configuration
- Discuss image tags, registries, health checks and common design mistakes

---

## The image design question

An image is more than a packaging format

```mermaid
flowchart LR
    Q{{"❓ <b>Question</b><br/>Can another environment run<br/>exactly what we tested?"}}
    A["🖼️ <b>Image design answers</b><br/>What runtime, files, startup command,<br/>version and assumptions are packaged together?"]
    Q ==> A

    classDef q fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef a fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class Q q
    class A a
```

**A reliable image reduces hidden host assumptions — it does not remove all design work.**

---

## The image as a deployment contract

The image records what the runtime should expect

| 📦 **Inside the contract** | ⚙️ **Outside the contract** |
|---|---|
| base runtime | database endpoint |
| application artifact | credentials/secrets |
| required files | environment profile |
| filesystem layout | runtime scale |
| default command | external services |
| expected process/port | deployment policy |

**Same image, different environment-specific configuration.**

---

## What belongs inside the image?

Package the stable runtime assumptions

- Application artifact or compiled output
- Language/runtime dependencies needed to start the application
- Minimal operating-system user-space tools required at runtime
- Directory structure and file permissions expected by the process
- Startup command or entry point

> [!TIP]
> Design principle: include only what is required to run the workload.

```dockerfile
FROM eclipse-temurin:17-jre
WORKDIR /app
COPY coupon.jar app.jar
ENTRYPOINT ["java","-jar","app.jar"]
```

---

## What should stay outside the image?

Keep environment-specific decisions configurable

- Secrets and passwords
- Database hostnames and environment-specific service URLs
- Values that differ between development, test and production
- Business data that must survive replacement
- Operational policies such as number of replicas

> [!CAUTION]
> **Why?** If a database password or production URL is baked into the image, changing the environment requires rebuilding the image and risks leaking sensitive values.

**Image = repeatable package**  
**Configuration = runtime decision**

---

## Images are layered

Each instruction contributes to a reusable stack

```mermaid
block-beta
    columns 1
    AF["📄 Application files"]
    DP["📚 Dependencies"]
    RT["☕ Runtime"]
    BF["🗂️ Base filesystem"]

    classDef af fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef dp fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef rt fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef bf fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    class AF af
    class DP dp
    class RT rt
    class BF bf
```

| ⬇️ Lower layers | ⬆️ Upper layers |
|---|---|
| **Lower layers can be shared by many images and containers.** | **Upper layers change more often as the application changes.** |

---

## Why layers matter

Layering affects speed, size and repeatability

| # | Benefit | What it means |
|---|---|---|
| 1️⃣ | **Build cache** | Unchanged layers do not need to be rebuilt |
| 2️⃣ | **Distribution** | Only missing layers need to be pulled |
| 3️⃣ | **Storage** | Shared files are not duplicated unnecessarily |
| 4️⃣ | **Traceability** | Image history records build steps |
| 5️⃣ | **Design** | Instruction order changes rebuild behaviour |

---

## Layer ordering is a design decision

Put stable work before frequently changing work

```dockerfile
# Better cache behaviour
COPY pom.xml .
RUN mvn dependency:go-offline

COPY src ./src
RUN mvn package
```

```dockerfile
# Poor cache behaviour
COPY . .
RUN mvn package
```

| ✅ | ❌ |
|---|---|
| Stable dependency steps can be reused across builds. | Copying everything too early can invalidate the cache. |

**The design goal is faster, more predictable rebuilds — not just a successful build.**

---

## Dockerfile as image definition

Image construction should be reproducible, not manual

```mermaid
flowchart LR
    M["🛠️ <b>Manual container changes</b><br/>Run container<br/>Install/change files<br/>Commit result<br/>Hope the steps are remembered"]
    D[/"📄 <b>Dockerfile</b><br/>Declare base image<br/>Copy files<br/>Install dependencies<br/>Define startup behaviour<br/>Rebuild consistently"/]
    M ==> D

    classDef m fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef d fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class M m
    class D d
```

**A Dockerfile is the build recipe for the image.**

---

## Build-time vs runtime behaviour

Some instructions create the image; others define what happens when it runs

| 🏗️ **Build-time** | ▶️ **Runtime** |
|---|---|
| `FROM` · `RUN` · `COPY` · `ADD` · `WORKDIR` | `CMD` · `ENTRYPOINT` · `EXPOSE` · `HEALTHCHECK` |
| These shape the filesystem and metadata of the image. | These influence how containers created from the image behave. |

> [!TIP]
> Question to ask: is this step needed while building the image, or when starting the container?

---

## Choosing a base image

The base image is inherited risk and capability

- Compatibility with the application runtime
- Size and startup implications
- Patch and vulnerability history
- Included tools and libraries
- Support, provenance and trust

> [!WARNING]
> Do not choose a base image casually: every image inherits its assumptions.

```dockerfile
FROM eclipse-temurin:17-jre
# Java runtime only, not a full build toolchain
```

---

## Copy only what the runtime needs

The build context can accidentally include too much

```dockerfile
# Good runtime-focused copy
COPY target/couponservice.jar app.jar
```

```dockerfile
# Risky: copies local clutter too
COPY . .
```

> [!TIP]
> Use `.dockerignore` to exclude target folders, credentials, logs, IDE files and temporary content.

- Smaller image
- Less accidental leakage
- Faster build context transfer
- Clearer runtime contents

---

## Define the main runtime process

A container should have a clear purpose

```mermaid
flowchart LR
    E["🔒 <b>ENTRYPOINT</b><br/>The fixed command the<br/>container exists to run."]
    C["🔧 <b>CMD</b><br/>Default arguments or command<br/>that can be overridden."]
    E ==> C

    classDef e fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class E e
    class C c
```

```dockerfile
ENTRYPOINT ["java","-jar"]
CMD ["app.jar"]
```

**A clear startup command makes the container easier to run, inspect and replace.**

---

## Ports: document vs publish

EXPOSE documents intent; publishing makes a port reachable

```mermaid
flowchart LR
    I[/"🖼️ <b>Inside the image</b><br/><code>EXPOSE 9091</code><br/>Documents the expected container port."/]
    R(["🌐 <b>At runtime</b><br/><code>docker run -p 9091:9091 image</code><br/>Publishes host traffic to the container port."])
    I ==> R

    classDef i fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef r fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class I i
    class R r
```

**A containerised service still needs explicit network reachability.**

---

## Health checks: running is not enough

A process can exist while the application is unusable

```mermaid
flowchart LR
    W["❤️‍🩹 <b>Without health check</b><br/>Runtime can tell whether<br/>the process is running."]
    H["💚 <b>With health check</b><br/>Runtime can also observe whether<br/>the application responds."]
    W ==> H

    classDef w fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef h fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class W w
    class H h
```

```dockerfile
HEALTHCHECK --interval=30s --timeout=3s \
  CMD curl -f http://localhost:9091/health || exit 1
```

**Health checks are design decisions: too shallow misses failure; too deep may overreact to dependencies.**

---

## Design for smaller, safer images

Minimal does not mean mysterious

- Use a runtime base when build tools are not needed at runtime
- Remove unnecessary packages and temporary files
- Avoid embedding credentials or private files
- Run as a non-root user where practical
- Keep base images updated and intentionally chosen

> [!TIP]
> Goal: reduce attack surface without making the image impossible to operate or debug.

---

## Tags and versioning

Tags identify what image we intend to run

```text
coupon:latest       # ambiguous over time
coupon:1.0.0        # clearer release identity
coupon:2026-09-24   # traceable build/date
registry.example.com/course/coupon:1.0.0
```

> [!NOTE]
> A tag is not a deployment guarantee by itself — use a versioning convention your team can explain.

- Trace which build was deployed
- Rollback to a known image
- Avoid accidental changes hidden behind latest
- Communicate release intent

---

## Registries distribute images

A registry makes the tested image available elsewhere

```mermaid
flowchart LR
    B["🔨 <b>Build</b><br/>Create image<br/>from definition"]
    T["🏷️ <b>Tag</b><br/>Name/version<br/>the image"]
    P["⬆️ <b>Push</b><br/>Upload image<br/>layers"]
    R[("🏬 <b>Registry</b><br/>Store and share")]
    D(["🚀 <b>Pull + Run</b><br/>Deploy<br/>elsewhere"])
    B ==> T ==> P ==> R ==> D

    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef t fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef r fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef d fill:#cffafe,stroke:#0891b2,color:#164e63,stroke-width:2px
    class B b
    class T t
    class P p
    class R r
    class D d
```

**Distribution is part of the software supply chain: trust, provenance and access control matter.**

---

## Apply it: Coupon Service image

Use the design questions, not just the commands

| 📦 **Inside image** | ⚙️ **Runtime config** | 🌍 **Outside lifecycle** |
|---|---|---|
| Java runtime | Database endpoint | RDS / database |
| Coupon JAR | Credentials/secrets | Volumes if needed |
| Working directory | Spring profile | Backups |
| Startup command | Port mapping | Network policy |
| Expected port | Environment values | Scaling decision |

**Containers package services; architecture connects and protects them.**

---

## Common image design mistakes

Most problems come from hidden assumptions

| Mistake | Why it hurts |
|---|---|
| 🔑 **Baking secrets into images** | Leaks credentials and blocks reuse |
| 🛠️ **Manual fixes inside containers** | Not repeatable or reviewable |
| 🏷️ **Using latest everywhere** | Hard to reproduce what actually ran |
| ❓ **No clear startup command** | Harder to operate consistently |
| 📂 **Copying the whole project** | Bloats images and may leak files |
| 🩺 **Ignoring health and observability** | Failures become harder to diagnose |

---

## Key takeaways

Container image design is deployment design

- An image is the repeatable artifact used to create containers
- Layers affect build speed, transfer and storage efficiency
- A Dockerfile makes image creation reproducible
- Runtime configuration and secrets should stay outside the image
- Tags and registries support traceability and distribution
- A good image has a clear process, expected port and health behaviour

**Next question: how do state and networking change when containers need to cooperate?**
