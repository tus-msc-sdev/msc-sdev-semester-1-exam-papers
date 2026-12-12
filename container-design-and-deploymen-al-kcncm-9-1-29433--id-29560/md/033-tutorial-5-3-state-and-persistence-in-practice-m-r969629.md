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

Software Design – Cloud Native

Container Design and Deployment Dr.

Mary

Giblin (Mary.Giblin@tus.ie)

---

Tutorial 5.3 State and Persistence in Practice

![image](images/tutorial-5-3-state-and-m-r969629/page02-1.jpeg)

---

State and Persistencein Practice

What survives when a container is replaced?

Disposable compute

Persistent data

Evidence

Containers are expected to stop, restart and be replaced.

Important state needs a lifecycle outside the container.

We will prove what disappears and what survives.

---

## Tutorial Goal

Use evidence to compare temporary container state with persistent storage

Experiment A

Write data inside a container and then remove that container.

Experiment C

Use a bind mount to deliberately share files with the host.

Experiment B

Write data to a Docker- managed volume and replace the container.

```
Evidence pattern:
1. create data  →  2. remove container  →  3. create replacement  →  4. check if data remains
```

The aim is not to memorise commands; it is to prove the lifecycle behaviour.

---

## Prerequisites and Clean Starting Point

Use a terminal where Docker is already installed and running

Check Docker

Choose a small image

Optional cleanup Confirm the runtime responds before starting the experiment.

Ubuntu is useful for simple file tests because it gives us a shell.

Remove old containers from previous attempts if names conflict.

```
docker version
docker info
```

```
docker pull ubuntu
docker images
```

```
docker ps -a
docker rm <name>
```

![image](images/tutorial-5-3-state-and-m-r969629/page05-1.png)

| C:\Users\mary>docker images |  |  |  |
|---|---|---|---|
| IMAGE | ID | DISK USAGE CONTENT | SIZE EXTRA |
| coupon:0.1 | 2fc61a7a718f | 351MB | OB |
| gcr.io/k8s-minikube/kicbase:v0.0.34 | 5f58fddaff43 | 1.14GB | OB |
| ubuntu latest | 5a0b35d45050 | 100MB | OB |

---

## Experiment A — Container Writable Layer

Question: what happens to files created inside a container?

```
docker run -it --name temp-state ubuntu bash
```

```
echo "created inside container" > /tmp/state.txt
cat /tmp/state.txt
exit
```

The file exists while this container instance exists.

```mermaid
flowchart LR
    n0["1. Start container<br/>Create a temporary Ubuntu container with a shell."]
    n1["2. Write a file<br/>Store evidence in the container filesystem."]
    n2["3. Remove container<br/>Delete the instance that owns that writable layer."]
    n0 --> n1
    n1 --> n2
```

![image](images/tutorial-5-3-state-and-m-r969629/page06-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\Usersmary>docker run-it --name temp-state ubuntu bash
root@cb2aa231bd0a:/# echo "created inside container">/tmp/state.txt
root@cb2aa231bd0a:/#cat/temp/state.txt
cat: /temp/state.txt: No such file or directory
root@cb2aa231bd0a:/#cat /tmp/state.txt
created inside container
root@cb2aa231bd0a:/#exit
exit
```

---

## Experiment A — Prove the Data Was Temporary

Remove the container and try to recover the file

**Expected result**

```
docker rm temp-state
```

The new container does not have the file. It is a different instance with a fresh writable layer.

```
docker run --rm ubuntu cat /tmp/state.txt
```

**Observation**

**Evidence**

**Conclusion A container filesystem can hold runtime changes.**

Deleting the container deletes that instance’s writable layer.

Do not use the container writable layer for important state.

**Container lifetime and data lifetime are different design concerns.**

![image](images/tutorial-5-3-state-and-m-r969629/page07-1.png)

| C: \Users\mary>docker | run ubuntu cat /tmp/state.txt |
|---|---|
| cat:/tmp/state.txt: No such file or | directory |
| what'snext: |  |
| Debug this container | error with Gordon dockerai "help me fix |

---

## Experiment B — Docker Managed Volume

Question: can data survive a container replacement?

```
docker volume create state-lab
```

```
docker run -it --name volume-writer -v state-lab:/data ubuntu bash
```

```
echo "survives replacement" > /data/state.txt
cat /data/state.txt
exit
```

**Now the file is written to /data, which is backed by a Docker-managed volume.**

```mermaid
flowchart LR
    n0["1. Create volume<br/>Ask Docker to manage a persistent location."]
    n1["2. Mount volume<br/>Attach that location to a path in the container."]
    n2["3. Replace container<br/>Start a new container using the same volume."]
    n0 --> n1
    n1 --> n2
```

![image](images/tutorial-5-3-state-and-m-r969629/page08-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:Usersmary>docker -it --name Volume writer V state-lab:/dataubuntubash
root@e0437384f663:/#echo survives replacement t">/data/state.txt
root@e0437384f663:/#cat/data/state.txt
survives replacement
ro0t@e0437384f663:/#exit
exit
```

---

## Experiment B — Replace the Container

The volume is reused by a different container instance

```
docker rm volume-writer
```

```
docker run --rm -v state-lab:/data ubuntu cat /data/state.txt
```

**Container removed**

**Volume remains**

**New container reads it**

The writer container is gone.

The data location exists independently.

Replacement can access the same state.

This is the practical evidence for separating compute lifecycle from data lifecycle.

![image](images/tutorial-5-3-state-and-m-r969629/page09-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\Users\mary>docker rm volume writer
volume writer
C:\Users\mary>docker run --rm-vstate-lab:/dataubuntu cat /data/state.txt
survives replacement
```

---

## Inspect and Manage the Volume

Volumes are named resources with their own lifecycle

Important warning

```
docker volume ls
```

```
docker volume inspect state-lab
```

Removing a volume removes the data stored in that volume. Volumes persist beyond a container, but they are not magic backups.

```
docker volume rm state-lab
```

Container lifecycle

Volume lifecycle

Data protection

start, stop, replace, remove

create, attach, inspect, remove

backup and ownership still matter

![image](images/tutorial-5-3-state-and-m-r969629/page10-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\Users\mary>docker volume inspect state-lab
"CreatedAt":"2026-09-28T11:23:25Z"
"Driver":"local"
"Labels": null
"Mountpoint": "/var/lib/docker/volumes/state-lab/_data"
"Name":"state-lab",
"Options":null,
"Scope": "1ocal"
C:\Users(mary>
```

---

## Experiment C — Bind Mounts

Deliberately share a host folder with a container

```
mkdir host-data
```

```
docker run --rm -it -v “C:/Users/mary/host-data:/data" ubuntu bash
```

```
echo "from container" > /data/bind.txt
exit
```

After exit, check the host folder: host-data/bind.txt

```mermaid
flowchart LR
    n0["Host folder<br/>A directory on your laptop or VM is mounted directly into the container."]
    n1["Container path<br/>The container reads and writes through that mounted path."]
    n0 --> n1
```

![image](images/tutorial-5-3-state-and-m-r969629/page11-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\Users\mary>docker --rm -it -V "C:/Users/mary/host-data:/data ubuntubash
root@fa666ea7c4ea:/#echo from container /data/bind.txt
root@fa666ea7c4ea:/#exit
exit
C:\Users(mary>
```

![image](images/tutorial-5-3-state-and-m-r969629/page11-2.png)

| Directory of C:\Users\mary\host-data |  |  |
|---|---|---|
| 28/09/2026 | 12:31 | `<DIR>` |
| 28/09/2026 | 12:31 | `<DIR>` |
| 28/09/2026 | 12:31 | 15 bind.txt File(s) 15 bytes 2 Dir(s) 39,551,930,368 bytes free |

---

## Choose the Right Storage Pattern

Different data has different lifecycle needs

Writable layer

Managed volume

Bind mount

External service

Independent of a container instance. Useful for persistent container data.

Uses a host directory. Useful for development and deliberate file sharing.

Database or object storage for production state.

Lives with one container instance. Useful for temporary files and disposable caches.

Decision question

Architecture rule What lifecycle should the data have, and who owns it?

Do not decide by command syntax — decide by lifecycle and ownership.

The storage choice is part of the application architecture.

---

## Apply the Idea to Coupon

The application can be replaced; business data should survive

```
Question to ask every time:
If I remove and recreate the Coupon container, what should still exist?
```

**Answer: the container instance is disposable; the system of record is not.**

```mermaid
flowchart LR
    n0["Coupon container<br/>Runs Java process<br/>Can stop/restart<br/>Can be replaced"]
    n1["Persistent state<br/>Coupon records<br/>Database tables<br/>Backups required"]
    n2["Configuration<br/>DB endpoint<br/>Credentials<br/>Runtime profile"]
    n0 --> n1
    n1 --> n2
```

---

## Troubleshooting Persistence

When the result is not what you expected, locate the layer

Was the volume attached?

Was the container removed?

docker inspect `<container>` docker volume ls

docker ps -a docker rm `<name>`

Can the container see the path?

ls /data pwd mount

Are paths correct?

Permissions?

Is it the right pattern?

absolute path quotes on paths with spaces

who owns files? read/write access?

volume vs bind mount external service?

Debug by asking: where was the file written, who owns that location, and what lifecycle controls it?

---

## Optional Cleanup

```
docker ps -a
```

```
docker rm <container-name>
```

```
docker volume ls
```

```
docker volume rm state-lab
```

```
rm -rf host-data
```

**Be deliberate**

Removing a container removes the runtime instance. Removing a volume removes the persisted data.

![image](images/tutorial-5-3-state-and-m-r969629/page15-1.png)

Terminal text in the image (OCR, check against the picture):

```
C: \Users\mary>rmdir /s/q host-data
C:users marv>
```

---

## Key Takeaways

State is a design decision, not an afterthought

A container writable layer belongs to one container instance.

Removing the container can remove runtime filesystem changes.

A managed volume can outlive the container and be reused by replacements.

A bind mount deliberately connects a host directory to a container path.

Important business data should have an intentional lifecycle, backup and ownership model.

Next: containers also need explicit communication paths.

Package compute, externalise important state, and prove the lifecycle with evidence.
