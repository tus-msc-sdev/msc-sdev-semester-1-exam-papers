# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Lecture#3 :Deploying and Testing a Cloud Microservice][o-link] | [![moodle]][m-link] |
|------------------|------------------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                        |                     |
| **Author**       | mgiblin                                                                |                     |
| **Created**      | Sep 17, 2026 - 16:05:35                                                |                     |
| **Modification** | Sep 17, 2026 - 16:05:35                                                |                     |
|                  |                                                                        |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=964214>
[o-link]: <../original/018-lecture-3-deploying-and-testing-a-cloud-microservice-m-r964214.pdf>
[i-link]: <../md-png/018-lecture-3-deploying-and-testing-a-cloud-microservice-m-r964214.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture #3 Deploying and Testing a Cloud Microservice

Driving question: ***What does a microservice need to run, communicate and be verified in a cloud environment?***

---

## Learning Outcomes

- Explain the role of a microservice within a cloud-native application.
- Interpret HTTP requests and responses sufficiently to test and troubleshoot a deployed API.
- Identify runtime, configuration, networking and data dependencies required by a microservice.
- Deploy and run a provided Java microservice on EC2.
- Verify and diagnose a deployment using curl, Postman, logs and process/network inspection.
- Explain how an AMI supports repeatable deployment of additional instances.

---

## Basic Web Communication

- The web is a two-tiered architecture.
  1. A web browser displays information content,
  2. A Web server that transfers information to the client.
  3. This back and forth communication is via HTTP Requests and HTTP Responses

```mermaid
flowchart LR
    B["🖥️ <b>Web browser</b><br/>(user's computer,<br/>or client)"]
    N(("☁️ Network"))
    S["🗄️ <b>Web server</b>"]
    B -- "Request for Web page" --> N -- "Request for Web page" --> S
    S -. "Web page HTML file" .-> N -. "Web page HTML file" .-> B

    classDef browser fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef net fill:#e5e7eb,stroke:#6b7280,color:#111827,stroke-width:2px
    classDef server fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class B browser
    class N net
    class S server
    linkStyle 0,1 stroke:#2563eb,stroke-width:2px
    linkStyle 2,3 stroke:#16a34a,stroke-width:2px
```

---

## From Lecture #2: The Host Is Ready

We provisioned and verified Linux compute. What comes next?

```mermaid
flowchart LR
    P["🚀 <b>PROVISION</b><br/>EC2<br/>Linux<br/>Network access<br/>Security Group"]
    O["🛠️ <b>OPERATE</b><br/>SSH<br/>Packages<br/>Processes<br/>Services"]
    V["✅ <b>VERIFY</b><br/>ss<br/>curl<br/>logs<br/>evidence"]
    P ==> O ==> V

    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef o fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef v fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class P p
    class O o
    class V v
```

**Now we place an application onto that compute environment.**

---

## What Are We Deploying?

> [!NOTE]
> **PROVIDED WORKLOAD:** Java microservice · Maven-built JAR · REST API · JSON messages · TCP port · Database/config dependencies

**You are not being asked to develop this service.**

Treat it as a workload you have been asked to deploy, expose, verify and troubleshoot.

**Deployment engineering starts with understanding the workload requirements.**

---

## What Is a Microservice?

*Enough definition to understand the deployment target.*

| 🎯 **FOCUSED** | 📦 **INDEPENDENTLY DEPLOYABLE** | 🔌 **COMMUNICATES** |
|---|---|---|
| Implements a focused business capability. | Can be packaged and released without redeploying an entire monolith. | Uses a defined interface—commonly an API—to interact with clients or other services. |

**Small does not mean simple: deployment introduces runtime, network and operational dependencies**

---

## The Name “REST”

> The name “Representational State Transfer” is intended to evoke an image of how a well-designed Web application behaves: a network of Web pages forms a virtual state machine, allowing a user to progress through the application by selecting a link or submitting a short data-entry form, with each action resulting in a transition to the next state of the application by transferring a representation of that state to the user.
>
> — *Fielding & Taylor 2002*

---

## What is a RESTful Web Service?

- REST-based Web services are <u>resource-centric</u> services.
  - Endpoints (URIs) represent resources
  - Endpoints are accessible by standard HTTP
  - Endpoints can be represented in a variety of formats(e.g. XML, JSON, HTML, plain text)

---

## JSON

- JSON is a lightweight, text-based format for representing and exchanging structured data
- Data encoded with JSON can be read into a variable which creates an object.
- *www.**json**.org*

---

## JSON - Syntax

- Data is represented in name/value pairs
- Curly braces hold objects and each name is followed by ':' (colon), the name/value pairs are separated by , (comma).

---

## JSON - Example

```json
{
"book":  [
{
"id":"01",
"language": "Java",
"edition": "third",
"author": "Herbert Schildt"
},
{
"id":"07",
"language": "C++",
"edition": "second"
"author": "E.Balagurusamy"
}]
}
```

> [!NOTE]
> As on the slide, `"edition": "second"` has no comma after it, so this example is not valid JSON.

---

## JSON – Collections of Objects

- Array: the value of `"book"` is an array (`[ ... ]`) holding two book objects, the same document as the example above.

---

## Monolith vs Microservice — Deployment View

| 🧱 **MONOLITH** | 🧩 **MICROSERVICES** |
|---|---|
| One deployable unit | Multiple deployable units |
| Shared runtime/process boundary | Independent processes/endpoints |
| Changes often released together | Can scale/release independently |
| Operationally simpler topology | More distributed-system complexity |

**Architecture changes what we have to deploy, connect, observe and secure.**

---

## How Do We Communicate With the Service?

```mermaid
flowchart LR
    C["💻 <b>CLIENT</b><br/>Browser<br/>Postman<br/>curl"]
    H{{"<b>HTTP</b><br/>Request →<br/>← Response"}}
    M["⚙️ <b>MICROSERVICE</b><br/>REST endpoint<br/>Business capability"]
    C --> H --> M

    classDef c fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef h fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef m fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class C c
    class H h
    class M m
```

**An endpoint gives us a concrete place to test whether deployment is working.**

---

## HTTP — Only What We Need

| | Meaning | Why it matters |
|---|---|---|
| 🔵 **GET** | Retrieve a resource | Useful for checking whether an endpoint responds. |
| 🟢 **POST** | Send/create data | Useful for exercising application behaviour. |
| 🟡 **2xx** | Request succeeded | Evidence that the service handled the request. |
| 🔴 **4xx / 5xx** | Client/request issue or server/application issue. | |

**Status codes are diagnostic evidence—not just API theory.**

---

## HTTP Status Codes as Diagnostic Evidence

- **200 / 201**: the service received and successfully handled the request.
- **400-series**: the service is reachable, but the request, authentication or requested resource may be the issue.
- **500-series**: the request reached the service, but the application failed while processing it.
- **Timeout / connection refused**: investigate process, port, binding and network before blaming the API logic.

**Different symptoms point us toward different layers of the system.**

---

## JSON — The Data We Send and Receive

```json
{
  "code": "SAVE20",
  "discount": 20
}
```

For deployment, you only need to recognise the structure well enough to send a request and interpret the response.

**JSON is the payload; HTTP is the transport; the deployment must make both reachable.**

---

## REST Architecture with use case

### Product and Coupon Microservices (REST Architecture)

```mermaid
flowchart LR
    C["💻 <b>Client</b><br/>Browser<br/>Postman<br/>curl"]
    PS["<b>Product Service</b><br/>(REST API)<br/>──────────<br/>GET /products · <i>Get product details</i><br/>POST /products · <i>Create product</i><br/>GET /products/{id} · <i>Get product by id</i><br/>..."]
    CS["<b>Coupon Service</b><br/>(REST API)<br/>──────────<br/>GET /coupons · <i>List coupons</i><br/>POST /coupons · <i>Create coupon</i><br/>GET /coupons/{id} · <i>Get coupon by id</i><br/>..."]
    PDB[("Product Database<br/>(e.g. MySQL)")]
    CDB[("Coupon Database<br/>(e.g. MySQL)")]
    C <-- "HTTP Request (GET / POST) JSON<br/>HTTP Response (JSON)" --> PS
    PS <-- "HTTP Request (GET / POST) JSON<br/>HTTP Response (JSON)" --> CS
    PS -- "Reads / Writes<br/>product data" --> PDB
    CS -- "Reads / Writes<br/>coupon data" --> CDB

    classDef client fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef prod fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef coup fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef pdb fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef cdb fill:#fed7aa,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    class C client
    class PS prod
    class CS coup
    class PDB pdb
    class CDB cdb
```

**Product accesses Coupon using its REST API. Each service is independently deployable and has its own database.**

---

## Deployment Specification

| Requirement   | Example value            |
|---------------|--------------------------|
| Artifact      | couponservice.jar        |
| Runtime       | Java 17+                 |
| Interface     | REST / JSON              |
| Port          | TCP 8080                 |
| Database      | MySQL                    |
| Configuration | Properties / environment |
| Verification  | Known GET/POST requests  |

**Before deployment, convert application knowledge into operational requirements.**

---

## What Does This Microservice Need to Run?

```mermaid
flowchart TB
    A["📦 <b>APPLICATION</b> — JAR"]
    R["☕ <b>RUNTIME</b> — Java"]
    C["⚙️ <b>CONFIGURATION</b> — properties / environment"]
    D["🗄️ <b>DATA</b> — database"]
    O["🐧 <b>OS</b> — Linux process + files"]
    N["🌐 <b>NETWORK</b> — port + access rules"]
    A --- R --- C --- D --- O --- N

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef r fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef c fill:#e0e7ff,stroke:#4f46e5,color:#312e81,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef o fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef n fill:#ffe4e6,stroke:#e11d48,color:#881337,stroke-width:2px
    class A a
    class R r
    class C c
    class D d
    class O o
    class N n
```

**A JAR file alone is not a deployment.**

---

## Build Artifact: Maven → JAR

```mermaid
flowchart LR
    S["📁 <b>SOURCE</b><br/>Provided project"]
    M["🔨 <b>MAVEN</b><br/>Build +<br/>dependencies"]
    J["📦 <b>JAR</b><br/>Deployable artifact"]
    S ==> M ==> J

    classDef s fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef m fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef j fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class S s
    class M m
    class J j
```

**The artifact is what we deploy. The source code is not the operational unit.**

---

## Configuration Is Part of Deployment

| ⚙️ **APPLICATION** | 🗄️ **DATABASE** | 🌍 **ENVIRONMENT** |
|---|---|---|
| Which port?<br/>Which profile?<br/>Which service URL? | Host<br/>Port<br/>Credentials<br/>Schema | Development ≠ test ≠ production<br/>Avoid hard-coding deployment-specific values. |

**Same artifact; different environment-specific configuration.**

---

## Database Dependency

```mermaid
flowchart LR
    M["⚙️ <b>MICROSERVICE</b><br/>Java process<br/>TCP 8080"]
    N{{"🌐 <b>NETWORK</b><br/>Can the service reach<br/>the database?"}}
    D[("🐬 <b>MYSQL</b><br/>Host + port<br/>credentials")]
    M ==> N ==> D

    classDef m fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef n fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class M m
    class N n
    class D d
```

**A healthy process can still be an unhealthy application if a dependency is unavailable.**

---

## Deployment Architecture — First Version

```mermaid
flowchart LR
    C["💻 <b>CLIENT</b><br/>Postman / curl"]
    subgraph EC2["🟧 EC2 INSTANCE"]
        direction TB
        L["Linux"] --- J["Java runtime"] --- P["Microservice process<br/>TCP 8080"]
    end
    D[("🗄️ <b>DATABASE</b><br/>MySQL/Amazon RDS<br/>application data")]
    C ==> EC2 ==> D

    classDef c fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef layer fill:#ffedd5,stroke:#ea580c,color:#7c2d12
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class C c
    class L,J,P layer
    class D d
    style EC2 fill:#fff7ed,stroke:#ea580c,stroke-width:2px
```

**Simple first deployment: one host, one application process, explicit dependencies.**

---

## Artifact Storage with Amazon S3

```mermaid
flowchart LR
    B["🔨 <b>BUILD</b><br/>Create JAR"]
    S[("🪣 <b>S3 BUCKET</b><br/>Store deployment artifact")]
    E["🟧 <b>EC2</b><br/>Retrieve artifact<br/>and run it"]
    B ==> S ==> E

    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef s fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef e fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    class B b
    class S s
    class E e
```

**S3 is object storage; it is not the filesystem on which the application runs.**

---

## Private S3 + IAM Role

How should EC2 retrieve the artifact?

```mermaid
flowchart LR
    E["🟧 EC2"]
    A["⚠️ <b>OPTION A</b><br/>Make the object public<br/><i>Easy, but broadens exposure.</i>"]
    B["🔑 <b>OPTION B</b><br/>Give EC2 an IAM role<br/>with only required S3 access."]
    S[("🔒 Private S3 bucket")]
    E -.-> A -.-> S
    E ==> B ==> S
    P["✅ <b>PRINCIPLE</b><br/>Keep the bucket private.<br/>Grant identity-based access<br/>only where needed."]
    B --- P

    classDef e fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef a fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef s fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef p fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class E e
    class A a
    class B b
    class S s
    class P p
```

**Least privilege applies to cloud identities as well as network rules.**

---

## Deploy the JAR to EC2

Example deployment sequence

```bash
aws s3 cp s3://<bucket>/couponservice.jar .
java -version
java -jar couponservice.jar
```

**Deployment is a sequence of assumptions we can verify.**

---

## Run the Application — Foreground vs Service

| ▶️ **FOREGROUND** | 🔁 **MANAGED SERVICE** |
|---|---|
| `java -jar app.jar` | systemd / service manager |
| Useful for first-run testing and seeing console output. | Suitable for a long-running host workload. |
| Stops when the session/process ends. | Status and logs become easier to inspect. |

**A deployment is not reliable merely because it started once.**

---

## Is the Process Running?

```bash
ps
systemctl status <service>
journalctl -u <service>
```

Evidence questions

- Did it start?
- Did it crash?
- What error was recorded?

**Status tells us what happened; logs help explain why.**

---

## Is the Port Listening?

```bash
ss -lntp
```

| ✅ **EXPECTED** | ⚠️ **WARNING** |
|---|---|
| `0.0.0.0:8080` or appropriate interface | `127.0.0.1:8080` means localhost only |

**A running process is not necessarily reachable on the expected network interface.**

---

## Test Locally with curl

```bash
curl http://localhost:8080/<endpoint>
```

```mermaid
flowchart LR
    T{{"curl localhost"}}
    F["❌ <b>LOCAL TEST FAILS</b><br/>Stay inside the host:<br/>process, logs, port,<br/>configuration."]
    W["✅ <b>LOCAL TEST WORKS</b><br/>Move outward:<br/>binding, Security Group,<br/>route, address."]
    T -- "fails" --> F
    T -- "works" --> W

    classDef t fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef f fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef w fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class T t
    class F f
    class W w
```

**Local curl is a powerful fault-boundary test.**

---

## Test Remotely with Postman

```mermaid
flowchart LR
    P["🧪 <b>POSTMAN</b><br/>Send known<br/>GET / POST request"]
    E["🌐 <b>PUBLIC ENDPOINT</b><br/>EC2 address<br/>+ TCP port"]
    M["⚙️ <b>MICROSERVICE</b><br/>HTTP status<br/>+ JSON response"]
    P ==> E ==> M

    classDef p fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef e fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef m fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class P p
    class E e
    class M m
```

**Postman verifies the deployment from the client’s perspective.**

---

## Deployment Verification Challenge

| Test | Question | Evidence |
|---|---|---|
| **TEST 1 — CREATE** | Can you create a coupon? | Record request, status code and response. |
| **TEST 2 — RETRIEVE** | Can you retrieve the coupon? | Confirm persistence and endpoint behaviour. |
| **TEST 3 — DEPENDENCY** | Can the product flow use the coupon? | What does failure tell you about dependencies? |

**A successful deployment is demonstrated with evidence, not assumed.**

---

## Something Does Not Work — Diagnose It

```mermaid
flowchart TB
    S1["<b>1</b> · Instance reachable?"]
    S2["<b>2</b> · Process running?"]
    S3["<b>3</b> · Expected port listening?"]
    S4["<b>4</b> · curl works locally?"]
    S5["<b>5</b> · Dependency reachable?"]
    S6["<b>6</b> · AWS rules permit remote access?"]
    S1 --> S2 --> S3 --> S4 --> S5 --> S6

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#e0e7ff,stroke:#4f46e5,color:#312e81,stroke-width:2px
    classDef c fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef d fill:#fae8ff,stroke:#c026d3,color:#701a75,stroke-width:2px
    classDef e fill:#ffe4e6,stroke:#e11d48,color:#881337,stroke-width:2px
    classDef f fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    class S1 a
    class S2 b
    class S3 c
    class S4 d
    class S5 e
    class S6 f
```

---

## From Manual Deployment to Repeatability

```mermaid
flowchart LR
    M["✋ <b>1. MANUAL</b><br/>SSH<br/>install<br/>configure"]
    S["📜 <b>2. SCRIPT</b><br/>Repeatable<br/>commands"]
    I["💿 <b>3. IMAGE</b><br/>Capture a<br/>known state"]
    X["📈 <b>4. SCALE</b><br/>Launch<br/>more"]
    M ==> S ==> I ==> X

    classDef m fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef s fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef i fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef x fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class M m
    class S s
    class I i
    class X x
```

**If deployment cannot be repeated reliably, scaling will amplify inconsistency.**

---

## Create an AMI — A Repeatable Starting Point

```mermaid
flowchart LR
    C["🟧 <b>CONFIGURED EC2</b><br/>Linux<br/>Runtime<br/>Application setup"]
    A["💿 <b>CREATE AMI</b><br/>Capture a reusable<br/>machine image"]
    N1["🟧 <b>NEW INSTANCES</b><br/>Launch additional<br/>consistent hosts"]
    C ==> A ==> N1

    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef a fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef n fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class C c
    class A a
    class N1 n
```

**AMI → EC2 instance now; later, container image → container.**

---

## Next: One Instance Is Not Enough

**Our microservice is running successfully on one EC2 instance.**

| 📈 **LOAD** | 💥 **FAILURE** | 🔀 **RESPONSE** |
|---|---|---|
| What happens when demand increases? | What happens when the instance fails? | How can traffic be distributed and capacity added? |

**Lecture #4 — Designing for Scalability and Resilience**

---

## Application

```mermaid
flowchart LR
    CL["Client"]
    subgraph MS1["MS1"]
        PS["Product Service"]
        PDB[("DB")]
        PS --> PDB
    end
    subgraph MS2["MS2"]
        CS["CouponService"]
        CDB[("DB")]
        CS --> CDB
    end
    CL --> PS
    PS -- "COUPONCODE" --> CS

    classDef client fill:#f6ad14,stroke:#b45309,color:#ffffff,stroke-width:2px
    classDef prod fill:#1690f0,stroke:#1e40af,color:#ffffff,stroke-width:2px
    classDef coup fill:#58d130,stroke:#3f6212,color:#ffffff,stroke-width:2px
    class CL client
    class PS,PDB prod
    class CS,CDB coup
    style MS1 fill:#eff6ff,stroke:#1690f0
    style MS2 fill:#f0fdf4,stroke:#58d130
```
