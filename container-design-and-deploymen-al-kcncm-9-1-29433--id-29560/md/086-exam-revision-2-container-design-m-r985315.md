# Exam_Revision_#2_Container_Design

| File             | [![pdf] Exam_Revision_#2_Container_Design][o-link] | [![moodle]][m-link] |
|------------------|----------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                    |                     |
| **Author**       | OpenAI                                             |                     |
| **Created**      | Nov 11, 2026 - 17:45:05                            |                     |
| **Modification** | Nov 11, 2026 - 17:45:05                            |                     |
|                  |                                                    |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=985315>
[o-link]: <../original/086-exam-revision-2-container-design-m-r985315.pdf>
[i-link]: <../md-png/086-exam-revision-2-container-design-m-r985315.md>

---

## Exam Revision Tutorial

## Container Design, Deployment and Dockerfile Reasoning

Spring Boot · Docker images · portability · immutability · build caching · multi-stage builds

Exam focus: identify the design issue → explain the consequence → propose a better design

## What you should be able to do by the end

Use these as your revision checklist

| Deployment unit       | Explain how containers change what is deployed                    |
| --------------------- | ----------------------------------------------------------------- |
| Portability           | Diagnose why "works on my machine" happens                        |
| State & configuration | Separate image content, runtime configuration and persistent data |
| Immutability          | Explain why containers are replaced rather than repaired          |
| Dockerfile design     | Evaluate ordering, caching, versions and multi-stage builds       |
| Exam technique        | Move beyond identification into explanation and evaluation        |

## What exactly are we deploying?

The deployment unit changes

![Image](images/exam-revision-2-container-m-r985315/image-001.png)

![Image](images/exam-revision-2-container-m-r985315/image-002.png)

The image becomes the repeatable deployment artifact.

![Image](images/exam-revision-2-container-m-r985315/image-003.png)

## Containerisation is not automatically better

Evaluate the trade-offs, not just the benefits

## Potential benefits

- Same artifact across dev, test and production
- Less dependence on host configuration
- Faster startup and lower overhead than full VMs
- Process/filesystem isolation
- Easier replacement and scaling of instances

## Design responsibilities / limitations

- Configuration must be externalised appropriately
- Persistent state must not depend on container lifetime
- Shared-kernel isolation is not the same as a separate VM
- Resource contention still needs controls
- Poor application design remains poor application design

Critical evaluation: containers improve packaging and operations, but they do not remove engineering trade-offs.

## What belongs inside the image?

Separate stable application content from environment-specific decisions

## IMAGE

- Spring Boot JAR
- Java runtime
- Required libraries
- Stable application files

## RUNTIME CONFIG

- Database hostname
- Service URLs
- Secrets/passwords
- Environment-specific settings
- Replica count / operational policy

## PERSISTENT DATA

- Customer/business data
- Database files
- Data that must survive container replacement

Build once · configure at runtime · deploy repeatedly

## Why does it work on my machine?

Look for hidden assumptions

| Hard-coded configuration      | A database or service URL only valid on the developer machine | Externalise and supply at deployment         |
| ----------------------------- | ------------------------------------------------------------- | -------------------------------------------- |
| Wrong network assumption      | Using localhost for another service                           | Use the correct service/network name         |
| Local filesystem dependency   | App expects a host file or directory                          | Package, mount or move to persistent storage |
| Missing secrets/ dependencies | Credentials or external services exist only locally           | Make dependencies explicit and provide them  |

![Image](images/exam-revision-2-container-m-r985315/image-004.png)

![Image](images/exam-revision-2-container-m-r985315/image-005.png)

Portability means minimising assumptions about the machine on which the container runs.

## A common networking trap: localhost

Where does localhost point from inside a container?

## Product container

GET

http://localhost:9091

localhost = this same container

![Image](images/exam-revision-2-container-m-r985315/image-006.png)

## Separate Coupon service

GET http://coupon:9091

Use service/network identity

Diagnostic question: "Where does localhost point from the process making the request?"

## Containers should be replaceable

Do not repair production containers by hand

## Manual change

Container A manual edit

Container B unchanged

Container C unchanged

## Creates

- Configuration drift
- Poor traceability
- Harder testing
- Harder troubleshooting
- Changes lost on replacement

![Image](images/exam-revision-2-container-m-r985315/image-007.png)

![Image](images/exam-revision-2-container-m-r985315/image-008.png)

## Better process

Change source/config

Build new image

Version image

Test

Redeploy

## Dockerfile A - read it in order

What exists inside the image at each step?

```
FROM eclipse-temurin:17-jdk WORKDIR /app COPY pom.xml . RUN ./mvnw dependency:go-offline COPY src ./src COPY mvnw . COPY .mvn .mvn RUN ./mvnw clean package -DskipTests EXPOSE 9091 CMD ["java", "-jar", "target/couponservice.jar"]
```

## Build failure

`RUN ./mvnw ...` executes before `mvnw` and `.mvn` have been copied into the image.

Exam method: read the Dockerfile sequentially

## Dockerfile B -multi-stage build

Separate the build environment from the runtime image

![Image](images/exam-revision-2-container-m-r985315/image-009.png)

![Image](images/exam-revision-2-container-m-r985315/image-010.png)

## Main advantage

- Build tools and source stay out of the final image
- Final image can be smaller and simpler
- Potentially reduces attack surface

## Dockerfile B still has design issues

A multi-stage build is good -but not perfect

![Image](images/exam-revision-2-container-m-r985315/image-011.png)

A change to almost any project file invalidates the layer and forces the Maven build step to run again.

![Image](images/exam-revision-2-container-m-r985315/image-012.png)

The tag can point to a different image later, so identical Dockerfiles may not produce identical results.

Full JDK/runtime

The final image may include more than is required to run the JAR; a smaller runtime image may be preferable.

Exam mindset: identify a specific design choice, then explain the operational consequence.

## Layer ordering is a design decision

Put stable work before frequently changing work

```
# Better cache behaviour COPY pom.xml . RUN mvn dependency:go-offline COPY src ./src RUN mvn package
```

Stable dependency work can be reused across builds.

![Image](images/exam-revision-2-container-m-r985315/image-013.png)

Copying everything early invalidates the cache more often.

Design goal: faster, more predictable rebuilds - not merely a successful build.

## Why `latest` weakens reproducibility

Controlled inputs lead to repeatable builds

![Image](images/exam-revision-2-container-m-r985315/image-014.png)

The Dockerfile did not change -but the base image did.

Use explicit versions appropriate to the application to make build inputs more predictable.

## Exam technique

## Structure the answer so the evaluation is visible

| 1. Define the change    | VM-installed application → versioned image/container               |
| ----------------------- | ------------------------------------------------------------------ |
| 2. Explain benefits     | Consistency, portability, isolation, startup/resource efficiency   |
| 3. Explain implications | Configuration, persistence, security, networking, replaceability   |
| 4. Evaluate             | Benefits depend on good design; containerisation is not a cure-all |

## Mini mock - 5 minutes

```
FROM maven:3.9-eclipse-temurin-17 AS builder WORKDIR /app COPY pom.xml . RUN mvn dependency:go-offline COPY src ./src RUN mvn package -DskipTests FROM eclipse-temurin:17-jdk WORKDIR /app COPY --from=builder /app/target/service.jar service.jar ENTRYPOINT ["java", "-jar", "service.jar"]
```

- A. Why is pom.xml copied before src?
- B. What benefit does the build stage provide?
- C. Why might the final base image still be improved?
- D. What problem occurs if the app expects localhost:3306 to be the DB?
- E. Should a production DB password change require rebuilding the image?

Use: identify → explain → consequence → better design

## Final mental model

Six statements to remember in the exam

- 1 Image = repeatable deployment artifact
- 2 Configuration = runtime decision
- 3 Container = replaceable instance
- 4 Persistent data must outlive containers
- 5 Dockerfile ordering affects build behaviour
- 6 Containerisation does not remove trade-offs

Strong exam answers repeatedly follow: Identify → Explain → Consequence → Better design
