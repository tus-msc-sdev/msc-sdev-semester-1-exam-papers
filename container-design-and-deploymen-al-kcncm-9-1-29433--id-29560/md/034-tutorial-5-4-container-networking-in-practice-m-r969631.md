# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Tutorial#5.4 Container Networking in Practice][o-link] | [![moodle]][m-link] |
|------------------|----------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                |                     |
| **Author**       | mary                                                           |                     |
| **Created**      | Sep 28, 2026 - 13:28:43                                        |                     |
| **Modification** | Sep 28, 2026 - 13:28:43                                        |                     |
|                  |                                                                |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=969631>
[o-link]: <../original/034-tutorial-5-4-container-networking-in-practice-m-r969631.pdf>
[i-link]: <../md-png/034-tutorial-5-4-container-networking-in-practice-m-r969631.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Tutorial 5.4 Container Networking in Practice

![Banner: "Container Design and Deployment" over stacked shipping containers and a crane](images/tutorial-5-4-container-m-r969631/page02-1.jpeg)

---

## Container Networking in Practice

How containers find each other before Compose automates the topology

> [!IMPORTANT]
> **Key question:** how does one container reach another container, and why does localhost often fail?

| 🎯 **We will show that** | 🧰 **We will use** | ➡️ **We will prepare for** |
|---|---|---|
| each container has its own network context | Docker CLI | Product → Coupon communication |
| service names are better than container IPs | a user-defined bridge network | database connection names |
| published ports are for external clients | small test containers | Docker Compose |

---

## From Concept to Practical Test

Lecture 5.4 introduced the minimal networking ideas. This tutorial makes them observable.

**Commands we will use**

```bash
docker network create app-network
docker run ... --network app-network
docker network inspect app-network
```

**Evidence to collect**

- What network is the container attached to?
- Can another container reach it by name?
- Which ports are exposed outside Docker?

**The aim is not to memorise commands; it is to understand the communication boundary.**

---

## The Localhost Trap

```mermaid
flowchart LR
    P(["🛒 Product<br/>container"]) ==> C(["🎟️ Coupon<br/>container"]) ==> D[("🗄️ Database<br/>or host")]

    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef d fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class P p
    class C c
    class D d
```

**Inside a container, localhost means “this container” — not the laptop and not another container.**

**Common failure**

```text
jdbc:mysql://localhost:3306/servicedb   # usually wrong from inside Product/Coupon
```

---

## Clean Start

Remove old test containers and networks so the demonstration is repeatable.

**Windows cmd-friendly cleanup**

```bat
docker rm -f app1 app2 coupon-demo product-demo 2>NUL
docker network rm app-network 2>NUL

# PowerShell alternative for errors:
# docker rm -f app1 app2 coupon-demo product-demo
# docker network rm app-network
```

---

## Create a User-Defined Network

**Create and list**

```bash
docker network create app-network
docker network ls
```

> [!TIP]
> **Why user-defined?**
>
> - containers can discover each other by name
> - better than relying on IP addresses
> - clear boundary for this application

```mermaid
flowchart LR
    N{{"🌉 app-network"}} ==> F(["🧩 future services"])

    classDef n fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef f fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px,stroke-dasharray: 5 4
    class N n
    class F f
```

```console
C:\Users\mary>docker network create app-network
49f988131c3bfbae146915046a28793025a47579255b5493834543d28371f1a3

C:\Users\mary>docker network ls
NETWORK ID     NAME          DRIVER    SCOPE
49f988131c3b   app-network   bridge    local
```

**Compose will later create this kind of network for us automatically.**

---

## Run a Service Container on the Network

**Start a simple HTTP service**

```bash
docker run -d --name coupon-demo \
  --network app-network \
  nginx

docker ps
```

> [!NOTE]
> **Notice**
>
> - no `-p` option is used
> - the service is not published to your laptop
> - it can still be reached inside the Docker network

```mermaid
flowchart LR
    subgraph NET["🌉 app-network"]
        C(["🎟️ <b>coupon-demo</b><br/>nginx:80"])
    end
    L["💻 <b>laptop browser</b><br/>not connected"]
    L x-.-x C

    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef l fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class C c
    class L l
    style NET fill:#f5f3ff,stroke:#7c3aed,stroke-width:2px,stroke-dasharray: 6 4
```

```console
C:\Users\mary>docker ps
CONTAINER ID   IMAGE   COMMAND                  CREATED         STATUS         PORTS    NAMES
8b4a25c165cb   nginx   "/docker-entrypoint.…"   6 seconds ago   Up 6 seconds   80/tcp   coupon-demo
```

**A service can be reachable internally without being exposed externally.**

---

## Test Name-Based Communication

**Temporary client container**

```bash
docker run --rm --network app-network \
  curlimages/curl \
  http://coupon-demo

# expected: nginx welcome HTML
```

```mermaid
flowchart LR
    subgraph NET["🌉 app-network"]
        direction LR
        T(["🧪 temporary<br/>curlimages/curl"]) == "http://coupon-demo" ==> C(["🎟️ coupon-demo<br/>nginx:80"])
    end

    classDef t fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class T t
    class C c
    style NET fill:#f5f3ff,stroke:#7c3aed,stroke-width:2px,stroke-dasharray: 6 4
```

> [!TIP]
> **What this proves**
>
> - Docker DNS can resolve coupon-demo
> - containers on the same network can communicate
> - no container IP was hard-coded

```console
C:\Users\mary>docker run --rm --network app-network curlimages/curl http://coupon-demo
…
Digest: sha256:58adaa4e8dca9c988bae2aba4ab3434a0bb2da16bbe3f92dec39ec7785166777
Status: Downloaded newer image for curlimages/curl:latest
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100   896  100   896    0     0  38929      0 --:--:-- --:--:-- --:--:--     0
<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
<style>
html { color-scheme: light dark; }
body { width: 35em; margin: 0 auto;
```

**Use service names, not changing container IP addresses.**

---

## Demonstrate Why Localhost Fails

**Run from a client container**

```bash
docker run --rm --network app-network \
  curlimages/curl \
  http://localhost

# expected: connection refused / failed
```

> [!WARNING]
> **Why it fails**
>
> - localhost points to the temporary client container
> - nginx is running in coupon-demo
> - the correct name is coupon-demo

```console
C:\Users\mary>docker run --rm --network app-network curlimages/curl http://localhost
curl: (7) Failed to connect to localhost:80 after 0 ms: Could not connect to server

What's next:
```

**This is the same reason `jdbc:mysql://localhost:3306` often fails inside an application container.**

---

## Publish a Port for External Access

**External access**

```bash
docker run -d --name product-demo \
  --network app-network \
  -p 8080:80 \
  nginx

# browser: http://localhost:8080
```

| Meaning of `-p 8080:80` | |
|---|---|
| `8080` | the host/laptop port |
| `80` | the container port |
| | external clients use the host port |

```mermaid
flowchart LR
    B["🌐 <b>Browser</b><br/>localhost:8080"] ==> H{{"🖥️ <b>Docker host</b><br/>8080 → 80"}} ==> P(["🛒 <b>product-demo</b><br/>nginx:80"])

    classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef h fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class B b
    class H h
    class P p
```

```console
C:\Users\mary>docker run -d --name product-demo --network app-network -p 8080:80 nginx
d9d1def5e4944371d99295f6714ceb9103d775293f144556e31819c2229d86f4
```

![Browser at http://localhost:8080 showing the "Welcome to nginx!" page](images/tutorial-5-4-container-m-r969631/page11-2.png)

---

## Inspect the Network

**Observe membership**

```bash
docker network inspect app-network
```

**Look for**

- container names
- internal IP addresses
- which services share the network

```console
C:\Users\mary>docker network inspect app-network
[
    {
        "Name": "app-network",
        "Id": "49f988131c3bfbae146915046a28793025a47579255b5493834543d28371f1a3",
        "Created": "2026-09-28T12:09:51.684530767Z",
        "Scope": "local",
        "Driver": "bridge",
        "EnableIPv4": true,
        "EnableIPv6": false,
        "IPAM": {
            "Driver": "default",
            "Options": {},
            "Config": [
                {
                    "Subnet": "172.22.0.0/16",
                    "Gateway": "172.22.0.1"
                }
            ]
        },
…
```

**The IPs are evidence, but we avoid depending on them. Names are the stable reference.**

---

## Apply It to Product and Coupon

```mermaid
flowchart LR
    CL["🧑‍💻 <b>Client</b><br/>Browser/Postman"] ==> P(["🛒 <b>Product</b><br/>container"]) ==> C(["🎟️ <b>Coupon</b><br/>container"]) ==> D[("🗄️ <b>Database</b><br/>service")]

    classDef cl fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef d fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    class CL cl
    class P p
    class C c
    class D d
```

**Container-friendly names**

```properties
COUPON_URL=http://coupon:9091
DB_URL=jdbc:mysql://mysql:3306/servicedb
```

> [!TIP]
> **Principle:** the application uses service names — not localhost, not private container IPs.

---

## Troubleshooting Network Failures

```mermaid
flowchart LR
    A["1️⃣ <b>Process</b><br/>is the service running?<br/>docker ps<br/>docker logs"]
    B["2️⃣ <b>Port</b><br/>is it listening?<br/>container port vs host port<br/>is -p needed?"]
    C["3️⃣ <b>Name / Network</b><br/>same Docker network?<br/>name resolves?<br/>right endpoint?"]
    A ==> B ==> C

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class A a
    class B b
    class C c
```

**Use the same diagnostic pattern from EC2: process → port → route/name → response.**

---

## What Compose Will Automate

**Manual coordination**

```bash
docker network create app-network
docker run ... product-demo
docker run ... coupon-demo
docker run ... mysql

# plus env vars, volumes, ports, health checks
```

```mermaid
mindmap
  root((📄 Compose file describes))
    🧩 services
    🌉 networks
    💾 volumes
    ⚙️ configuration
    🔌 published ports
```

**Compose is not magic — it records the topology we have just built manually.**

---

## Cleanup and Takeaways

**Cleanup**

```bash
docker rm -f coupon-demo product-demo
docker network rm app-network
```

> [!NOTE]
> **Key takeaways**
>
> - localhost means this container
> - names beat IP addresses
> - publish only external entry points
> - Compose will define the topology

**Next: Multi-container applications with Docker Compose.**
