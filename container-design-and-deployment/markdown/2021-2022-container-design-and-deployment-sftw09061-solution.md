# SFTW09061-29433 Container Design and Deployment: Winter Examinations 2021/2022: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Aug 16, 2022 - 14:06           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/Postgraduate%20Certificate%20in%20Cloud%20Native%20Computing/Postgraduate%20Certificate%20in%20Cloud%20Native%20Computing%202021-2022/SFTW09061-29433%20-%20Container%20Design%20and%20Deployment.pdf>
[p-link]: <../pdf/2021-2022-container-design-and-deployment-sftw09061-paper.pdf>
[q-link]: <2021-2022-container-design-and-deployment-sftw09061-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2021-2022-container-design-and-deployment-sftw09061-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2.5 Hours

**Instructions:** Answer 5 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

#### Question 1.a.1

What is Hypervisor?

#### Answer 1.a.1

A **hypervisor** (virtual machine monitor, VMM) is a layer of software, firmware or hardware that creates and runs **virtual machines**. It abstracts the physical CPU, memory, storage and network and shares them among several VMs, each running its own guest operating system, keeping them isolated from each other.

#### Question 1.a.2

Name and explain the types of hypervisors with a neat diagram.

#### Answer 1.a.2

```mermaid
flowchart TB
    subgraph t1["Type 1: bare-metal (native)"]
        direction TB
        a1["VM 1<br/>apps + guest OS"] --- h1["Hypervisor"]
        a2["VM 2<br/>apps + guest OS"] --- h1
        h1 --- hw1["Hardware"]
    end
    subgraph t2["Type 2: hosted"]
        direction TB
        b1["VM 1<br/>apps + guest OS"] --- h2["Hypervisor (application)"]
        b2["VM 2<br/>apps + guest OS"] --- h2
        h2 --- hos["Host OS"]
        hos --- hw2["Hardware"]
    end
```

- **Type 1, bare-metal (native):** runs directly on the physical hardware, with no host OS underneath. It controls the hardware itself, so it's efficient, secure and used in data centres and clouds. Examples: VMware ESXi, Microsoft Hyper-V, Xen, KVM.
- **Type 2, hosted:** runs as an application on top of an ordinary operating system (Windows, macOS, Linux), which handles the hardware. Easier to install and use, but slower, because requests pass through the host OS. Used on desktops for development and testing. Examples: Oracle VirtualBox, VMware Workstation, Parallels.

### Question 1.b [10 Marks]

#### Question 1.b.1

What are the default networks available for the docker services on a system with a new Docker installation?

#### Answer 1.b.1

A new Docker installation creates three networks:

| Name     | Driver |                                    |
|----------|--------|------------------------------------|
| `bridge` | bridge | The default network for containers |
| `host`   | host   | Shares the host's network stack    |
| `none`   | null   | No networking                      |

#### Question 1.b.2

Which command will you execute to find these?

#### Answer 1.b.2

```bash
docker network ls
```

```text
NETWORK ID     NAME      DRIVER    SCOPE
7b369448dccb   bridge    bridge    local
a1c0c6d3b2d1   host      host      local
e4e2d3f5a6b7   none      null      local
```

`docker network inspect bridge` shows the details of one, such as its subnet and attached containers.

#### Question 1.b.3

Draw a neat diagram and write a short description for each network

#### Answer 1.b.3

```mermaid
flowchart TB
    subgraph host["Docker host"]
        subgraph br["bridge network (docker0, 172.17.0.0/16)"]
            c1["Container A<br/>eth0 172.17.0.2"]
            c2["Container B<br/>eth0 172.17.0.3"]
        end
        c3["Container C (--network host)<br/>uses the host's interfaces directly"]
        c4["Container D (--network none)<br/>loopback only"]
        heth["Host eth0"]
        br -->|NAT| heth
        c3 --- heth
    end
    heth --- internet["Outside network"]
```

- **`bridge`:** a private internal network on the host (the `docker0` bridge). Every container started without `--network` joins it and gets its own IP (e.g. `172.17.0.2`). Containers on it can reach each other by IP and reach the outside through NAT; to be reachable from outside, a port must be published (`-p 8080:80`). (User-defined bridge networks also give name-based DNS between containers.)
- **`host`:** removes network isolation: the container uses the host's network stack directly, so a service on port 80 in the container is on port 80 of the host. No NAT, so best performance, but no port isolation and possible port clashes.
- **`none`:** the container has only a loopback interface and no external networking: complete network isolation, for batch jobs or security-sensitive work.

## Question 2 [20 Marks]

### Question 2.a [10 Marks]

#### Question 2.a.1

What is a Dockerfile?

#### Answer 2.a.1

A **Dockerfile** is a plain-text file of instructions that Docker reads, in order, to build an image automatically with `docker build`. Each instruction (`FROM`, `RUN`, `COPY`, `CMD`...) describes one step, such as choosing a base image, installing software or copying in the application, and most instructions add a layer to the image. It makes image builds scripted, repeatable and version-controlled.

#### Question 2.a.2

Give an example of a Dockerfile to create an image with at least 4 layers (instructions)

#### Answer 2.a.2

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

This builds an image with the base image's layers plus layers from `WORKDIR`, `COPY requirements.txt`, `RUN pip install` and `COPY . .`.

#### Question 2.a.3

Write a short description for each instruction.

#### Answer 2.a.3

| Instruction                                          | Description                                                                                        |
|------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| `FROM python:3.11-slim`                              | The base image to build on: a slim Debian with Python 3.11. Must be the first instruction          |
| `WORKDIR /app`                                       | Creates `/app` and makes it the working directory for the following instructions and the container |
| `COPY requirements.txt .`                            | Copies the dependency list from the build context into the image (its own layer, for caching)      |
| `RUN pip install --no-cache-dir -r requirements.txt` | Runs a command at build time, installing the Python packages into a new layer                      |
| `COPY . .`                                           | Copies the application source code into `/app`                                                     |
| `EXPOSE 5000`                                        | Documents the port the application listens on (metadata; publishing still needs `-p`)              |
| `CMD ["python", "app.py"]`                           | The default command run when a container starts from the image                                     |

### Question 2.b [10 Marks]

#### Question 2.b.1

What is a Docker Container?

#### Answer 2.b.1

A **Docker container** is a runnable instance of a Docker image: an isolated process (or group of processes) on the host, with its own file system (the image's read-only layers plus a writable layer), network interface and process space, created with Linux namespaces and resource-limited with cgroups. It shares the host's kernel, so it is light and starts in seconds. Containers can be created, started, stopped, moved and deleted, and many can run from one image.

#### Question 2.b.2

What are the lifecycle stages of a Docker Container?

#### Answer 2.b.2

```mermaid
stateDiagram-v2
    [*] --> Created: docker create
    Created --> Running: docker start
    Running --> Paused: docker pause
    Paused --> Running: docker unpause
    Running --> Stopped: docker stop / kill / process exits
    Stopped --> Running: docker start / docker restart
    Stopped --> Deleted: docker rm
    Created --> Deleted: docker rm
    Deleted --> [*]
```

1. **Created:** `docker create` makes the container from an image, but doesn't start it.
2. **Running:** `docker start` (or `docker run`, which creates and starts) runs its main process.
3. **Paused:** `docker pause` freezes all its processes; `docker unpause` resumes them.
4. **Stopped (exited):** `docker stop` (graceful SIGTERM, then SIGKILL), `docker kill`, or the main process finishing. It can be started again; `docker restart` stops and starts.
5. **Deleted (dead/removed):** `docker rm` removes the stopped container and its writable layer.

## Question 3 [20 Marks]

### Question 3.a [10 Marks]

#### Question 3.a.1

What is container orchestration?

#### Answer 3.a.1

**Container orchestration** is the automated management of containers across a cluster of machines throughout their lifecycle: deployment, placement on hosts (scheduling), networking, scaling, health monitoring, recovery from failures, updates and rollbacks. Tools include Kubernetes, Docker Swarm, Amazon ECS and Nomad. You declare the desired state (for example 5 replicas of this image) and the orchestrator keeps it that way.

#### Question 3.a.2

Give at least four reasons why it should be used.

#### Answer 3.a.2

1. **Automated deployment and scheduling:** containers are placed on suitable hosts automatically, based on available resources, instead of being started by hand on each server.
2. **Scaling:** replicas are added or removed easily, or automatically with load.
3. **High availability and self-healing:** failed containers are restarted and those on failed nodes are rescheduled elsewhere, keeping the desired number running.
4. **Service discovery and load balancing:** services get stable names and traffic is spread across healthy replicas.
5. **Rolling updates and rollbacks:** new versions are deployed with no downtime and rolled back if they fail.
6. **Efficient resource use:** containers are packed onto hosts according to their CPU and memory requests, reducing the number of machines needed.

### Question 3.b [10 Marks]

#### Question 3.b.1

What is ssh server?

#### Answer 3.b.1

An **SSH server** (such as OpenSSH's `sshd`) is a program that listens, by default on TCP port 22, for Secure Shell connections. It authenticates clients (by password or public key) and gives them an encrypted remote terminal session, remote command execution and file transfer (`scp`/`sftp`) on that machine.

#### Question 3.b.2

How can I run a ssh-server and ssh-client as docker containers? Explain the steps with an example.

#### Answer 3.b.2

Steps: create a user-defined network, run an SSH server container on it, then run an SSH client container on the same network and connect to the server by its container name.

```mermaid
flowchart LR
    subgraph net["Network: ssh-net"]
        client["ssh-client container<br/>ssh root@ssh-server"] -->|TCP 22| server["ssh-server container<br/>sshd"]
    end
```

1. **Build an SSH server image:**

   ```dockerfile
   FROM ubuntu:22.04
   RUN apt-get update && apt-get install -y openssh-server \
       && mkdir /var/run/sshd \
       && echo 'root:password' | chpasswd \
       && sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin yes/' /etc/ssh/sshd_config
   EXPOSE 22
   CMD ["/usr/sbin/sshd", "-D"]
   ```

   ```bash
   docker build -t ssh-server-img .
   ```

2. **Create a network** so the containers can find each other by name:

   ```bash
   docker network create ssh-net
   ```

3. **Run the server** (also publishing port 22 as 2222 on the host, optional):

   ```bash
   docker run -d --name ssh-server --network ssh-net -p 2222:22 ssh-server-img
   ```

4. **Run a client container** on the same network and connect:

   ```bash
   docker run -it --rm --name ssh-client --network ssh-net alpine sh
   / # apk add --no-cache openssh-client
   / # ssh root@ssh-server
   root@ssh-server's password: password
   root@a1b2c3d4:~#
   ```

From the host, `ssh -p 2222 root@localhost` reaches the same server. In practice use key-based authentication instead of a password, and avoid root login.

## Question 4 [20 Marks]

### Question 4.a [10 Marks]

#### Question 4.a.1

What are the various Kubernetes related services running on nodes?

#### Answer 4.a.1

**Worker nodes** run three services:

- **kubelet**
- **kube-proxy**
- **container runtime** (containerd, CRI-O, or Docker in older clusters)

The **master (control plane) node** runs the control-plane services: **kube-apiserver**, **etcd**, **kube-scheduler** and **kube-controller-manager** (plus **cloud-controller-manager** in a cloud).

#### Question 4.a.2

What is the role of each service?

#### Answer 4.a.2

| Service                     | Where      | Role                                                                                                                                                                                |
|-----------------------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **kubelet**                 | Every node | The node agent: takes the Pod specs assigned to its node from the API server, gets the container runtime to start them, runs the health probes and reports node and Pod status back |
| **kube-proxy**              | Every node | Maintains the network rules (iptables/IPVS) that send traffic for a Service to its Pods, giving load balancing and service discovery                                                |
| **Container runtime**       | Every node | Pulls images and runs the containers                                                                                                                                                |
| **kube-apiserver**          | Master     | Front end of the control plane: the REST API that every component and `kubectl` uses                                                                                                |
| **etcd**                    | Master     | Key-value store holding all the cluster's state                                                                                                                                     |
| **kube-scheduler**          | Master     | Picks a node for each new Pod                                                                                                                                                       |
| **kube-controller-manager** | Master     | Runs the controllers that keep the actual state matching the desired state (replicas, nodes, endpoints)                                                                             |

### Question 4.b [10 Marks]

What are the main differences between the Docker Swarm and Kubernetes? List at least 5 differences.

### Answer 4.b

|                             | Docker Swarm                                               | Kubernetes                                                                                          |
|-----------------------------|------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| **Installation and setup**  | Built into Docker; `docker swarm init` and `join`, minutes | Many components to install and configure (kubeadm, or a managed service)                            |
| **Learning curve**          | Gentle: Docker CLI and Compose files                       | Steep: new concepts (Pods, Deployments, Services, Ingress) and `kubectl`                            |
| **Scaling**                 | Manual (`docker service scale`), no built-in autoscaling   | Manual plus automatic (Horizontal Pod Autoscaler, Cluster Autoscaler)                               |
| **Load balancing**          | Automatic, built-in routing mesh                           | Services and kube-proxy internally; Ingress or cloud load balancers externally (more configuration) |
| **Unit of deployment**      | Service / task (a container)                               | Pod (one or more containers)                                                                        |
| **Monitoring and logging**  | Basic built-in; third-party tools needed                   | Rich ecosystem (metrics-server, Prometheus, Grafana, EFK)                                           |
| **Ecosystem and community** | Smaller, less active                                       | Very large: the industry standard, supported by every cloud                                         |
| **Features**                | Simpler feature set                                        | Rich: StatefulSets, DaemonSets, Jobs, RBAC, network policies, custom resources, Helm                |
| **Cluster size**            | Small to medium                                            | Very large clusters (thousands of nodes)                                                            |

## Question 5 [20 Marks]

### Question 5.a [10 Marks]

#### Question 5.a.1

What is a replica set and replication controller in Kubernetes?

#### Answer 5.a.1

Both keep a specified number of identical Pod replicas running: if a Pod dies or a node fails, they create a replacement; if there are too many, they delete some.

- A **ReplicationController** is the original Kubernetes object for this. It selects the Pods it manages with **equality-based** selectors only (`app = web`).
- A **ReplicaSet** is its newer replacement (apps/v1). It does the same job but supports **set-based** selectors (`matchExpressions` with `In`, `NotIn`, `Exists`). ReplicaSets are normally created and managed for you by a **Deployment**.

```yaml
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: web
spec:
  replicas: 3
  selector:
    matchExpressions:
      - key: tier
        operator: In
        values: [frontend, web]
  template:
    metadata:
      labels:
        tier: web
    spec:
      containers:
        - name: nginx
          image: nginx:1.27
```

#### Question 5.a.2

How do they differ from each other?

#### Answer 5.a.2

|                 | ReplicationController                                   | ReplicaSet                                                                       |
|-----------------|---------------------------------------------------------|----------------------------------------------------------------------------------|
| API             | `v1` (legacy)                                           | `apps/v1` (current)                                                              |
| Selector        | Equality-based only (`app: web`)                        | Set-based too (`In`, `NotIn`, `Exists`) via `matchLabels` / `matchExpressions`   |
| Rolling updates | Used to be done with `kubectl rolling-update` (removed) | Done by a Deployment, which creates a new ReplicaSet and scales the old one down |
| Use today       | Deprecated: don't use                                   | Used through Deployments rather than directly                                    |

### Question 5.b [10 Marks]

List some important `kubectl` commands (at least 5) and briefly describe each command

### Answer 5.b

| Command                                                           | What it does                                                                                          |
|-------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| `kubectl get pods` (`-o wide`, `-A`, `-n <ns>`)                   | Lists resources (Pods here; also `nodes`, `deployments`, `services`) and their status                 |
| `kubectl describe pod <name>`                                     | Detailed information about a resource, including its events, useful for finding why a Pod won't start |
| `kubectl apply -f deployment.yaml`                                | Creates or updates the resources defined in a manifest (declarative)                                  |
| `kubectl delete -f deployment.yaml` / `kubectl delete pod <name>` | Deletes resources                                                                                     |
| `kubectl logs <pod> [-c container] [-f]`                          | Shows (or follows) a container's logs                                                                 |
| `kubectl exec -it <pod> -- /bin/sh`                               | Runs a command, e.g. a shell, inside a container                                                      |
| `kubectl scale deployment web --replicas=5`                       | Changes the number of replicas                                                                        |
| `kubectl rollout status/undo deployment/web`                      | Watches a rolling update, or rolls back to the previous version                                       |
| `kubectl port-forward pod/<name> 8080:80`                         | Forwards a local port to a Pod, for testing                                                           |
| `kubectl get nodes`                                               | Lists the cluster's nodes and whether they're Ready                                                   |

## Question 6 [20 Marks]

### Question 6.a [10 Marks]

Explain Kubernetes architecture with a neat diagram.

### Answer 6.a

```mermaid
flowchart LR
    user["kubectl / UI / CI"] --> api
    subgraph master["Master node (control plane)"]
        api["kube-apiserver"]
        etcd[("etcd")]
        sched["kube-scheduler"]
        cm["kube-controller-manager"]
        api <--> etcd
        sched <--> api
        cm <--> api
    end
    subgraph w1["Worker node 1"]
        k1["kubelet"]
        p1["kube-proxy"]
        r1["container runtime"]
        pod1["Pod"]
        pod2["Pod"]
        k1 --> r1
        r1 --> pod1
        r1 --> pod2
    end
    subgraph w2["Worker node 2"]
        k2["kubelet"]
        p2["kube-proxy"]
        r2["container runtime"]
        pod3["Pod"]
        k2 --> r2 --> pod3
    end
    api <--> k1
    api <--> k2
```

Kubernetes is a cluster of **master (control plane)** nodes that manage it, and **worker** nodes that run the applications in Pods.

**Control plane:**

- **kube-apiserver:** the central management point; exposes the Kubernetes API and is the only component that talks to etcd.
- **etcd:** a distributed key-value store of the cluster's configuration and state.
- **kube-scheduler:** assigns new Pods to nodes based on resources and constraints.
- **kube-controller-manager:** control loops (node, replication, endpoints, service account controllers) that drive the actual state towards the desired state.
- **cloud-controller-manager:** integrates with the cloud provider (load balancers, volumes, nodes).

**Worker nodes:**

- **kubelet:** makes sure the containers described in the node's Pod specs are running and healthy, and reports to the API server.
- **kube-proxy:** network proxy and load balancer that implements Services on each node.
- **Container runtime:** runs the containers (containerd, CRI-O).
- **Pods:** the smallest deployable unit, one or more containers sharing a network and storage.

**Flow:** `kubectl apply` sends the desired state to the API server, which stores it in etcd; the scheduler picks nodes for the new Pods; the kubelets on those nodes start the containers; controllers keep watching and correct any differences.

### Question 6.b [10 Marks]

How POD to POD communication works? Explain with the help of suitable examples.

### Answer 6.b

Kubernetes networking has three rules: **every Pod gets its own IP address**, every Pod can reach **every other Pod directly by IP, on any node, without NAT**, and containers in the same Pod share that IP and reach each other on `localhost`. A CNI plugin (Calico, Flannel, Cilium, Weave) implements this.

```mermaid
flowchart LR
    subgraph n1["Node 1 (Pod CIDR 10.244.1.0/24)"]
        pa["Pod A 10.244.1.5<br/>app + sidecar share localhost"]
        pb["Pod B 10.244.1.6"]
        br1["cni0 bridge"]
        pa --- br1
        pb --- br1
    end
    subgraph n2["Node 2 (Pod CIDR 10.244.2.0/24)"]
        pc["Pod C 10.244.2.7"]
        br2["cni0 bridge"]
        pc --- br2
    end
    br1 <-->|CNI overlay / routing| br2
    svc["Service backend: ClusterIP 10.96.0.20"] -.kube-proxy.-> pc
    pa -->|"http://backend"| svc
```

1. **Containers in the same Pod:** share one network namespace, so the app talks to its sidecar on `localhost:port`. Example: an app container calling a logging agent at `localhost:24224`.
2. **Pods on the same node:** each Pod's virtual ethernet (veth) pair connects it to the node's bridge (`cni0`); packets go across the bridge directly. Example: Pod A (`10.244.1.5`) calls Pod B at `10.244.1.6:8080`.
3. **Pods on different nodes:** each node has its own Pod subnet; the CNI plugin routes the traffic between nodes (with routes, or by encapsulating it in an overlay such as VXLAN), and the destination node delivers it to the Pod. Example: Pod A reaches Pod C at `10.244.2.7` with no NAT.
4. **Through a Service (the normal way):** because Pod IPs change when Pods are replaced, Pods call a **Service** by its DNS name. CoreDNS resolves `backend.default.svc.cluster.local` to the Service's ClusterIP, and kube-proxy forwards the traffic to one of the healthy backend Pods. Example:

   ```bash
   kubectl run test --rm -it --image=busybox -- wget -qO- http://backend:8080
   ```

**NetworkPolicies** can then restrict which Pods may talk to which.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
