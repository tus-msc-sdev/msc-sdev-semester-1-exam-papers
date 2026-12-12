# Exam_Revision#6_Docker_Compose

| File             | [![pdf] Exam_Revision#6_Docker_Compose][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                 |                     |
| **Author**       | OpenAI                                          |                     |
| **Created**      | Nov 19, 2026 - 16:55:45                         |                     |
| **Modification** | Nov 19, 2026 - 16:55:45                         |                     |
|                  |                                                 |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=988350>
[o-link]: <../original/090-exam-revision-6-docker-compose-m-r988350.pdf>
[i-link]: <../md-png/090-exam-revision-6-docker-compose-m-r988350.md>

---

## Docker Compose Revision Tutorial

```mermaid
flowchart LR
    Q1["🔎 <b>1</b><br/>Can services<br/>find each other?"]
    Q2["💾 <b>2</b><br/>Is important<br/>data safe?"]
    Q3["⚙️ <b>3</b><br/>Is config<br/>handled safely?"]
    Q4["🚪 <b>4</b><br/>Is unnecessary<br/>access exposed?"]
    Q5["🚀 <b>5</b><br/>Can the system<br/>start reliably?"]
    Q1 ~~~ Q2 ~~~ Q3 ~~~ Q4 ~~~ Q5

    classDef q1 fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef q2 fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    classDef q3 fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef q4 fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    classDef q5 fill:#ede9fe,stroke:#7c3aed,color:#5b21b6,stroke-width:2px
    class Q1 q1
    class Q2 q2
    class Q3 q3
    class Q4 q4
    class Q5 q5
```

> [!TIP]
> **Exam pattern:** Identify → Explain why it matters → Propose an improvement

---

## Start by reading the configuration as architecture

Product → Coupon → MySQL: three containers, one application topology

```yaml
services:

  product:
    image: product:1.0
    ports:
      - "8080:8080"
    depends_on:
      - coupon

  coupon:
    image: coupon:1.0
    ports:
      - "9091:9091"
    depends_on:
      - db

  db:
    image: mysql:8
    ports:
      - "3306:3306"
    environment:
      MYSQL_DATABASE: servicedb
      MYSQL_ROOT_PASSWORD: password123
```

Product's configuration:

```yaml
server:
  port: 8080

coupon:
  url: http://localhost:9091
```

Coupon's configuration:

```yaml
server:
  port: 9091

spring:
  datasource:
    url: jdbc:mysql://localhost:3306/servicedb
    username: root
    password: password123
```

### What to inspect

- Service-to-service addresses
- Published ports
- Persistent data
- Credentials and user accounts
- Startup order vs readiness
- Configuration tied to one environment

> [!NOTE]
> Read Compose as a system design, not as a list of commands.

---

## Problem 1 — Product uses localhost for Coupon

Inside a container, localhost means "this container"

Current configuration:

```yaml
coupon:
  url: http://localhost:9091
```

Better configuration:

```yaml
coupon:
  url: http://coupon:9091
```

> [!WARNING]
> **Why this matters:** Product would look for port 9091 inside the Product container itself. Compose provides DNS using service names, so Product should address the Coupon service as coupon:9091.

**Mental model: localhost = me • coupon = Coupon service**

---

## Problem 2 — Coupon uses localhost for MySQL

The same network-context mistake appears again

Current configuration:

```yaml
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/servicedb
```

Better configuration:

```yaml
spring:
  datasource:
    url: jdbc:mysql://db:3306/servicedb
```

> [!WARNING]
> **Why this matters:** Coupon would try to find MySQL inside its own container. The Compose database service is named db, so the internal connection should use db:3306.

**Use stable service names, not hard-coded container IP addresses or localhost.**

---

## Problem 3 — MySQL has no persistent storage

Container lifetime and data lifetime should not be the same

```mermaid
flowchart LR
    subgraph WO["❌ Without a volume"]
        direction TB
        A["🗑️ Container removed"] --> B["Writable layer disappears"] --> C["💥 Database records may be lost"]
    end
    subgraph W["✅ With a volume"]
        D["💾 The MySQL container can be replaced<br/>while the named volume remains<br/>available for the next container."]
    end
    WO ==> W

    classDef bad fill:#ffffff,stroke:#dc2626,color:#991b1b
    classDef good fill:#ffffff,stroke:#16a34a,color:#166534
    class A,B,C bad
    class D good
    style WO fill:#fee2e2,stroke:#dc2626,stroke-width:2px
    style W fill:#dcfce7,stroke:#16a34a,stroke-width:2px
```

Named volume:

```yaml
db:
  image: mysql:8
  volumes:
    - db-data:/var/lib/mysql

volumes:
  db-data:
```

> [!IMPORTANT]
> Container lifetime ≠ data lifetime.

---

## Problem 4 — Credentials are hard-coded

Environment-specific and sensitive values should not be embedded in configuration

Current design:

```yaml
environment:
  MYSQL_ROOT_PASSWORD: password123

username: root
password: password123
```

### Better design

- Externalise passwords and environment-specific values
- Use environment variables / secrets mechanisms
- Create a dedicated application database user
- Grant only the permissions the service needs

> [!WARNING]
> **Why this matters:** hard-coded credentials are easy to leak, difficult to rotate and tightly couple the same image/configuration to one environment. Using the MySQL root account also violates least privilege.

**Build once; configure at runtime.**

---

## Problem 5 — MySQL is unnecessarily published to the host

Publish only what external clients actually need

Current configuration:

```yaml
db:
  ports:
    - "3306:3306"
```

```mermaid
flowchart LR
    C[["📄 <b>Current configuration</b><br/>db: ports: - #quot;3306:3306#quot;"]]
    I["🔒 <b>Internal access</b><br/>Coupon can already reach<br/>MySQL on the Compose<br/>network using db:3306."]
    B["✅ <b>Better design</b><br/>Remove the host mapping unless<br/>administrators or external tools<br/>genuinely require it."]
    C ==> I ==> B

    classDef c fill:#0f172a,stroke:#0f172a,color:#ffffff,stroke-width:2px
    classDef i fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class C c
    class I i
    class B b
```

> [!CAUTION]
> **Security consequence:** publishing 3306 creates an additional externally reachable path. Keeping the database internal reduces the exposed attack surface.

**Design principle: publish the edge, not every service.**

---

## Problem 6 — depends_on is startup order, not readiness

A container can exist before the application inside it is usable

```mermaid
flowchart LR
    A["🐬 <b>MySQL<br/>container starts</b>"]
    B["⏳ <b>MySQL still<br/>initialising</b>"]
    C["🎟️ <b>Coupon<br/>starts</b>"]
    D["💥 <b>Connection<br/>attempt fails</b>"]
    A ==> B ==> C ==> D

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef d fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    class A,C a
    class B b
    class D d
```

| 🟣 **depends_on helps with** | 🟢 **It does not prove** |
|---|---|
| Container startup ordering. It can express that Coupon should be started after db is started. | That MySQL is accepting connections or that Coupon is ready to serve useful requests. Add meaningful health checks and/or retry logic. |

> [!IMPORTANT]
> Running ≠ healthy ≠ ready.

---

## The five strongest exam answers

Use one sentence to identify the issue, one to explain the consequence, one to improve it

| Issue | Appropriate improvement |
|---|---|
| Product uses localhost for Coupon | Use `http://coupon:9091` |
| Coupon uses localhost for MySQL | Use `jdbc:mysql://db:3306/servicedb` |
| No persistent DB storage | Attach a named volume |
| Hard-coded credentials / root user | Externalise secrets; use least-privilege DB user |
| MySQL port unnecessarily published | Keep DB internal unless host access is needed |

> [!TIP]
> A very good sixth point: depends_on does not guarantee readiness.
