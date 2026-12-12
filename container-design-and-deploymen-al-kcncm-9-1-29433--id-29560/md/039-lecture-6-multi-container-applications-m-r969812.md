# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Lecture#6 Multi-Container-Applications][o-link] | [![moodle]][m-link] |
|------------------|---------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                         |                     |
| **Author**       | Dr. Mary Giblin                                         |                     |
| **Created**      | Sep 28, 2026 - 16:50:31                                 |                     |
| **Modification** | Sep 28, 2026 - 16:50:31                                 |                     |
|                  |                                                         |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=969812>
[o-link]: <../original/039-lecture-6-multi-container-applications-m-r969812.pdf>
[i-link]: <../md-png/039-lecture-6-multi-container-applications-m-r969812.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture #6 Multi-Container Applications with Docker Compose

From individual containers to a reproducible application topology

![Docker Compose logo: an octopus holding containers](images/lecture-6-multi-container-m-r969812/page02-1.jpeg)

```mermaid
flowchart LR
    P(["🛒 Product"]) ==> C(["🎟️ Coupon"])
    P ==> D[("🗄️ Database")]
    C ==> D

    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class P p
    class C c
    class D d
```

*Compose describes the relationships*

---

## Learning outcomes

By the end of this lecture, you will be able to:

- Explain why multi-container applications become difficult to manage manually
- Model an application as services, networks, volumes and configuration
- Explain how Compose gives service-to-service communication by name
- Distinguish internal container ports from externally published ports
- Use Compose concepts to reason about state, startup, health and failure
- Identify what Compose solves and where full orchestration is still needed

> [!NOTE]
> The focus is not YAML syntax alone — it is describing a repeatable application topology.

---

## From individual containers to a system

One container is simple; several cooperating containers create an application.

```mermaid
flowchart LR
    P(["🛒 Product<br/>container"]) == "HTTP/API" ==> C(["🎟️ Coupon<br/>container"]) == "JDBC" ==> D[("🗄️ Database<br/>container")]

    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class P p
    class C c
    class D d
```

- Each service has its own image and runtime process
- Services need communication paths and configuration
- Some data must survive container replacement
- The whole application must be repeatable, not just each container

---

## The manual multi-container problem

Running a system by hand quickly becomes fragile.

**manual coordination**

```bash
docker network create app-net
docker volume create coupon-data
docker run ... mysql
docker run ... coupon
docker run ... product
docker logs ...
docker stop ...
docker rm ...
```

- Commands are easy to mistype or forget
- Configuration becomes scattered across terminals and shell history
- Startup order and health become unclear
- Recreating the same environment later is harder than it should be

> [!WARNING]
> The problem is not that manual commands never work — it is that they are difficult to reproduce consistently.

---

## From commands to desired application

Compose describes the application we want, rather than every command we type.

```mermaid
flowchart LR
    I["⌨️ Imperative commands"] ==> F[/"📄 Compose file"/] ==> T(["🗺️ Application topology"])

    classDef i fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef f fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef t fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class I i
    class F f
    class T t
```

| ⌨️ **Manual approach** | 📄 **Compose approach** |
|---|---|
| Sequence of commands | Application definition |
| Easy to drift over time | Easier to repeat |
| Harder to review or version | Can be version controlled |
| Good for experiments | Good for local system topology |

---

## Anatomy of a Compose application

Compose combines concepts we have already studied.

```mermaid
mindmap
  root((📄 Compose<br/>application))
    🧩 Services
      Runnable roles such as product, coupon, database
    🌉 Networks
      Communication boundaries and service naming
    💾 Volumes
      Persistent or shared data outside disposable containers
    ⚙️ Configuration
      Environment-specific values supplied at runtime
```

> [!TIP]
> Compose is powerful because it brings runtime, networking, state and configuration into one application definition.

---

## Services are runtime roles

A service definition describes the role a container plays in the application.

**compose excerpt**

```yaml
services:
  product:
    image: product:1.0

  coupon:
    image: coupon:1.0

  coupon-db:
    image: mysql:8
```

- A service is a named part of the application
- Each service creates one or more containers
- The name becomes important for communication
- Product, Coupon and the database are different roles

**Think of services as application roles, not merely containers with labels.**

---

## Product + Coupon as a topology

Compose lets us describe how the services fit together.

```mermaid
flowchart LR
    CL["🧑‍💻 Client"] ==> P(["🛒 Product"]) ==> C(["🎟️ Coupon"]) ==> D[("🗄️ Database")]

    classDef cl fill:#ffffff,stroke:#1e293b,color:#1e293b,stroke-width:2px
    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class CL cl
    class P p
    class C c
    class D d
```

- Expose only what the client needs
- Let services communicate internally by name
- Keep business data outside disposable services

---

## Service-to-service communication

Use logical service names instead of container IP addresses.

**configuration idea**

```yaml
product:
  environment:
    COUPON_URL: http://coupon:9091

coupon:
  image: coupon:1.0
```

- Container IPs can change
- Service names are stable within the Compose network
- Product can call Coupon using the service name `coupon`
- This is the practical reason the networking tutorial mattered

**A good multi-container design avoids hard-coded container IP addresses.**

---

## Why localhost no longer works

Inside a container, localhost means that container.

```mermaid
flowchart LR
    P(["🛒 Product<br/>container"])
    C(["🎟️ Coupon<br/>container"])
    L["❌ <b>localhost</b><br/>wrong target"]
    P == "✅ http://coupon:9091<br/>correct service name" ==> C
    P -.-> L

    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef l fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class P p
    class C c
    class L l
    linkStyle 0 stroke:#16a34a,stroke-width:3px
    linkStyle 1 stroke:#dc2626,stroke-width:2px
```

> [!TIP]
> When Product needs Coupon, configure Product with the Coupon service name — not localhost.

---

## Internal ports vs published ports

Publishing is for traffic entering from outside the Compose network.

```mermaid
flowchart LR
    B["🌐 Browser / Postman"]
    H{{"🖥️ <b>Host</b><br/>port 8080"}}
    subgraph NET["🌉 Compose network"]
        direction LR
        P(["🛒 <b>Product</b><br/>port 8080"])
        C(["🎟️ <b>Coupon</b><br/>port 9091"])
        P == "internal" ==> C
    end
    B ==> H == "published" ==> P

    classDef b fill:#ffffff,stroke:#1e293b,color:#1e293b,stroke-width:2px
    classDef h fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class B b
    class H h
    class P p
    class C c
    style NET fill:#f5f3ff,stroke:#7c3aed,stroke-width:2px,stroke-dasharray: 6 4
```

- Only publish ports needed by external clients
- Internal services can talk over the Compose network
- Avoid exposing the database unless there is a clear reason

---

## State in a multi-container application

Persistent data should outlive the container that uses it.

```mermaid
flowchart LR
    A(["🗄️ Database<br/>container"]) ==> V[("💾 Named volume<br/>coupon-data")] ==> B(["🗄️ Replacement<br/>database container"])

    classDef a fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef v fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:3px
    class A,B a
    class V v
```

**state is declared explicitly**

```yaml
volumes:
  coupon-data:

services:
  coupon-db:
    volumes:
      - coupon-data:/var/lib/mysql
```

> [!NOTE]
> Compose can declare persistent storage, but you still decide what data must survive.

---

## Runtime configuration

The same image can run with different settings.

**configuration outside the image**

```yaml
coupon:
  image: coupon:1.0
  environment:
    DB_URL: jdbc:mysql://coupon-db:3306/coupondb
    DB_USERNAME: couponuser
    DB_PASSWORD: couponpass
```

- Do not rebuild an image just because an endpoint changes
- Service URLs, profiles and credentials are runtime concerns
- Compose centralises local runtime configuration
- Use safer secret management for production systems

**Build once; configure at runtime.**

---

## Read Compose as architecture

A Compose file should tell the story of the application.

**topology outline**

```yaml
services:
  product:
  coupon:
  coupon-db:

networks:
  app-net:

volumes:
  coupon-data:
```

- Which services exist?
- Which images or builds define them?
- Which ports are exposed to the host?
- Which services depend on shared state?
- Which values differ between environments?
- Which parts are internal to the application?

**A well-designed Compose file is documentation as well as automation.**

---

## A minimal Compose definition

Start simple, then add health, volumes and configuration deliberately.

```yaml
# compose.yaml
services:
  coupon:
    image: coupon:1.0
    ports:
      - "9091:9091"
    environment:
      DB_URL: jdbc:mysql://coupon-db:3306/coupondb

  coupon-db:
    image: mysql:8
    volumes:
      - coupon-data:/var/lib/mysql

volumes:
  coupon-data:
```

---

## Lifecycle as one application

Compose lets us manage the set of services together.

**core commands**

```bash
docker compose up -d
docker compose ps
docker compose logs -f
docker compose stop
docker compose down
```

| Command | What it does |
|---|---|
| `up` | creates resources and starts services |
| `ps` | shows the application containers |
| `logs` | supports investigation across services |
| `down` | removes the runtime environment |

> [!CAUTION]
> Use volume flags carefully: data may be removed if requested.

**We are now managing an application environment, not isolated containers.**

---

## Startup order is not readiness

A container can exist before the application inside it is ready.

```mermaid
flowchart LR
    A["📦 container created"] ==> B["⚙️ process started"] ==> C["✅ service ready"] ==> D["🔗 dependency ready"]

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef d fill:#ffffff,stroke:#1e293b,color:#1e293b,stroke-width:2px
    class A a
    class B b
    class C c
    class D d
```

- A database container may exist before MySQL accepts connections
- A Spring Boot container may exist before the app is ready
- Dependency order is not the same as readiness
- Health-aware design becomes more important as systems grow

---

## Health checks and dependencies

Running is not the same as healthy.

| 🟦 **Weak signal** | 🟩 **Stronger signal** |
|---|---|
| Container exists | Health endpoint responds |
| Process is running | Dependency is available if required |
| Port may be open | Service can do useful work |

> [!IMPORTANT]
> A health check is a design decision: what does healthy mean for this service?

---

## A useful failure experiment

Do not just show that Compose starts — observe what happens when something fails.

```mermaid
flowchart LR
    A["📨 Requests running"] ==> B["⏹️ Stop Coupon"] ==> C["👀 Observe Product"] ==> D["▶️ Restart Coupon"]

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#cffafe,stroke:#0891b2,color:#164e63,stroke-width:2px
    classDef d fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class A a
    class B b
    class C c
    class D d
```

- What does the client experience?
- What do the logs show?
- Does Product recover when Coupon returns?
- What limitations of Compose become visible?

**Evidence of behaviour is more valuable than a screenshot of a running container list.**

---

## What Compose solves — and what it does not

Compose is excellent for local application topology, but it is not full orchestration.

| ✅ **Compose helps with** | ⏭️ **Compose does not fully solve** |
|---|---|
| Repeatable local topology | Cluster scheduling |
| Service naming and networking | Advanced self-healing |
| Volumes and configuration | Production rollout strategy |
| Single-host multi-container workflow | Multi-node orchestration |

> [!TIP]
> Compose prepares us for orchestration by making the application topology explicit.

---

## From Compose to orchestration

The same concepts continue, but the operational model changes.

```mermaid
flowchart LR
    C["🐙 Compose"] ==> T(["🗺️ Application<br/>topology"]) ==> K{{"☸️ Kubernetes"}}

    classDef c fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef t fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef k fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class C c
    class T t
    class K k
```

- Services, configuration, state and health remain central concepts
- Kubernetes adds a stronger model for desired state across machines
- The Compose work helps students understand what Kubernetes is operating

---

## Key takeaways

Multi-container design is application architecture.

- Compose moves us from individual container commands to a declarative application definition
- Services communicate by logical names on a shared network
- Only externally required ports should be published
- Persistent data should remain outside disposable containers
- Runtime configuration belongs outside the image
- Health and failure behaviour should be observed, not assumed

**Containerisation packages workloads; Compose begins to describe how those workloads form a system.**
