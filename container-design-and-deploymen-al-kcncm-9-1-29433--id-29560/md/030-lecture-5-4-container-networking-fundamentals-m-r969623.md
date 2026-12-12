# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Lecture#5.4 Container Networking Fundamentals][o-link] | [![moodle]][m-link] |
|------------------|----------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                |                     |
| **Author**       | OpenAI                                                         |                     |
| **Created**      | Sep 28, 2026 - 10:42:16                                        |                     |
| **Modification** | Sep 28, 2026 - 10:42:16                                        |                     |
|                  |                                                                |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=969623>
[o-link]: <../original/030-lecture-5-4-container-networking-fundamentals-m-r969623.pdf>
[i-link]: <../md-png/030-lecture-5-4-container-networking-fundamentals-m-r969623.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture 5.4 Container Networking

Build once, use anywhere

![Banner: "Container Networking" over parcels moving on conveyor belts](images/lecture-5-4-container-m-r969623/page02-1.jpeg)

![Docker logo: a whale carrying containers](images/lecture-5-4-container-m-r969623/page02-2.jpeg)

---

## Minimal Container Networking

The small set of networking ideas needed before multi-container applications.

```mermaid
flowchart LR
    C(["📦 container"]) ==> P{{"🔌 port"}} ==> N["🛣️ network path"]

    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef p fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef n fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class C c
    class P p
    class N n
```

**Question to carry forward: what must be reachable, and from where?**

---

## Why Networking Appears Now

A container can run successfully but still be unreachable.

```mermaid
flowchart LR
    A(["⚙️ A process is running<br/>inside the container"]) ==> B{{"👂 The application listens<br/>on an internal port"}} ==> C["🧑‍💻 Clients need a<br/>network path to it"]

    classDef a fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class A a
    class B b
    class C c
```

**A successful container start does not automatically mean the service is accessible.**

---

## Minimal Mental Model

Think in terms of boundary, port and path.

```mermaid
flowchart LR
    C(["📦 <b>CONTAINER</b><br/>Own process view<br/>Own filesystem view<br/>Own network view"])
    P{{"🔌 <b>APPLICATION PORT</b><br/>The service listens inside the container,<br/>for example port 8080 or 9091."}}
    N["🛣️ <b>NETWORK PATH</b><br/>Something outside the container<br/>must have a valid route to that port."]
    C ==> P ==> N

    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef p fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef n fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class C c
    class P p
    class N n
```

**Troubleshooting always asks: is the process running, is the port listening, and is the path allowed?**

---

## Internal Port vs Published Port

The container has its own port; the host may publish a different one.

```mermaid
flowchart LR
    CL["🧑‍💻 <b>CLIENT</b><br/>Browser / curl /<br/>Postman"]
    H{{"🖥️ <b>HOST</b><br/>port 8080"}}
    C(["📦 <b>CONTAINER</b><br/>app listens on port 80"])
    CL ==> H ==> C

    classDef cl fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef h fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class CL cl
    class H h
    class C c
```

```bash
docker run -d \
  -p 8080:80 \
  --name web nginx
```

**The left side of `-p` is the host port. The right side is the container port.**

---

## Without Publishing, External Clients Cannot Reach It

A service can be alive internally but invisible externally.

| 🔴 **Container-only service** — *Internal only* | 🟢 **Published service** — *Published deliberately* |
|---|---|
| App listens on 80 | Host 8080 → Container 80 |
| No published host port | External client can test it |

```bash
# no external access
docker run -d nginx

# host port published
docker run -d -p 8080:80 nginx
```

---

## The “localhost” Trap

localhost means “this network context”, not “the whole application”.

| 💻 **On your laptop** | 🛒 **Inside Product container** | 🎟️ **Inside Coupon container** |
|---|---|---|
| localhost = your laptop | localhost = Product container | localhost = Coupon container |

**This is why hard-coded localhost URLs break when services move into separate containers.**

```text
Bad for separate containers:
http://localhost:9091/coupon

Better idea:
http://coupon:9091/coupon
```

---

## A User-Defined Bridge Network

A simple private network for containers on the same host.

```mermaid
flowchart LR
    subgraph NET["🌉 app-net (user-defined bridge network)"]
        direction LR
        P(["🛒 product<br/>container"]) ==> C(["🎟️ coupon<br/>container"]) ==> D[("🗄️ db<br/>container or external DB")]
    end

    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef d fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class P p
    class C c
    class D d
    style NET fill:#f5f3ff,stroke:#7c3aed,stroke-width:2px,stroke-dasharray: 6 4
```

```bash
docker network create app-net
docker run --network app-net --name coupon ...
docker run --network app-net --name product ...
```

**A shared network creates a controlled communication space.**

---

## Use Service Names, Not Container IPs

Container IP addresses are operational details. Names express intent.

| ❌ **Avoid** | ✅ **Prefer** |
|---|---|
| `http://172.18.0.3:9091` | `http://coupon:9091` |

**A container may be replaced; a service role remains.**

This is the same design idea as using an ALB endpoint rather than hard-coding one EC2 instance.

---

## Publish Only the Edge

Internal communication does not always need external exposure.

```mermaid
flowchart LR
    E["🧑‍💻 <b>External client</b><br/>Postman / browser"]
    subgraph HOST["🖥️ Host"]
        direction LR
        P{{"🛒 <b>Product</b><br/>published port"}}
        C(["🎟️ <b>Coupon</b><br/>internal only"])
        P ==> C
    end
    E ==> P

    classDef e fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class E e
    class P p
    class C c
    style HOST fill:#f8fafc,stroke:#475569,stroke-width:2px
```

**Not every container should be reachable from outside the host.**

Networking is part of the architecture and security boundary.

---

## Minimal Troubleshooting Sequence

Use the same evidence-first approach as EC2 deployment.

```mermaid
flowchart LR
    S1["1️⃣ process<br/>running?"] --> S2["2️⃣ port<br/>listening?"] --> S3["3️⃣ published<br/>if needed?"] --> S4["4️⃣ right<br/>hostname?"] --> S5["5️⃣ same<br/>network?"] --> S6["6️⃣ HTTP<br/>response?"]

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#e0e7ff,stroke:#4f46e5,color:#312e81,stroke-width:2px
    classDef c fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef d fill:#fae8ff,stroke:#c026d3,color:#701a75,stroke-width:2px
    classDef e fill:#ffe4e6,stroke:#e11d48,color:#881337,stroke-width:2px
    classDef f fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class S1 a
    class S2 b
    class S3 c
    class S4 d
    class S5 e
    class S6 f
```

**Different symptoms point to different layers of the container network path.**

---

## Prepare for Multi-Container Apps

The networking concepts now have a purpose.

```mermaid
flowchart LR
    P(["🛒 Product<br/>container"]) ==> C(["🎟️ Coupon<br/>container"]) ==> D[("💾 Persistent<br/>data")]

    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef d fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class P p
    class C c
    class D d
```

**Networking asks: what should talk to what?**

Compose will let us define services, networks, volumes and configuration together.

---

## Key Takeaways

Enough networking to reason about the next step.

- A container has its own network context
- A running service is not automatically reachable
- Publishing maps a host port to a container port
- localhost changes meaning inside containers
- User-defined networks support service-to-service communication
- Publish only what external clients need

**Next: define a multi-container application rather than starting every container by hand.**
