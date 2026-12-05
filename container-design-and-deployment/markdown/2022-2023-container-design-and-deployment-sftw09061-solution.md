# SFTW09061-29433 Container Design and Deployment: Winter Examinations 2022/2023: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Dec 11, 2023 - 14:06           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202022-2023%20Sem%201/Winter/SFTW09061-29433%20-%20Container%20Design%20and%20Deployment.pdf>
[p-link]: <../pdf/2022-2023-container-design-and-deployment-sftw09061-paper.pdf>
[q-link]: <2022-2023-container-design-and-deployment-sftw09061-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2022-2023-container-design-and-deployment-sftw09061-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [4 Marks]

What is a hypervisor and what is the main task of a hypervisor?

### Answer 1.a

A **hypervisor** (virtual machine monitor) is software, firmware or hardware that creates and runs virtual machines. Its main task is to **share one physical machine's resources (CPU, memory, storage, network) among several isolated virtual machines**, each with its own guest operating system, while keeping them isolated from each other and scheduling their access to the real hardware.

### Question 1.b [6 Marks]

With the aid of a diagram, describe the types of hypervisors.

### Answer 1.b

```mermaid
flowchart TB
    subgraph t1["Type 1: bare-metal"]
        direction TB
        g1["VM: guest OS + apps"] --- hv1["Hypervisor"]
        g2["VM: guest OS + apps"] --- hv1
        hv1 --- hw1["Physical hardware"]
    end
    subgraph t2["Type 2: hosted"]
        direction TB
        g3["VM: guest OS + apps"] --- hv2["Hypervisor (an application)"]
        g4["VM: guest OS + apps"] --- hv2
        hv2 --- os["Host operating system"]
        os --- hw2["Physical hardware"]
    end
```

|                      | Type 1 (bare-metal, native)                  | Type 2 (hosted)                                          |
|----------------------|----------------------------------------------|----------------------------------------------------------|
| Runs on              | Directly on the hardware; it is the OS layer | As an application on a normal host OS                    |
| Performance          | High: no host OS in between                  | Lower: every call goes through the host OS               |
| Security / isolation | Stronger, small attack surface               | Depends on the host OS too                               |
| Used for             | Data centres, cloud providers, servers       | Desktops, development and testing                        |
| Examples             | VMware ESXi, Microsoft Hyper-V, Xen, KVM     | Oracle VirtualBox, VMware Workstation, Parallels Desktop |

### Question 1.c [10 Marks]

Discuss how containerisation is different from virtualisation? Use a diagram to support your answer. Discuss the main advantages of containerisation over virtualisation. Use a diagram to show how memory utilisation differs between virtualisation and containerisation.

### Answer 1.c

**How they differ:** virtualisation virtualises the **hardware**: a hypervisor runs complete virtual machines, each with its own guest OS kernel. Containerisation virtualises the **operating system**: containers are isolated processes that share the host's single kernel, isolated with namespaces and limited with cgroups, and carry only the application and its libraries.

```mermaid
flowchart LR
    subgraph v["Virtualisation"]
        direction TB
        va["App A"] --- vla["Libs"] --- vga["Guest OS"]
        vb["App B"] --- vlb["Libs"] --- vgb["Guest OS"]
        vga --- hyp["Hypervisor"]
        vgb --- hyp
        hyp --- hw1["Hardware"]
    end
    subgraph c["Containerisation"]
        direction TB
        ca["App A"] --- cla["Libs"]
        cb["App B"] --- clb["Libs"]
        cla --- eng["Container engine"]
        clb --- eng
        eng --- hos["Host OS (shared kernel)"]
        hos --- hw2["Hardware"]
    end
```

**Advantages of containerisation over virtualisation:**

- **Lightweight:** images are megabytes, not gigabytes, since there's no guest OS.
- **Fast start-up:** seconds or less, since it starts a process rather than booting an OS.
- **Density and cost:** many more containers than VMs fit on a host, so less hardware.
- **Portability and consistency:** the image includes all dependencies and runs the same on a laptop, a server or any cloud.
- **DevOps and microservices fit:** quick to build, ship, scale and replace; ideal for CI/CD and orchestration.

**Memory utilisation:**

```mermaid
flowchart LR
    subgraph vmmem["16 GB host with VMs"]
        direction TB
        m1["VM 1: 4 GB reserved<br/>(guest OS ~1.5 GB + app ~0.5 GB, rest idle)"]
        m2["VM 2: 4 GB reserved"]
        m3["VM 3: 4 GB reserved"]
        m4["Host OS + hypervisor: 2 GB"]
        m5["Free: 2 GB"]
    end
    subgraph ctmem["16 GB host with containers"]
        direction TB
        k1["Host OS (one kernel): 1.5 GB"]
        k2["Container 1: 0.5 GB (app only)"]
        k3["Container 2: 0.5 GB"]
        k4["Container 3: 0.5 GB"]
        k5["... room for about 20 more containers"]
    end
```

Each VM reserves a fixed block of memory and spends much of it on its own guest OS, with unused memory stuck inside the VM. Containers share the one kernel and only use what their processes actually use; cgroup limits cap them, and the unused memory stays available to other containers.

## Question 2 [20 Marks]

### Question 2.a [4 Marks]

Infrastructure as a Service (IaaS) is a cloud category based on a service model. IaaS provides a platform of operating system, compute services, memory and persistence storage. AWS EC2 or Azure VM are examples of IaaS services hosted on public clouds. Briefly describe four other cloud categories or classifications and for each classification, give one example of a service provided by service providers on public clouds.

### Answer 2.a

| Category                                      | What's provided                                                                                     | Example                                                              |
|-----------------------------------------------|-----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| **Platform as a Service (PaaS)**              | A managed runtime platform: deploy code and the provider runs the OS, runtime, scaling and patching | AWS Elastic Beanstalk, Azure App Service, Google App Engine          |
| **Software as a Service (SaaS)**              | A complete application used over the internet                                                       | Microsoft 365, Gmail, Salesforce                                     |
| **Containers as a Service (CaaS)**            | A managed container platform / orchestrator to run your container images                            | Amazon ECS / EKS, Azure Kubernetes Service, Google Kubernetes Engine |
| **Function as a Service (FaaS) / serverless** | Run individual functions on events, billed per execution, no servers to manage                      | AWS Lambda, Azure Functions                                          |

Also accepted: Database as a Service (Amazon RDS, Azure SQL Database), Storage as a Service (Amazon S3).

### Question 2.b [8 Marks]

Describe in detail the Docker architecture. Use a diagram showing the main components in the architecture and how they interact. Give a description of each component.

### Answer 2.b

Docker uses a **client-server architecture**:

```mermaid
flowchart LR
    subgraph client["Client"]
        cli["docker CLI<br/>docker build / pull / run"]
    end
    subgraph host["Docker host"]
        daemon["Docker daemon (dockerd)"]
        subgraph objects["Docker objects"]
            images["Images"]
            containers["Containers"]
            nets["Networks"]
            vols["Volumes"]
        end
        cd["containerd + runc"]
        daemon --> images
        daemon --> nets
        daemon --> vols
        daemon --> cd --> containers
    end
    subgraph registry["Registry"]
        hub["Docker Hub / private registry"]
    end
    cli -->|REST API| daemon
    daemon <-->|pull / push| hub
```

- **Docker client (`docker` CLI):** where users type commands. It turns them into REST API calls to the daemon, locally over a Unix socket or remotely over TCP. One client can talk to several daemons.
- **Docker daemon (`dockerd`):** the background service on the Docker host that does the work: it listens for API requests, builds images, pulls and pushes them, and creates, runs and manages containers, networks and volumes. It uses **containerd** to manage container lifecycles, and **runc** to create each container's namespaces and cgroups and start its process.
- **Docker objects:**
  - **Images:** read-only, layered templates with the application and its dependencies, built from a Dockerfile.
  - **Containers:** runnable instances of images, each with its own writable layer, network and process space.
  - **Networks:** bridge, host, overlay and none drivers connecting containers to each other and the outside.
  - **Volumes:** persistent storage that outlives containers.
- **Docker registry:** stores and distributes images. Docker Hub is the default public registry; companies use private ones (ECR, GitHub Container Registry, Harbor). `docker pull` fetches images from it; `docker push` uploads them.

**How they interact:** `docker run nginx` → the client asks the daemon → the daemon pulls `nginx` from the registry if it isn't local → creates and starts a container from the image → the client shows the result.

### Question 2.c [8 Marks]

Outline the full sequence of actions that will take place when the following docker command is run. The interaction that will occur between the main docker architectural components, the docker objects created, the allocation of read-write file system and network interface creation should form part of your answer. State the significance of the flags used in the command.

```bash
$ docker run -i -t ubuntu /bin/bash
```

### Answer 2.c

`$ docker run -i -t ubuntu /bin/bash`

1. **Client:** the `docker` CLI sends the request to the Docker daemon through its REST API.
2. **Image:** the daemon checks for `ubuntu:latest` locally. If it's missing, it pulls it from Docker Hub (the configured registry), layer by layer, as if `docker pull ubuntu` had been run.
3. **Container object:** the daemon creates a new container from the image, as with `docker container create`.
4. **Read-write file system:** Docker allocates a writable layer on top of the image's read-only layers (union file system / overlay2), so the container can create and change files without altering the image (copy-on-write).
5. **Network interface:** with no network option, the container joins the default `bridge` network: Docker creates a network interface (a veth pair whose container end is `eth0`) connected to the `docker0` bridge and gives it an IP address from the bridge's pool. Through the host it can reach the outside world (NAT); nothing is published to it.
6. **Start:** Docker starts the container and runs `/bin/bash` as its main process, in new namespaces and cgroups.
7. **Interactive terminal:** because of `-i` and `-t`, the container's bash is attached to your terminal, so you type commands into it and see the output, as if logged in to an Ubuntu machine.
8. **Exit:** typing `exit` ends `/bin/bash`, the container's main process, so the container **stops** (Exited). It isn't removed, since `--rm` wasn't used; `docker start -ai` would bring it back.

**The flags:**

- `-i` (`--interactive`): keep the container's standard input open, so it can read what you type.
- `-t` (`--tty`): allocate a pseudo-terminal, so you get a proper prompt and line editing.
- Together (`-it`) they give an interactive shell. `ubuntu` is the image; `/bin/bash` overrides the image's default command.

## Question 3 [20 Marks]

### Question 3.a [8 Marks]

You are a website developer and you want to use an Nginx container to test your website on your desktop computer. There are two available approaches:

1. Start the Nginx container on the command line with `docker run`
2. Start the Nginx with the `docker-compose up` and a preconfigured YAML file.

Your team members feel that a `docker run` is sufficient in this case. The `docker run` command to start the Nginx container with parameters to configure memory, CPU limits, port exposure and a volume mapping on Windows, looks like this:

```bash
docker run -d --rm --name=my-website --cpus=1.5 --memory=2048m -p 80:80 -v ./website:/usr/share/nginx/html/ nginx:latest
```

Which of the two approachs would you choose and why (stating any assumptions you make)? Provide an example of a `docker-compose.yml` file that is equivalent to the `docker run` command. Outline three situations in which docker-compose is a suitable alternative to `docker run`.

### Answer 3.a

**Choice:** for one container on a developer's own desktop, `docker run` is enough; I'd still choose **Docker Compose**, assuming the setup will be reused, shared with the team, or grow (a back end or database added later). The long command is hard to remember, easy to mistype, and not version-controlled; the Compose file is self-documenting, kept in git with the website, and started with just `docker compose up -d`.

Equivalent `docker-compose.yml`:

```yaml
services:
  website:
    image: nginx:latest
    container_name: my-website
    ports:
      - "80:80"
    volumes:
      - ./website:/usr/share/nginx/html/
    deploy:
      resources:
        limits:
          cpus: "1.5"
          memory: 2048M
```

(`--rm` has no direct equivalent: `docker compose down` removes the container; `-d` is `docker compose up -d`. Older file formats used `cpus: 1.5` and `mem_limit: 2048m` at service level.)

**Three situations where docker-compose suits better than `docker run`:**

1. **Multi-container applications:** a web server, API, database and cache that must run together, on one shared network, reachable by service name.
2. **Repeatable development and test environments:** the whole stack described in one file in version control, so every developer and the CI pipeline bring up exactly the same environment with one command.
3. **Many or complex settings:** lots of ports, volumes, environment variables, resource limits and start order (`depends_on`), which would make a fragile, unreadable `docker run` command line.

### Question 3.b [6 Marks]

"Don't use docker-compose in production" is a statement that is motivated by hidden assumptions which are not necessarily valid for everybody and propagated by unclear communication. List three assumptions that are behind this recommendation.

### Answer 3.b

1. **"Production means more than one host."** The advice assumes production needs a cluster with failover and scaling across machines, which Compose (single-host) can't provide. Many small production systems genuinely run on one server, where Compose works well.
2. **"Production needs zero-downtime deployments and self-healing."** It assumes rolling updates, health-based rescheduling and automatic recovery are required. Compose only recreates containers and restarts them on the same host; but for some applications brief downtime during a deploy is acceptable.
3. **"Compose files are development configurations."** It assumes the Compose file contains development-only settings (bind-mounted source code, debug ports, plain-text passwords in environment variables, `build:` instead of versioned images). A separate, properly written production Compose file (fixed image tags, secrets, restart policies, resource limits) removes that objection.

(Also accepted: that there's a team able to run an orchestrator such as Kubernetes; that the scale is large enough to need one.)

### Question 3.c [6 Marks]

Explain how the "Union File System" (UFS) works in Docker. Use a diagram to support your answer.

### Answer 3.c

A **union file system** (UnionFS; in modern Docker, overlay2) merges several directories, the layers, into a single view. A Docker image is a stack of **read-only layers**, one for each Dockerfile instruction that changes files. When a container starts, Docker adds a thin **writable container layer** on top, and the union mount presents all the layers as one ordinary file system.

```mermaid
flowchart TB
    view["Merged view the container sees: /bin, /etc, /app ..."]
    view --> rw["Container layer (read-write): changed and new files, whiteouts for deletions"]
    rw --> l3["Layer 3 (read-only): COPY app.py /app"]
    l3 --> l2["Layer 2 (read-only): RUN apt-get install python3"]
    l2 --> l1["Layer 1 (read-only): FROM ubuntu"]
```

- **Reading:** a file is looked up from the top layer down; the first layer that has it wins, so upper layers hide lower ones.
- **Writing (copy-on-write):** changing a file from a read-only layer first **copies it up** into the container layer, and the copy is changed. The image layers are never modified.
- **Deleting:** a "whiteout" file in the container layer hides the file below.
- **Benefits:** layers are shared between images and containers (stored once), containers start instantly (no copying), and unchanged layers are reused by the build cache.
- When the container is removed its writable layer is deleted, which is why persistent data belongs in volumes.

## Question 4 [20 Marks]

### Question 4.a [12 Marks]

The two primary orchestration tools in the container world are Kubernetes and Docker Swarm. Compare and contrast Kubernetes and Docker Swarm in terms of

- Installation and learning curve,
- Application deployment capabilities,
- Availability and scaling,
- Monitoring features,
- Security
- Load balancing.

### Answer 4.a

| Area                                | Kubernetes                                                                                                                                                                                                                                    | Docker Swarm                                                                                                                                                                  |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Installation and learning curve** | Complex: many components (API server, etcd, scheduler, controllers, kubelet), a new CLI (`kubectl`) and many concepts (Pods, Deployments, Services, Ingress). Managed services (EKS, AKS, GKE) or kubeadm/minikube help. Steep learning curve | Built into Docker: `docker swarm init` / `join`. Uses the familiar Docker CLI and Compose file format. Quick to learn                                                         |
| **Application deployment**          | Very rich: Deployments, StatefulSets, DaemonSets, Jobs and CronJobs; rolling updates, rollbacks, canary/blue-green; Helm charts; huge ecosystem and extensibility (custom resources, operators)                                               | Services and stacks from Compose files (`docker stack deploy`); rolling updates with rollback; simpler and less flexible                                                      |
| **Availability and scaling**        | Self-healing (replaces failed Pods, reschedules from failed nodes), multi-master control plane; manual scaling and automatic scaling (Horizontal Pod Autoscaler, Cluster Autoscaler); scales to thousands of nodes                            | Multiple managers with Raft consensus; replaces failed tasks; manual scaling (`docker service scale`) with no built-in autoscaling; fast at deploying, suits smaller clusters |
| **Monitoring**                      | Built-in metrics API (metrics-server), probes, events; integrates with Prometheus and Grafana, ELK/EFK, and the cloud providers' tools                                                                                                        | Basic (`docker service ls/ps/logs`, events); relies on third-party tools (Prometheus, cAdvisor) for real monitoring                                                           |
| **Security**                        | Fine-grained RBAC, namespaces, network policies, Secrets, Pod security standards, service accounts; TLS between components                                                                                                                    | Mutual TLS between nodes by default, encrypted overlay networks option, Docker secrets; no fine-grained RBAC in the open-source version                                       |
| **Load balancing**                  | Services (ClusterIP, NodePort, LoadBalancer) via kube-proxy, plus Ingress controllers for HTTP routing; external load balancers from the cloud                                                                                                | Automatic internal load balancing through DNS and the routing mesh: any node accepts traffic on a published port and forwards it to a replica                                 |

**In short:** Kubernetes is more powerful, extensible and production-proven at large scale, at the cost of complexity; Swarm is simpler and quicker to adopt, suiting smaller teams and workloads.

### Question 4.b [8 Marks]

Using diagrams to support your answer, describe the main components and their purpose in a Kubernetes Master Node and a Kubernetes Worker Node.

### Answer 4.b

```mermaid
flowchart LR
    user["kubectl"] --> api
    subgraph master["Master node (control plane)"]
        api["kube-apiserver"]
        etcd[("etcd")]
        sched["kube-scheduler"]
        cm["kube-controller-manager"]
        ccm["cloud-controller-manager"]
        api <--> etcd
        sched <--> api
        cm <--> api
        ccm <--> api
    end
    subgraph worker["Worker node"]
        kubelet["kubelet"]
        proxy["kube-proxy"]
        runtime["Container runtime (containerd)"]
        pod1["Pod"]
        pod2["Pod"]
        kubelet --> runtime
        runtime --> pod1
        runtime --> pod2
    end
    api <--> kubelet
    proxy -.network rules.-> pod1
```

**Master node components:**

- **kube-apiserver:** the front end of the control plane. Every request (from `kubectl`, the other components and the nodes) goes through its REST API, where it's authenticated, validated and stored.
- **etcd:** a consistent, distributed key-value store holding the entire cluster state and configuration: the single source of truth.
- **kube-scheduler:** watches for new Pods with no node and picks a node for each, based on resource requests, affinity rules, taints and tolerations.
- **kube-controller-manager:** runs the controllers (node, ReplicaSet, Deployment, endpoints, service account) that keep checking the actual state against the desired state and act to correct differences.
- **cloud-controller-manager:** links the cluster to the cloud provider's API for load balancers, volumes and nodes.

**Worker node components:**

- **kubelet:** the agent on each node. It receives Pod specs from the API server, makes the container runtime run them, checks their health (liveness/readiness probes) and reports status back.
- **kube-proxy:** maintains network rules (iptables/IPVS) on the node so traffic to a Service's IP reaches the right Pods, wherever they run.
- **Container runtime:** containerd or CRI-O, which pulls images and runs the containers.
- **Pods:** the application workloads themselves.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
