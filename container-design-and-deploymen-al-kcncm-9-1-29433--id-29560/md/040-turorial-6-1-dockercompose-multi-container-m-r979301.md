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

<!-- -->

From individual containers to a reproducible application topology

Build on
Images, runtime configuration,
networks and volumes

Create
A single Compose definition for
Product, Coupon and data

Prove
Startup, communication,
persistence and failure
behaviour

---

## Learning Outcomes

Describe topology
Explain Product, Coupon and database
as cooperating services.

Write Compose YAML
Define services, environment variables,
networks and volumes.

Run the application
Use docker compose up, ps, logs and
down.

Verify behaviour
Test API calls, persistence and service-to-
service communication.

Interpret limits
Explain what Compose solves and what
orchestration still adds.

Focus: evidence of behaviour, not just “the YAML ran”.

Container Design & Deployment - Tutorial 6.1

---

## Why Compose?

Manual coordination becomes fragile once several containers must work together.

Create network
docker network create
app-net

Create volume
docker volume create
coupon-data

Run database

Run services

docker run mysql ...

docker run coupon/product
...

The commands work, but the application definition is scattered across terminals, notes and memory.

Compose captures the application topology in one versioned file.

Container Design & Deployment - Tutorial 6.1

---

## Target Application

A local multi-container version of the Product–Coupon system.

Client

Browser / Postman

Product

published port
external entry point

Coupon

internal service
HTTP API

Coupon DB

MySQL + volume

Compose will declare the services, network, volume and runtime configuration.

---

## Project Setup

Keep the folder simple so the Compose file is easy to understand.

Suggested folder structure

project-folder/
compose.yaml
product-service/

Dockerfile
target/product-service.jar

coupon-service/
Dockerfile
target/coupon-service.jar

db-init/

schema.sql        # optional
data.sql          # optional

Before you start

Make sure Product and Coupon images can each run on their own.

Keep secrets out of images
Use runtime configuration rather than baking database settings into
the JAR/image.

Use service names

Within Compose, services reach each other by service name.

---

## Step 1 — Define the Database Service

Start with the stateful dependency and its persistent volume.

compose.yaml
services:

docker-mysql:

container_name: docker-mysql
image: mysql:8.0.32
restart: always
environment:

MYSQL_DATABASE: service-db
MYSQL_ROOT_PASSWORD: test1234
MYSQL_ROOT_HOST: '%'

volumes:

- ./sql:/docker-entrypoint-initdb.d
- ./mysql-data:/var/lib/mysql

ports:

- 6666:3306

health-check:

Design point

The database container is disposable; the database data
should not be.

Volume
coupon-data persists MySQL files outside the
individual container lifecycle.

Optional

SQL files can be mounted into /docker-entrypoint-
initdb.d for first-time setup.

test: "/usr/bin/mysql --user=root --password=test1234 --execute \"SHOW DATABASES \""
interval: 4s
timeout: 20s
retries: 5

---

## Step 2 — Add Coupon Service and Product Service

Coupon uses the database service name as its hostname.

Add to services:

coupon-app:

container_name: coupon-app
image: m-giblin/coupon_app
restart: on-failure
ports:

- 10555:9091

environment:

WAIT_HOSTS: mysql:3306
JAVA_TOOL_OPTIONS: "-XX:-UseContainerSupport"

depends_on:

- docker-mysql

Important

docker-mysql is the service name. It resolves on
the Compose network.

Do not use localhost

Inside Coupon, localhost means the Coupon
container itself.

Published port

9091 is published so you can test Coupon
directly during the tutorial.

---

## Step 2 — Add Coupon Service and Product Service

Coupon uses the database service name as its hostname.

Add to services:

product-app:

container_name: product-app
image: m-giblin/product_app
restart: on-failure
ports:

- 10666:9090

environment:

WAIT_HOSTS: mysql:3306
JAVA_TOOL_OPTIONS: "-XX:-UseContainerSupport"

depends_on:

- docker-mysql
- coupon-app

---

## Step 3 — Run and Observe

Bring up the current application and inspect what Compose created.

Commands

docker compose up

## or run in the background

docker compose up -d

## see containers

docker compose ps

## inspect logs

docker compose logs
docker compose logs coupon-app

Watch for readiness

A container can exist before the application is ready.

Check the network

Compose creates a default application network
automatically.

Check the volume

The named volume should be visible with docker volume ls.

---

## Step 4 — Test Coupon

Verify Coupon through the host port published by Compose.

**Endpoint**  
<http://localhost:10555/couponapi/coupons>

**Host port**  
10555 on your laptop

**Container**  
9091 inside coupon-app

**Evidence to collect**  

```docker
curl <http://localhost:10555/couponapi/coupons>
# or use Postman to create and retrieve a coupon
```

If this fails, inspect coupon-app and docker-mysql logs before editing the Compose file.

---

## Compose as Application Topology

Read the supplied YAML as the concrete local architecture.

**Services**  
product-app  
coupon-app  
docker-mysql  

**Published ports**  
10666 → 9090  
10555 → 9091  
6666 → 3306  

**Bind mounts**  
./sql → init scripts  
./mysql-data → DB files

**Runtime config**  
WAIT_HOSTS  
JAVA_TOOL_OPTIONS  
MySQL environment  

docker compose up

**One command creates the three-container application and its default network.**

---

## Experiment 1 — Persistence

Prove that MySQL data survives container removal because it is bind-mounted to the host.

1. Create data
   Create a coupon through localhost:10555.

2. Stop runtime
   docker compose down

3. Recreate
   docker compose up -d

4. Verify
   Retrieve the same coupon.

Commands

```docker
docker compose down
docker compose up -d
curl <http://localhost:10555/couponapi/coupons>
```

**Important: ./mysql-data is a host bind mount; docker compose down -v does not delete that folder.**

---

## Experiment 2 — Service Failure

Stop Coupon and observe how Product behaves when a declared dependency is unavailable.

Failure commands

docker compose stop coupon-app

\# call Product through localhost:10666  
\# observe the response and logs

docker compose logs product-app
docker compose start coupon-app

Question 1  
Does Product remain running when coupon-app is stopped?

Question 2  
What do the product-app logs show when its dependency is unavailable?

Question 3  
How does restart: on-failure differ from intentionally stopping a container?

**Use the result to distinguish local restart policy from full orchestration and self-healing.**

---

## Useful Compose Commands

Use the actual service names from this Compose file.

What is running?  
docker compose ps

What happened?  
docker compose logs

Start it  
docker compose up -d

Stop it  
docker compose down

Investigation commands

```docker
docker compose logs coupon-app
docker compose logs product-app
docker compose logs docker-mysql
docker compose exec coupon-app sh
docker compose exec docker-mysql mysql -u root -p test1234 service-db
```

**Troubleshooting note: the supplied WAIT_HOSTS value is mysql:3306; the Compose service itself is named docker-mysql.**

---

## What This Compose File Solves

And what still remains outside a single-host Compose environment.

**This Compose file provides**  

- one definition for Product, Coupon and MySQL
- host-to-container port mappings
- a default application network
- MySQL init scripts and persistent bind-mounted data
- restart policies and a MySQL health check

**Compose still does not provide**  

- multi-node scheduling
- cluster-level self-healing
- automatic horizontal scaling
- production-grade rolling deployments
- cross-host service placement

**Compose defines the local topology; an orchestrator maintains desired state across hosts at scale.**

---

## Clean Up and Carry Forward

Remove the runtime intentionally while understanding what remains on the host.

Cleanup

docker compose down

\# ./mysql-data remains because it is a bind mount
\# for a completely fresh DB, stop the stack and
\# rename/delete ./mysql-data only when safe to do so

Takeaway 1  
Host ports 10666, 10555 and 6666 map to container ports 9090, 9091 and 3306.

Takeaway 2  
Product, Coupon and MySQL communicate on the default Compose network.

Takeaway 3  
MySQL data persists through ./mysql-data, independent of the database container lifecycle.

**Next: who maintains desired state when containers or nodes fail?**
