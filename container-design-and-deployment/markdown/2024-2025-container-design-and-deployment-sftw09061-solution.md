# SFTW09061-29433 Container Design and Deployment: Winter Examinations 2024/2025: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Jul 3, 2025 - 10:36            |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202024-2025%20Sem%201/Winter/SFTW09061-29433%20-%20Container%20Design%20and%20Deployment.pdf>
[p-link]: <../pdf/2024-2025-container-design-and-deployment-sftw09061-paper.pdf>
[q-link]: <2024-2025-container-design-and-deployment-sftw09061-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2024-2025-container-design-and-deployment-sftw09061-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [4 Marks]

**Platform as a Service (PaaS)** is a cloud service category where providers offer a platform that includes operating systems, development frameworks, and databases, enabling developers to build, test, and deploy applications without managing the underlying infrastructure. Examples include AWS Elastic Beanstalk and Google App Engine. Briefly describe four other cloud service models or categories, and for each, provide an example of a service offered by a major cloud provider.

### Answer 1.a

```mermaid
flowchart TB
    saas["SaaS: the finished application"] --> faas["FaaS / serverless: just your functions"]
    faas --> caas["CaaS: your containers"]
    caas --> paas["PaaS: your code (given)"]
    paas --> iaas["IaaS: your VMs, OS and up"]
```

| Model                                         | What the provider manages / what you manage                                                             | Example service                                                      |
|-----------------------------------------------|---------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| **Infrastructure as a Service (IaaS)**        | Provider runs the hardware, network and virtualisation; you manage the VM's OS, runtime and application | Amazon EC2, Azure Virtual Machines                                   |
| **Software as a Service (SaaS)**              | Provider runs the whole application; you just use it (and your data)                                    | Microsoft 365, Google Workspace, Salesforce                          |
| **Containers as a Service (CaaS)**            | Provider runs the container platform / orchestrator; you supply container images                        | Amazon ECS / EKS, Azure Kubernetes Service, Google Kubernetes Engine |
| **Function as a Service (FaaS) / serverless** | You upload functions that run on events; the provider handles servers and scaling, billing per call     | AWS Lambda, Azure Functions, Google Cloud Functions                  |

Also accepted: Database as a Service (Amazon RDS), Storage as a Service (Amazon S3).

### Question 1.b [4 Marks]

In a scenario where you are running several microservices that need to communicate with each other, provide at least four reasons why using a **Service Mesh** could enhance your microservices architecture.

### Answer 1.b

A **service mesh** (Istio, Linkerd) adds a sidecar proxy beside every microservice; all traffic between services goes through the proxies, which a control plane configures.

```mermaid
flowchart LR
    subgraph podA["Pod: orders"]
        a["orders"] <--> pa["sidecar proxy"]
    end
    subgraph podB["Pod: payments"]
        pb["sidecar proxy"] <--> b["payments"]
    end
    pa <-->|mTLS| pb
    cp["Mesh control plane (Istio / Linkerd)"] -.config, certs.-> pa
    cp -.-> pb
```

1. **Security:** automatic mutual TLS encrypts and authenticates every service-to-service call, with access policies saying which service may call which, without changing application code.
2. **Reliability:** retries, timeouts and circuit breaking are applied in the proxy, so one slow or failing service doesn't bring the others down.
3. **Traffic control:** fine-grained routing and load balancing make canary releases, blue-green and A/B testing possible (send 5% of traffic to v2).
4. **Observability:** the proxies record metrics, logs and distributed traces for every call, giving a picture of latency and errors across all the services.
5. **Service discovery and consistency:** these concerns are handled once, the same way, in the mesh rather than re-implemented in every service and language.

### Question 1.c [12 Marks]

In relation to Kubernetes, explain what a **Namespace** is and how it is used in organizing resources. Your answer should cover the following Kubernetes concepts: Namespace, ConfigMap, PersistentVolume, PersistentVolumeClaim, HorizontalPodAutoscaler, and ResourceQuota. For each concept, describe its purpose and how it contributes to managing applications in Kubernetes.

### Answer 1.c

A **Namespace** is a virtual cluster inside a Kubernetes cluster: a named scope for resources. Names must be unique within a namespace but can repeat across namespaces, so `dev`, `test` and `prod` (or each team) can each have a Deployment called `web`. Namespaces are also the unit for access control (RBAC), resource limits and network policies. `kubectl get pods -n prod` lists one namespace.

```mermaid
flowchart TB
    subgraph cluster["Cluster"]
        subgraph ns["Namespace: shop-prod"]
            rq["ResourceQuota: cpu 20, memory 40Gi, pods 50"]
            cm["ConfigMap: shop-config"]
            dep["Deployment: web"] --> pods["Pods"]
            hpa["HorizontalPodAutoscaler: 3-10 replicas at 70% CPU"] --> dep
            pvc["PersistentVolumeClaim: 10Gi"]
            pods --> cm
            pods --> pvc
        end
        pv["PersistentVolume: 10Gi disk (cluster-wide)"]
        pvc -->|bound| pv
    end
```

| Concept                           | Purpose                                                                                                                               | How it helps                                                                                                                          |
|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **Namespace**                     | Groups and isolates resources                                                                                                         | Separates environments and teams, scopes names, RBAC and quotas                                                                       |
| **ConfigMap**                     | Holds non-secret configuration as key-value pairs or files                                                                            | Configuration is kept out of the image and injected as environment variables or mounted files, so one image runs in every environment |
| **PersistentVolume (PV)**         | A piece of storage in the cluster (a cloud disk, NFS share), provisioned by an admin or dynamically by a StorageClass; not namespaced | Storage exists independently of any Pod, so data outlives Pods                                                                        |
| **PersistentVolumeClaim (PVC)**   | A Pod's request for storage ("10Gi, ReadWriteOnce") in a namespace, bound to a matching PV                                            | Applications ask for storage without knowing the infrastructure behind it                                                             |
| **HorizontalPodAutoscaler (HPA)** | Changes a Deployment's number of replicas from metrics such as CPU use                                                                | The application scales out under load and back in when it's quiet                                                                     |
| **ResourceQuota**                 | Caps the total CPU, memory, storage and object counts a namespace may use                                                             | Stops one team or environment using up the whole cluster                                                                              |

## Question 2 [20 Marks]

### Question 2.a [6 Marks]

Explain the lifecycle of a Docker container, from the moment a container is created to when it is removed. Describe each state a Docker container can be in (and the primary commands used to transition between these states). Use a diagram to illustrate the lifecycle transitions of a Docker container.

### Answer 2.a

```mermaid
stateDiagram-v2
    [*] --> Created: docker create
    Created --> Running: docker start
    Running --> Paused: docker pause
    Paused --> Running: docker unpause
    Running --> Exited: docker stop / docker kill / process ends
    Exited --> Running: docker start / docker restart
    Running --> Running: docker restart
    Exited --> Removed: docker rm
    Created --> Removed: docker rm
    Removed --> [*]
```

| State                | Meaning                                                                            | Commands into it                                                                          |
|----------------------|------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| **Created**          | Container made from the image (writable layer, config) but its process not started | `docker create` (`docker run` = create + start)                                           |
| **Running**          | Main process running                                                               | `docker start`, `docker run`, `docker restart`, `docker unpause`                          |
| **Paused**           | Processes frozen (cgroup freezer), memory kept                                     | `docker pause`                                                                            |
| **Exited (stopped)** | Main process has ended; the container and its writable layer still exist           | `docker stop` (SIGTERM, then SIGKILL after 10 s), `docker kill`, or the process finishing |
| **Removed**          | Container and its writable layer deleted                                           | `docker rm` (`docker rm -f` for a running one), or `--rm` on exit                         |

### Question 2.b [6 Marks]

Consider the following Docker command:

```bash
docker container run --rm ubuntu ls /tmp
```

#### Question 2.b.1

What will be the state of the container immediately after this command is executed and why?

#### Answer 2.b.1

The container will already be **gone (removed)** once the command returns. It runs `ls /tmp`, which lists the directory and ends straight away; the container's main process has ended, so the container stops (exits with code 0), and because of `--rm` Docker then deletes it automatically. Without `--rm` it would be left in the **Exited** state.

#### Question 2.b.2

Explain the purpose of the `--rm` flag in this command. Discuss its importance in resource management.

#### Answer 2.b.2

`--rm` tells Docker to remove the container (its writable layer and metadata, and any anonymous volumes) as soon as it exits. It matters for resource management because short-lived, one-off containers (running a command, a test, a script) would otherwise pile up as stopped containers, each taking disk space and cluttering `docker ps -a`, until someone ran `docker container prune`.

#### Question 2.b.3

Which Docker command can you use to verify the container's state after execution? Explain how you would interpret the output to verify the command's effect on container clean-up.

#### Answer 2.b.3

```bash
docker ps -a
docker ps -a --filter ancestor=ubuntu
```

`docker ps` lists only running containers; `-a` includes stopped ones. If the `ubuntu` container from the command doesn't appear at all, `--rm` worked: it was removed when it exited. Had `--rm` been left out, it would appear with the status `Exited (0) ... ago`, still taking space until removed.

### Question 2.c [8 Marks]

Docker images can be built on top of different **base images** to provide a foundational environment for applications.

#### Question 2.c.1

**Explain what a base image is** in the context of Docker, and why it is often necessary when creating Docker images for applications.

#### Answer 2.c.1

A **base image** is the image a Dockerfile starts from with `FROM`: it supplies the starting file system, typically a minimal OS userland (`ubuntu`, `alpine`, `debian-slim`) and often a language runtime (`node:20`, `python:3.12-slim`). It's necessary because a container shares only the host's kernel; the application still needs the libraries, shell, package manager and runtime it depends on, and building on a maintained base image saves putting all that together by hand. (`FROM scratch` is an empty base, used only for static binaries.)

#### Question 2.c.2

**Compare the `alpine` and `ubuntu` base images:**

- Describe the key characteristics of each.
- Discuss the advantages and disadvantages of using `alpine` versus `ubuntu` as a base image.

#### Answer 2.c.2

|                 | `alpine`           | `ubuntu`                                      |
|-----------------|--------------------|-----------------------------------------------|
| Size            | About 5 MB         | About 30 MB compressed (about 80 MB unpacked) |
| C library       | musl libc          | glibc                                         |
| Package manager | `apk`              | `apt`                                         |
| Shell and tools | BusyBox (minimal)  | bash and the usual GNU tools                  |
| Packages        | Smaller repository | Huge repository, long-term support releases   |

- **`alpine` advantages:** tiny images that pull and start quickly; very few packages, so a small attack surface and fewer vulnerabilities to patch.
- **`alpine` disadvantages:** musl isn't fully compatible with glibc, so some binaries and Python/Node native modules fail or must be compiled from source (slow builds); fewer debugging tools; DNS and performance quirks.
- **`ubuntu` advantages:** familiar, maximum compatibility, everything is available through `apt`, easy to debug.
- **`ubuntu` disadvantages:** much larger images, more packages to keep patched, slower pulls.

#### Question 2.c.3

**Explain why developers might choose one base image over another** when building Docker images for production. Include considerations such as image size, security, and compatibility.

#### Answer 2.c.3

- **Image size:** smaller images (Alpine, slim or distroless) pull faster, start faster when scaling, and cost less to store and transfer.
- **Security:** fewer packages mean a smaller attack surface and fewer CVEs reported by scanners; official, regularly updated images get security fixes quickly.
- **Compatibility:** if the application needs glibc, particular system libraries or native extensions, a Debian/Ubuntu-based or `-slim` image avoids musl problems and long compile times.
- **Others:** what the team knows and can debug, long-term support, and multi-stage builds (build on a full image, copy the result into a minimal runtime image) to get the best of both.

## Question 3 [20 Marks]

### Question 3.a [8 Marks]

Docker uses a Copy-on-Write (CoW) file system to manage the storage layers of containers efficiently.

**Explain the Copy-on-Write (CoW) mechanism** and how it works within Docker containers. Describe how CoW enables Docker containers to share base image layers without duplicating storage.

**Describe the advantages of the Copy-on-Write mechanism** in terms of resource management, startup speed, and storage efficiency for containers. **Consider a scenario** where multiple containers are created from the same base image. Explain what happens to the storage layers when:

- The base image layers remain unchanged across containers.
- A container modifies a file within one of the shared layers.

Discuss how Docker's CoW mechanism handles this modification without affecting the original layer or other containers.

### Answer 3.a

**Copy-on-Write:** an image's layers are read-only and shared. When a container starts, Docker's storage driver (overlay2) adds a thin writable layer on top and presents all the layers as one file system. Reading a file reads it from whichever layer holds it. The first time the container changes a file that lives in a lower layer, the driver **copies the file up** into the container's writable layer and changes the copy; from then on the container sees its copy, which hides the original. Deleting a file writes a "whiteout" marker in the writable layer. Nothing in the read-only layers is ever changed.

```mermaid
flowchart TB
    subgraph c1["Container 1"]
        w1["Writable layer: copy of /etc/nginx/nginx.conf (changed)"]
    end
    subgraph c2["Container 2"]
        w2["Writable layer: empty"]
    end
    subgraph c3["Container 3"]
        w3["Writable layer: empty"]
    end
    subgraph img["Image layers (read-only, stored once)"]
        l3["Layer 3: app files"]
        l2["Layer 2: packages, original nginx.conf"]
        l1["Layer 1: base OS"]
        l3 --- l2 --- l1
    end
    w1 --> l3
    w2 --> l3
    w3 --> l3
```

**Advantages:**

- **Storage efficiency:** however many containers run from an image, its layers are stored once; each container only costs the size of its own changes.
- **Startup speed:** starting a container doesn't copy the image, it just creates an empty writable layer, so containers start in well under a second.
- **Resource management:** less disk use, and the shared files' pages can be shared in the page cache too, so more containers fit on a host.

**The scenario:**

- **Base layers unchanged:** all the containers point at the same read-only layers; each has an empty (or small) writable layer. No duplication.
- **A container modifies a file in a shared layer:** the driver copies just that file up into that container's own writable layer and applies the change there. The original stays untouched in the read-only layer, so the image and the other containers still see the original file. The cost is a one-off copy of that file (slow for large files, which is why heavily written data belongs in a volume). When the container is removed, its writable layer and change go with it.

### Question 3.b [12 Marks]

Consider the following Dockerfile used to create a Docker image for a Node.js web application:

**Listing 1**

```dockerfile
# Dockerfile
FROM node:14
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
```

#### Question 3.b.1

**Identify and explain each layer in this Dockerfile.** For each command, describe the layer it creates and its purpose in the context of this Docker image.

#### Answer 3.b.1

| Instruction                              | Layer                                                                   | Purpose                                                                                 |
|------------------------------------------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| `FROM node:14`                           | The base image's own layers (a Debian userland with Node.js 14 and npm) | The starting environment: the Node runtime the application needs                        |
| `WORKDIR /app`                           | Creates `/app` (a tiny layer; mostly metadata)                          | Sets the working directory for the following instructions and for the running container |
| `COPY package.json package-lock.json ./` | A layer holding just the two dependency files                           | Copies the dependency list on its own so the next step can be cached                    |
| `RUN npm install`                        | A large layer with `node_modules`                                       | Installs the application's dependencies                                                 |
| `COPY . .`                               | A layer with the application source                                     | Adds the code (which changes most often) last                                           |
| `EXPOSE 3000`                            | Metadata only, no file system layer                                     | Documents that the application listens on port 3000 (`-p` still publishes it)           |
| `CMD ["npm", "start"]`                   | Metadata only                                                           | The default command when a container starts                                             |

#### Question 3.b.2

**Explain how Docker's layered architecture helps with storage efficiency and caching** when building this Docker image.

#### Answer 3.b.2

- **Storage:** each layer is stored once by content hash. The `node:14` layers are shared with every other image built on `node:14`, and every container from this image shares all its layers, adding only its own writable layer.
- **Caching:** when rebuilding, Docker reuses a layer if the instruction and its inputs haven't changed. Because the package files are copied and `npm install` run *before* `COPY . .`, a code-only change invalidates just the last `COPY` layer: `npm install`, the slow step, comes from the cache, and the build takes seconds. Only changing `package.json` or `package-lock.json` reruns the install.
- Pushing and pulling also only transfer layers that changed.

#### Question 3.b.3

**Suggest a modification** that could reduce the number of layers or improve build efficiency.

#### Answer 3.b.3

Use a smaller base, install only production dependencies reproducibly, and keep junk out of the build context:

```dockerfile
FROM node:20-alpine
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev && npm cache clean --force
COPY . .
EXPOSE 3000
USER node
CMD ["node", "server.js"]
```

- `node:20-alpine` (or `-slim`): a supported, much smaller base than `node:14`, which is end-of-life.
- `npm ci --omit=dev`: a faster, exact install from the lock file, without development dependencies; the cache is cleaned in the same layer.
- A `.dockerignore` listing `node_modules`, `.git` and logs keeps the context small, so `COPY . .` is quicker and changes less often.
- For apps with a build step, a multi-stage build compiles in one stage and copies only the output into the final image.

## Question 4 [20 Marks]

### Question 4.a [7 Marks]

Given the following `docker-compose.yml` file, **identify and explain the purpose of each service and configuration**. Describe how Docker Compose manages networking between these services.

**Listing 2**

```yaml
version: '3'
services:
 web:
   image: nginx
   ports:
     - "80:80"
 app:
   build: .
   depends_on:
     - db
 db:
   image: mysql:5.7
   environment:
     MYSQL_ROOT_PASSWORD: example
```

### Answer 4.a

| Item                                        | Purpose                                                                                                                     |
|---------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| `version: '3'`                              | The Compose file format version (ignored by current Docker Compose)                                                         |
| `web`                                       | An Nginx web server from the `nginx` image on Docker Hub, the front end or reverse proxy                                    |
| `ports: - "80:80"`                          | Publishes container port 80 on host port 80, so the site is reachable at `http://localhost`                                 |
| `app`                                       | The application itself, built from the `Dockerfile` in the current directory (`build: .`) instead of pulled                 |
| `depends_on: - db`                          | Start `db` before `app` (start order only, not readiness)                                                                   |
| `db`                                        | A MySQL 5.7 database from the `mysql:5.7` image                                                                             |
| `environment: MYSQL_ROOT_PASSWORD: example` | Sets the MySQL root password the first time the database starts (a plain-text secret: fine for development, not production) |

**Networking:** Compose creates a default bridge network for the project (`<project>_default`) and attaches all three services to it. Each service is reachable from the others by its service name through Docker's embedded DNS, so `app` connects to MySQL at `db:3306` and `web` can proxy to `app`. Only `web` publishes a port to the host; `app` and `db` are reachable only inside the network, which keeps the database private.

```mermaid
flowchart LR
    host["Host :80"] --> web["web (nginx)"]
    subgraph net["Network: project_default (DNS by service name)"]
        web --> app["app (built from .)"]
        app -->|db:3306| db[("db (mysql:5.7)")]
    end
```

### Question 4.b [6 Marks]

**Explain the `depends_on` keyword** in Docker Compose. What limitations does it have, and how can you manage service startup dependencies more reliably?

### Answer 4.b

`depends_on` sets the **order** in which Compose starts (and stops) services: in Listing 2, `db` is started before `app`.

**Limitation:** by default it only waits until the `db` container has *started*, not until MySQL is *ready* to accept connections, which can take many seconds. `app` may start, fail to connect and crash. It also has no effect in Swarm mode (`docker stack deploy`) and doesn't watch the dependency after start-up.

**More reliable approaches:**

1. A **healthcheck** on the dependency plus the long form of `depends_on` with `condition: service_healthy`:

   ```yaml
   services:
     app:
       build: .
       depends_on:
         db:
           condition: service_healthy
     db:
       image: mysql:5.7
       environment:
         MYSQL_ROOT_PASSWORD: example
       healthcheck:
         test: ["CMD", "mysqladmin", "ping", "-h", "localhost", "-pexample"]
         interval: 5s
         retries: 10
   ```

2. A **wait script** in the app's entrypoint (`wait-for-it.sh db:3306`, `dockerize`, or `WAIT_HOSTS` with the `wait` tool) that blocks until the port answers.
3. Best of all, make the application **retry** its connection with back-off, plus `restart: on-failure`, so it copes with the database restarting at any time, not just at start-up.

### Question 4.c [7 Marks]

**Explain the purpose of Helm and Helm charts in Kubernetes**. Why might a developer or DevOps engineer choose to use Helm charts instead of manually managing Kubernetes YAML files?

**Describe the structure of a typical Helm chart**. Explain the purpose of each of the following files or directories commonly found in a Helm chart:

- `Chart.yaml`
- `values.yaml`
- `templates/`
- `requirements.yaml`

Given the following `values.yaml` snippet, explain how it affects a Helm chart's configuration:

**Listing 3**

```yaml
replicaCount: 3
image:
 repository: nginx
 tag: 1.19.3
service:
 type: LoadBalancer
 port: 80
```

### Answer 4.c

**Helm** is the package manager for Kubernetes, and a **chart** is a package: a set of templated Kubernetes manifests plus default values. `helm install` renders them and deploys them as a versioned **release**; `helm upgrade` and `helm rollback` change it as one unit.

**Why use Helm instead of hand-managed YAML:** one application may need a Deployment, Service, ConfigMap, Ingress and more, repeated for each environment with small differences. Hand-copied YAML drifts and is error-prone. Helm gives templating (one set of files, different values per environment), versioned releases with upgrade and rollback, dependency management, and reusable shared charts (for example a ready-made PostgreSQL chart).

**Structure of a typical chart:**

```text
mychart/
├── Chart.yaml
├── values.yaml
├── requirements.yaml   (Helm 2; dependencies are in Chart.yaml in Helm 3)
├── charts/
└── templates/
    ├── deployment.yaml
    ├── service.yaml
    └── _helpers.tpl
```

- **`Chart.yaml`:** the chart's metadata: `apiVersion`, `name`, `description`, the chart `version` and the `appVersion` it deploys (and, in Helm 3, its dependencies).
- **`values.yaml`:** the default configuration values the templates use; overridden per install with `-f my-values.yaml` or `--set`.
- **`templates/`:** the Kubernetes manifests written as Go templates (`{{ .Values.replicaCount }}`) that Helm fills in from the values.
- **`requirements.yaml`:** (Helm 2) lists the charts this chart depends on, such as a database, with versions and repositories; `helm dependency update` downloads them into `charts/`.

**The `values.yaml` snippet:**

- `replicaCount: 3`: the Deployment template's `replicas` becomes 3, so three Pods run.
- `image.repository: nginx` and `image.tag: 1.19.3`: the container image becomes `nginx:1.19.3`, a pinned version rather than `latest`.
- `service.type: LoadBalancer` and `service.port: 80`: the Service template creates a `LoadBalancer` Service on port 80, so the cloud provider gives it an external load balancer and public address.

Changing a value (`helm upgrade web ./mychart --set replicaCount=5`) changes the deployed application without editing the templates.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
