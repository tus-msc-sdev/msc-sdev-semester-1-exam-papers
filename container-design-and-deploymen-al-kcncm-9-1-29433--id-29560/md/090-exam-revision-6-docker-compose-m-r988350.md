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

1 Can services find each other?

5 Can the system start reliably?

## Docker Compose Revision Tutorial

2 Is important data safe?

3 Is config handled safely?

4 Is unnecessary access exposed?

## Start by reading the configuration as architecture

Product → Coupon → MySQL: three containers, one application topology

```
services: product: image: product:1.0 ports: "8080:8080" 1 depends_on: coupon 1 coupon: image: coupon:1.0 ports: "9091:9091" depends_on: db 1 db: image: mysql:8 ports: "3306:3306" environment: MYSQL DATABASE: servicedb MYSQL_ROOT_PASSWORD: password123
```

```
server: port: 8080 coupon: url: http://1ocalhost:9091
```

```
server: port: 9091 spring: datasource: url: jdbc:mysql://localhost:3306/servicedb username: root password: password123
```

## What to inspect

- Service-to-service addresses
- Published ports
- Persistent data
- Credentials and user accounts
- Startup order vs readiness
- Configuration tied to one environment

## Problem 1 -Product uses localhost for Coupon

Inside a container, localhost means "this container"

![Image](images/exam-revision-6-docker-compose-m-r988350/image-001.png)

## Why this matters

Product would look for port 9091 inside the Product container itself. Compose provides DNS using service names, so Product should address the Coupon service as coupon:9091.

## Problem 2 -Coupon uses localhost for MySQL

The same network-context mistake appears again

![Image](images/exam-revision-6-docker-compose-m-r988350/image-002.png)

## Why this matters

Coupon would try to find MySQL inside its own container. The Compose database service is named db, so the internal connection should use db:3306.

Use stable service names, not hard-coded container IP addresses or localhost.

## Problem 3 -MySQL has no persistent storage

Container lifetime and data lifetime should not be the same

## Without a volume

Container removed ↓ Writable layer disappears ↓

Database records may be lost

![Image](images/exam-revision-6-docker-compose-m-r988350/image-003.png)

## Named volume

db:

image: mysql:8

volumes:

- db-data:/var/lib/mysql

volumes: db-data:

## With a volume

The MySQL container can be replaced while the named volume remains available for the next container.

## Problem 4 -Credentials are hard-coded

Environment-specific and sensitive values should not be embedded in configuration

## Current design

environment:

MYSQL\_ROOT\_PASSWORD: password123

username: root password: password123

![Image](images/exam-revision-6-docker-compose-m-r988350/image-004.png)

## Why this matters

Hard-coded credentials are easy to leak, difficult to rotate and tightly couple the same image/configuration to one environment. Using the MySQL root account also violates least privilege.

## Better design

- Externalise passwords and environment-specific values
- Use environment variables / secrets mechanisms
- Create a dedicated application database user
- Grant only the permissions the service needs

## Problem 5 -MySQL is unnecessarily published to the host

Publish only what external clients actually need

## Current configuration

db: ports: - "3306:3306"

![Image](images/exam-revision-6-docker-compose-m-r988350/image-005.png)

![Image](images/exam-revision-6-docker-compose-m-r988350/image-006.png)

## Security consequence

Publishing 3306 creates an additional externally reachable path. Keeping the database internal reduces the exposed attack surface.

## Internal access

Coupon can already reach MySQL on the Compose network using db:3306.

## Better design

Remove the host mapping unless administrators or external tools genuinely require it.

## Problem 6-depends\_on is startup order, not readiness

A container can exist before the application inside it is usable

![Image](images/exam-revision-6-docker-compose-m-r988350/image-007.png)

## depends\_on helps with

Container startup ordering. It can express that Coupon should be started after db is started.

## It does not prove

That MySQL is accepting connections or that Coupon is ready to serve useful requests. Add meaningful health checks and/or retry logic.

## The five strongest exam answers

Use one sentence to identify the issue, one to explain the consequence, one to improve it

| Issue Issue                        | Appropriate improvement Appropriate improvement  |
| ---------------------------------- | ------------------------------------------------ |
| Product uses localhost for Coupon  | Use http://coupon:9091                           |
| Coupon uses localhost for MySQL    | Use jdbc:mysql://db:3306/servicedb               |
| No persistent DB storage           | Attach a named volume                            |
| Hard-coded credentials / root user | Externalise secrets; use least-privilege DB user |
| MySQL port unnecessarily published | Keep DB internal unless host access is needed    |
