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

Software Design – Cloud Native

Container Design and Deployment Dr. Mary Giblin (Mary.Giblin@tus.ie)

---

Tutorial #5.2 Containerising Coupon Service

![image](images/tutorial-5-2-containerising-m-r969626/page02-1.jpeg)

![image](images/tutorial-5-2-containerising-m-r969626/page02-2.png)

Text in the image (OCR, check against the picture):

IMAGE
CONTAINER
build once
run consistently

![image](images/tutorial-5-2-containerising-m-r969626/page02-3.png)

---

## Tutorial Outcomes

What you should be able to do by the end

**Build an image**

**Run a container**

**Gather evidence**

Create a repeatable Coupon container image from a Maven-built JAR.

Start Coupon as a container with a published port and runtime configuration.

Use docker commands, curl/Postman and logs to prove the container works.

**Explain decisions**

**Prepare for next step**

Identify what belongs in the image and what remains external.

See why multi-container apps need coordination.

---

## Where This Fits

From concept to practical packaging

Today we turn the Coupon Service into a runnable image and prove it works as a container.

```mermaid
flowchart LR
    n0["Lecture 5<br/>Why containers?"]
    n1["Tutorial 5.1<br/>Run and observe containers"]
    n2["Lecture 5.2<br/>Design images"]
    n3["Tutorial 5.2<br/>Containerise Coupon"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
```

---

## Tutorial Goal Architecture

One service container, external configuration and external data

HTTP :9091

JDBC :3306

Important boundary The image packages Coupon and its runtime assumptions. The database endpoint, credentials and environment-specific settings are supplied at runtime.

```mermaid
flowchart LR
    n0["Docker Host<br/>Docker Engine<br/>Coupon container<br/>Port published"]
    n1["External Data<br/>MySQL / RDS<br/>Persistent state"]
    n2["Client<br/>Browser<br/>Postman curl"]
    n2 --> n0
    n0 --> n1
```

---

## Starting Point

We begin with a working Coupon application

mvn clean package

ls target/*.jar

```mermaid
flowchart LR
    n0["Provided application<br/>Spring Boot Coupon Service<br/>REST API<br/>Maven project"]
    n1["Build artifact<br/>JAR created by Maven<br/>Not the whole deployment yet"]
    n2["Runtime need<br/>Java runtime<br/>Port 9091<br/>Database configuration"]
    n0 --> n1
    n1 --> n2
```

---

## What Belongs in the Image?

Separate reusable package from environment-specific values

**Put inside the image**

**Keep outside the image**

  - Database endpoint
  - Database password
  - Environment profile
  - Secrets and credentials
  - Persistent application data
- Java runtime or suitable base image
- Coupon JAR
- Required runtime files
- Default startup command
- Expected application port

**Same image; different runtime configuration.**

---

## Dockerfile Roadmap

A repeatable recipe for the Coupon image

**1**

**Base runtime**

Start from a Java image

**2**

**Working directory**

Choose where the app lives

**3**

**Copy JAR**

Add the built artifact

**4**

**Expose port**

Document expected port

**5**

**Start command**

Run the Spring Boot app

---

## Create the Dockerfile

A first-pass image definition for Coupon

**FROM**

Defines the base runtime we inherit from.

FROM eclipse-temurin:17-jre

**COPY**

WORKDIR /app Adds the Coupon artifact to the image. COPY target/couponservice.jar app.jar

**ENTRYPOINT**

EXPOSE 9091

Defines the main process of the container.

ENTRYPOINT ["java", "-jar", "app.jar"]

**EXPOSE**

Documents the port. It does not publish the port by itself.

![image](images/tutorial-5-2-containerising-m-r969626/page09-1.png)

| 1 | #Start withabase image contaning Javaruntime |
|---|---|
| 2 | FROM eclipse-temurin:17-jre WORKDIR /app COPY target/couponservice.jar app.jar |
| 5 | EXPOSE 9091 ENTRYPOINT ["java -jar" app.jar"] |

---

## Control the Build Context

Only send what the image build needs

**Why it matters**

The build context is copied to the Docker daemon. Large or sensitive files should not be included.

**Design principle**

Copy only what is required to run the application.

# .dockerignore target/classes/ target/test-classes/ .git/ .idea/ *.log *.tmp

**Security principle**

Do not accidentally include secrets, IDE files or logs.

![image](images/tutorial-5-2-containerising-m-r969626/page10-1.jpeg)

Text in the image (OCR, check against the picture):

couponservice[boot][devtools]
src/main/resources
src/test/resources
AJRESystemLibrary[JavaSE-17]
Maven Dependencies
src/main/java
src/test/java
target/generated-sources/annotations
target/generated-test-sources/test-annotations
bs
src
target
generated sources
generated test sources
maven archiver
maven status
coupon service jar
couponservice-0.0.1-SNAPSHOT.jar.original
Dockerfile

---

## Build the Image

Turn the Dockerfile into a versioned deployment artifact

**Tag deliberately coupon:0.1 identifies the image version used in this tutorial.**

docker build -t coupon:0.1 .

docker images

docker image inspect coupon:0.1

Look for evidence The image should appear in docker images after a successful build.

Build failures are useful They usually reveal an incorrect path, wrong JAR name or missing build artifact.

![image](images/tutorial-5-2-containerising-m-r969626/page11-1.png)

| IMAGE | ID DISK USAGE CONTENTSIZE EXTRA |
|---|---|
| coupon:0.1 | 2fc61a7a718f 351MB OB |
| gcr.io/k8s-minikube/kicbase:v0.0.34 | 5f58fddaff43 1.14GB OB |

---

## Run the Coupon Container

Create a running instance from the image

**-d**

Run detached so the container continues in the background.

docker run -d --name coupon1

**-p 9091:9091**

Publish host port 9091 to container port 9091.

-p 9091:9091 \ -e DB_HOST=`<rds-or-mysql-host>` \ -e DB_USERNAME=`<user>` \ -e DB_PASSWORD=`<password>` \ coupon:0.1

**-e Supply runtime configuration without rebuilding the image.**

![image](images/tutorial-5-2-containerising-m-r969626/page12-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\LectureNotes\2026_2027\ContainerDesign\wk3\Code\couponservice\couponservice\couponservice>docker run -d --name coupon -p 9091:9091 -e
M1C SPRING_DATASOURCE_URL=jdbc:mysql://host.docker.internal:3306/servicedb -e SPRING DATASOURCE_USERNAME=root -e SPRING_DATASOURCE_PASSWORD=
coupon:0.1
DO 8807ea51428e02a0d8b965251f1e0f0a67595d6c72199ac6840827425759d9a1
```

---

## Verify from the Client Side

A running container is not enough: test the service

**Process evidence docker ps shows that the container exists and is running.**

docker ps

curl -i http://localhost:9091/actuator/health

**Endpoint evidence curl/Postman proves the service is reachable.**

curl -i http://localhost:9091/couponapi/coupons

**Response evidence**

Status code and payload show application behaviour.

![image](images/tutorial-5-2-containerising-m-r969626/page13-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\LectureNotes\2026_2027\ContainerDesign\wk3\Code\couponservice\couponservice\couponservice>docker ps
CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES
8807ea51428e coupon:0.1 "java -jar app.jar" 5minutes ago Up 5 minutes 0.0.0.0:9091->9091/tcp,[::]:9091->9091/tcp coupon
```

---

## Verify from the Client Side

A running container is not enough: test the service

![image](images/tutorial-5-2-containerising-m-r969626/page14-1.png)

Terminal text in the image (OCR, check against the picture):

```
C:\LectureNotes\2026_2027\ContainerDesign\wk3\Code\couponservice\couponservice\couponservice>curl -i http://localhost:9091/actuator/healt
HTTP/1.1200
Content-Type:application/vnd.spring-boot.actuator.v3+json
Transfer Encoding chunked
Date: Sun, 27 Sep 2026 20:18:27 GMT
groups":["liveness readiness"], "status":"Up"}
```

![image](images/tutorial-5-2-containerising-m-r969626/page14-2.png)

Terminal text in the image (OCR, check against the picture):

```
C:\LectureNotes\2026_2027\ContainerDesign\wk3\Code\couponservice\couponservice\couponservice>curl -i http://localhost:9091/couponapi/coup
ons
HTTP/1.1200
Content Type application/json
Content-Length:69
Date: Sun, 27 Sep 2026 20:21:09 GMT
```

---

## Observe and Diagnose the Container

Use evidence before guessing

**logs What did the application report during startup? docker logs coupon**

**inspect**

docker inspect coupon What configuration did Docker apply?

docker exec -it coupon sh

**exec**

Open a shell for targeted troubleshooting.

# inside the container pwd ls -l printenv | grep DATASOURCE

![image](images/tutorial-5-2-containerising-m-r969626/page15-1.png)

| # printenv |  | grep DATASOURCE |
|---|---|---|
| SPRING | DATASOURCE | PASSWORD= |
| SPRING | DATASOURCE | URL=jdbc:mysql://host.docker.internal:3306/servicedb |
| SPRING | DATASOURCE | USERNAME=root |

---

## Prove Repeatability

Replace the running instance with the same image

**The container instance is disposable; the image is the reusable artifact.**

```mermaid
flowchart LR
    n0["Stop<br/>docker stop coupon"]
    n1["Remove<br/>docker rm coupon"]
    n2["Re-run<br/>docker run ... coupon:0.1"]
    n3["Retest<br/>curl /health"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
```

---

## Common Failure Patterns

Use symptoms to locate the layer

**Build fails**

Wrong JAR name Wrong build context Base image unavailable

**Container exits**

Wrong ENTRYPOINT App startup error Missing config

**Cannot connect**

Port not published Wrong host port App bound incorrectly

**Health is DOWN**

Database unreachable Bad credentials Dependency not ready

**Data missing**

State stored in container No persistent store Wrong DB config

**Works locally only**

Configuration differs Hard-coded localhost Missing runtime value

---

## From One Container to Several

Why the next topic is multi-container applications

Manual coordination grows quickly More services means more commands, settings and dependencies.

**The problem shifts**

docker network create app-net docker volume create mysql-data docker run ... mysql docker run ... coupon docker run ... product # plus ports, env vars, dependencies... We no longer just run a container; we define an application topology.

**Next step Describe Product, Coupon, database, networks and volumes together.**

---

## Key Takeaways

Container images are operational contracts

**An image is the repeatable artifact**

A container is a replaceable instance It packages Coupon and its runtime expectations.

It can be stopped, removed and recreated from the same image.

**Configuration stays external**

**Evidence matters**

Build, run, test, observe and explain.

Database endpoint and credentials should not be baked into the image.

**Next: Product + Coupon + database as a coordinated multi-container application.**
