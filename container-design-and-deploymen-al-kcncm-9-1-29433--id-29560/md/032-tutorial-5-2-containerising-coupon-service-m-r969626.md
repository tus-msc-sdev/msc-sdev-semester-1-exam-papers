# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Tutorial#5.2 Containerising Coupon Service][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                             |                     |
| **Author**       | OpenAI                                                      |                     |
| **Created**      | Sep 27, 2026 - 21:27:46                                     |                     |
| **Modification** | Sep 27, 2026 - 21:27:46                                     |                     |
|                  |                                                             |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=969626>
[o-link]: <../original/032-tutorial-5-2-containerising-coupon-service-m-r969626.pdf>
[i-link]: <../md-png/032-tutorial-5-2-containerising-coupon-service-m-r969626.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Tutorial #5.2 Containerising Coupon Service

![Stacks of coloured shipping containers beside a truck at sunset](images/tutorial-5-2-containerising-m-r969626/page02-1.jpeg)

![Small diagram: an IMAGE (yellow hexagon) becomes a CONTAINER (green box): build once, run consistently](images/tutorial-5-2-containerising-m-r969626/page02-2.png)

![Docker logo: a whale carrying containers](images/tutorial-5-2-containerising-m-r969626/page02-3.png)

---

## Tutorial Outcomes

What you should be able to do by the end

| Outcome | What it means |
|---|---|
| 🏗️ **Build an image** | Create a repeatable Coupon container image from a Maven-built JAR. |
| ▶️ **Run a container** | Start Coupon as a container with a published port and runtime configuration. |
| 🔎 **Gather evidence** | Use docker commands, curl/Postman and logs to prove the container works. |
| 💬 **Explain decisions** | Identify what belongs in the image and what remains external. |
| ➡️ **Prepare for next step** | See why multi-container apps need coordination. |

---

## Where This Fits

From concept to practical packaging

```mermaid
flowchart LR
    L5["📖 <b>Lecture 5</b><br/>Why containers?"]
    T51["🛠️ <b>Tutorial 5.1</b><br/>Run and observe containers"]
    L52["📖 <b>Lecture 5.2</b><br/>Design images"]
    T52["🛠️ <b>Tutorial 5.2</b><br/>Containerise Coupon"]
    L5 ==> T51 ==> L52 ==> T52

    classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef yellow fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef purple fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:3px
    class L5 blue
    class T51 green
    class L52 yellow
    class T52 purple
```

**Today we turn the Coupon Service into a runnable image and prove it works as a container.**

---

## Tutorial Goal Architecture

One service container, external configuration and external data

```mermaid
flowchart LR
    CL["🧑‍💻 <b>Client</b><br/>Browser<br/>Postman<br/>curl"]
    subgraph DH["🐳 Docker Host · ⚙️ Docker Engine"]
        C(["📦 Coupon container<br/>Port published"])
    end
    DB[("🗄️ <b>External Data</b><br/>MySQL / RDS<br/>Persistent state")]
    CL == "HTTP :9091" ==> C
    C == "JDBC :3306" ==> DB

    classDef cl fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef db fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class CL cl
    class C c
    class DB db
    style DH fill:#f0fdf4,stroke:#16a34a,stroke-width:2px
```

> [!IMPORTANT]
> **Important boundary:** the image packages Coupon and its runtime assumptions. The database endpoint, credentials and environment-specific settings are supplied at runtime.

---

## Starting Point

We begin with a working Coupon application

```mermaid
flowchart LR
    A["🍃 <b>Provided application</b><br/>Spring Boot Coupon Service<br/>REST API<br/>Maven project"]
    B[/"☕ <b>Build artifact</b><br/>JAR created by Maven<br/>Not the whole deployment yet"/]
    C{{"🧩 <b>Runtime need</b><br/>Java runtime<br/>Port 9091<br/>Database configuration"}}
    A ==> B ==> C

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class A a
    class B b
    class C c
```

```bash
mvn clean package

ls target/*.jar
```

---

## What Belongs in the Image?

Separate reusable package from environment-specific values

| 📦 **Put inside the image** | 🔒 **Keep outside the image** |
|---|---|
| Java runtime or suitable base image | Database endpoint |
| Coupon JAR | Database password |
| Required runtime files | Environment profile |
| Default startup command | Secrets and credentials |
| Expected application port | Persistent application data |

**Same image; different runtime configuration.**

---

## Dockerfile Roadmap

A repeatable recipe for the Coupon image

```mermaid
flowchart TB
    S1["1️⃣ <b>Base runtime</b><br/>Start from a Java image"]
    S2["2️⃣ <b>Working directory</b><br/>Choose where the app lives"]
    S3["3️⃣ <b>Copy JAR</b><br/>Add the built artifact"]
    S4["4️⃣ <b>Expose port</b><br/>Document expected port"]
    S5["5️⃣ <b>Start command</b><br/>Run the Spring Boot app"]
    S1 ==> S2 ==> S3 ==> S4 ==> S5

    classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    class S1,S3,S5 green
    class S2,S4 blue
```

---

## Create the Dockerfile

A first-pass image definition for Coupon

```dockerfile
#Start with a base image containing Java runtime
FROM eclipse-temurin:17-jre
WORKDIR /app
COPY target/couponservice.jar app.jar
EXPOSE 9091
ENTRYPOINT ["java", "-jar", "app.jar"]
```

| Instruction | What it does |
|---|---|
| `FROM` | Defines the base runtime we inherit from. |
| `COPY` | Adds the Coupon artifact to the image. |
| `ENTRYPOINT` | Defines the main process of the container. |
| `EXPOSE` | Documents the port. It does not publish the port by itself. |

---

## Control the Build Context

Only send what the image build needs

```text
# .dockerignore
target/classes/
target/test-classes/
.git/
.idea/
*.log
*.tmp
```

The project in the IDE, with the `Dockerfile` at its root:

```text
couponservice [boot] [devtools]
├── src/main/resources
├── src/test/resources
├── JRE System Library [JavaSE-17]
├── Maven Dependencies
├── src/main/java
├── src/test/java
├── target/generated-sources/annotations
├── target/generated-test-sources/test-annotations
├── sql
├── src
├── target
│   ├── generated-sources
│   ├── generated-test-sources
│   ├── maven-archiver
│   ├── maven-status
│   ├── couponservice.jar
│   └── couponservice-0.0.1-SNAPSHOT.jar.original
└── Dockerfile
```

| | |
|---|---|
| ❓ **Why it matters** | The build context is copied to the Docker daemon. Large or sensitive files should not be included. |
| 📐 **Design principle** | Copy only what is required to run the application. |
| 🔐 **Security principle** | Do not accidentally include secrets, IDE files or logs. |

---

## Build the Image

Turn the Dockerfile into a versioned deployment artifact

```bash
docker build -t coupon:0.1 .

docker images

docker image inspect coupon:0.1
```

```console
IMAGE                               ID             DISK USAGE   CONTENT SIZE   EXTRA
coupon:0.1                          2fc61a7a718f        351MB             0B
gcr.io/k8s-minikube/kicbase:v0.0.34 5f58fddaff43       1.14GB             0B    U
```

| | |
|---|---|
| 🏷️ **Tag deliberately** | `coupon:0.1` identifies the image version used in this tutorial. |
| 🔎 **Look for evidence** | The image should appear in `docker images` after a successful build. |
| 💥 **Build failures are useful** | They usually reveal an incorrect path, wrong JAR name or missing build artifact. |

---

## Run the Coupon Container

Create a running instance from the image

```bash
docker run -d --name coupon1 \
  -p 9091:9091 \
  -e DB_HOST=<rds-or-mysql-host> \
  -e DB_USERNAME=<user> \
  -e DB_PASSWORD=<password> \
  coupon:0.1
```

| Flag | Meaning |
|---|---|
| `-d` | Run detached so the container continues in the background. |
| `-p 9091:9091` | Publish host port 9091 to container port 9091. |
| `-e` | Supply runtime configuration without rebuilding the image. |

The run in the lecture, with Spring's own datasource variables and a local MySQL:

```console
C:\LectureNotes\2026_2027\ContainerDesign\wk3\Code\couponservice\couponservice\couponservice>docker run -d --name coupon -p 9091:9091 -e SPRING_DATASOURCE_URL=jdbc:mysql://host.docker.internal:3306/servicedb -e SPRING_DATASOURCE_USERNAME=root -e SPRING_DATASOURCE_PASSWORD= coupon:0.1
8807ea51428e02a0d8b965251f1e0f0a67595d6c72199ac6840827425759d9a1
```

---

## Verify from the Client Side

A running container is not enough: test the service

```bash
docker ps

curl -i http://localhost:9091/actuator/health

curl -i http://localhost:9091/couponapi/coupons
```

| | |
|---|---|
| ⚙️ **Process evidence** | `docker ps` shows that the container exists and is running. |
| 🔌 **Endpoint evidence** | curl/Postman proves the service is reachable. |
| 📨 **Response evidence** | Status code and payload show application behaviour. |

```console
C:\LectureNotes\2026_2027\ContainerDesign\wk3\Code\couponservice\couponservice\couponservice>docker ps
CONTAINER ID   IMAGE        COMMAND                CREATED         STATUS         PORTS                                         NAMES
8807ea51428e   coupon:0.1   "java -jar app.jar"    5 minutes ago   Up 5 minutes   0.0.0.0:9091->9091/tcp, [::]:9091->9091/tcp   coupon
```

---

## Verify from the Client Side (responses)

A running container is not enough: test the service

```console
C:\LectureNotes\2026_2027\ContainerDesign\wk3\Code\couponservice\couponservice\couponservice>curl -i http://localhost:9091/actuator/health
HTTP/1.1 200
Content-Type: application/vnd.spring-boot.actuator.v3+json
Transfer-Encoding: chunked
Date: Sun, 27 Sep 2026 20:18:27 GMT

{"groups":["liveness","readiness"],"status":"UP"}
```

```console
C:\LectureNotes\2026_2027\ContainerDesign\wk3\Code\couponservice\couponservice\couponservice>curl -i http://localhost:9091/couponapi/coupons
HTTP/1.1 200
Content-Type: application/json
Content-Length: 69
Date: Sun, 27 Sep 2026 20:21:09 GMT

[{"code":"SUPERSALE","discount":20.00,"expDate":"31/12/2026","id":1}]
```

---

## Observe and Diagnose the Container

Use evidence before guessing

```bash
docker logs coupon

docker inspect coupon

docker exec -it coupon sh

# inside the container
pwd
ls -l
printenv | grep DATASOURCE
```

| Command | Question it answers |
|---|---|
| 📜 `logs` | What did the application report during startup? |
| 🔍 `inspect` | What configuration did Docker apply? |
| 🐚 `exec` | Open a shell for targeted troubleshooting. |

```console
# printenv | grep DATASOURCE
SPRING_DATASOURCE_PASSWORD=
SPRING_DATASOURCE_URL=jdbc:mysql://host.docker.internal:3306/servicedb
SPRING_DATASOURCE_USERNAME=root
```

---

## Prove Repeatability

Replace the running instance with the same image

```mermaid
flowchart LR
    A["⏹️ <b>Stop</b><br/>docker stop coupon"]
    B["🗑️ <b>Remove</b><br/>docker rm coupon"]
    C["▶️ <b>Re-run</b><br/>docker run ...<br/>coupon:0.1"]
    D["✅ <b>Retest</b><br/>curl /health"]
    A ==> B ==> C ==> D
    D -. "same image, new instance" .-> A

    classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef red fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class A,C blue
    class B red
    class D green
```

**The container instance is disposable; the image is the reusable artifact.**

---

## Common Failure Patterns

Use symptoms to locate the layer

| Symptom | Likely causes |
|---|---|
| 🔴 **Build fails** | Wrong JAR name · Wrong build context · Base image unavailable |
| 🔴 **Container exits** | Wrong ENTRYPOINT · App startup error · Missing config |
| 🔴 **Cannot connect** | Port not published · Wrong host port · App bound incorrectly |
| 🟡 **Health is DOWN** | Database unreachable · Bad credentials · Dependency not ready |
| 🟡 **Data missing** | State stored in container · No persistent store · Wrong DB config |
| 🟡 **Works locally only** | Configuration differs · Hard-coded localhost · Missing runtime value |

---

## From One Container to Several

Why the next topic is multi-container applications

```bash
docker network create app-net
docker volume create mysql-data
docker run ... mysql
docker run ... coupon
docker run ... product
# plus ports, env vars, dependencies...
```

| | |
|---|---|
| 📈 **Manual coordination grows quickly** | More services means more commands, settings and dependencies. |
| 🔀 **The problem shifts** | We no longer just run a container; we define an application topology. |
| ➡️ **Next step** | Describe Product, Coupon, database, networks and volumes together. |

---

## Key Takeaways

Container images are operational contracts

| | |
|---|---|
| 📦 **An image is the repeatable artifact** | It packages Coupon and its runtime expectations. |
| ♻️ **A container is a replaceable instance** | It can be stopped, removed and recreated from the same image. |
| 🔒 **Configuration stays external** | Database endpoint and credentials should not be baked into the image. |
| 🔎 **Evidence matters** | Build, run, test, observe and explain. |

**Next: Product + Coupon + database as a coordinated multi-container application.**
