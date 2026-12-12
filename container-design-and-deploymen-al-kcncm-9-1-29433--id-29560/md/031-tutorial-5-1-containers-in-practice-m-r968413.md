# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Tutorial#5.1_Containers_In_Practice][o-link] | [![moodle]][m-link] |
|------------------|------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                      |                     |
| **Author**       | OpenAI                                               |                     |
| **Created**      | Sep 24, 2026 - 17:57:01                              |                     |
| **Modification** | Sep 24, 2026 - 17:57:01                              |                     |
|                  |                                                      |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=968413>
[o-link]: <../original/031-tutorial-5-1-containers-in-practice-m-r968413.pdf>
[i-link]: <../md-png/031-tutorial-5-1-containers-in-practice-m-r968413.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Tutorial #5.1 Docker In Action

Pull • Run • Observe • Access • Troubleshoot • Clean up

![Stacks of coloured shipping containers beside a truck at sunset](images/tutorial-5-1-containers-in-m-r968413/page02-1.jpeg)

![Small diagram: an IMAGE (yellow hexagon) becomes a CONTAINER (green box): build once, run consistently](images/tutorial-5-1-containers-in-m-r968413/page02-2.png)

![Docker logo: a whale carrying containers](images/tutorial-5-1-containers-in-m-r968413/page02-3.png)

---

## What this tutorial is for?

Use Docker commands to apply the container concepts from Lecture 5.1.

| ✅ **By the end, you should be able to:** | 🚫 **What this tutorial is not:** |
|---|---|
| run a container from an existing image | a full Docker reference manual |
| distinguish images from running containers | a production security guide |
| expose a simple web service through port mapping | a replacement for image design |
| inspect running containers, logs and metadata | |
| interact with a running container for troubleshooting | |
| manage the container lifecycle safely | |

**Concepts first. Commands are used as evidence.**

---

## From concept to Docker command

The command is less important than the question it answers.

| | 🖼️ Image | 📦 Container | 🔌 Port | 📜 Logs | 🔍 Exec |
|---|---|---|---|---|---|
| **Question** | What package will I run? | What instance is running? | How can I reach it? | What did it report? | How can I inspect it? |
| **Command** | `docker images` | `docker ps` | `docker run -p` | `docker logs` | `docker exec` |

> [!TIP]
> **Operational habit**
>
> - start from the behaviour you need to observe
> - choose the smallest command that answers the question
> - verify before changing configuration
> - keep commands repeatable and explainable

---

## Practical workflow

We will run a small workload and inspect it from several angles.

```mermaid
flowchart LR
    S1["1️⃣ <b>Check Docker</b><br/>version + info"]
    S2["2️⃣ <b>Run first container</b><br/>hello-world"]
    S3["3️⃣ <b>Run web service</b><br/>nginx"]
    S4["4️⃣ <b>Expose a port</b><br/>host → container"]
    S5["5️⃣ <b>Observe</b><br/>ps + logs + inspect"]
    S6["6️⃣ <b>Control lifecycle</b><br/>stop/start/remove"]
    S1 ==> S2 ==> S3 ==> S4 ==> S5 ==> S6

    classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class S1,S3,S5 blue
    class S2,S4,S6 green
```

**The sequence mirrors the container lifecycle: create, run, observe, manage.**

---

## Step 1 — Check the Docker environment

Before running containers, confirm that the client can talk to the Docker Engine.

```bash
docker version
docker info
```

> [!NOTE]
> **Look for:**
>
> - Client and Server information
> - Docker Engine is running
> - available images and storage/network details
> - permission issues on Linux if Docker requires sudo

```console
C:\Users\mary>docker version
Client:
 Version:           29.8.0
 API version:       1.56
 Go version:        go1.26.8
 Git commit:        88096ef
```

```console
C:\Users\mary>docker info
Client:
 Version:    29.8.0
 Context:    desktop-linux
 Debug Mode: false
 Plugins:
  agent: Docker AI Agent Runner (Docker Inc.)
```

---

## Step 2 — Run the first container

hello-world proves the basic image-pull and container-run path.

```bash
docker run hello-world
```

**What happens?**

1. Docker checks whether the image exists locally
2. If missing, the image is pulled from a registry
3. A container is created from the image
4. The container runs and exits

```mermaid
flowchart LR
    I[/"🖼️ image"/] ==> C(["📦 container"]) ==> E(("🚪 exit"))

    classDef i fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef e fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class I i
    class C c
    class E e
```

```console
C:\Users\mary>docker run hello-world
Unable to find image 'hello-world:latest' locally
latest: Pulling from library/hello-world
4f55086f7dd0: Pull complete
Digest: sha256:5e23090353324d887c48ad5e5c56d294eab81588df9605b07d1afe895f9c…
Status: Downloaded newer image for hello-world:latest

Hello from Docker!
This message shows that your installation appears to be working correctly.
```

> [!TIP]
> **Key point**
>
> - a container does not have to keep running
> - a container runs a process
> - when the main process exits, the container exits

---

## Step 3 — Run an interactive container

Use an Ubuntu image to see that a container has its own filesystem view.

```bash
docker run -it ubuntu bash
pwd
ls
exit
```

**What to notice**

- the shell is inside the container
- the filesystem is not your host filesystem
- Ubuntu here is user-space tooling, not a separate kernel
- exit stops the interactive shell process

```console
C:\Users\mary>docker run -it ubuntu bash
Unable to find image 'ubuntu:latest' locally
latest: Pulling from library/ubuntu
09923199ca0e: Pull complete
d9b985643753: Pull complete
Digest: sha256:da6fc2be547864451aa253836dd926da33623312df4a9a243e35dc877c378a78
Status: Downloaded newer image for ubuntu:latest
root@0fc25a1eee3d:/# pwd
/
root@0fc25a1eee3d:/# ls
bin  boot  dev  etc  home  lib  lib64  media  mnt  opt  proc  root  run  sbin  srv  …
```

> [!WARNING]
>
> - interactive mode is useful for learning and investigation
> - production containers should not depend on manual shell changes
> - manual fixes disappear when the container is replaced

---

## Step 4 — Work with images

Images are the packaged artifacts; containers are created from them.

```bash
docker images
docker pull nginx
docker images
```

> [!NOTE]
> **IMAGE:** packaged · versioned · reusable · not running by itself

```console
C:\Users\mary>docker images

IMAGE                               ID             DISK USAGE   CONTENT SIZE   EXTRA
gcr.io/k8s-minikube/kicbase:v0.0.34 5f58fddaff43       1.14GB             0B    U
hello-world:latest                  e2ac70e7319a       10.1kB             0B    U
ubuntu:latest                       5a0b35d45050        100MB             0B    U
```

| 💡 **Useful distinction** | 📋 **Evidence to collect** |
|---|---|
| pulling an image downloads a package | image name |
| running an image creates a container instance | tag |
| removing a container does not remove the image | image ID |
| | created date / size |

---

## Step 5 — Run a web container

Now run a process that keeps serving HTTP requests.

```bash
docker run -d --name web -p 8080:80 nginx
docker ps
```

| Part | Command meaning |
|---|---|
| `-d` | run detached in the background |
| `--name web` | give the container a useful name |
| `-p 8080:80` | publish host port 8080 to container port 80 |
| `nginx` | image used to create the container |

**Detached mode lets the service continue running after the command returns.**

```console
C:\Users\mary>docker run -d --name mynginx -p 8080:80 nginx
e622b8db9fad9a17ea3fca33a1b96fc7cd8b87ddd90bce38d619567496b422c3

C:\Users\mary>
```

![Browser at http://localhost:8080 showing the "Welcome to nginx!" page](images/tutorial-5-1-containers-in-m-r968413/page10-1.png)

---

## Step 6 — Understand port mapping

The application listens inside the container; clients connect to the host port.

```mermaid
flowchart LR
    B["🌐 <b>Browser / curl</b>"]
    subgraph HOST["🖥️ Docker host"]
        direction LR
        N(["📦 <b>nginx container</b><br/>port 80"])
    end
    B == "host:8080" ==> N

    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef n fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class B b
    class N n
    style HOST fill:#ffffff,stroke:#475569,stroke-width:2px
```

**Test**

```bash
curl http://localhost:8080
```

```console
C:\Users\mary>curl http://localhost:8080
<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
<style>
html { color-scheme: light dark; }
body { width: 35em; margin: 0 auto;
font-family: Tahoma, Verdana, Arial, sans-serif; }
</style>
</head>
```

> [!TIP]
> **If using EC2**
>
> - test inside EC2 with localhost:8080 first
> - remote browser uses public-ip:8080
> - Security Group must allow the host port

---

## Step 7 — Observe the running container

Do not guess: inspect the current state.

```bash
docker ps
docker logs web
docker inspect web
```

**Use these to answer:**

- Is the container running?
- Which image created it?
- Which ports are published?
- What did the process log?
- What network settings did Docker assign?

```console
172.17.0.1 - - [24/Sep/2026:16:48:43 +0000] "GET / HTTP/1.1" 200 896 "-" "curl/8.0.1" "-"

C:\Users\mary>docker inspect mynginx
[
    {
        "Id": "e622b8db9fad9a17ea3fca33a1b96fc7cd8b87ddd90bce38d619567496b422c3",
        "Created": "2026-09-24T16:47:15.990545515Z",
        "Path": "/docker-entrypoint.sh",
        "Args": [
            "nginx",
            "-g",
            "daemon off;"
        ],
        "State": {
            "Status": "running",
```

---

## Step 8 — Inspect from inside the container

docker exec starts a new process inside an existing container.

```bash
docker exec -it web sh
pwd
ls /usr/share/nginx/html
exit
```

```console
# ls /usr/share/nginx/html
50x.html  index.html
#
```

| ✅ **What exec is for** | 🚫 **What exec is not for** |
|---|---|
| investigation | manual production repair |
| checking files and paths | installing permanent dependencies |
| understanding the container view | creating hidden changes no one can reproduce |
| short troubleshooting sessions | |

---

## Step 9 — Manage the container lifecycle

Containers are disposable instances of an image.

```bash
docker stop web
docker start web
docker restart web
docker rm -f web
```

```mermaid
flowchart LR
    R(["▶️ running"]) ==> S(["⏸️ stopped"]) ==> X(["🗑️ removed"])

    classDef r fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef s fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef x fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class R r
    class S s
    class X x
```

> [!NOTE]
> **Principle**
>
> - the image remains available after a container is removed
> - a replacement container can be created from the same image
> - important data should not depend on one disposable container

---

## Step 10 — Clean up deliberately

Leaving many stopped containers and unused images makes later work confusing.

```bash
docker ps -a
docker rm <container>
docker rmi <image>
# use prune commands only when you understand what will be removed
```

> [!TIP]
> **Safe cleanup habit**
>
> - list before removing
> - remove named tutorial containers first
> - avoid deleting images needed for later practicals
> - record what you removed if evidence matters

---

## A warning about manual changes

docker commit exists, but it is not the design we want to rely on.

```mermaid
flowchart LR
    M["✋ Manual change"] ==> C{{"💾 docker commit"}} ==> N[/"❓ New image?"/]

    classDef m fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef n fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class M m
    class C c
    class N n
```

**Problem**

- what exact changes were made?
- could another person reproduce them?
- are updates, security and dependencies visible?
- is this suitable for a repeatable deployment pipeline?

**Next step: define the image reproducibly with a Dockerfile.**

---

## Key take away

The goal is operational understanding, not command memorisation.

| 🧠 **You should now be able to explain:** | ➡️ **Next practical direction** |
|---|---|
| which image a container was created from | build an image from a Dockerfile |
| whether the container is running or stopped | package the Coupon service |
| how a containerised service is exposed through a host port | supply configuration at runtime |
| where to find logs and runtime metadata | connect the service to external dependencies |
| why manual changes are not a repeatable deployment strategy | |

**Build images. Run containers. Observe behaviour. Replace instances.**
