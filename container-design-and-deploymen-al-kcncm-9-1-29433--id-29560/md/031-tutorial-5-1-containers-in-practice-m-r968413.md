# Masters of Science in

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

Software Design – Cloud Native

Container Design and Deployment Dr. Mary Giblin (Mary.Giblin@tus.ie)

---

Tutorial #5.1 Docker In Action

Pull • Run • Observe • Access • Troubleshoot • Clean up

![image](images/tutorial-5-1-containers-in-m-r968413/page02-1.jpeg)

![image](images/tutorial-5-1-containers-in-m-r968413/page02-2.png)

Text in the image (OCR, check against the picture):

IMAGE
CONTAINER
build once
run consistently

![image](images/tutorial-5-1-containers-in-m-r968413/page02-3.png)

---

## What this tutorial is for?

Use Docker commands to apply the container concepts from Lecture 5.1.

By the end, you should be able to: What this tutorial is not:

- run a container from an existing image
- distinguish images from running containers
  - a full Docker reference manual
  - a production security guide
  - a replacement for image design
- expose a simple web service through port mapping
- inspect running containers, logs and metadata
- interact with a running container for troubleshooting
- manage the container lifecycle safely

**Concepts first. Commands are used as evidence.**

---

## From concept to Docker command

The command is less important than the question it answers.

Image

Container

Port

Logs

Exec

What package will I run?

What instance is running?

How can I reach it?

What did it report?

How can I inspect it? docker images

docker ps

docker run -p

docker logs

docker exec

Operational habit

- start from the behaviour you need to observe
- choose the smallest command that answers the question
- verify before changing configuration
- keep commands repeatable and explainable

---

## Practical workflow

We will run a small workload and inspect it from several angles.

**Check Docker**

**Run first container**

**Run web service**

**Expose a port**

**Observe**

**Control lifecycle**

**version + info**

**hello-world**

**nginx**

**host → container**

**ps + logs + inspect**

**stop/start/remove**

The sequence mirrors the container lifecycle: create, run, observe, manage.

---

## Step 1 —Check the Docker environment

Before running containers, confirm that the client can talk to the Docker Engine.

**Look for:**

**Commands**

- Client and Server information

docker version docker info

- Docker Engine is running
- available images and storage/network details
- permission issues on Linux if Docker requires sudo

![image](images/tutorial-5-1-containers-in-m-r968413/page06-1.png)

| C:4. | Command Prompt |  |
|---|---|---|
| C:\Users\mary>docker version |  |  |
| Client: |  |  |
| Version: |  | 29.8.0 |
| API | version: | 1.56 |
| Go version: |  | g01.26.8 |
| Git | commit: | 88096ef |

![image](images/tutorial-5-1-containers-in-m-r968413/page06-2.png)

Terminal text in the image (OCR, check against the picture):

```
C:\Users\mary>docker info
Client:
Version: 29.8.0
Context: desktop linux
Debug Mode: false
Plugins:
agent locke Agent Docker
```

---

## Step 2 — Run the first container

hello-world proves the basic image-pull and container-run path.

What happens?

Command docker run hello-world 1. Docker checks whether the image exists locally 2. If missing, the image is pulled from a registry 3. A container is created from the image 4. The container runs and exits

Key point

- a container does not have to keep running
- a container runs a process
- when the main process exits, the container exits

```mermaid
flowchart LR
    n0["image"]
    n1["container"]
    n2["exit"]
    n0 --> n1
    n1 --> n2
```

![image](images/tutorial-5-1-containers-in-m-r968413/page07-1.png)

| C:Users\mary>docker | run hel1o-world |
|---|---|
| Unable to find image | 'hello-world:latest' 1ocally |
| latest Pulling | from library/hello-world |
| 4f55086f7dd0:Pu11 | complete |
| Digest: sha256:5e23090353324d887c48ad5e5c56d294eab81588df9605b07d1afe895f90 |  |
| Status Downloaded | newer image e for hello world latest |
| Hello from Docker! |  |
| This message | shows that your installation appears to be working correctly. |

---

## Step 3 — Run an interactive container

Use an Ubuntu image to see that a container has its own filesystem view.

Commands

What to notice docker run -it ubuntu bash pwd ls exit

  - the shell is inside the container
  - the filesystem is not your host filesystem
  - Ubuntu here is user-space tooling, not a separate kernel
  - exit stops the interactive shell process
- interactive mode is useful for learning and investigation
- production containers should not depend on manual shell changes
- manual fixes disappear when the container is replaced

![image](images/tutorial-5-1-containers-in-m-r968413/page08-1.png)

| C:\Users\mary>docker run -it ubuntu bash |  |
|---|---|
| Unable to find image | 'ubuntu:latest' locally |
| latest: Pulling | from 1library/ubuntu |
| 09923199ca0e:Pu11 | complete |
| d9b985643753:Pu11 | complete |
| Digest: sha256:da6fc2be547864451aa253836dd926da33623312df4a9a243e35dc877c378a78 |  |
| Status: Downloaded newer image for ubuntu latest |  |
| root@0fc25a1eee3d:/# pwd |  |
| root@0fc25a1eee3d:/# | 1s |
| bin boot | devetc home lib 1ib64 media mnt opt proc root run sbin srv 5 |

---

## Step 4 — Work with images

Images are the packaged artifacts; containers are created from them.

**Commands**

**IMAGE**

docker images docker pull nginx docker images

packaged versioned reusable not running by itself

**Useful distinction**

  - pulling an image downloads a package
  - running an image creates a container instance
  - removing a container does not remove the image

**Evidence to collect**

- image name
- tag
- image ID
- created date / size

![image](images/tutorial-5-1-containers-in-m-r968413/page09-1.png)

| C:\Users\mary>docker images |  |  |  |
|---|---|---|---|
| IMAGE | ID | DISK USAGE CONTENT | SIZE EXTRA |
| gcr.io/k8s-minikube/kicbase:v0.0.34 | 5f58fddaff43 | 1.14GB | OB |
| hello world latest | e2ac70e7319a | 10.1kB | OB |
| ubuntu latest | 5a0b35d45050 | 100MB | OB |

---

## Step 5 — Run a web container

Now run a process that keeps serving HTTP requests.

Commands

Command meaning docker run -d --name web -p 8080:80 nginx docker ps

- -d: run detached in the background
- --name web: give the container a useful name
- -p 8080:80: publish host port 8080 to container port 80
- nginx: image used to create the container

Detached mode lets the service continue running after the command returns.

![image](images/tutorial-5-1-containers-in-m-r968413/page10-1.png)

Text in the image (OCR, check against the picture):

http://localhost:8080
Welcome to nginx!
If you see this page, nginx is successfully installed and working. Further
balancer, content cache, or other features.
For online documentation and support please refer to nginx.org.
To engage with the community please visit community ng in x org
For enterprise grade support, professional services, additional security feai

![image](images/tutorial-5-1-containers-in-m-r968413/page10-2.png)

Terminal text in the image (OCR, check against the picture):

```
(ic:\users\mary>docker run -d --name mynginx-p 8080:80 nginx
e622b8db9fad9a17ea3fca33a1b96fc7cd8b87ddd90bce38d619567496b422c3
F:
aciC:\users\mary>
```

---

## Step 6 —Understand port mapping

The application listens inside the container; clients connect to the host port.

**Docker host**

**Test**

host:8080

**nginx container**

**Browser / curl**

curl http://localhost:8080

**port 80**

**If using EC2**

- test inside EC2 with localhost:8080 first
- remote browser uses public-ip:8080
- Security Group must allow the host port

![image](images/tutorial-5-1-containers-in-m-r968413/page11-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\Users\mary>curl http://localhost:8080
<!DoCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
<style>
html color-scheme:1ight dark;}
body{width:35em;I margin: 0 auto;
font family Tahoma,Verdana,Arial,sans-serif;}
</style>
</head>
```

---

## Step 7 — Observe the running container

Do not guess: inspect the current state.

Commands

Use these to answer: docker ps docker logs web docker inspect web

- Is the container running?
- Which image created it?
- Which ports are published?
- What did the process log?
- What network settings did Docker assign?

![image](images/tutorial-5-1-containers-in-m-r968413/page12-1.png)

Terminal text in the image (OCR, check against the picture):

```
oca1host:8080/"
172.17.0.1-- "_""curl/8.0.1"
C:\Users\mary>docker inspect mynginx
"Id":"e622b8db9fad9a17ea3fca33a1b96fc7cd8b87ddd90bce38d619567496b422c3"
"Created":"2026-09-24T16:47:15.990545515Z"
"Path":"/docker-entrypoint.sh",
"Args":[
nginx"
"daemon off;'
"state":{
"status
```

---

## Step 8 —Inspect from inside the container

docker exec starts a new process inside an existing container.

Commands

What exec is for

docker exec -it web sh pwd ls /usr/share/nginx/html exit

  - investigation
  - checking files and paths
  - understanding the container view
  - short troubleshooting sessions

What exec is not for

- manual production repair
- installing permanent dependencies
- creating hidden changes no one can reproduce

![image](images/tutorial-5-1-containers-in-m-r968413/page13-1.png)

Terminal text in the image (OCR, check against the picture):

```
开 15 /usr/share/nginx/html
50x.html index.html
#
```

---

## Step 9 — Manage the container lifecycle

Containers are disposable instances of an image.

Commands docker stop web docker start web docker restart web docker rm -f web

Principle

- the image remains available after a container is removed
- a replacement container can be created from the same image
- important data should not depend on one disposable container

```mermaid
flowchart LR
    n0["running"]
    n1["stopped"]
    n2["removed"]
    n0 --> n1
    n1 --> n2
```

---

## Step 10 —Clean up deliberately

Leaving many stopped containers and unused images makes later work confusing.

**Commands**

**Safe cleanup habit**

- list before removing
- remove named tutorial containers first
- avoid deleting images needed for later practicals
- record what you removed if evidence matters

docker ps -a docker rm `<container>` docker rmi `<image>` # use prune commands only when you understand what will be removed

---

## A warning about manual changes

docker commit exists, but it is not the design we want to rely on.

Problem

- what exact changes were made?
- could another person reproduce them?
- are updates, security and dependencies visible?
- is this suitable for a repeatable deployment pipeline?

**Next step: define the image reproducibly with a Dockerfile.**

```mermaid
flowchart LR
    n0["Manual change"]
    n1["docker commit"]
    n2["New image?"]
    n0 --> n1
    n1 --> n2
```

---

## Key take away

The goal is operational understanding, not command memorisation.

You should now be able to explain:

Next practical direction

  - build an image from a Dockerfile
  - package the Coupon service
  - supply configuration at runtime
  - connect the service to external dependencies
- which image a container was created from
- whether the container is running or stopped
- how a containerised service is exposed through a host port
- where to find logs and runtime metadata
- why manual changes are not a repeatable deployment strategy

**Build images. Run containers. Observe behaviour. Replace instances.**
