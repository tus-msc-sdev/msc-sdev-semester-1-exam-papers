# Exam_Revision_#2_Container_Design

| File             | [![pdf] Exam_Revision_#2_Container_Design][o-link] | [![moodle]][m-link] |
|------------------|----------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                    |                     |
| **Author**       | OpenAI                                             |                     |
| **Created**      | Nov 11, 2026 - 17:45:05                            |                     |
| **Modification** | Nov 11, 2026 - 17:45:05                            |                     |
|                  |                                                    |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=985315>
[o-link]: <../original/086-exam-revision-2-container-design-m-r985315.pdf>
[i-link]: <../md-png/086-exam-revision-2-container-design-m-r985315.md>

---

## Exam Revision Tutorial

**Container Design, Deployment and Dockerfile Reasoning**

Spring Boot • Docker images • portability • immutability • build caching • multi-stage builds

> [!IMPORTANT]
> **Exam focus:** identify the design issue → explain the consequence → propose a better design

---

## What you should be able to do by the end

Use these as your revision checklist

| Topic | Checklist |
|---|---|
| 📦 **Deployment unit** | Explain how containers change what is deployed |
| 🚚 **Portability** | Diagnose why "works on my machine" happens |
| ⚙️ **State & configuration** | Separate image content, runtime configuration and persistent data |
| 🔒 **Immutability** | Explain why containers are replaced rather than repaired |
| 🐳 **Dockerfile design** | Evaluate ordering, caching, versions and multi-stage builds |
| 📝 **Exam technique** | Move beyond identification into explanation and evaluation |

---

## What exactly are we deploying?

The deployment unit changes

```mermaid
flowchart LR
    subgraph VM["🖥️ Traditional VM deployment"]
        direction TB
        V1["Operating system"] --- V2["Java runtime"] --- V3["Dependencies"] --- V4["Configuration"] --- V5["🌱 Spring Boot app"]
    end
    subgraph CT["🐳 Containerised deployment"]
        direction TB
        IMG[["📦 <b>Versioned container image</b>"]]
        IMG -. "packages" .- C1["Application"]
        C1 --- C2["Runtime"] --- C3["Required dependencies"]
    end
    VM ==> CT

    classDef layer fill:#ffffff,stroke:#94a3b8,color:#0f172a
    classDef app fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef img fill:#ffffff,stroke:#2563eb,color:#1e3a8a,stroke-width:3px
    class V1,V2,V3,V4,C1,C2,C3 layer
    class V5 app
    class IMG img
    style VM fill:#f8fafc,stroke:#94a3b8,stroke-width:2px
    style CT fill:#dbeafe,stroke:#2563eb,stroke-width:2px
```

**The image becomes the repeatable deployment artifact.**

---

## Containerisation is not automatically better

Evaluate the trade-offs, not just the benefits

| ✅ **Potential benefits** | ⚠️ **Design responsibilities / limitations** |
|---|---|
| Same artifact across dev, test and production | Configuration must be externalised appropriately |
| Less dependence on host configuration | Persistent state must not depend on container lifetime |
| Faster startup and lower overhead than full VMs | Shared-kernel isolation is not the same as a separate VM |
| Process/filesystem isolation | Resource contention still needs controls |
| Easier replacement and scaling of instances | Poor application design remains poor application design |

> [!WARNING]
> **Critical evaluation:** containers improve packaging and operations, but they do not remove engineering trade-offs.

---

## What belongs inside the image?

Separate stable application content from environment-specific decisions

| 📦 **IMAGE** | ⚙️ **RUNTIME CONFIG** | 💾 **PERSISTENT DATA** |
|---|---|---|
| Spring Boot JAR | Database hostname | Customer/business data |
| Java runtime | Service URLs | Database files |
| Required libraries | Secrets/passwords | Data that must survive container replacement |
| Stable application files | Environment-specific settings | |
| | Replica count / operational policy | |

**Build once • configure at runtime • deploy repeatedly**

---

## Why does it work on my machine?

Look for hidden assumptions

| Assumption | Example | ➡️ Fix |
|---|---|---|
| 🔵 **Hard-coded configuration** | A database or service URL only valid on the developer machine | Externalise and supply at deployment |
| 🟢 **Wrong network assumption** | Using localhost for another service | Use the correct service/network name |
| 🟠 **Local filesystem dependency** | App expects a host file or directory | Package, mount or move to persistent storage |
| 🟣 **Missing secrets/dependencies** | Credentials or external services exist only locally | Make dependencies explicit and provide them |

> [!CAUTION]
> Portability means minimising assumptions about the machine on which the container runs.

---

## A common networking trap: localhost

Where does localhost point from inside a container?

```mermaid
flowchart LR
    subgraph P["🛒 Product container"]
        PG[["GET http://localhost:9091"]]
        PN["❌ localhost = this same container"]
        PG ~~~ PN
    end
    subgraph C["🎟️ Separate Coupon service"]
        CG[["GET http://coupon:9091"]]
        CN["✅ Use service/network identity"]
        CG ~~~ CN
    end
    P ==> C

    classDef code fill:#0f172a,stroke:#0f172a,color:#ffffff
    classDef bad fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef good fill:#dcfce7,stroke:#16a34a,color:#14532d
    class PG,CG code
    class PN bad
    class CN good
    style P fill:#dbeafe,stroke:#2563eb,stroke-width:2px
    style C fill:#dcfce7,stroke:#16a34a,stroke-width:2px
```

> [!TIP]
> **Diagnostic question:** "Where does localhost point from the process making the request?"

---

## Containers should be replaceable

Do not repair production containers by hand

```mermaid
flowchart LR
    subgraph MC["✋ Manual change"]
        direction TB
        A["🔧 Container A<br/>manual edit"]
        B["Container B<br/>unchanged"]
        C["Container C<br/>unchanged"]
    end
    subgraph CR["⚠️ Creates"]
        direction TB
        X["• Configuration drift<br/>• Poor traceability<br/>• Harder testing<br/>• Harder troubleshooting<br/>• Changes lost on replacement"]
    end
    subgraph BP["✅ Better process"]
        direction TB
        S1["Change source/config"] --> S2["Build new image"] --> S3["Version image"] --> S4["Test"] --> S5["🚀 Redeploy"]
    end
    MC ==> CR ==> BP

    classDef bad fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef same fill:#ffffff,stroke:#94a3b8,color:#0f172a
    classDef list fill:#ffffff,stroke:#ffffff,color:#0f172a
    classDef step fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef done fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class A bad
    class B,C same
    class X list
    class S1,S2,S3,S4 step
    class S5 done
    style MC fill:#fff1f2,stroke:#dc2626,stroke-width:2px
    style CR fill:#ffffff,stroke:#94a3b8,stroke-width:1px
    style BP fill:#f0fdf4,stroke:#16a34a,stroke-width:2px
```

---

## Dockerfile A — read it in order

What exists inside the image at each step?

```dockerfile
FROM eclipse-temurin:17-jdk
WORKDIR /app
COPY pom.xml .
RUN ./mvnw dependency:go-offline
COPY src ./src
COPY mvnw .
COPY .mvn .mvn
RUN ./mvnw clean package -DskipTests
EXPOSE 9091
CMD ["java", "-jar", "target/couponservice.jar"]
```

> [!CAUTION]
> **Build failure:** `RUN ./mvnw ...` executes before `mvnw` and `.mvn` have been copied into the image.

> [!TIP]
> **Exam method:** read the Dockerfile sequentially

---

## Dockerfile B — multi-stage build

Separate the build environment from the runtime image

```dockerfile
FROM maven:latest AS build
WORKDIR /app
COPY . .
RUN mvn clean package -DskipTests

FROM eclipse-temurin:latest
WORKDIR /app
COPY --from=build /app/target/couponservice.jar app.jar
EXPOSE 9091
ENTRYPOINT ["java", "-jar", "app.jar"]
```

```mermaid
flowchart LR
    B["🏗️ <b>BUILD STAGE</b><br/>Maven<br/>Source<br/>Build tools"]
    R(["🚀 <b>RUNTIME</b><br/>Java<br/>JAR only"])
    B ==> R

    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef r fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class B b
    class R r
```

### Main advantage

- Build tools and source stay out of the final image
- Final image can be smaller and simpler
- Potentially reduces attack surface

---

## Dockerfile B still has design issues

A multi-stage build is good — but not perfect

| 🟨 **COPY . .** | 🟥 **latest** | 🟦 **Full JDK/runtime** |
|---|---|---|
| A change to almost any project file invalidates the layer and forces the Maven build step to run again. | The tag can point to a different image later, so identical Dockerfiles may not produce identical results. | The final image may include more than is required to run the JAR; a smaller runtime image may be preferable. |

> [!TIP]
> **Exam mindset:** identify a specific design choice, then explain the operational consequence.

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

✅ Stable dependency work can be reused across builds.

```dockerfile
# Poorer cache behaviour
COPY . .
RUN mvn package
```

❌ Copying everything early invalidates the cache more often.

**Design goal: faster, more predictable rebuilds — not merely a successful build.**

---

## Why `latest` weakens reproducibility

Controlled inputs lead to repeatable builds

```mermaid
flowchart LR
    T["📅 <b>Today</b><br/>latest → image X"]
    D[["🐳 <b>Same Dockerfile</b>"]]
    L["⏭️ <b>Later</b><br/>latest → image Y"]
    T ==> D ==> L

    classDef t fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef d fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef l fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class T t
    class D d
    class L l
```

**The Dockerfile did not change — but the base image did.**

> [!TIP]
> Use explicit versions appropriate to the application to make build inputs more predictable.

---

## Exam technique

Structure the answer so the evaluation is visible

| Step | |
|---|---|
| 🔵 **1. Define the change** | VM-installed application → versioned image/container |
| 🟢 **2. Explain benefits** | Consistency, portability, isolation, startup/resource efficiency |
| 🟠 **3. Explain implications** | Configuration, persistence, security, networking, replaceability |
| 🟣 **4. Evaluate** | Benefits depend on good design; containerisation is not a cure-all |

---

## Mini mock — 5 minutes

```dockerfile
FROM maven:3.9-eclipse-temurin-17 AS builder
WORKDIR /app
COPY pom.xml .
RUN mvn dependency:go-offline
COPY src ./src
RUN mvn package -DskipTests

FROM eclipse-temurin:17-jdk
WORKDIR /app
COPY --from=builder /app/target/service.jar service.jar
ENTRYPOINT ["java", "-jar", "service.jar"]
```

- A. Why is pom.xml copied before src?
- B. What benefit does the build stage provide?
- C. Why might the final base image still be improved?
- D. What problem occurs if the app expects localhost:3306 to be the DB?
- E. Should a production DB password change require rebuilding the image?

> [!TIP]
> **Use:** identify → explain → consequence → better design

---

## Final mental model

Six statements to remember in the exam

| # | |
|---|---|
| 🔵 1 | Image = repeatable deployment artifact |
| 🟢 2 | Configuration = runtime decision |
| 🟠 3 | Container = replaceable instance |
| 🟣 4 | Persistent data must outlive containers |
| 🔵 5 | Dockerfile ordering affects build behaviour |
| 🔴 6 | **Containerisation does not remove trade-offs** |

> [!IMPORTANT]
> Strong exam answers repeatedly follow: **Identify → Explain → Consequence → Better design**
