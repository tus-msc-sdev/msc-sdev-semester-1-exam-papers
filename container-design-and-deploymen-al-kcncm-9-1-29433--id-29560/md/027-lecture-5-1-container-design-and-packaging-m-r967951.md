# Masters of Science in

| File             | [![pdf] Lecture#5.1_Container Design and Packaging][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                             |                     |
| **Author**       | OpenAI                                                      |                     |
| **Created**      | Sep 24, 2026 - 13:14:46                                     |                     |
| **Modification** | Sep 24, 2026 - 13:14:46                                     |                     |
|                  |                                                             |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=967951>
[o-link]: <../original/027-lecture-5-1-container-design-and-packaging-m-r967951.pdf>
[i-link]: <../md-png/027-lecture-5-1-container-design-and-packaging-m-r967951.md>

---

Software Design – Cloud Native

Container Design and Deployment Dr. Mary Giblin (Mary.Giblin@tus.ie)

---

Lecture #5 Containerised Deployment

![image](images/lecture-5-1-container-design-m-r967951/page02-1.jpeg)

![image](images/lecture-5-1-container-design-m-r967951/page02-2.png)

![image](images/lecture-5-1-container-design-m-r967951/page02-3.png)

---

## Learning Outcomes

By the end of this lecture you should be able to:

- Explain the deployment problem containerisation addresses
- Distinguish a container image from a running container
- Compare containers with virtual machines at a conceptual level
- Identify what belongs inside a container and what should remain external
- Discuss benefits, limitations and security trade-offs
- Relate Docker vocabulary to the underlying container concepts

---

## From Cloud Deployment to Packaging

We solved “where does it run?” — now we ask “what exactly are we deploying?”

The problem is not just infrastructure — it is repeatable application delivery.

```mermaid
flowchart LR
    n0["BEFORE<br/>Host, OS, runtime and application were prepared directly on EC2."]
    n1["NOW<br/>Package the application and its runtime<br/>assumptions into a repeatable unit."]
    n2["WHY<br/>Launch, test and replace application<br/>instances more consistently."]
    n0 --> n1
    n1 --> n2
```

---

## The Deployment Problem

A running service is more than a JAR file

RUNTIME

APPLICATION

ENVIRONMENT

language runtime libraries OS user space

configuration network external dependencies

code artifact startup command

A deployment unit must describe the application and the conditions it expects.

---

## “Works on My Machine”

A symptom of hidden environmental assumptions

- Different Java/runtime versions

HIDDEN ASSUMPTION

- Missing operating-system packages or tools
- Different environment variables or configuration files
- Different network names, ports or routes

If the deployment depends on something undocumented, it may fail when the environment changes.

- Different assumptions about files and permissions

Containerisation makes more of the runtime environment explicit.

![image](images/lecture-5-1-container-design-m-r967951/page06-1.jpeg)

Text in the image (OCR, check against the picture):

WORKSONMY
MACHINE
YOURPROBLEM
NOW

---

## Understanding the Challenge

```mermaid
flowchart TD
    A["Download the installer"] --> B["Run the installer"]
    B --> C["Error message during installation"]
    C --> D["Troubleshoot the issue"]
    D --> E["Re-run the installer"]
    E --> F["Get another error"]
    F -.->|"and around again"| C
```

---

Multiplicity of stacks (each service has its own set of dependencies):

| Service | Stack |
|---|---|
| Static website | nginx 1.5 + modsecurity + openssl + bootstrap 2 |
| User DB | postgresql + pgv8 + v8 |
| Queue | Redis + redis-sentinel |
| Analytics DB | hadoop + hive + thrift + OpenJDK |
| Background workers | Python 3.0 + celery + pyredis + libcurl + ffmpeg + libopencv + nodejs + phantomjs |
| Web frontend | Ruby + Rails + sass + Unicorn |
| API endpoint | Python 2.7 + Flask + pyredis + celery + psycopg + postgresql-client |

Multiplicity of hardware environments: Development VM, QA server, Public Cloud, Disaster recovery, Production Cluster, Production Servers, Customer Data Center, Contributor's laptop.

Two questions follow from the matrix:

- Do services and apps interact appropriately? (stacks)
- Can I migrate smoothly and quickly? (hardware environments)

---

## What Would a Good Deployment Unit Need?

The target is repeatability, not magic

- Portable: can move between environments with fewer surprises
- Repeatable: can be rebuilt and rerun consistently
- Versioned: the exact deployment unit can be identified
- Isolated: reduces interference between applications
- Disposable: instances can be replaced rather than manually repaired

---

## Shipping Solution Intermodal Container

```mermaid
flowchart LR
    G["Multiplicity of goods<br/>cars, crates, barrels, sacks, a piano, servers ..."] <--> C["Standard container<br/>Loaded with virtually any goods, and stays sealed until it reaches final delivery"]
    C <--> T["Multiplicity of transport<br/>truck, train, crane, ship ...<br/>In between, it can be loaded and unloaded, stacked, transported efficiently over long distances, and transferred from one mode of transport to another"]
```

Two questions the standard container answers:

- Do I worry about how goods interact (for example coffee beans next to spices)?
- Can I transport quickly and smoothly (for example from boat to train to truck)?

![image](images/lecture-5-1-container-design-m-r967951/page10-2.jpeg)

Text in the image (OCR, check against the picture):

Storage Container Sizes
L
10-foot 20-1oot t0-foot

![image](images/lecture-5-1-container-design-m-r967951/page10-3.jpeg)

---

## Standardised Packaging

A brief analogy: the value of a common shape

**BEFORE**

**AFTER**

Every workload may need special handling, special instructions and local knowledge.

A standard package can be moved, started and replaced in a predictable way.

**Standardisation does not remove design work — it makes the design more visible.**

---

## What Is a Container?

A container is an isolated application process with packaged user-space dependencies

- Runs as a process on a host

**CONTAINER MENTAL MODEL**

- Uses a packaged filesystem and dependencies
- Has isolated views of process, network and filesystem resources Not a miniature server.
- Shares the host kernel rather than booting a separate guest OS
- Can be started, stopped and replaced quickly

Think: packaged process + isolation boundary.

---

## Docker –A shipping container for code

```mermaid
flowchart LR
    S["Multiplicity of stacks<br/>Static website, User DB, Web frontend, Queue, Analytics DB"] <--> D["Docker container<br/>An engine that enables any payload to be encapsulated as a lightweight, portable, self-sufficient container ..."]
    D <--> H["Multiplicity of hardware environments<br/>Development VM, QA server, Customer Data Center, Public Cloud, Production Cluster, Contributor's laptop<br/>... that can be manipulated using standard operations and run consistently on virtually any hardware platform"]
```

The same two questions: do services and apps interact appropriately, and can I migrate smoothly and quickly?

---

## Container ≠ Virtual Machine

They solve some similar problems using different mechanisms

**CONTAINER**

**VIRTUAL MACHINE**

Application Runtime / libraries Packaged user space Shared host kernel

Application Runtime Guest OS + kernel Virtual hardware

**VMs virtualise a machine; containers isolate processes.**

```mermaid
flowchart TB
    subgraph VMS["Virtual machines"]
        direction TB
        V1["App A<br/>Bins/Libs<br/>Guest OS"]
        V2["App A'<br/>Bins/Libs<br/>Guest OS"]
        V3["App B<br/>Bins/Libs<br/>Guest OS"]
        HV["Hypervisor (Type 2)"]
        HO1["Host OS"]
        SV1["Server"]
        V1 --> HV
        V2 --> HV
        V3 --> HV
        HV --> HO1 --> SV1
    end
    subgraph CTS["Containers"]
        direction TB
        C1["App A<br/>Bins/Libs"]
        C2["App A'<br/>Bins/Libs"]
        C3["App B<br/>Bins/Libs"]
        DK["Docker"]
        HO2["Host OS"]
        SV2["Server"]
        C1 --> DK
        C2 --> DK
        C3 --> DK
        DK --> HO2 --> SV2
    end
```

Containers are isolated, but share the OS and, where appropriate, bins/libraries. The result is significantly faster deployment, much less overhead, easier migration and faster restart.

---

## Where Does the Isolation Come From?

Isolation is a set of boundaries, not a force field

PROCESS

FILESYSTEM

NETWORK

What files and directories does it see?

What ports and addresses does it use?

What processes can this workload see and manage?

RESOURCES

CPU and memory limits can shape how much capacity a container consumes.

```mermaid
flowchart TB
    A["App A"] --> DK
    B["App B"] --> DK
    C["App C"] --> DK
    D["App D"] --> DK
    E["App E"] --> DK
    F["App F"] --> DK
    DK["Docker"] --> HOS["Host operating system"]
    HOS --> INF["Infrastructure"]
```

---

## Why Containers Are Lightweight

They do not carry a complete operating system kernel per application

- No separate guest kernel per application
- Images can share layers and reuse common files
- Startup is process startup rather than machine boot
- Higher density is possible on the same host
- The host kernel remains part of the trust boundary

```mermaid
flowchart BT
    K["Linux kernel"]
    C1["Container<br/>NGINX + Java<br/>Ubuntu userland"] --> K
    C2["Container<br/>Python<br/>CentOS userland"] --> K
    C3["Container<br/>MySQL<br/>Red Hat userland"] --> K
```

Each container carries its own userland (Ubuntu, CentOS, Red Hat), but all of them share the one Linux kernel.

---

## Why are Docker Containers Lightweight?

| | Virtual machines | Containers |
|---|---|---|
| What is copied | Every app, every copy of an app and every slight modification of the app requires a new virtual server (App + Bins/Libs + Guest OS) | Original app: no OS to take up space or resources, or require a restart |
| A copy of the app | A whole new VM | No OS. Can share bins/libs |
| A modified app | A whole new VM | Copy-on-write lets us save only the differences between container A and container A' |

---

## Containers vs VMs

Memory example, 16 GB of total memory:

| | Containers (Docker) | Virtual machines |
|---|---|---|
| Allocation | App 1: 4 GB, App 2: 3 GB, App 3: 2 GB | VM 1: 6 GB (4 GB + 2 GB), VM 2: 4 GB (3 GB + 1 GB), VM 3: 6 GB (2 GB + 4 GB) |
| Memory used | 9 GB | 9 GB |
| What is left | Only 9 GB of memory is utilised, so 7 GB can be allotted to a new container | 7 GB of memory is wasted: it is blocked and cannot be allotted to a new VM |

---

## Image vs Running Container

Separate the template from the instance

Build images; run containers.

```mermaid
flowchart LR
    n0["IMAGE<br/>Immutable package<br/>Application + dependencies<br/>Versioned artifact"]
    n1["CONTAINER<br/>Running instance<br/>Has runtime state<br/>Can be stopped/replaced"]
    n0 --> n1
```

```mermaid
flowchart LR
    SRC["Source code, built in an IDE (Eclipse)"] -->|build| IMG["Docker image<br/>Java, Apache Tomcat, NGINX ..."]
    IMG -->|run| CON["Docker container<br/>Java, Apache Tomcat, NGINX, application files, environment variables"]
```

---

## From Source Code to Running Container

The lifecycle is a chain of transformations

Each step should be repeatable and observable.

```mermaid
flowchart LR
    n0["SOURCE<br/>SOURCE code + tests"]
    n1["ARTIFACT<br/>ARTIFACT<br/>JAR / app output"]
    n2["IMAGE<br/>IMAGE packaged runtime"]
    n3["CONTAINER<br/>CONTAINER running instance"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
```

---

## The Image as a Deployment Contract

An image records what the runtime should expect

- Base runtime and required dependencies

NOT EVERYTHING BELONGS INSIDE

- Application artifact and filesystem layout
- Default command or entry point
- Expected port and process behaviour

Database endpoints, credentials and environment- specific settings should remain configurable outside the image.

- Versioned package that can be stored and reused

---

## Designing a Good Container Image

Smaller, clearer and more predictable is usually better

- Start from a suitable base image
- Install only required runtime dependencies
- Copy only the application files needed at runtime
- Use a clear startup command
- Avoid manual changes inside running containers
- Prefer non-root execution where practical

---

## Containers Are Disposable

Treat running instances as replaceable

**REPLACEABLE INSTANCE**

**MANUAL REPAIR**

SSH in Change files Hope it keeps working

Stop failed container Start a new one Same image, same contract

**Repeatability matters more than rescuing a single instance.**

---

## What About State?

Important data should outlive a container instance

- Container runtime files are not a reliable database
- Replacing a container should not delete business data
- State belongs in an external service or managed volume
- Backups, permissions and lifecycle must be designed intentionally
- Stateless application containers are easier to scale and replace

---

## Persistence Is an Architectural Decision

Separate the lifecycle of compute from the lifecycle of data

**APPLICATION CONTAINER**

**PERSISTENT DATA**

Runs code Can be replaced Scales horizontally

**→**

Database Volume Object storage

**The container should not be the system of record.**

---

## Containers Need Networking

Services communicate through explicit interfaces

- A containerised service still listens on a port
- Ports may be internal, published or routed through another component
- Service names and endpoints replace hard-coded machine addresses
- Network policy still matters for access control
- Troubleshooting still asks: process, port, route, rule, response?

---

## Configuration and Secrets

Same image, different environments

CONFIG IMAGE

RUNTIME

Same application package

Container starts with supplied settings

Environment-specific values Profiles Service URLs

Do not hide environment-specific decisions inside the image.

---

## Isolation Is Not Absolute Security

Containers reduce some risks and introduce others

- Shared kernel means host security still matters
- Images can contain vulnerable or outdated packages
- Overly privileged containers increase risk
- Secrets should not be built into images
- Least privilege still applies to users, files, network and identity

---

## Benefits and Trade-offs

Containerisation is useful because it changes the deployment boundary

BENEFITS

TRADE-OFFS

Portability Consistency Fast startup Efficient density Repeatable delivery

New concepts Image security Networking complexity State management Operational discipline

Use containers because they solve a deployment problem — not because they are fashionable.

---

## Basic Docker functions

```mermaid
flowchart LR
    DF["Dockerfile"] -->|build| IM["Images"]
    IM -->|tag| IM
    IM -->|push| RG["Docker registry"]
    RG -->|pull| IM
    IM -->|save| BK["backup.tar"]
    BK -->|load| IM
    IM -->|run| CT["Containers"]
    CT -->|commit| IM
    CT -->|"stop, start, restart"| CT
```

All of this happens within the local Docker instance on your computer.

---

## Practical Vocabulary

- Image: packaged, versioned deployment artifact
- Container: running instance of an image
- Image definition / Dockerfile: instructions to build the image
- Registry: place to store and retrieve images
- Volume: persistent or shared data location
- Network: communication boundary between containers and services

---

## Back to Product and Coupon

Containerisation changes the packaging boundary, not the architecture by itself

PRODUCT

COUPON

DATA

Own process Own image Own configuration

Separate process Separate image Separate API

External database Persistent state Managed separately

Containers package services; architecture connects them.

---

## Key Takeaways

Containerisation is a design choice, not just a command set

- A container is a packaged process with isolation boundaries
- An image is the repeatable artifact; a container is a running instance
- Containers are lightweight because they share the host kernel
- Important state should live outside disposable container instances
- Configuration, networking and security still require deliberate design
- Next: running multiple cooperating services

Question to carry forward: what assumptions about the host have we removed, and which still remain?
