# SFTW09061-29433 Container Design and Deployment: Winter Examinations 2023/2024: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Jul 10, 2024 - 12:17           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202023-2024%20Sem%201/Winter/SFTW09061-29433%20-%20Container%20Design%20and%20Deployment.pdf>
[p-link]: <../pdf/2023-2024-container-design-and-deployment-sftw09061-paper.pdf>
[q-link]: <2023-2024-container-design-and-deployment-sftw09061-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2023-2024-container-design-and-deployment-sftw09061-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

Explain the primary motivation behind the creation of Docker. Specifically, discuss how Docker facilitates the adoption of microservices architecture and how it helps in reducing resource overhead compared to traditional virtualization methods. What other problems or set of problems was Docker designed to address, and how does it provide solutions to these issues?

### Answer 1.a

**Motivation:** before Docker (2013), getting an application to run the same way on a developer's laptop, the test server and production was hard: different OS versions, library versions and configuration caused "it works on my machine" failures, and the usual isolation tool, the virtual machine, was heavy. Linux already had the building blocks (namespaces, cgroups, union file systems), but they were hard to use. Docker packaged them into a simple tool and a standard, portable image format: build once, run anywhere.

**Microservices:** each service is packaged with its own runtime and libraries as an independent image, so services written in different languages, or needing different versions of the same library, run side by side without conflict. Each one can be built, tested, deployed, scaled and rolled back on its own, and Compose and orchestrators (Swarm, Kubernetes) run the many small services together.

**Lower resource overhead than VMs:**

```mermaid
flowchart LR
    subgraph vm["3 apps on VMs"]
        direction TB
        a1["App + guest OS (1 GB+)"]
        a2["App + guest OS (1 GB+)"]
        a3["App + guest OS (1 GB+)"]
        h["Hypervisor + host"]
        a1 --- h
        a2 --- h
        a3 --- h
    end
    subgraph ct["3 apps in containers"]
        direction TB
        b1["App (MBs)"]
        b2["App (MBs)"]
        b3["App (MBs)"]
        k["Docker engine + one shared kernel"]
        b1 --- k
        b2 --- k
        b3 --- k
    end
```

A container is just an isolated process on the host's kernel, with no guest operating system to boot or hold in memory. It starts in seconds instead of minutes, its image is megabytes instead of gigabytes, image layers are shared, and many more containers than VMs fit on one host.

**Other problems Docker addresses:**

| Problem                                         | Docker's solution                                                                                    |
|-------------------------------------------------|------------------------------------------------------------------------------------------------------|
| Environment inconsistency, dependency conflicts | The image holds the app and all its dependencies; the same image runs everywhere                     |
| Slow, manual, unrepeatable deployments          | Dockerfiles make builds scripted and repeatable; images are versioned (tags) and fit CI/CD pipelines |
| Rolling back a bad release                      | Run the previous image tag                                                                           |
| Distributing software                           | Registries (Docker Hub) to push and pull images                                                      |
| Isolation of applications on one host           | Namespaces (process, network, file system) and cgroups (CPU and memory limits)                       |
| Scaling                                         | Start more identical containers in seconds; orchestrators automate it                                |

### Question 1.b [6 Marks]

Explain the lifecycle of a Docker container from creation to termination. What are the various states a Docker container can be in, and what are the primary commands used to transition between these states? Use a diagram to support your answer.

### Answer 1.b

```mermaid
stateDiagram-v2
    [*] --> Created: docker create
    Created --> Running: docker start
    Running --> Paused: docker pause
    Paused --> Running: docker unpause
    Running --> Exited: docker stop / docker kill / process ends
    Exited --> Running: docker start / docker restart
    Exited --> Deleted: docker rm
    Created --> Deleted: docker rm
    Deleted --> [*]
```

- **Created:** made from the image with `docker create`; the writable layer and settings exist but no process has run.
- **Running:** the main process runs (`docker start`; `docker run` does create and start in one).
- **Paused:** all its processes frozen with `docker pause`, resumed with `docker unpause`.
- **Exited (stopped):** the main process has ended, by itself or through `docker stop` (SIGTERM, then SIGKILL after a grace period) or `docker kill` (SIGKILL straight away). The container and its writable layer still exist, so it can be started again; `docker restart` stops and starts it.
- **Deleted:** removed with `docker rm` (or automatically with `--rm`); its writable layer is gone.

### Question 1.c [4 Marks]

In the context of the docker command below, what will be the state of the container immediately after the command execution and why? How can you confirm the state of the container using Docker commands?

```bash
docker run ubuntu echo "Hello, World!"
```

### Answer 1.c

The container will be in the **Exited** state, with exit code 0.

`docker run ubuntu echo "Hello, World!"` creates a container from `ubuntu` and runs `echo` as its main process instead of the image's default `bash`. `echo` prints `Hello, World!` and finishes immediately. A container only runs as long as its main process, so it stops at once. Without `--rm` it isn't deleted: it stays on the host, stopped.

To confirm:

```bash
docker ps                     # not listed: it isn't running
docker ps -a                  # listed with STATUS "Exited (0) 3 seconds ago"
docker inspect -f '{{.State.Status}} {{.State.ExitCode}}' <container-id>   # exited 0
docker logs <container-id>    # Hello, World!
```

## Question 2 [20 Marks]

### Question 2.a [10 Marks]

What distinguishes volumes from bind mounts in Docker in terms of definition, file location, performance, portability, use cases, ease of backup and recovery, and configuration?".

### Answer 2.a

|                         | Volume                                                                                                                                                        | Bind mount                                                                                                                  |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **Definition**          | Storage created and managed by Docker (`docker volume create`, or named in `-v name:/path`)                                                                   | An existing file or directory on the host mounted into the container                                                        |
| **File location**       | Docker's own area, `/var/lib/docker/volumes/<name>/_data` on Linux; you don't need to know it                                                                 | Any path on the host you choose, e.g. `/home/me/site`                                                                       |
| **Performance**         | Native file system speed; on Docker Desktop (Mac/Windows) much faster because it lives inside the Docker VM                                                   | Native on Linux; slower on Docker Desktop where files cross from the host OS into the VM                                    |
| **Portability**         | Independent of the host's folder structure; works the same on any host, and with volume drivers (NFS, cloud storage)                                          | Tied to a path existing on that particular host, and to its permissions                                                     |
| **Use cases**           | Persistent application data: databases, uploads; sharing data between containers                                                                              | Development (edit source on the host, see it live in the container); injecting config files; reading host files             |
| **Backup and recovery** | Easy with Docker tooling: `docker run --rm -v data:/data -v $(pwd):/backup alpine tar czf /backup/data.tgz /data`; managed with `docker volume ls/inspect/rm` | Back up the host directory with ordinary host tools                                                                         |
| **Configuration**       | `-v mydata:/var/lib/mysql` or `--mount type=volume,source=mydata,target=/var/lib/mysql`; `volumes:` in Compose; created automatically if missing              | `-v /abs/host/path:/container/path` or `--mount type=bind,source=...,target=...`; the host path must exist (with `--mount`) |

Rule of thumb: volumes for data the application owns and must keep; bind mounts when the host's own files need to appear in the container.

### Question 2.b [10 Marks]

Outline in detail the full sequence of actions that will transpire when the following Docker command is executed. Discuss the interaction among the main Docker architectural components, the Docker objects created, the allocation of read-write file system, and network interface creation as part of your response. Explain the significance of the flags used in the command.

```bash
$ docker run -d -p 8080:80 --name webserver nginx
```

### Answer 2.b

`docker run -d -p 8080:80 --name webserver nginx`

```mermaid
sequenceDiagram
    participant U as docker CLI
    participant D as Docker daemon
    participant R as Registry (Docker Hub)
    participant C as containerd / runc
    U->>D: POST /containers/create (image nginx, name webserver, port 8080:80)
    D->>D: Look for nginx:latest locally
    D->>R: Not found: pull nginx:latest
    R-->>D: Image layers
    D->>D: Create container: writable layer on the image layers, config
    D->>D: Network: veth pair on docker0 bridge, IP 172.17.0.x, NAT rule 8080 -> 80
    U->>D: POST /containers/webserver/start
    D->>C: Start the container's process (nginx) in new namespaces and cgroups
    D-->>U: Container ID (CLI returns: detached)
```

1. **Client to daemon:** the `docker` CLI turns the command into REST API calls to the Docker daemon (`dockerd`) over its socket.
2. **Image:** the daemon looks for `nginx:latest` in the local image store. If it isn't there, it pulls it from Docker Hub, downloading only the layers it doesn't already have.
3. **Container object:** the daemon creates a container named `webserver` from the image, with its config (command, environment, ports).
4. **Read-write file system:** the storage driver (overlay2) stacks the image's read-only layers and adds a new, empty read-write layer on top for this container; all its changes go there (copy-on-write).
5. **Network:** with no `--network`, it joins the default `bridge` network: Docker creates a virtual ethernet (veth) pair, one end inside the container's network namespace as `eth0` and the other attached to the `docker0` bridge, gives it an IP address (e.g. `172.17.0.2`), and adds iptables NAT rules forwarding host port 8080 to the container's port 80.
6. **Start:** the daemon hands the container to containerd, and runc creates the namespaces (PID, network, mount, UTS, IPC) and cgroups and starts nginx as PID 1.
7. **Detached:** the CLI prints the container ID and returns; nginx keeps running in the background.

**The flags:**

- `-d` (detached): run in the background and print the container ID, rather than attaching the terminal to its output.
- `-p 8080:80` (publish): map port 8080 on the host to port 80 in the container, so `http://localhost:8080` reaches nginx.
- `--name webserver`: give the container a fixed name to use in later commands (`docker logs webserver`, `docker stop webserver`) and for DNS on user-defined networks, instead of a random one.
- `nginx`: the image (tag `latest` by default).

## Question 3 [20 Marks]

### Question 3.a [6 Marks]

Docker Compose is widely used for defining and running multi-container Docker applications. However, it may not be the ideal solution in certain scenarios. Can you name a disadvantage of Docker Compose and explain a scenario where this disadvantage might impact the deployment of a Dockerized application?

### Answer 3.a

**Disadvantage:** Docker Compose runs a multi-container application on **one host only**. It has no clustering, no automatic failover to another machine, and no automatic scaling across machines; restart policies only restart containers on the same host.

**Scenario:** an online shop runs its web front end, API and database with Compose on a single EC2 instance. During a sale, traffic outgrows what one machine can serve, and Compose can't spread more replicas over extra servers or load-balance across them. Worse, if that one host fails or is rebooted for patching, the whole shop is down until someone brings it back, because nothing reschedules the containers elsewhere. An orchestrator (Kubernetes, Docker Swarm, ECS) would run replicas on several nodes, replace failed ones and roll out updates without downtime.

(Other accepted disadvantages: `depends_on` only orders start-up and doesn't wait for readiness; no built-in rolling updates; secrets in plain environment variables.)

### Question 3.b [8 Marks]

In Docker Compose, there are mechanisms to control the order of service startup and ensure service readiness in multi-container applications. Two such mechanisms are `depends_on` and `WAIT_HOSTS`. Can you describe the differences between these two mechanisms in terms of functionality, configuration, use cases, and implementation? How do they contribute to managing service dependencies and readiness in a Dockerized environment?

### Answer 3.b

```mermaid
sequenceDiagram
    participant C as Compose
    participant DB as db container
    participant APP as app container
    Note over C,APP: depends_on only
    C->>DB: start
    C->>APP: start straight away (db process started, maybe not ready)
    APP--xDB: connect fails if db is still initialising
    Note over C,APP: WAIT_HOSTS
    C->>DB: start
    C->>APP: start
    APP->>APP: /wait polls db:5432 until it accepts TCP connections
    APP->>DB: then starts the application and connects
```

|                    | `depends_on`                                                                                                                                                                               | `WAIT_HOSTS`                                                                                                                                                                                                                                                |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Functionality**  | Built into Compose: controls the **order** containers are started and stopped. By default it only waits for the dependency's container to start, not for the service inside it to be ready | An environment variable read by the `wait` tool (ufoscout/docker-compose-wait) run in the dependent container: it blocks until each listed `host:port` accepts TCP connections, then runs the real command. It checks **readiness** (that the port is open) |
| **Configuration**  | In `compose.yaml`: `depends_on: [db]`, or the long form `depends_on: { db: { condition: service_healthy } }` with a `healthcheck` on `db`                                                  | Add the `wait` binary to the image, set `WAIT_HOSTS: db:5432` (plus optional `WAIT_HOSTS_TIMEOUT`, `WAIT_SLEEP_INTERVAL`), and start with `command: sh -c "/wait && node server.js"`                                                                        |
| **Use cases**      | Simple start ordering; with `service_healthy`, real readiness on Compose v2                                                                                                                | Apps that crash if the database or broker isn't listening yet; older Compose versions without health conditions; waiting for services outside Compose                                                                                                       |
| **Implementation** | Done by the Compose orchestrator itself, outside the containers                                                                                                                            | Done inside the container by a small script/binary before the application starts                                                                                                                                                                            |

```yaml
services:
  app:
    build: .
    depends_on:
      - db
    environment:
      WAIT_HOSTS: db:5432
      WAIT_HOSTS_TIMEOUT: 60
    command: sh -c "/wait && npm start"
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: secret
```

**Contribution:** `depends_on` makes sure the dependency is started first (and stopped last); `WAIT_HOSTS` (or a health check condition) makes sure it's actually accepting connections before the dependent application starts. Used together they stop the start-up race where an app crashes because its database isn't ready. Applications should still retry connections, since a dependency can restart later.

### Question 3.c [6 Marks]

You are the cloud architect for a company that hosts a high-traffic e-commerce website on AWS. The website experiences significant variations in traffic, with substantial increases during holiday sales. To ensure that the application remains responsive during high traffic periods while keeping costs low during off-peak times, you decide to implement a solution for dynamically adjusting the number of EC2 instances based on the current load.

Describe the steps to set up a mechanism to automatically adjust the number of EC2 instances according to the varying traffic load.

### Answer 3.c

Use an **EC2 Auto Scaling Group behind an Elastic Load Balancer**:

```mermaid
flowchart LR
    users["Customers"] --> alb["Application Load Balancer<br/>(across 2-3 AZs)"]
    alb --> tg["Target group"]
    tg --> e1["EC2"]
    tg --> e2["EC2"]
    tg -.-> e3["EC2 (added during sales)"]
    subgraph asg["Auto Scaling Group: min 2, desired 2, max 10"]
        e1
        e2
        e3
    end
    cw["CloudWatch metrics and alarms"] -->|target tracking: 50% CPU| asg
    lt["Launch template"] --> asg
```

1. **Create an AMI / launch template:** an AMI with the website installed (or a user-data script that installs and starts it), the instance type, security group, key pair and IAM role. Every new instance is built from this.
2. **Create an Application Load Balancer** across at least two availability zones, with a target group and a health check (e.g. `HTTP /health`).
3. **Create the Auto Scaling Group** from the launch template, in the same subnets, attached to the target group. Set minimum (e.g. 2, for availability), desired (2) and maximum (e.g. 10, to cap cost) capacity. Turn on ELB health checks, so unhealthy instances are replaced.
4. **Add scaling policies:** a **target tracking** policy (keep average CPU at 50%, or ALB request count per target at a set value) scales out when traffic rises and in when it falls; CloudWatch alarms drive it. Add **scheduled scaling** to raise capacity before known holiday sales, and optionally predictive scaling.
5. **Set cooldown / instance warm-up** so new instances can start before more are added.
6. **Test and monitor:** load-test to check scale-out and scale-in, and watch CloudWatch metrics and the group's activity history; set notifications (SNS) for scaling events.

Result: during sales the group adds instances and the load balancer spreads traffic over them; off-peak it removes them, so the site stays responsive while you only pay for what's needed.

## Question 4 [20 Marks]

### Question 4.a [6 Marks]

You are a newly appointed Lead DevOps Engineer at a tech company that is transitioning to a microservices architecture using Kubernetes. Your team is new to Kubernetes, and you are tasked with explaining some core Kubernetes concepts to them.

#### Question 4.a.1

Describe the role of a Pod in Kubernetes and explain how it differs from a container.

#### Answer 4.a.1

A **Pod** is the smallest unit Kubernetes deploys and manages: a wrapper around **one or more containers** that are always scheduled together on the same node and share a network namespace (one IP address; they talk over `localhost`) and storage volumes.

How it differs from a container: a container is one isolated process from one image; a Pod is the Kubernetes-level object around it, adding a shared IP, volumes, restart policy, health probes and resource limits, and it can group tightly coupled containers (an app plus a logging or proxy sidecar). Pods are short-lived and disposable: Kubernetes replaces failed Pods with new ones (with new IPs) rather than repairing them, so they're normally managed by a Deployment.

#### Question 4.a.2

Explain what a Service is in Kubernetes, and how it helps in managing network communication within and outside the Kubernetes cluster.

#### Answer 4.a.2

A **Service** gives a set of Pods, chosen by a label selector, **one stable IP address and DNS name**, and load-balances traffic across them. Pods come and go with changing IPs; the Service doesn't, so other parts of the application just call `http://orders` and always reach a healthy Pod.

| Type                  | Reachable from                                            | Use                                            |
|-----------------------|-----------------------------------------------------------|------------------------------------------------|
| `ClusterIP` (default) | Inside the cluster only                                   | Service-to-service communication               |
| `NodePort`            | Outside, on every node's IP at a fixed port (30000-32767) | Simple external access, testing                |
| `LoadBalancer`        | Outside, through a cloud load balancer with a public IP   | Exposing an application in the cloud           |
| `ExternalName`        | A DNS alias for an external service                       | Reaching an outside database by a cluster name |

Inside the cluster, kube-proxy and CoreDNS make the name resolve and route to the Pods; for outside access, NodePort/LoadBalancer (or an Ingress in front of ClusterIP Services) bring traffic in.

#### Question 4.a.3

Describe the purpose of ConfigMaps in Kubernetes and provide an example of how they can be used to manage configuration data in a Kubernetes cluster.

#### Answer 4.a.3

A **ConfigMap** stores non-confidential configuration as key-value pairs or whole files, separately from the container image, so the same image can run in development, test and production with different settings, and settings change without rebuilding. (Passwords go in a Secret.)

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: shop-config
data:
  LOG_LEVEL: "info"
  DB_HOST: "postgres"
  app.properties: |
    feature.newCheckout=true
    cache.ttl=300
---
apiVersion: v1
kind: Pod
metadata:
  name: shop
spec:
  containers:
    - name: shop
      image: shop/api:1.4
      envFrom:
        - configMapRef:
            name: shop-config        # LOG_LEVEL and DB_HOST become environment variables
      volumeMounts:
        - name: config
          mountPath: /etc/shop       # app.properties appears as /etc/shop/app.properties
  volumes:
    - name: config
      configMap:
        name: shop-config
```

### Question 4.b [2 Marks]

In Kubernetes, how would you design a Pod manifest for an application that requires a Redis cache and a PostgreSQL database, ensuring they share the same network namespace?

### Answer 4.b

Put all three containers in **one Pod**: the containers of a Pod share its network namespace, so the application reaches Redis at `localhost:6379` and PostgreSQL at `localhost:5432`.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: app-with-cache-and-db
  labels:
    app: shop
spec:
  containers:
    - name: app
      image: shop/app:1.0
      env:
        - name: REDIS_URL
          value: redis://localhost:6379
        - name: DATABASE_URL
          value: postgres://postgres:secret@localhost:5432/shop
    - name: redis
      image: redis:7
      ports:
        - containerPort: 6379
    - name: postgres
      image: postgres:16
      env:
        - name: POSTGRES_PASSWORD
          value: secret          # use a Secret in practice
      ports:
        - containerPort: 5432
      volumeMounts:
        - name: pgdata
          mountPath: /var/lib/postgresql/data
  volumes:
    - name: pgdata
      persistentVolumeClaim:
        claimName: pgdata
```

Note: this meets the requirement, but in production the database would normally be its own StatefulSet with a Service, so it can be scaled and kept independently of the app.

### Question 4.c [2 Marks]

Describe a scenario where you would use a Blue-Green deployment strategy over a Rolling update in Kubernetes. How would you implement it?

### Answer 4.c

**Scenario:** a release with a database schema change or a major API change, where old and new versions mustn't run side by side and an instant rollback is needed (for example a payment service during peak trading). A rolling update mixes v1 and v2 Pods for a while; blue-green switches all traffic at once and can switch back at once.

**Implementation:** run two Deployments, `app-blue` (v1, live) and `app-green` (v2), with labels `version: blue` / `version: green`. The Service selects the live one. Test green directly, then change the Service's selector to `version: green` (`kubectl patch service app -p '{"spec":{"selector":{"app":"app","version":"green"}}}'`). If something is wrong, patch it back to blue; once happy, delete or scale down blue.

### Question 4.d [2 Marks]

Explain how you would set up a service to expose a set of replicas of a Pod to network traffic in a Kubernetes cluster. What types of services would you consider and why?

### Answer 4.d

Run the Pods as a **Deployment** with several replicas and a label, and put a **Service** in front of them that selects that label:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
        - name: web
          image: nginx:1.27
          ports:
            - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  type: LoadBalancer
  selector:
    app: web
  ports:
    - port: 80
      targetPort: 80
```

**Which type:** `ClusterIP` if only other services in the cluster call it; `NodePort` for simple external access or on-premises/testing; `LoadBalancer` in a cloud to get an external load balancer and public IP; or several `ClusterIP` services behind one **Ingress** for HTTP routing by host and path with TLS, which is cheaper than one load balancer per service.

### Question 4.e [8 Marks]

You are the head of operations for a growing startup that has been utilizing standalone Docker containers to handle its workloads. As the company grows, so does the complexity and scale of its operations. You have identified a need to ensure high availability, efficient orchestration, and seamless scaling of your applications.

#### Question 4.e.1

Explain why Docker Swarm might be a suitable choice for transitioning from standalone Docker containers to a more orchestrated environment.

#### Answer 4.e.1

- **Built into Docker:** the team already knows Docker and Compose. `docker swarm init` on one machine and `docker swarm join` on the others makes a cluster in minutes, with no new tools to install.
- **Same file format:** existing Compose files deploy to the cluster with `docker stack deploy -c docker-compose.yml app`, adding a `deploy:` section for replicas and update policy.
- **Gentle learning curve and low overhead:** far fewer concepts and moving parts than Kubernetes, which suits a growing startup without a dedicated platform team, while still giving clustering, scaling and failover.

#### Question 4.e.2

Describe the key features of Docker Swarm that would address the challenges of high availability, orchestration, and scaling in your operations.

#### Answer 4.e.2

```mermaid
flowchart TB
    subgraph managers["Manager nodes (Raft consensus, 3 for HA)"]
        m1["Manager (leader)"]
        m2["Manager"]
        m3["Manager"]
    end
    subgraph workers["Worker nodes"]
        w1["Worker: web.1, api.1"]
        w2["Worker: web.2, api.2"]
        w3["Worker: web.3"]
    end
    m1 --> w1
    m1 --> w2
    m1 --> w3
    lb["Routing mesh: any node :80"] --> w1
    lb --> w2
    lb --> w3
```

| Challenge             | Swarm feature                                                                                                                                                                                                                                                                                   |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **High availability** | Several manager nodes keep the cluster state with Raft consensus (3 managers survive 1 failure); if a node fails, its tasks are rescheduled on healthy nodes; services declare a desired replica count that Swarm keeps up (self-healing)                                                       |
| **Orchestration**     | Declarative services and stacks; the scheduler places tasks across nodes with constraints and placement preferences; rolling updates with `update_config` (parallelism, delay) and automatic rollback; built-in secrets and configs; overlay networks spanning hosts; service discovery by name |
| **Scaling**           | `docker service scale web=10` or `replicas:` in the stack file; the routing mesh and built-in load balancing spread requests from any node's published port to all replicas                                                                                                                     |

#### Question 4.e.3

Provide an example scenario where Docker Swarm would significantly improve the operational efficiency and reliability of your company's applications as compared to using standalone Docker containers.

#### Answer 4.e.3

**Scenario:** the startup's web shop runs as standalone containers on one server. A hardware fault takes the server down on a Friday night, and the site is offline until an engineer rebuilds it by hand; during a promotion the single server can't keep up either.

With **Docker Swarm** on three nodes, the stack (`web` with 6 replicas, `api` with 4, `redis`) is deployed with one command. When a node fails, Swarm restarts its containers on the other two automatically and the routing mesh keeps sending traffic to the surviving replicas, so customers see no outage. For the promotion, `docker service scale web=12` adds capacity in seconds; new releases go out as rolling updates with automatic rollback, with no downtime and no manual steps. The result is higher availability and much less manual operations work than looking after individual containers.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

The page footers of this paper say "Winter Examinations 2022/2023"; its front page says 2023/2024.
