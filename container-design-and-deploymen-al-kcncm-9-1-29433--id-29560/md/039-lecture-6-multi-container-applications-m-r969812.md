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

Software Design – Cloud Native

Container Design and Deployment Dr. Mary Giblin (Mary.Giblin@tus.ie)

---

## Lecture #6

**Multi-Container Applications with Docker Compose**

From individual containers to a reproducible application topology

```mermaid
flowchart LR
    n0["Product"]
    n1["Coupon"]
    n2["Database"]
    n0 --> n1
    n1 --> n2
```

![image](images/lecture-6-multi-container-m-r969812/page02-1.jpeg)

---

Learning outcomes

By the end of this lecture, you will be able to:

- Explain why multi-container applications become difficult to manage manually
- Model an application as services, networks, volumes and configuration
- Explain how Compose gives service-to-service communication by name
- Distinguish internal container ports from externally published ports
- Use Compose concepts to reason about state, startup, health and failure
- Identify what Compose solves and where full orchestration is still needed

The focus is not YAML syntax alone — it is describing a repeatable application topology.

---

## From individual containers to a system

One container is simple; several cooperating containers create an application.

HTTP/API

JDBC

- Each service has its own image and runtime process
- Services need communication paths and configuration
- Some data must survive container replacement
- The whole application must be repeatable, not just each container

```mermaid
flowchart LR
    n0["Product container"]
    n1["Coupon container"]
    n2["Database container"]
    n0 --> n1
    n1 --> n2
```

---

The manual multi-container problem Running a system by hand quickly becomes fragile.

**manual coordination**

- Commands are easy to mistype or forget
- Configuration becomes scattered across terminals and shell history
- Startup order and health become unclear
- Recreating the same environment later is harder than it should be

docker network create app-net docker volume create coupon-data docker run ... mysql docker run ... coupon docker run ... product docker logs ... docker stop ... docker rm ...

The problem is not that manual commands never work — it is that they are difficult to reproduce consistently.

---

**From commands to desired application**

Compose describes the application we want, rather than every command we type.

**Manual approach**

**Compose approach**

- Sequence of commands
- Easy to drift over time
- Harder to review or version
- Good for experiments
  - Application definition
  - Easier to repeat
  - Can be version controlled
  - Good for local system topology

```mermaid
flowchart LR
    n0["Imperative commands"]
    n1["Compose file"]
    n2["Application topology"]
    n0 --> n1
    n1 --> n2
```

---

Anatomy of a Compose application

Compose combines concepts we have already studied.

**Services**

**Networks**

Runnable roles such as product, coupon, database

Communication boundaries and service naming

**Volumes**

**Configuration**

Persistent or shared data outside disposable containers

Environment-specific values supplied at runtime

Compose is powerful because it brings runtime, networking, state and configuration into one application definition.

---

Services are runtime roles A service definition describes the role a container plays in the application.

**compose excerpt**

- A service is a named part of the application

services:

- Each service creates one or more containers

product: image: product:1.0

- The name becomes important for communication

coupon: image: coupon:1.0

- Product, Coupon and the database are different roles

coupon-db: image: mysql:8

**Think of services as application roles, not merely containers with labels.**

---

Product + Coupon as a topology

Compose lets us describe how the services fit together.

- Expose only what the client needs

**Database**

- Let services communicate internally by name
- Keep business data outside disposable services

```mermaid
flowchart LR
    n0["Client"]
    n1["Product"]
    n2["Coupon"]
    n0 --> n1
    n1 --> n2
```

---

Service-to-service communication Use logical service names instead of container IP addresses.

**configuration idea**

- Container IPs can change
- Service names are stable within the Compose network

product: environment:

- Product can call Coupon using the service name

COUPON_URL: http://coupon:9091

`coupon`

coupon: image: coupon:1.0

- This is the practical reason the networking tutorial mattered

**A good multi-container design avoids hard-coded container IP addresses.**

---

Why localhost no longer works Inside a container, localhost means that container.

**http://coupon:9091**

**wrong target**

**correct service name**

When Product needs Coupon, configure Product with the Coupon service name — not localhost.

```mermaid
flowchart LR
    n0["Product container"]
    n1["Coupon container"]
    n2["localhost"]
    n0 --> n2
    n0 --> n1
```

---

**Internal ports vs published ports**

Publishing is for traffic entering from outside the Compose network.

published

**internal**

- Only publish ports needed by external clients
- Internal services can talk over the Compose network

**Coupon port 9091**

- Avoid exposing the database unless there is a clear reason

```mermaid
flowchart LR
    n0["Host port 8080"]
    n1["Product port 8080"]
    n2["Browser / Postman"]
    n2 --> n0
    n0 --> n1
```

---

State in a multi-container application

Persistent data should outlive the container that uses it.

**state is declared explicitly**

volumes: coupon-data:

services: coupon-db: volumes:

- coupon-data:/var/lib/mysql

Compose can declare persistent storage, but you still decide what data must survive.

```mermaid
flowchart LR
    n0["Database container"]
    n1["Named volume<br/>coupon-data"]
    n2["Replacement database container"]
    n0 --> n1
    n1 --> n2
```

---

**Runtime configuration The same image can run with different settings.**

**configuration outside the image**

- Do not rebuild an image just because an endpoint changes

coupon:

- Service URLs, profiles and credentials are runtime concerns

image: coupon:1.0 environment:

- Compose centralises local runtime configuration

DB_URL: jdbc:mysql://coupon-db:3306/coupondb DB_USERNAME: couponuser DB_PASSWORD: couponpass

- Use safer secret management for production systems

**Build once; configure at runtime.**

---

Read Compose as architecture A Compose file should tell the story of the application.

**topology outline**

services:

- Which services exist?
- Which images or builds define them?

product: coupon: coupon-db:

- Which ports are exposed to the host?
- Which services depend on shared state?

networks: app-net:

- Which values differ between environments?
- Which parts are internal to the application?

volumes: coupon-data:

**A well-designed Compose file is documentation as well as automation.**

---

**A minimal Compose definition**

Start simple, then add health, volumes and configuration deliberately.

**compose.yaml**

services: coupon: image: coupon:1.0 ports: -"9091:9091" environment: DB_URL: jdbc:mysql://coupon-db:3306/coupondb

coupon-db: image: mysql:8 volumes: -coupon-data:/var/lib/mysql

volumes: coupon-data:

---

## Compose lets us manage the set of services together.

Lifecycle as one application

**core commands**

- `up` creates resources and starts services
- `ps` shows the application containers
- `logs` supports investigation across services
- `down` removes the runtime environment

docker compose up -d docker compose ps docker compose logs -f docker compose stop docker compose down

- Use volume flags carefully: data may be removed if requested

**We are now managing an application environment, not isolated containers.**

---

Startup order is not readiness A container can exist before the application inside it is ready.

- A database container may exist before MySQL accepts connections
- A Spring Boot container may exist before the app is ready
- Dependency order is not the same as readiness
- Health-aware design becomes more important as systems grow

```mermaid
flowchart LR
    n0["container created"]
    n1["process started"]
    n2["service ready"]
    n3["dependency ready"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
```

---

Health checks and dependencies Running is not the same as healthy.

**Weak signal**

**Stronger signal**

- Container exists
  - Health endpoint responds
- Process is running
  - Dependency is available if required
- Port may be open
  - Service can do useful work

**A health check is a design decision: what does healthy mean for this service?**

---

**A useful failure experiment**

Do not just show that Compose starts — observe what happens when something fails.

- What does the client experience?
- What do the logs show?
- Does Product recover when Coupon returns?
- What limitations of Compose become visible?

Evidence of behaviour is more valuable than a screenshot of a running container list.

```mermaid
flowchart LR
    n0["Requests running"]
    n1["Stop Coupon"]
    n2["Observe Product"]
    n3["Restart Coupon"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
```

---

What Compose solves — and what it does not

Compose is excellent for local application topology, but it is not full orchestration.

**Compose helps with**

**Compose does not fully solve**

- Repeatable local topology
  - Cluster scheduling
- Service naming and networking
  - Advanced self-healing
- Volumes and configuration
  - Production rollout strategy
- Single-host multi-container workflow
  - Multi-node orchestration

Compose prepares us for orchestration by making the application topology explicit.

---

## The same concepts continue, but the operational model changes.

**From Compose to orchestration**

- Services, configuration, state and health remain central concepts
- Kubernetes adds a stronger model for desired state across machines
- The Compose work helps students understand what Kubernetes is operating

```mermaid
flowchart LR
    n0["Compose"]
    n1["Application<br/>topology"]
    n2["Kubernetes"]
    n0 --> n1
    n1 --> n2
```

---

Key takeaways

Multi-container design is application architecture.

- Compose moves us from individual container commands to a declarative application definition
- Services communicate by logical names on a shared network
- Only externally required ports should be published
- Persistent data should remain outside disposable containers
- Runtime configuration belongs outside the image
- Health and failure behaviour should be observed, not assumed

Containerisation packages workloads; Compose begins to describe how those workloads form a system.
