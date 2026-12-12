# Masters of Science in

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

Software Design – Cloud Native

Container Design and Deployment Dr. Mary Giblin (Mary.Giblin@tus.ie)

---

**Lecture 5.3**

**Container State & Persistence**

What must survive when a container disappears?

![image](images/lecture-5-3-container-state-m-r969622/page02-1.jpeg)

---

## Where This Fits

The container section progresses from package to run to persist and connect.

**Today: the container can disappear — the data must not.**

```mermaid
flowchart LR
    n0["1. Package<br/>Image design"]
    n1["2. Run<br/>Container lifecycle"]
    n2["3. Persist<br/>State & data"]
    n3["4. Connect<br/>Networking"]
    n4["5. Coordinate<br/>Multi-container apps"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
```

---

## Learning Outcomes

By the end of this lecture you should be able to:

Explain why container runtime storage is not a reliable system of record Distinguish the writable container layer from volumes, bind mounts and external data services Choose an appropriate persistence approach for a containerised workload Explain how data lifetime differs from container lifetime Identify common persistence risks around backups, permissions, portability and security Connect persistence decisions back to the Product and Coupon application

---

## The Persistence Problem

A container can be replaced quickly — but what about the data it created?

The design question is not “where can I write a file?” but “what lifecycle should this data have?”

```mermaid
flowchart LR
    n0["Container<br/>Runs the application process<br/>Can stop, fail or be replaced"]
    n1["Runtime files<br/>Created while the container is running<br/>May be temporary"]
    n2["Business data<br/>Orders, coupons, users, records<br/>Must survive replacement"]
    n0 --> n1
    n1 --> n2
```

---

## Containers Are Disposable; Data Is Not

Treat running containers as replaceable instances, not as long-lived servers.

**Manual server mindset**

**Container mindset**

- Log in
- Change files
- Hope the machine keeps working
- Data and compute drift together
  - Replace failed instances
  - Run from the same image
  - Keep important state elsewhere
  - Recreate rather than repair

**Repeatability depends on replacing compute without losing state.**

---

## The Writable Container Layer

A running container can write files, but those files belong to that container instance.

Writable container layer

**What this means**

Application files

Runtime / libraries

Files created or changed at runtime live above the image layers. They are tied to that running container. Removing the container can remove those changes unless storage is deliberately mounted elsewhere.

Base image layer

**An image is repeatable; runtime writes are instance-specific.**

---

## Evidence Test: Data Inside the Container

Use a small experiment to prove the lifecycle.

**Interpretation docker run --name tempbox -it ubuntu bash**

The file existed while that container existed. If we remove the container and create a new one from the same image, the file is not automatically part of the image.

echo "created in container" > /tmp/evidence.txt cat /tmp/evidence.txt exit

docker rm tempbox

**The experiment makes the lifecycle visible.**

---

## Separate Compute Lifetime from Data Lifetime

The container and the data should not always share the same lifecycle.

**Compute lifecycle**

**Data lifecycle**

Start Stop Replace Scale out Scale in

Create Read/update Back up Protect Retain/delete intentionally

**Different lifetimes require different controls**

**Replacing compute should not accidentally delete the system of record.**

---

## Storage Choices at a Glance

Different storage mechanisms support different intentions.

|  | Option |  | Useful for | Main caution |
|---|---|---|---|---|
| Writable layer |  |  | Temporary runtime changes | Not for important state |
|  | Volume |  | Managed persistent container data | Docker-managed location |
|  | Bind mount |  | Share a specific host path | Tied to host filesystem |
|  | tmpfs |  | Fast temporary memory-backed data | Disappears when stopped |
|  | External service |  | Database / object storage / managed state | Best for business data |

---

## Docker Volumes: Managed Persistence

A volume gives a container a persistent location that is managed by Docker.

**mount**

docker volume create coupon-data

docker run -d --name app \ -v coupon-data:/app/data \ my-coupon-image

**The container can be replaced; the volume can remain.**

```mermaid
flowchart LR
    n0["Container<br/>Application process<br/>Reads/writes data"]
    n1["Volume<br/>Managed storage<br/>Survives container replacement"]
    n0 --> n1
```

---

## Evidence Test: Volume Survives Replacement

The replacement container can see data written by the previous container.

**What this proves**

docker volume create demo-data

docker run --name writer -v demo-data:/data ubuntu \ bash -c 'echo persistent > /data/evidence.txt'

The data is no longer tied to one specific container instance. A replacement container can mount the same volume and read the existing file. docker rm writer

docker run --name reader -v demo-data:/data ubuntu \ cat /data/evidence.txt

---

## Bind Mounts: Host Path as Source of Truth

A bind mount maps a specific host file or directory into the container.

mkdir mydata

docker run -it --name bind-demo \ -v "$PWD/mydata:/app/data" \ ubuntu bash

**Bind mounts are explicit host/container sharing — powerful but less portable.**

```mermaid
flowchart LR
    n0["Host directory<br/>/home/ec2-user/mydata<br/>Visible to host tools"]
    n1["Container path<br/>/app/data<br/>Visible inside container"]
    n0 --> n1
```

---

## Volumes vs Bind Mounts

Both persist data outside the container, but they express different intentions.

**Volume**

**Bind mount**

- Managed by Docker
- Easier to move between containers
- Good default for container-managed data
- Location abstracted from application users
- Better when host path should not matter
  - Uses a chosen host path
  - Useful for development and local files
  - Easy to inspect/edit from host
  - More dependent on host layout
  - Higher risk of accidental host changes

**The choice is about ownership, portability and lifecycle.**

---

## External Data Services

Many applications should not store important state in the container host at all.

For business data, external services often provide clearer ownership, backup and recovery.

```mermaid
flowchart LR
    n0["Application container<br/>Runs code<br/>Disposable instance"]
    n1["Network/API<br/>Defined endpoint<br/>Access control"]
    n2["External state<br/>Database<br/>Object storage<br/>Managed service"]
    n0 --> n1
    n1 --> n2
```

---

## Product and Coupon: Where Should State Live?

Containerisation changes the packaging boundary, not the need for architecture.

Key decision Deleting or replacing a Product or Coupon container should not delete product records, coupon records or other business state.

```mermaid
flowchart LR
    n0["Product container<br/>Own process<br/>Own image<br/>Runtime configuration"]
    n1["Coupon container<br/>Own process<br/>Own image<br/>Runtime configuration"]
    n2["Database<br/>Coupons<br/>Products<br/>Persistent records"]
    n0 --> n1
    n1 --> n2
```

---

## Persistence Design Questions

Before choosing a storage mechanism, ask what the data means.

Should the data survive container replacement? Who owns and backs up the data? Can another container safely read or write it? Does it contain secrets or personal information? What permissions should apply on the host and inside the container? Is portability or host-specific access more important? What happens during scale-out: shared state or independent state?

---

## Troubleshooting Persistence

When data is missing, ask which lifecycle it was attached to.

Was the data written inside the container only?

Was a volume or bind mount actually attached?

Did the container write to the expected path?

Did permissions block the write?

Was the volume removed during cleanup?

Was the state meant to be in an external database instead?

**Diagnose by following the data path, not just the container status.**

---

## Key Takeaways

State must be designed, not assumed. A container can write files, but runtime writes are tied to an instance unless storage is mounted deliberately The writable container layer is not a reliable system of record Volumes provide Docker-managed persistent storage Bind mounts share a specific host path with a container External databases and object storage are often better homes for business data Next: networking — how isolated containers communicate as services
