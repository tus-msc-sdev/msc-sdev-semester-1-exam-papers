# Tutorial 6.1 Building a Multi-Container Application with Docker Compose

| File             | [![pdf] Turorial_#6.1_DockerCompose_Multi-container][o-link] | [![moodle]][m-link] |
|------------------|--------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                              |                     |
| **Author**       | OpenAI                                                       |                     |
| **Created**      | Oct 21, 2026 - 17:44:32                                      |                     |
| **Modification** | Oct 21, 2026 - 17:44:32                                      |                     |
|                  |                                                              |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=979301>
[o-link]: <../original/040-turorial-6-1-dockercompose-multi-container-m-r979301.pdf>
[i-link]: <../md-png/040-turorial-6-1-dockercompose-multi-container-m-r979301.md>

---

From individual containers to a reproducible application topology

| 🧱 **Build on** | 🛠️ **Create** | ✅ **Prove** |
|---|---|---|
| Images, runtime configuration, networks and volumes | A single Compose definition for Product, Coupon and data | Startup, communication, persistence and failure behaviour |

---

## Learning Outcomes

| Outcome | What it means |
|---|---|
| 🗺️ **Describe topology** | Explain Product, Coupon and database as cooperating services. |
| 📝 **Write Compose YAML** | Define services, environment variables, networks and volumes. |
| ▶️ **Run the application** | Use docker compose up, ps, logs and down. |
| 🔎 **Verify behaviour** | Test API calls, persistence and service-to-service communication. |
| 🧭 **Interpret limits** | Explain what Compose solves and what orchestration still adds. |

**Focus: evidence of behaviour, not just “the YAML ran”.**

---

## Why Compose?

Manual coordination becomes fragile once several containers must work together.

```mermaid
flowchart LR
    A["🌉 <b>Create network</b><br/>docker network create<br/>app-net"]
    B["💾 <b>Create volume</b><br/>docker volume create<br/>coupon-data"]
    C["🗄️ <b>Run database</b><br/>docker run mysql ..."]
    D["📦 <b>Run services</b><br/>docker run coupon/product<br/>..."]
    A ==> B ==> C ==> D

    classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef yellow fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class A,D blue
    class B green
    class C yellow
```

The commands work, but the application definition is scattered across terminals, notes and memory.

**Compose captures the application topology in one versioned file.**

---

## Target Application

A local multi-container version of the Product–Coupon system.

```mermaid
flowchart LR
    CL["🧑‍💻 <b>Client</b><br/>Browser / Postman"]
    P(["🛒 <b>Product</b><br/>published port<br/>external entry point"])
    C(["🎟️ <b>Coupon</b><br/>internal service<br/>HTTP API"])
    D[("🗄️ <b>Coupon DB</b><br/>MySQL + volume")]
    CL ==> P ==> C ==> D

    classDef cl fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef d fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class CL cl
    class P p
    class C c
    class D d
```

**Compose will declare the services, network, volume and runtime configuration.**

---

## Project Setup

Keep the folder simple so the Compose file is easy to understand.

**Suggested folder structure**

```text
project-folder/
  compose.yaml
  product-service/
    Dockerfile
    target/productservice.jar
  coupon-service/
    Dockerfile
    target/couponservice.jar
  db-init/
    schema.sql        # optional
    data.sql          # optional
```

| | |
|---|---|
| ✅ **Before you start** | Make sure Product and Coupon images can each run on their own. |
| 🔐 **Keep secrets out of images** | Use runtime configuration rather than baking database settings into the JAR/image. |
| 🏷️ **Use service names** | Within Compose, services reach each other by service name. |

---

## Step 1 — Define the Database Service

Start with the stateful dependency and its persistent volume.

```yaml
# compose.yaml
services:
  docker-mysql:
    container_name: docker-mysql
    image: mysql:8.0.32
    restart: always
    environment:
      MYSQL_DATABASE: servicedb
      MYSQL_ROOT_PASSWORD: test1234
      MYSQL_ROOT_HOST: '%'
    volumes:
      - ./sql:/docker-entrypoint-initdb.d
      - ./mysql-data:/var/lib/mysql
    ports:
      - 6666:3306
    healthcheck:
      test: "/usr/bin/mysql --user=root --password=test1234 --execute \"SHOW DATABASES \""
      interval: 4s
      timeout: 20s
      retries: 5
```

| | |
|---|---|
| 📐 **Design point** | The database container is disposable; the database data should not be. |
| 💾 **Volume** | coupon-data persists MySQL files outside the individual container lifecycle. |
| ➕ **Optional** | SQL files can be mounted into /docker-entrypoint-initdb.d for first-time setup. |

> [!NOTE]
> The slide's "Volume" note names `coupon-data`, but this Compose file keeps the MySQL files in the `./mysql-data` bind mount — later slides call it that.

---

## Step 2 — Add Coupon Service and Product Service (Coupon)

Coupon uses the database service name as its hostname.

**Add to services:**

```yaml
  coupon-app:
    container_name: coupon-app
    image: mgiblin/coupon_app
    restart: on-failure
    ports:
      - 10555:9091
    environment:
      WAIT_HOSTS: mysql:3306
      JAVA_TOOL_OPTIONS: "-XX:-UseContainerSupport"
    depends_on:
      - docker-mysql
```

> [!IMPORTANT]
> `docker-mysql` is the service name. It resolves on the Compose network.

> [!CAUTION]
> **Do not use localhost:** inside Coupon, localhost means the Coupon container itself.

> [!TIP]
> **Published port:** 9091 is published so you can test Coupon directly during the tutorial.

---

## Step 2 — Add Coupon Service and Product Service (Product)

Coupon uses the database service name as its hostname.

**Add to services:**

```yaml
  product-app:
    container_name: product-app
    image: mgiblin/product_app
    restart: on-failure
    ports:
      - 10666:9090
    environment:
      WAIT_HOSTS: mysql:3306
      JAVA_TOOL_OPTIONS: "-XX:-UseContainerSupport"
    depends_on:
      - docker-mysql
      - coupon-app
```

---

## Step 3 — Run and Observe

Bring up the current application and inspect what Compose created.

```bash
docker compose up

# or run in the background
docker compose up -d

# see containers
docker compose ps

# inspect logs
docker compose logs
docker compose logs coupon-app
```

| | |
|---|---|
| ⏳ **Watch for readiness** | A container can exist before the application is ready. |
| 🌉 **Check the network** | Compose creates a default application network automatically. |
| 💾 **Check the volume** | The named volume should be visible with `docker volume ls`. |

---

## Step 4 — Test Coupon

Verify Coupon through the host port published by Compose.

```mermaid
flowchart LR
    E["🔗 <b>Endpoint</b><br/>http://localhost:10555/couponapi/coupons"]
    H{{"💻 <b>Host port</b><br/>10555 on your laptop"}}
    C(["🎟️ <b>Container</b><br/>9091 inside coupon-app"])
    E ==> H ==> C

    classDef e fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef h fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class E e
    class H h
    class C c
```

**Evidence to collect**

```bash
curl http://localhost:10555/couponapi/coupons
# or use Postman to create and retrieve a coupon
```

**If this fails, inspect coupon-app and docker-mysql logs before editing the Compose file.**

---

## Compose as Application Topology

Read the supplied YAML as the concrete local architecture.

```mermaid
flowchart TB
    S["🧩 <b>Services</b><br/>product-app<br/>coupon-app<br/>docker-mysql"]
    P["🔌 <b>Published ports</b><br/>10666 → 9090<br/>10555 → 9091<br/>6666 → 3306"]
    B["📂 <b>Bind mounts</b><br/>./sql → init scripts<br/>./mysql-data → DB files"]
    R["⚙️ <b>Runtime config</b><br/>WAIT_HOSTS<br/>JAVA_TOOL_OPTIONS<br/>MySQL environment"]
    U(["▶️ docker compose up"])
    S --> U
    P --> U
    B --> U
    R --> U

    classDef s fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef r fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef u fill:#ffffff,stroke:#1e293b,color:#1e293b,stroke-width:3px
    class S s
    class P p
    class B b
    class R r
    class U u
```

**One command creates the three-container application and its default network.**

---

## Experiment 1 — Persistence

Prove that MySQL data survives container removal because it is bind-mounted to the host.

```mermaid
flowchart LR
    A["1️⃣ <b>Create data</b><br/>Create a coupon through<br/>localhost:10555."]
    B["2️⃣ <b>Stop runtime</b><br/>docker compose down"]
    C["3️⃣ <b>Recreate</b><br/>docker compose up -d"]
    D["4️⃣ <b>Verify</b><br/>Retrieve the same<br/>coupon."]
    A ==> B ==> C ==> D

    classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef yellow fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class A,D blue
    class B yellow
    class C green
```

**Commands**

```bash
docker compose down
docker compose up -d
curl http://localhost:10555/couponapi/coupons
```

> [!IMPORTANT]
> `./mysql-data` is a host bind mount; `docker compose down -v` does not delete that folder.

---

## Experiment 2 — Service Failure

Stop Coupon and observe how Product behaves when a declared dependency is unavailable.

**Failure commands**

```bash
docker compose stop coupon-app

# call Product through localhost:10666
# observe the response and logs

docker compose logs product-app
docker compose start coupon-app
```

| | |
|---|---|
| ❓ **Question 1** | Does Product remain running when coupon-app is stopped? |
| ❓ **Question 2** | What do the product-app logs show when its dependency is unavailable? |
| ❓ **Question 3** | How does `restart: on-failure` differ from intentionally stopping a container? |

**Use the result to distinguish local restart policy from full orchestration and self-healing.**

---

## Useful Compose Commands

Use the actual service names from this Compose file.

| ❓ What is running? | 📜 What happened? | ▶️ Start it | ⏹️ Stop it |
|---|---|---|---|
| `docker compose ps` | `docker compose logs` | `docker compose up -d` | `docker compose down` |

**Investigation commands**

```bash
docker compose logs coupon-app
docker compose logs product-app
docker compose logs docker-mysql
docker compose exec coupon-app sh
docker compose exec docker-mysql mysql -uroot -ptest1234 servicedb
```

> [!WARNING]
> **Troubleshooting note:** the supplied WAIT_HOSTS value is `mysql:3306`; the Compose service itself is named `docker-mysql`.

---

## What This Compose File Solves

And what still remains outside a single-host Compose environment.

| ✅ **This Compose file provides** | ❌ **Compose still does not provide** |
|---|---|
| one definition for Product, Coupon and MySQL | multi-node scheduling |
| host-to-container port mappings | cluster-level self-healing |
| a default application network | automatic horizontal scaling |
| MySQL init scripts and persistent bind-mounted data | production-grade rolling deployments |
| restart policies and a MySQL health check | cross-host service placement |

**Compose defines the local topology; an orchestrator maintains desired state across hosts at scale.**

---

## Clean Up and Carry Forward

Remove the runtime intentionally while understanding what remains on the host.

**Cleanup**

```bash
docker compose down

# ./mysql-data remains because it is a bind mount
# for a completely fresh DB, stop the stack and
# rename/delete ./mysql-data only when safe to do so
```

| | |
|---|---|
| 1️⃣ **Takeaway 1** | Host ports 10666, 10555 and 6666 map to container ports 9090, 9091 and 3306. |
| 2️⃣ **Takeaway 2** | Product, Coupon and MySQL communicate on the default Compose network. |
| 3️⃣ **Takeaway 3** | MySQL data persists through ./mysql-data, independent of the database container lifecycle. |

**Next: who maintains desired state when containers or nodes fail?**
