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

Software Design – Cloud Native

Container Design and Deployment Dr. Mary Giblin (Mary.Giblin@tus.ie)

---

Tutorial 5.4 Container Networking in Practice

![image](images/tutorial-5-4-container-m-r969631/page02-1.jpeg)

---

## Container Networking in Practice

How containers find each other before Compose automates the topology

Key question: how does one container reach another container, and why does localhost often fail?

**We will use**

Docker CLI a user-defined bridge network small test containers

**We will prepare for**

Product → Coupon communication database connection names Docker Compose

**We will show that**

each container has its own network context service names are better than container IPs published ports are for external clients

---

## From Concept to Practical Test

Lecture 5.4 introduced the minimal networking ideas. This tutorial makes them observable.

**Evidence to collect**

What network is the container attached to? Can another container reach it by name? Which ports are exposed outside Docker?

**Commands we will use**

```
dockernetwork create app-network
dockerrun ... --network app-network
dockernetwork inspect app-network
```

The aim is not to memorise commands; it is to understand the communication boundary.

---

## The Localhost Trap

Inside a container, localhost means “this container” — not the laptop and not another container.

**Common failure**

```
jdbc:mysql://localhost:3306/servicedb
```

```
# usually wrong from inside Product/Coupon
```

```mermaid
flowchart LR
    n0["Product container"]
    n1["Coupon container"]
    n2["Database<br/>or host"]
    n0 --> n1
    n1 --> n2
```

---

## Clean Start

Remove old test containers and networks so the demonstration is repeatable.

**Windows cmd-friendly cleanup**

```
dockerrm-f app1 app2 coupon-demo product-demo 2>NUL
dockernetwork rmapp-network 2>NUL
```

```
# PowerShell alternative for errors:
# dockerrm-f app1 app2 coupon-demo product-demo
# dockernetwork rmapp-network
```

---

## Create a User-Defined Network

**Create and list**

```
docker network create app-network
docker network ls
```

**Why user-defined?**

containers can discover each other by name better than relying on IP addresses clear boundary for this application

**Compose will later create this kind of network for us automatically.**

```mermaid
flowchart LR
    n0["app-network"]
    n1["future services"]
    n0 --> n1
```

![image](images/tutorial-5-4-container-m-r969631/page07-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\Users\mary>docker network create app-network
49f988131c3bfbae146915046a28793025a47579255b5493834543d28371f1a3
C:\Users\mary>docker network ls
NETWORK ID NAME DRIVER SCOPE
49+988131c3b app-network bridge local
```

---

## Run a Service Container on the Network

**Start a simple HTTP service**

```
dockerrun -d --name coupon-demo \
--network app-network \
nginx
```

**Notice**

no -p option is used the service is not published to your laptop it can still be reached inside the Docker network

```
dockerps
```

**coupon-demo**

**laptop browser nginx:80**

**not connected**

**A service can be reachable internally without being exposed externally.**

![image](images/tutorial-5-4-container-m-r969631/page08-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\users\mary>docker ps
CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES
8b4a25c165cb nginx "/docker-entrypoint.. 6 seconds ago Up 6 seconds 80/tcp coupon-demo
```

---

## Test Name-Based Communication

```
dockerrun --rm--network app-network \
curlimages/curl \
http://coupon-demo
```

```
# expected: nginxwelcome HTML
```

**Use service names, not changing container IP addresses.**

```mermaid
flowchart LR
    n0["Temporary client container"]
    n1["What this proves<br/>Docker DNS can resolve coupon-demo containers on the same network can communicate no container IP was hard-coded"]
    n0 --> n1
```

![image](images/tutorial-5-4-container-m-r969631/page09-1.png)

Terminal text in the image (OCR, check against the picture):

```
Digest: sha256:58adaa4e8dca9c988bae2aba4ab3434a0bb2da16bbe3f92dec39ec7785166777
Status: Downloaded newer image for curlimages/curl:latest
% Total %Received% Xferd Average Speed Time Time Time Current
Dload Upload Total Spent Left Speed
100 896100 896 38929
<!DoCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
<style>
html color scheme light dark; }
body width:35em; margin:0 auto;
```

---

## Demonstrate Why Localhost Fails

**Run from a client container**

```
dockerrun --rm--network app-network \
curlimages/curl \
http://localhost
```

**Why it fails**

localhost points to the temporary client container nginx is running in coupon-demo the correct name is coupon-demo

```
# expected: connection refused / failed
```

This is the same reason jdbc:mysql://localhost:3306 often fails inside an application container.

![image](images/tutorial-5-4-container-m-r969631/page10-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\Users\mary>docker run --rm --network app-network curlimages/curl http://localhost
curl:(7) Failed to connect to localhost:80 after 0 ms: Could not connect to server
What'snext:
```

---

## Publish a Port for External Access

**External access**

```
dockerrun -d --name product-demo \
--network app-network \
-p 8080:80 \
nginx
```

**Meaning of -p**

8080 is the host/laptop port 80 is the container port external clients use the host port

```
# browser: http://localhost:8080
```

```mermaid
flowchart LR
    n0["Browser localhost:8080"]
    n1["Docker host<br/>8080 → 80"]
    n2["product-demo<br/>nginx:80"]
    n0 --> n1
    n1 --> n2
```

![image](images/tutorial-5-4-container-m-r969631/page11-1.png)

![image](images/tutorial-5-4-container-m-r969631/page11-2.png)

Text in the image (OCR, check against the picture):

http://localhost:8080
Welcome to nginx!
If you see this page, nginx is successfully installed and v
configuration is required for the web server, reverse prox

---

## Inspect the Network

**Observe membership**

```
dockernetwork inspect app-network
```

**Look for**

container names internal IP addresses which services share the network

The IPs are evidence, but we avoid depending on them. Names are the stable reference.

![image](images/tutorial-5-4-container-m-r969631/page12-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\Users\mary>docker network inspect app-network
"Name":"app-network",
"Id":"49f988131c3bfbae146915046a28793025a47579255b5493834543d28371f1a3"
"Scope": "local"
"Driver": "bridge",
"EnableIPv4": true,
"EnableIPv6": false,
"IPAM":{
"Driver":"default"
"Options":{},
"Config":[
"Subnet": "172.22.0.0/16"
"Gateway": "172.22.0.1"
```

---

## Apply It to Product and Coupon

**Database**

**Client Browser/Postman**

**Product container**

**Coupon container**

**service**

**Container-friendly names**

```
COUPON_URL=http://coupon:9091
DB_URL=jdbc:mysql://mysql:3306/servicedb
```

**Principle**

the application uses service names not localhost not private container IPs

---

## Troubleshooting Network Failures

**1. Process**

is the service running? docker ps docker logs

**2. Port**

is it listening? container port vs host port is -p needed?

**3. Name / Network**

same Docker network? name resolves? right endpoint?

Use the same diagnostic pattern from EC2: process → port → route/name → response.

---

## What Compose Will Automate

**Manual coordination**

```
dockernetwork create app-network
dockerrun ... product-demo
dockerrun ... coupon-demo
dockerrun ... mysql
```

**Compose file describes**

services networks volumes configuration published ports

```
# plus envvars, volumes, ports, health checks
```

**Compose is not magic — it records the topology we have just built manually.**

---

## Cleanup and Takeaways

**Cleanup**

```
dockerrm-f coupon-demo product-demo
dockernetwork rmapp-network
```

**Key takeaways**

localhost means this container names beat IP addresses publish only external entry points Compose will define the topology

**Next: Multi-container applications with Docker Compose.**
