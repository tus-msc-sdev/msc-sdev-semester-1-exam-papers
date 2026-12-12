# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Lecture#5.3 Container State and Persistence][o-link] | [![moodle]][m-link] |
|------------------|--------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                              |                     |
| **Author**       | OpenAI                                                       |                     |
| **Created**      | Sep 25, 2026 - 20:30:11                                      |                     |
| **Modification** | Sep 25, 2026 - 20:30:11                                      |                     |
|                  |                                                              |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=969622>
[o-link]: <../original/029-lecture-5-3-container-state-and-persistence-m-r969622.pdf>
[i-link]: <../md-png/029-lecture-5-3-container-state-and-persistence-m-r969622.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture 5.3 Container State & Persistence

What must survive when a container disappears?

![Banner: "Container Design and Deployment" over stacked shipping containers at sunset](images/lecture-5-3-container-state-m-r969622/page02-1.jpeg)

---

## Where This Fits

The container section progresses from package to run to persist and connect.

```mermaid
flowchart LR
    A["📦 <b>1. Package</b><br/>Image design"]
    B["▶️ <b>2. Run</b><br/>Container lifecycle"]
    C["💾 <b>3. Persist</b><br/>State & data"]
    D["🔗 <b>4. Connect</b><br/>Networking"]
    E["🧩 <b>5. Coordinate</b><br/>Multi-container apps"]
    A --> B --> C --> D --> E

    classDef other fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1px
    classDef now fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:4px
    class A,B,D,E other
    class C now
```

**Today: the container can disappear — the data must not.**

---

## Learning Outcomes

By the end of this lecture you should be able to:

- Explain why container runtime storage is not a reliable system of record
- Distinguish the writable container layer from volumes, bind mounts and external data services
- Choose an appropriate persistence approach for a containerised workload
- Explain how data lifetime differs from container lifetime
- Identify common persistence risks around backups, permissions, portability and security
- Connect persistence decisions back to the Product and Coupon application

---

## The Persistence Problem

A container can be replaced quickly — but what about the data it created?

```mermaid
flowchart LR
    C(["📦 <b>Container</b><br/>Runs the application process<br/>Can stop, fail or be replaced"])
    R["📄 <b>Runtime files</b><br/>Created while the container is running<br/>May be temporary"]
    B[("💼 <b>Business data</b><br/>Orders, coupons, users, records<br/>Must survive replacement")]
    C ==> R ==> B

    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef r fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:3px
    class C c
    class R r
    class B b
```

**The design question is not “where can I write a file?” but “what lifecycle should this data have?”**

---

## Containers Are Disposable; Data Is Not

Treat running containers as replaceable instances, not as long-lived servers.

| 🔴 **Manual server mindset** | 🟢 **Container mindset** |
|---|---|
| Log in | Replace failed instances |
| Change files | Run from the same image |
| Hope the machine keeps working | Keep important state elsewhere |
| Data and compute drift together | Recreate rather than repair |

**Repeatability depends on replacing compute without losing state.**

---

## The Writable Container Layer

A running container can write files, but those files belong to that container instance.

```mermaid
block-beta
    columns 1
    W["✏️ Writable container layer"]
    A["📄 Application files"]
    R["☕ Runtime / libraries"]
    B["🗂️ Base image layer"]

    classDef w fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:3px
    classDef a fill:#e2e8f0,stroke:#64748b,color:#1e293b
    classDef r fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    class W w
    class A a
    class R r
    class B b
```

> [!NOTE]
> **What this means:** Files created or changed at runtime live above the image layers. They are tied to that running container. Removing the container can remove those changes unless storage is deliberately mounted elsewhere.

**An image is repeatable; runtime writes are instance-specific.**

---

## Evidence Test: Data Inside the Container

Use a small experiment to prove the lifecycle.

```bash
docker run --name tempbox -it ubuntu bash

echo "created in container" > /tmp/evidence.txt
cat /tmp/evidence.txt
exit

docker rm tempbox
```

> [!NOTE]
> **Interpretation:** The file existed while that container existed. If we remove the container and create a new one from the same image, the file is not automatically part of the image.

**The experiment makes the lifecycle visible.**

---

## Separate Compute Lifetime from Data Lifetime

The container and the data should not always share the same lifecycle.

```mermaid
flowchart LR
    subgraph DATA["💾 Data lifecycle"]
        direction TB
        D1["Create"] --> D2["Read/update"] --> D3["Back up"] --> D4["Protect"] --> D5["Retain/delete intentionally"]
    end
    subgraph COMPUTE["⚙️ Compute lifecycle"]
        direction TB
        S1["Start"] --> S2["Stop"] --> S3["Replace"] --> S4["Scale out"] --> S5["Scale in"]
    end
    COMPUTE ~~~ DATA

    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f
    class S1,S2,S3,S4,S5 c
    class D1,D2,D3,D4,D5 d
    style COMPUTE fill:#f0fdf4,stroke:#16a34a,stroke-width:2px
    style DATA fill:#fffbeb,stroke:#d97706,stroke-width:2px
```

**Different lifetimes require different controls**

**Replacing compute should not accidentally delete the system of record.**

---

## Storage Choices at a Glance

Different storage mechanisms support different intentions.

| Option | Useful for | Main caution |
|---|---|---|
| ✏️ Writable layer | Temporary runtime changes | Not for important state |
| 📦 Volume | Managed persistent container data | Docker-managed location |
| 📂 Bind mount | Share a specific host path | Tied to host filesystem |
| ⚡ tmpfs | Fast temporary memory-backed data | Disappears when stopped |
| 🗄️ External service | Database / object storage / managed state | Best for business data |

---

## Docker Volumes: Managed Persistence

A volume gives a container a persistent location that is managed by Docker.

```mermaid
flowchart LR
    C(["📦 <b>Container</b><br/>Application process<br/>Reads/writes data"])
    V[("💾 <b>Volume</b><br/>Managed storage<br/>Survives container replacement")]
    C == "mount" ==> V

    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef v fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:3px
    class C c
    class V v
```

```bash
docker volume create coupon-data

docker run -d --name app \
  -v coupon-data:/app/data \
  my-coupon-image
```

**The container can be replaced; the volume can remain.**

---

## Evidence Test: Volume Survives Replacement

The replacement container can see data written by the previous container.

```bash
docker volume create demo-data

docker run --name writer -v demo-data:/data ubuntu \
  bash -c 'echo persistent > /data/evidence.txt'

docker rm writer

docker run --name reader -v demo-data:/data ubuntu \
  cat /data/evidence.txt
```

> [!TIP]
> **What this proves:** The data is no longer tied to one specific container instance. A replacement container can mount the same volume and read the existing file.

---

## Bind Mounts: Host Path as Source of Truth

A bind mount maps a specific host file or directory into the container.

```mermaid
flowchart LR
    H[/"🖥️ <b>Host directory</b><br/>/home/ec2-user/mydata<br/>Visible to host tools"/]
    C[\"📦 <b>Container path</b><br/>/app/data<br/>Visible inside container"\]
    H ==> C

    classDef h fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class H h
    class C c
```

```bash
mkdir mydata

docker run -it --name bind-demo \
  -v "$PWD/mydata:/app/data" \
  ubuntu bash
```

**Bind mounts are explicit host/container sharing — powerful but less portable.**

---

## Volumes vs Bind Mounts

Both persist data outside the container, but they express different intentions.

| 💾 **Volume** | 📂 **Bind mount** |
|---|---|
| Managed by Docker | Uses a chosen host path |
| Easier to move between containers | Useful for development and local files |
| Good default for container-managed data | Easy to inspect/edit from host |
| Location abstracted from application users | More dependent on host layout |
| Better when host path should not matter | Higher risk of accidental host changes |

**The choice is about ownership, portability and lifecycle.**

---

## External Data Services

Many applications should not store important state in the container host at all.

```mermaid
flowchart LR
    A(["📦 <b>Application container</b><br/>Runs code<br/>Disposable instance"])
    N{{"🌐 <b>Network/API</b><br/>Defined endpoint<br/>Access control"}}
    E[("☁️ <b>External state</b><br/>Database<br/>Object storage<br/>Managed service")]
    A ==> N ==> E

    classDef a fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef n fill:#e2e8f0,stroke:#475569,color:#0f172a,stroke-width:2px
    classDef e fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:3px
    class A a
    class N n
    class E e
```

**For business data, external services often provide clearer ownership, backup and recovery.**

---

## Product and Coupon: Where Should State Live?

Containerisation changes the packaging boundary, not the need for architecture.

```mermaid
flowchart LR
    P(["🛒 <b>Product container</b><br/>Own process<br/>Own image<br/>Runtime configuration"])
    C(["🎟️ <b>Coupon container</b><br/>Own process<br/>Own image<br/>Runtime configuration"])
    D[("🗄️ <b>Database</b><br/>Coupons<br/>Products<br/>Persistent records")]
    P ==> C ==> D

    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#d1fae5,stroke:#059669,color:#064e3b,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:3px
    class P p
    class C c
    class D d
```

> [!IMPORTANT]
> **Key decision:** Deleting or replacing a Product or Coupon container should not delete product records, coupon records or other business state.

---

## Persistence Design Questions

Before choosing a storage mechanism, ask what the data means.

- Should the data survive container replacement?
- Who owns and backs up the data?
- Can another container safely read or write it?
- Does it contain secrets or personal information?
- What permissions should apply on the host and inside the container?
- Is portability or host-specific access more important?
- What happens during scale-out: shared state or independent state?

---

## Troubleshooting Persistence

When data is missing, ask which lifecycle it was attached to.

| # | Question |
|---|---|
| 1️⃣ | Was the data written inside the container only? |
| 2️⃣ | Was a volume or bind mount actually attached? |
| 3️⃣ | Did the container write to the expected path? |
| 4️⃣ | Did permissions block the write? |
| 5️⃣ | Was the volume removed during cleanup? |
| 6️⃣ | Was the state meant to be in an external database instead? |

**Diagnose by following the data path, not just the container status.**

---

## Key Takeaways

State must be designed, not assumed.

- A container can write files, but runtime writes are tied to an instance unless storage is mounted deliberately
- The writable container layer is not a reliable system of record
- Volumes provide Docker-managed persistent storage
- Bind mounts share a specific host path with a container
- External databases and object storage are often better homes for business data
- Next: networking — how isolated containers communicate as services
