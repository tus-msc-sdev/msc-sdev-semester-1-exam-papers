# Masters of Science in

| File             | [![pdf] Lecture#5.4 Container Networking Fundamentals][o-link] | [![moodle]][m-link] |
|------------------|----------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                |                     |
| **Author**       | OpenAI                                                         |                     |
| **Created**      | Sep 28, 2026 - 10:42:16                                        |                     |
| **Modification** | Sep 28, 2026 - 10:42:16                                        |                     |
|                  |                                                                |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=969623>
[o-link]: <../original/030-lecture-5-4-container-networking-fundamentals-m-r969623.pdf>
[i-link]: <../md-png/030-lecture-5-4-container-networking-fundamentals-m-r969623.md>

---

Software Design – Cloud Native

Container Design and Deployment Dr. Mary Giblin (Mary.Giblin@tus.ie)

---

**Lecture 5.4**

Build once, use anywhere

![image](images/lecture-5-4-container-m-r969623/page02-1.jpeg)

![image](images/lecture-5-4-container-m-r969623/page02-2.jpeg)

---

## Minimal Container Networking

The small set of networking ideas needed before multi-container applications.

Question to carry forward: what must be reachable, and from where?

```mermaid
flowchart LR
    n0["container"]
    n1["port"]
    n2["network path"]
    n0 --> n1
    n1 --> n2
```

---

## Why Networking Appears Now

A container can run successfully but still be unreachable.

A successful container start does not automatically mean the service is accessible.

```mermaid
flowchart LR
    n0["A process is running<br/>inside the container"]
    n1["The application listens<br/>on an internal port"]
    n2["Clients need a network path to it"]
    n0 --> n1
    n1 --> n2
```

---

## Minimal Mental Model

Think in terms of boundary, port and path.

Troubleshooting always asks: is the process running, is the port listening, and is the path allowed?

```mermaid
flowchart LR
    n0["CONTAINER<br/>Own process view<br/>Own filesystem view<br/>Own network view"]
    n1["APPLICATION PORT<br/>The service listens inside the container, for example port 8080 or<br/>9091."]
    n2["NETWORK PATH<br/>Something outside the container must have a valid route to that port."]
    n0 --> n1
    n1 --> n2
```

---

## Internal Port vs Published Port

The container has its own port; the host may publish a different one.

```
docker run -d \
-p 8080:80 \
--name web nginx
```

The left side of -p is the host port. The right side is the container port.

```mermaid
flowchart LR
    n0["CLIENT<br/>Browser / curl /<br/>Postman"]
    n1["HOST port 8080"]
    n2["CONTAINER app listens on port 80"]
    n0 --> n1
    n1 --> n2
```

---

## Without Publishing, External Clients Cannot Reach It

A service can be alive internally but invisible externally.

Container-only service

Published service

Host 8080 → Container 80

App listens on 80 No published host port

External client can test it

Internal only

Published deliberately

```
# no external access
docker run -d nginx
```

```
# host port published
docker run -d -p 8080:80 nginx
```

---

## The “localhost” Trap

localhost means “this network context”, not “the whole application”.

Inside Product container

Inside Coupon container localhost = Product

localhost = Coupon

On your laptop localhost = your laptop

container

container

This is why hard-coded localhost URLs break when services move into separate containers.

```
Bad for separate containers:
http://localhost:9091/coupon
```

```
Better idea:
http://coupon:9091/coupon
```

---

## A User-Defined Bridge Network

A simple private network for containers on the same host.

```
docker network create app-net
docker run --network app-net --name coupon ...
docker run --network app-net --name product ...
```

A shared network creates a controlled communication space.

```mermaid
flowchart LR
    n0["product container"]
    n1["coupon container"]
    n2["db container or external<br/>DB"]
    n0 --> n1
    n1 --> n2
```

---

## Use Service Names, Not Container IPs

Container IP addresses are operational details. Names express intent.

Avoid

Prefer

http://172.18.0.3:9091

http://coupon:9091

A container may be replaced; a service role remains. This is the same design idea as using an ALB endpoint rather than hard-coding one EC2 instance.

---

## Publish Only the Edge

Internal communication does not always need external exposure.

Not every container should be reachable from outside the host. Networking is part of the architecture and security boundary.

```mermaid
flowchart LR
    n0["External client<br/>Postman / browser"]
    n1["Product published port"]
    n2["Coupon internal only"]
    n0 --> n1
    n1 --> n2
```

---

## Minimal Troubleshooting Sequence

Use the same evidence-first approach as EC2 deployment.

process running?

port listening?

published if needed?

right hostname?

same network?

HTTP response?

Different symptoms point to different layers of the container network path.

---

## Prepare for Multi-Container Apps

The networking concepts now have a purpose.

Networking asks: what should talk to what? Compose will let us define services, networks, volumes and configuration together.

```mermaid
flowchart LR
    n0["Product container"]
    n1["Coupon container"]
    n2["Persistent<br/>data"]
    n0 --> n1
    n1 --> n2
```

---

## Key Takeaways

Enough networking to reason about the next step.

- A container has its own network context
- A running service is not automatically reachable
- Publishing maps a host port to a container port
- localhost changes meaning inside containers
- User-defined networks support service-to-service communication
- Publish only what external clients need

Next: define a multi-container application rather than starting every container by hand.
