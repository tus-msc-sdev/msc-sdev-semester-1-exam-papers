# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Tutorial#5.3 State and Persistence in Practice][o-link] | [![moodle]][m-link] |
|------------------|-----------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                 |                     |
| **Author**       | OpenAI                                                          |                     |
| **Created**      | Sep 28, 2026 - 12:36:18                                         |                     |
| **Modification** | Sep 28, 2026 - 12:36:18                                         |                     |
|                  |                                                                 |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=969629>
[o-link]: <../original/033-tutorial-5-3-state-and-persistence-in-practice-m-r969629.pdf>
[i-link]: <../md-png/033-tutorial-5-3-state-and-persistence-in-practice-m-r969629.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Tutorial 5.3 State and Persistence in Practice

![Banner: "Container Design and Deployment" over stacked shipping containers and a crane](images/tutorial-5-3-state-and-m-r969629/page02-1.jpeg)

---

## State and Persistence in Practice

What survives when a container is replaced?

| ♻️ **Disposable compute** | 💾 **Persistent data** | 🔎 **Evidence** |
|---|---|---|
| Containers are expected to stop, restart and be replaced. | Important state needs a lifecycle outside the container. | We will prove what disappears and what survives. |

---

## Tutorial Goal

Use evidence to compare temporary container state with persistent storage

| 🅰️ **Experiment A** | 🅱️ **Experiment B** | 🅲 **Experiment C** |
|---|---|---|
| Write data inside a container and then remove that container. | Write data to a Docker-managed volume and replace the container. | Use a bind mount to deliberately share files with the host. |

```mermaid
flowchart LR
    S1["1️⃣ create data"] ==> S2["2️⃣ remove container"] ==> S3["3️⃣ create replacement"] ==> S4{"4️⃣ check if<br/>data remains"}

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class S1 a
    class S2 b
    class S3 c
    class S4 d
```

**The aim is not to memorise commands; it is to prove the lifecycle behaviour.**

---

## Prerequisites and Clean Starting Point

Use a terminal where Docker is already installed and running

**🩺 Check Docker:** confirm the runtime responds before starting the experiment.

```bash
docker version
docker info
```

**🐧 Choose a small image:** Ubuntu is useful for simple file tests because it gives us a shell.

```bash
docker pull ubuntu
docker images
```

**🧹 Optional cleanup:** remove old containers from previous attempts if names conflict.

```bash
docker ps -a
docker rm <name>
```

```console
C:\Users\mary>docker images

IMAGE                               ID             DISK USAGE   CONTENT SIZE   EXTRA
coupon:0.1                          2fc61a7a718f        351MB             0B    U
gcr.io/k8s-minikube/kicbase:v0.0.34 5f58fddaff43       1.14GB             0B    U
ubuntu:latest                       5a0b35d45050        100MB             0B
```

---

## Experiment A — Container Writable Layer

Question: what happens to files created inside a container?

```mermaid
flowchart LR
    A["1️⃣ <b>Start container</b><br/>Create a temporary Ubuntu<br/>container with a shell."]
    B["2️⃣ <b>Write a file</b><br/>Store evidence in the<br/>container filesystem."]
    C["3️⃣ <b>Remove container</b><br/>Delete the instance that<br/>owns that writable layer."]
    A ==> B ==> C

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class A a
    class B b
    class C c
```

```bash
docker run -it --name temp-state ubuntu bash

echo "created inside container" > /tmp/state.txt
cat /tmp/state.txt
exit
```

**The file exists while this container instance exists.**

```console
C:\Users\mary>docker run -it --name temp-state ubuntu bash
root@cb2aa231bd0a:/# echo "created inside container" > /tmp/state.txt
root@cb2aa231bd0a:/# cat /temp/state.txt
cat: /temp/state.txt: No such file or directory
root@cb2aa231bd0a:/# cat /tmp/state.txt
created inside container
root@cb2aa231bd0a:/# exit
exit
```

---

## Experiment A — Prove the Data Was Temporary

Remove the container and try to recover the file

```bash
docker rm temp-state

docker run --rm ubuntu cat /tmp/state.txt
```

> [!CAUTION]
> **Expected result:** the new container does not have the file. It is a different instance with a fresh writable layer.

```console
temp-state
C:\Users\mary>docker run --rm ubuntu cat /tmp/state.txt
cat: /tmp/state.txt: No such file or directory

What's next:
    Debug this container error with Gordon → docker ai "help me fix t…
```

| 👀 **Observation** | 🧾 **Evidence** | ✅ **Conclusion** |
|---|---|---|
| A container filesystem can hold runtime changes. | Deleting the container deletes that instance’s writable layer. | Do not use the container writable layer for important state. |

**Container lifetime and data lifetime are different design concerns.**

---

## Experiment B — Docker Managed Volume

Question: can data survive a container replacement?

```mermaid
flowchart LR
    A["1️⃣ <b>Create volume</b><br/>Ask Docker to manage<br/>a persistent location."]
    B["2️⃣ <b>Mount volume</b><br/>Attach that location to<br/>a path in the container."]
    C["3️⃣ <b>Replace container</b><br/>Start a new container<br/>using the same volume."]
    V[("💾 state-lab")]
    A ==> B ==> C
    A -.- V
    V -.- C

    classDef a fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef v fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    class A a
    class B b
    class C c
    class V v
```

```bash
docker volume create state-lab

docker run -it --name volume-writer -v state-lab:/data ubuntu bash

echo "survives replacement" > /data/state.txt
cat /data/state.txt
exit
```

```console
C:\Users\mary>docker volume create state-lab
state-lab
```

```console
C:\Users\mary>docker run -it --name volume-writer -v state-lab:/data ubuntu bash
root@e0437384f663:/# echo "survives replacement" > /data/state.txt
root@e0437384f663:/# cat /data/state.txt
survives replacement
root@e0437384f663:/# exit
exit
```

**Now the file is written to /data, which is backed by a Docker-managed volume.**

---

## Experiment B — Replace the Container

The volume is reused by a different container instance

```bash
docker rm volume-writer

docker run --rm -v state-lab:/data ubuntu cat /data/state.txt
```

```mermaid
flowchart LR
    W(["🗑️ <b>Container removed</b><br/>The writer container is gone."])
    V[("💾 <b>Volume remains</b><br/>The data location<br/>exists independently.")]
    N(["📖 <b>New container reads it</b><br/>Replacement can access<br/>the same state."])
    W ~~~ V
    V ==> N

    classDef w fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px,stroke-dasharray: 5 4
    classDef v fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:3px
    classDef n fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class W w
    class V v
    class N n
```

```console
C:\Users\mary>docker rm volume-writer
volume-writer

C:\Users\mary>docker run --rm -v state-lab:/data ubuntu cat /data/state.txt
survives replacement
```

**This is the practical evidence for separating compute lifecycle from data lifecycle.**

---

## Inspect and Manage the Volume

Volumes are named resources with their own lifecycle

```bash
docker volume ls

docker volume inspect state-lab

docker volume rm state-lab
```

> [!WARNING]
> **Important warning:** removing a volume removes the data stored in that volume. Volumes persist beyond a container, but they are not magic backups.

| 📦 **Container lifecycle** | 💾 **Volume lifecycle** | 🛡️ **Data protection** |
|---|---|---|
| start, stop, replace, remove | create, attach, inspect, remove | backup and ownership still matter |

```console
C:\Users\mary>docker volume inspect state-lab
[
    {
        "CreatedAt": "2026-09-28T11:23:25Z",
        "Driver": "local",
        "Labels": null,
        "Mountpoint": "/var/lib/docker/volumes/state-lab/_data",
        "Name": "state-lab",
        "Options": null,
        "Scope": "local"
    }
]
C:\Users\mary>
```

---

## Experiment C — Bind Mounts

Deliberately share a host folder with a container

```mermaid
flowchart LR
    H[("💻 <b>Host folder</b><br/>A directory on your laptop or VM<br/>is mounted directly into the container.")]
    C(["📦 <b>Container path</b><br/>The container reads and writes<br/>through that mounted path."])
    H <== "-v host-data:/data" ==> C

    classDef h fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class H h
    class C c
```

```bash
mkdir host-data

docker run --rm -it -v "C:/Users/mary/host-data:/data" ubuntu bash

echo "from container" > /data/bind.txt
exit
```

After exit, check the host folder: `host-data/bind.txt`

```console
C:\Users\mary>docker run --rm -it -v "C:/Users/mary/host-data:/data" ubuntu bash
root@fa666ea7c4ea:/# echo "from container" > /data/bind.txt
root@fa666ea7c4ea:/# exit
exit

C:\Users\mary>
```

```console
 Directory of C:\Users\mary\host-data

28/09/2026  12:31    <DIR>          .
28/09/2026  12:31    <DIR>          ..
28/09/2026  12:31                15 bind.txt
               1 File(s)             15 bytes
               2 Dir(s)  39,551,930,368 bytes free
```

---

## Choose the Right Storage Pattern

Different data has different lifecycle needs

```mermaid
flowchart LR
    Q{"🤔 What lifecycle should<br/>the data have, and<br/>who owns it?"}
    W["📝 <b>Writable layer</b><br/>Lives with one container instance.<br/>Useful for temporary files<br/>and disposable caches."]
    M[("💾 <b>Managed volume</b><br/>Independent of a container instance.<br/>Useful for persistent container data.")]
    B[/"📂 <b>Bind mount</b><br/>Uses a host directory.<br/>Useful for development and<br/>deliberate file sharing."/]
    E[("☁️ <b>External service</b><br/>Database or object storage<br/>for production state.")]
    Q --> W
    Q --> M
    Q --> B
    Q --> E

    classDef q fill:#fef9c3,stroke:#ca8a04,color:#713f12,stroke-width:2px
    classDef w fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef m fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef e fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class Q q
    class W w
    class M m
    class B b
    class E e
```

| ❓ **Decision question** | 📐 **Architecture rule** |
|---|---|
| What lifecycle should the data have, and who owns it? | Do not decide by command syntax — decide by lifecycle and ownership. |

> [!TIP]
> The storage choice is part of the application architecture.

---

## Apply the Idea to Coupon

The application can be replaced; business data should survive

```mermaid
flowchart LR
    C(["📦 <b>Coupon container</b><br/>Runs Java process<br/>Can stop/restart<br/>Can be replaced"])
    P[("💾 <b>Persistent state</b><br/>Coupon records<br/>Database tables<br/>Backups required")]
    G{{"⚙️ <b>Configuration</b><br/>DB endpoint<br/>Credentials<br/>Runtime profile"}}
    C ==> P ==> G

    classDef c fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef g fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class C c
    class P p
    class G g
```

```text
Question to ask every time:
If I remove and recreate the Coupon container, what should still exist?
```

**Answer: the container instance is disposable; the system of record is not.**

---

## Troubleshooting Persistence

When the result is not what you expected, locate the layer

| Question | Check |
|---|---|
| 👁️ **Can the container see the path?** | `ls /data` · `pwd` · `mount` |
| 🔗 **Was the volume attached?** | `docker inspect <container>` · `docker volume ls` |
| 🗑️ **Was the container removed?** | `docker ps -a` · `docker rm <name>` |
| 🛣️ **Are paths correct?** | absolute path · quotes on paths with spaces |
| 🔐 **Permissions?** | who owns files? · read/write access? |
| 🧭 **Is it the right pattern?** | volume vs bind mount · external service? |

**Debug by asking: where was the file written, who owns that location, and what lifecycle controls it?**

---

## Optional Cleanup

```bash
docker ps -a

docker rm <container-name>

docker volume ls

docker volume rm state-lab

rm -rf host-data
```

> [!CAUTION]
> **Be deliberate:** removing a container removes the runtime instance. Removing a volume removes the persisted data.

On Windows the folder goes with `rmdir`:

```console
C:\Users\mary>rmdir /s /q host-data

C:\Users\mary>
```

---

## Key Takeaways

State is a design decision, not an afterthought

- A container writable layer belongs to one container instance.
- Removing the container can remove runtime filesystem changes.
- A managed volume can outlive the container and be reused by replacements.
- A bind mount deliberately connects a host directory to a container path.
- Important business data should have an intentional lifecycle, backup and ownership model.
- Next: containers also need explicit communication paths.

**Package compute, externalise important state, and prove the lifecycle with evidence.**
