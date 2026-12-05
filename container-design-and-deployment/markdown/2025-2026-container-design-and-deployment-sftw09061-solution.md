# SFTW09061-29433 Container Design and Deployment: Winter Examinations 2025/2026: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Apr 22, 2026 - 11:01           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202025-2026%20Sem%201/Winter/SFTW09061-29433%20-%20Container%20Design%20and%20Deployment-FZXyT1m.pdf>
[p-link]: <../pdf/2025-2026-container-design-and-deployment-sftw09061-paper.pdf>
[q-link]: <2025-2026-container-design-and-deployment-sftw09061-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-container-design-and-deployment-sftw09061-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

You have been asked to advise a company that currently hosts all of its applications on **virtual machines (VMs)** in an on-premises environment. The company plans to modernise its infrastructure and development practices to adopt **cloud-native technologies**.

- Describe the key differences between **virtualization** and **containerisation**, and explain how adopting container-based solutions could benefit the organisation.
- Discuss how the use of **cloud platforms** and **DevOps methodologies** can improve the **deployment, scalability, and reliability** of applications in this modernized environment.
- Explain the purpose of **container orchestration tools** in a cloud-native architecture, and discuss how such tools contribute to the **efficiency and resilience** of distributed applications.
- Outline two strategic or operational reasons why an organisation might decide to adopt a **cloud-native approach**.

### Answer 1.a

**Virtualisation compared with containerisation**

```mermaid
flowchart TB
    subgraph VM["Virtual machines"]
        direction TB
        va1["App A"] --- vb1["Bins/Libs"] --- vg1["Guest OS"]
        va2["App B"] --- vb2["Bins/Libs"] --- vg2["Guest OS"]
        vg1 --- hv["Hypervisor"]
        vg2 --- hv
        hv --- vh["Host OS / hardware"]
    end
    subgraph CT["Containers"]
        direction TB
        ca1["App A"] --- cb1["Bins/Libs"]
        ca2["App B"] --- cb2["Bins/Libs"]
        cb1 --- ce["Container engine (Docker)"]
        cb2 --- ce
        ce --- ck["Host OS kernel"] --- chw["Hardware"]
    end
```

|                 | Virtual machine                                               | Container                                                     |
|-----------------|---------------------------------------------------------------|---------------------------------------------------------------|
| What's isolated | A whole computer: its own guest OS and kernel on a hypervisor | A process: namespaces and cgroups on the host's shared kernel |
| Size            | Gigabytes (a full OS per VM)                                  | Megabytes (the app and its libraries)                         |
| Start-up        | Minutes (boots an OS)                                         | Seconds or less (starts a process)                            |
| Density         | Tens per host                                                 | Hundreds per host                                             |
| Isolation       | Strong (hardware-level)                                       | Weaker (shared kernel)                                        |
| Portability     | Image tied to the hypervisor format                           | The same image runs on any host with a container runtime      |

**Benefits for the company:** each application and its dependencies ship as one immutable image, so "works on my machine" problems go away and the same image runs in development, test and production. Far less memory and disk is wasted on guest operating systems, so more applications fit on the same hardware. Containers start in seconds, which makes scaling and rolling out new versions fast, and they suit splitting the applications into microservices that can be released independently.

**Cloud platforms and DevOps:**

- **Deployment:** a CI/CD pipeline builds the image on every commit, tests it and pushes it to a registry; deployments become automatic, repeatable and easy to roll back (redeploy the previous tag). Infrastructure as code (Terraform, CloudFormation, Kubernetes manifests) makes environments reproducible.
- **Scalability:** the cloud provides capacity on demand (auto scaling groups, managed Kubernetes such as EKS/AKS/GKE), paid for only while used.
- **Reliability:** managed services run across availability zones; monitoring and automated health checks replace failed instances; small, frequent releases lower the risk of each change.

**Container orchestration tools** (Kubernetes, Docker Swarm, ECS) run containers across a cluster of machines instead of one host. They schedule containers onto nodes with free capacity (efficiency), restart or reschedule containers that fail and keep the desired number of replicas running (self-healing, resilience), scale replicas up and down with load, give each service a stable name and load-balance between its replicas, and roll out new versions gradually with rollback.

**Two reasons to adopt cloud-native:**

1. **Strategic: speed to market.** Microservices, containers and CI/CD let teams release features many times a day instead of in large, risky releases.
2. **Operational: cost and elasticity.** Paying for capacity only when it's needed, and packing containers densely, cuts the cost of idle on-premises VMs while still coping with peaks.

### Question 1.b [6 Marks]

A cloud-based web application is experiencing unpredictable spikes in traffic, leading to performance issues during peak demand and wasted resources during off-peak periods. Explain how **AWS Auto Scaling** can help address this problem. Describe the role of an **Elastic Load Balancer (ELB)** in improving application performance and availability and outline how **Auto Scaling Groups**, **Launch Configurations**, and **Health Checks** work together to maintain application reliability.

### Answer 1.b

**AWS Auto Scaling** watches a metric (CPU, request count per target, queue length) and adds EC2 instances when demand rises and removes them when it falls, so there's enough capacity at peaks and no paying for idle servers off-peak.

```mermaid
flowchart LR
    users["Users"] --> elb["Elastic Load Balancer"]
    elb --> i1["EC2 instance"]
    elb --> i2["EC2 instance"]
    elb -.-> i3["EC2 instance (added at peak)"]
    subgraph asg["Auto Scaling Group (min 2, desired 2, max 6)"]
        i1
        i2
        i3
    end
    cw["CloudWatch alarm / target tracking policy"] -->|scale out / in| asg
    lt["Launch Template / Configuration<br/>AMI, instance type, security group, user data"] --> asg
```

- **Elastic Load Balancer:** the single entry point. It spreads requests across the healthy instances in several availability zones, so no one server is overloaded, and it stops sending traffic to an instance that fails its health check. New instances are registered with it automatically as the group grows.
- **Auto Scaling Group:** the set of identical instances, with a minimum, desired and maximum size. A scaling policy (for example target tracking at 60% average CPU) changes the desired size.
- **Launch Configuration (now Launch Template):** the recipe for each new instance: AMI, instance type, key pair, security groups and start-up script. Every instance the group launches is built the same way.
- **Health checks:** EC2 status checks and the ELB's own HTTP health check. An instance that fails is marked unhealthy, terminated and replaced from the launch configuration, so the group always holds the desired number of working instances.

Together: the ELB spreads the load and reports unhealthy instances, the group replaces them and changes its size with demand, and the launch configuration makes every new instance identical.

### Question 1.c [4 Marks]

Describe one scenario where **Docker Swarm** would be more suitable than **Kubernetes** for container orchestration, and give two reasons to support your answer.

### Answer 1.c

**Scenario:** a small team runs a handful of services (a web front end, an API and a database) for an internal application on three servers, and already uses Docker Compose files.

1. **Simplicity:** Swarm is built into Docker. `docker swarm init` and `docker swarm join` create the cluster in minutes, and the team keeps the Docker CLI and concepts it already knows, with far less to learn and run than Kubernetes' control plane.
2. **Reuse of Compose files:** `docker stack deploy -c docker-compose.yml app` deploys the existing Compose file to the cluster, adding replicas, rolling updates and the routing mesh, with no rewriting into Kubernetes manifests.

## Question 2 [20 Marks]

### Question 2.a [5 Marks]

Explain the relationship between a **Docker image** and a **Docker container**, and describe how the **Docker Engine** and **Docker Daemon** work together to manage these components.

### Answer 2.a

A **Docker image** is a read-only template: a stack of file system layers plus metadata (the command to run, environment, exposed ports). A **container** is a running (or stopped) instance of an image: Docker adds a thin writable layer on top of the image's layers and starts a process in its own namespaces. One image can be the template for many containers, as a class is for objects.

```mermaid
flowchart LR
    cli["docker CLI (client)"] -->|REST API over socket| dockerd["Docker daemon (dockerd)"]
    dockerd --> containerd["containerd"] --> runc["runc"] --> c1["Container"]
    dockerd <-->|pull / push| reg["Registry (Docker Hub)"]
    dockerd --> img["Local images"]
```

The **Docker Engine** is the whole client-server application: the `docker` CLI, the REST API and the **Docker daemon** (`dockerd`). The daemon is the long-running background service that does the work: it receives the CLI's API requests, pulls and stores images, creates containers (through containerd and runc), and manages networks and volumes. So `docker run nginx` is the CLI asking the daemon to make sure the `nginx` image is present and to start a container from it.

### Question 2.b [5 Marks]

Explain how **Docker image layers** work and discuss two advantages of Docker's layered architecture when creating and managing container images.

### Answer 2.b

An image is made of read-only layers, one for each instruction in the Dockerfile that changes the file system (`FROM`, `RUN`, `COPY`, `ADD`). Each layer records only the files added, changed or deleted compared with the layer below. A union file system (overlay2) stacks the layers into one view, and a running container adds a thin writable layer on top; any change copies the file up into it (copy-on-write).

```mermaid
flowchart TB
    w["Container layer (read-write)"] --> l4["COPY . . (app code)"] --> l3["RUN pip install"] --> l2["COPY requirements.txt"] --> l1["FROM python:3.11-slim (base layers)"]
```

**Two advantages:**

1. **Sharing and storage:** layers are identified by their content hash, so images built on the same base share those layers on disk and in the registry; 10 containers from one image store the image once.
2. **Build caching and faster transfers:** an unchanged layer is reused from the cache on the next build, and `docker pull`/`push` only transfer the layers the other side doesn't have.

### Question 2.c [4 Marks]

Explain the purpose of a **Docker image registry** and describe how **namespaces** are used to organize and manage images within a registry.

### Answer 2.c

A **registry** (Docker Hub, Amazon ECR, GitHub Container Registry, or a private one) stores and distributes images, so an image built once (for example by CI) can be pulled by any host, and versions are kept as tags.

**Namespaces** organise the images in a registry by owner: an image's full name is `registry/namespace/repository:tag`, for example `docker.io/library/nginx:1.27` (official images live in `library`) or `ghcr.io/mycompany/orders-api:2.3.0`. The namespace is a user or organisation, so different teams can each have a repository called `api` without clashing, and access rights (who can push or pull) are set per namespace.

### Question 2.d [6 Marks]

Explain the purpose of **Docker volumes** and distinguish them from **bind mounts**. In your answer, describe how volumes support **data persistence and sharing** between containers, and give one example command that demonstrates how a volume is created or used.

### Answer 2.d

A **volume** is storage managed by Docker (kept under `/var/lib/docker/volumes/` on Linux) that lives outside any container's writable layer. A **bind mount** maps a particular path on the host into the container.

|             | Volume                                     | Bind mount                                   |
|-------------|--------------------------------------------|----------------------------------------------|
| Managed by  | Docker (`docker volume` commands)          | You: any host path                           |
| Location    | Docker's storage area                      | Wherever the path is                         |
| Portability | Doesn't depend on the host's folder layout | Depends on that path existing on the host    |
| Typical use | Database files and other data to keep      | Source code during development, config files |

**Persistence:** a container's writable layer is deleted with the container, but a volume isn't, so a new container (say, a newer database version) can mount the same volume and find the data. **Sharing:** several containers can mount the same volume at once, so one writes files that another reads.

```bash
docker volume create pgdata
docker run -d --name db -e POSTGRES_PASSWORD=secret -v pgdata:/var/lib/postgresql/data postgres:16
```

## Question 3 [20 Marks]

### Question 3.a [10 Marks]

Given the two Dockerfiles shown below.

**Figure 1: Dockerfile 1**

```dockerfile
FROM ubuntu:22.04

RUN apt-get update
RUN apt-get install -y python3 python3-pip

WORKDIR /app
COPY . /app

RUN pip install -r requirements.txt

CMD ["python3", "app.py"]
```

**Figure 2: Dockerfile 2**

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Only copy dependencies first to maximize caching
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Now copy application code
COPY . .

CMD ["python", "app.py"]
```

#### Question 3.a.1

Discuss how the **order of `COPY` and `RUN` instructions** affects Docker's **build caching mechanism**.

#### Answer 3.a.1

Each instruction is a cached layer, and once one layer's cache is invalidated, every instruction after it is rebuilt too. For a `COPY` the cache key is the checksum of the files copied; for a `RUN` it's the command text.

- **Dockerfile 1** copies the whole project (`COPY . /app`) before `RUN pip install`. Any change to any file, even one line of `app.py`, invalidates the `COPY` layer, so `pip install` runs again on every build.
- **Dockerfile 2** copies only `requirements.txt` first, installs the packages, then copies the code. Code changes only invalidate the last `COPY`, so the slow dependency install stays cached.

Rule: put the instructions that change least near the top, and the ones that change most (the source code) last.

#### Question 3.a.2

Explain how the choice of **base image** (e.g., `ubuntu:22.04` vs `python:3.11-slim`) influences **build time, image size, and security**.

#### Answer 3.a.2

|            | `ubuntu:22.04`                                                                     | `python:3.11-slim`                                                                  |
|------------|------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| Build time | Slower: Python and pip have to be installed with `apt-get` in every uncached build | Faster: Python and pip are already in the base image                                |
| Image size | Larger (about 80 MB base, plus Python, pip and the apt lists: several hundred MB)  | Smaller (about 50 MB compressed): a trimmed Debian with just Python                 |
| Security   | More packages, so a bigger attack surface and more CVEs to patch                   | Fewer packages, smaller attack surface; maintained and patched as an official image |

A smaller, purpose-built base image builds and pulls faster and has less to go wrong; a general base like Ubuntu gives more tools but you pay for them in size and patching.

#### Question 3.a.3

Describe why **chaining `apt-get update` and `apt-get install`** into a single `RUN` command is recommended.

#### Answer 3.a.3

```dockerfile
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-pip \
    && rm -rf /var/lib/apt/lists/*
```

- **Stale cache problem:** in Dockerfile 1, `RUN apt-get update` is its own layer and is cached. If the install line changes later, Docker reuses the old cached `update` layer and the install uses an out-of-date package list, which can fail or install old versions. Chaining them means the list is always refreshed when the install changes.
- **Fewer, smaller layers:** one layer instead of two, and the package lists can be deleted in the same layer, so they never end up in the image.

#### Question 3.a.4

Explain what happens to the **build cache** when `requirements.txt` changes versus when only `app.py` changes.

#### Answer 3.a.4

- **Dockerfile 1:** both changes invalidate `COPY . /app`, so `pip install -r requirements.txt` and everything after it run again either way. Only `FROM`, the `apt-get` layers and `WORKDIR` are reused.
- **Dockerfile 2, `requirements.txt` changes:** `COPY requirements.txt .` is invalidated, so `pip install` runs again and the final `COPY . .` is rebuilt. That's correct: the dependencies really have changed.
- **Dockerfile 2, only `app.py` changes:** `COPY requirements.txt .` and `RUN pip install` come from the cache; only `COPY . .` (a few kilobytes) is rebuilt, so the build takes seconds.

### Question 3.b [5 Marks]

Explain the purpose of **Docker Compose** and describe how it simplifies the management of multi-container applications.

In your answer, outline at least **two advantages** of using Docker Compose and include an example of a **YAML configuration** that defines a simple multi-service setup.

### Answer 3.b

**Docker Compose** defines a multi-container application in one YAML file (services, networks, volumes, environment, ports) and starts or stops all of it with one command, instead of a series of long `docker run` commands.

Advantages:

1. **One declarative, version-controlled file:** the whole stack is described in `compose.yaml`, kept in git, and anyone can bring it up identically with `docker compose up -d`.
2. **Networking and order handled for you:** Compose puts the services on one network where each is reachable by its service name (`db`, `web`), and `depends_on` sets the start order.
3. One command for the whole lifecycle: `docker compose up`, `down`, `logs`, `ps`.

```yaml
services:
  web:
    build: .
    ports:
      - "8000:5000"
    environment:
      DATABASE_URL: postgres://postgres:secret@db:5432/shop
    depends_on:
      - db
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: secret
      POSTGRES_DB: shop
    volumes:
      - pgdata:/var/lib/postgresql/data
volumes:
  pgdata:
```

### Question 3.c [5 Marks]

Consider the following Docker command:

```bash
docker container run alpine echo "Hello from Docker"
```

What will be the **state of the container** immediately after this command completes, and **why** does this happen?

### Answer 3.c

The container is in the **Exited** state (`Exited (0)`).

A container lives only as long as its main process (PID 1). Here the main process is `echo "Hello from Docker"`: it prints the line and ends straight away with exit code 0, so the container stops. It isn't removed, because `--rm` wasn't given; it stays on the host, stopped.

```bash
docker container ls -a --filter ancestor=alpine
# STATUS: Exited (0) 5 seconds ago
```

## Question 4 [20 Marks]

### Question 4.a [10 Marks]

Your company is migrating from manually managed Docker containers to a **Kubernetes-based deployment** to improve scalability and consistency. As part of this process, the DevOps team is introducing **Helm charts** to automate deployment and configuration management.

#### Question 4.a.1

Explain the role of **Kubernetes** in managing containerised applications and describe how it differs from Docker Compose in terms of scalability and orchestration.

#### Answer 4.a.1

**Kubernetes** is a container orchestrator for a cluster of machines. You declare the desired state (this image, 5 replicas, this much CPU, exposed as this service) and its control loops keep the actual state matching it: they schedule Pods onto nodes, restart or replace failed ones, scale with load (HorizontalPodAutoscaler), roll out and roll back versions, and provide service discovery and load balancing.

|              | Docker Compose                            | Kubernetes                                         |
|--------------|-------------------------------------------|----------------------------------------------------|
| Runs on      | One host                                  | A cluster of many nodes                            |
| Scaling      | Manual (`--scale web=3`) on one machine   | Replicas spread over nodes, autoscaling on metrics |
| Self-healing | A restart policy at most                  | Failed Pods and nodes are replaced automatically   |
| Updates      | Recreate containers                       | Rolling updates and rollbacks, readiness checks    |
| Aim          | Development and simple single-host stacks | Production orchestration at scale                  |

#### Question 4.a.2

Define what a **Helm chart** is and explain how it simplifies the deployment and management of applications in Kubernetes.

#### Answer 4.a.2

A **Helm chart** is a package of templated Kubernetes manifests (Deployments, Services, ConfigMaps...) with default settings and metadata. Helm is the package manager for Kubernetes: `helm install shop ./shop-chart` renders the templates and applies everything as one versioned **release**.

It simplifies deployment because a whole application, which might be a dozen YAML files, installs, upgrades (`helm upgrade`) and rolls back (`helm rollback shop 1`) as one unit; charts can be shared and reused (for example `bitnami/postgresql`); and Helm keeps a history of each release.

#### Question 4.a.3

Describe how **Helm values files** and **templates** work together to support reusability and environment-specific customisation.

#### Answer 4.a.3

The **templates** (`templates/*.yaml`) are Kubernetes manifests with placeholders written in Go template syntax; the **values file** (`values.yaml`) supplies the values. At install time Helm merges them and produces the final manifests.

```yaml
# templates/deployment.yaml (part)
spec:
  replicas: {{ .Values.replicaCount }}
  template:
    spec:
      containers:
        - name: web
          image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
```

```yaml
# values.yaml (defaults)
replicaCount: 1
image:
  repository: shop/web
  tag: "latest"
```

```yaml
# values-prod.yaml (production overrides)
replicaCount: 5
image:
  tag: "2.3.0"
```

```bash
helm install shop ./shop-chart -f values-prod.yaml
```

The same templates are reused for every environment; only the values change (`values-dev.yaml`, `values-prod.yaml`, or `--set replicaCount=3`), so there's one source of truth for the manifests and no copying of YAML per environment.

### Question 4.b [10 Marks]

A software development company is deploying a cloud-native microservices application on **Kubernetes**.

#### Question 4.b.1

Describe the main components of the **Kubernetes architecture** and explain the role of the **control plane** and the **worker nodes**.

#### Answer 4.b.1

```mermaid
flowchart LR
    kubectl["kubectl / CI"] --> api
    subgraph cp["Control plane"]
        api["kube-apiserver"]
        etcd[("etcd")]
        sched["kube-scheduler"]
        cm["kube-controller-manager"]
        api <--> etcd
        sched <--> api
        cm <--> api
    end
    subgraph n1["Worker node"]
        kl1["kubelet"]
        kp1["kube-proxy"]
        rt1["container runtime (containerd)"]
        p1["Pods"]
        kl1 --> rt1 --> p1
    end
    subgraph n2["Worker node"]
        kl2["kubelet"]
        kp2["kube-proxy"]
        rt2["container runtime"]
        p2["Pods"]
        kl2 --> rt2 --> p2
    end
    api <--> kl1
    api <--> kl2
```

**Control plane** (the cluster's brain, decides what should run where):

- **kube-apiserver:** the front door; every command and component talks to the cluster through its REST API.
- **etcd:** the key-value store holding the cluster's whole state (desired and actual).
- **kube-scheduler:** chooses a node for each new Pod, based on its resource requests and constraints.
- **kube-controller-manager:** the control loops (Deployment, ReplicaSet, Node controllers) that keep comparing actual state with desired state and act to close the gap.

**Worker nodes** (run the workloads):

- **kubelet:** the agent on each node; it starts the Pods it's assigned through the container runtime and reports their health.
- **kube-proxy:** sets up the network rules that route Service traffic to the right Pods.
- **Container runtime:** containerd or CRI-O, which actually runs the containers.

#### Question 4.b.2

Explain the function of key Kubernetes objects such as **Pods**, **Deployments**, and **Services**, and how they interact to deliver scalable and reliable applications.

#### Answer 4.b.2

- **Pod:** the smallest deployable unit, one or more containers that share a network address and storage. Pods are disposable: when one dies it's replaced by a new one with a new IP address.
- **Deployment:** declares the desired Pod template and number of replicas. Through a ReplicaSet it keeps that many Pods running, replaces failed ones, and changes versions by rolling update (with rollback).
- **Service:** a stable virtual IP address and DNS name in front of a changing set of Pods, chosen by label selector, load-balancing between them (`ClusterIP` inside the cluster, `NodePort`/`LoadBalancer` from outside).

```mermaid
flowchart LR
    client["Client"] --> svc["Service: web<br/>selector app=web"]
    svc --> p1["Pod app=web"]
    svc --> p2["Pod app=web"]
    svc --> p3["Pod app=web"]
    dep["Deployment: web, replicas 3"] --> rs["ReplicaSet"] --> p1
    rs --> p2
    rs --> p3
```

How they interact: the Deployment keeps three `app=web` Pods running; the Service selects Pods by the same label, so clients always reach whichever Pods currently exist. Scaling the Deployment to 10 replicas, or rolling it to a new image, needs no change for clients.

#### Question 4.b.3

Outline two benefits of using Kubernetes for managing containerised workloads compared to traditional deployment methods.

#### Answer 4.b.3

1. **Self-healing and high availability:** failed containers and nodes are detected and their Pods are replaced automatically, so the application keeps running without someone being paged to restart a server.
2. **Scalability and efficient use of resources:** replicas scale up and down with load (HorizontalPodAutoscaler) and the scheduler packs Pods onto nodes, so capacity follows demand instead of over-provisioned servers sitting idle. Rolling updates with rollback also make releases safer than replacing software by hand on each server.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
