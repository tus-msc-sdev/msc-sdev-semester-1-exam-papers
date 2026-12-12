# Exam_Revision_#1_Maven_Tutorial

| File             | [![pdf] Exam_Revision_#1_Maven_Tutorial][o-link] | [![moodle]][m-link] |
|------------------|--------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                  |                     |
| **Author**       | OpenAI                                           |                     |
| **Created**      | Nov 11, 2026 - 16:48:43                          |                     |
| **Modification** | Nov 11, 2026 - 16:48:43                          |                     |
|                  |                                                  |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=985302>
[o-link]: <../original/085-exam-revision-1-maven-tutorial-m-r985302.pdf>
[i-link]: <../md-png/085-exam-revision-1-maven-tutorial-m-r985302.md>

---

## Maven and Maven Wrapper

How Java projects are built, dependencies are resolved, and why mvnw matters

pom.xml

Build instructions mvn Maven executable mvnw Project wrapper

Mental model: describe → resolve → build → package

## What is Maven?

A build and dependency-management tool for J ava projects

Reads the project model pom.xml

MAVE N

![Image](images/exam-revision-1-maven-tutorial-m-r985302/image-001.png)

## Maven automates

- Downloading libraries the project needs
- Compiling Java source code
- Running tests
- Packaging the application as a JAR/WAR
- Executing build plugins

![Image](images/exam-revision-1-maven-tutorial-m-r985302/image-002.png)

## What Maven is not

- It is not the Java compiler itself
- It is not your application runtime
- It does not replace Java/JDK
- It coordinates tools and dependencies according to the project model

## Builds the application

compile · test · package

Think of Maven as the build coordinator.

## A typical Maven project

The files tell Maven what to build and where to find it

![Image](images/exam-revision-1-maven-tutorial-m-r985302/image-003.png)

pom.xml Project definition: dependencies, plugins, versions, metadata

s rc/main Application source code and resources

s rc/tes t Test source code

target Generated output: compiled classes, JAR/WAR, reports

mvnw + .mvn Project-specific Maven Wrapper

The target directory is output, not source.

## pom.xml - the project model

POM = Project Object Model

```
<project> <groupId>ie.example</groupId> <artifactId>couponservice</artifactId> <version>1.0.0</version> <dependencies> <dependency> <groupId>org.springframework.boot</groupId> <artifactId>spring-boot-starterweb</artifactId> </dependency> </dependencies> </project>
```

Coordinates groupId + artifactId + version identify the project/artifact

Dependencies Libraries that Maven should resolve and place on the build classpath

Plugins Extend the build: compile, test, package, Spring Boot repackage, etc.

Build rules Compiler level, test settings, plugin configuration and other build choices

## The Maven build lifecycle

A command invokes a phase -and all earlier phases required to reach it

![Image](images/exam-revision-1-maven-tutorial-m-r985302/image-004.png)

![Image](images/exam-revision-1-maven-tutorial-m-r985302/image-005.png)

You normally reques t the phase you want to reach -Maven handles the path.

What does mvn clean package do?

Two lifecycles are invoked in one command

mvn clean package -DskipTests

| 1 clean   | Remove previous build output | Deletes target/                              |
| --------- | ---------------------------- | -------------------------------------------- |
| 2 compile | Compile application source   | Creates compiled .clas s files               |
| 3 tes t   | Test phase is reached        | With -DskipTes ts , tes ts are not executed  |
| 4 package | Create deployable artifact   | For Spring Boot, typically a J AR in target/ |

Result: target/couponservice.jar

## How Maven resolves dependencies

Libraries are fetched once and then reused locally where possible

![Image](images/exam-revision-1-maven-tutorial-m-r985302/image-006.png)

Dependency caching reduces repeated downloads -but only while the relevant cache/layer remains reusable.

## What is mvnw?

The Maven Wrapper lets the project control how Maven is invoked

## Project contains

```
mvnw ← Linux/macOS script mvnw.cmd ← Windows script .mvn/ ← wrapper/configuration files pom.xml ← project model
```

Run ./mvnw clean package

instead of relying on a globally installed mvn executable.

## Why use it?

- Developers and CI can invoke Maven the same way
- The wrapper can obtain the Maven distribution expected by the project
- Reduces dependence on whichever Maven version happens to be installed on the machine
- Useful in Docker builds when the base image has Java but not Maven

mvnw is a script - it mus t exis t before RUN ./mvnw can succeed.

## mvn vs mvnw

They trigger the same Maven build model, but Maven is obtained differently

## Ques tion

Where does Maven come from?

Command

Machine dependency

Good for reproducibility?

Needs J ava?

## mvn

Installed on the machine

mvn package

Depends on installed Maven

Can be, if versions are controlled externally

Yes

./mvnw

Wrapper obtains/uses the project-configured Maven distribution

./mvnw package

Lower dependency on a pre-installed Maven executable

Helps keep project invocation/version expectations with the project

Yes

Both ultimately build according to pom.xml.

## Why this Dockerfile fails

Read it top-to-bottom and ask what exists at each step

```
FROM eclipse-temurin:17-jdk WORKDIR /app COPY pom.xml . RUN ./mvnw dependency:go-offline COPY src ./src COPY mvnw . COPY .mvn .mvn RUN ./mvnw clean package -DskipTests
```

Exam technique: an ins truction can use only files and tools that already exis t at that point.

After COPY pom.xml . /app/

![Image](images/exam-revision-1-maven-tutorial-m-r985302/image-007.png)

RUN ./mvnw ... Docker looks for /app/mvnw -but it has not been copied yet.

Fix the order Copy pom.xml, mvnw and .mvn before the first RUN ./mvnw.

## Maven + Docker caching

Put stable dependency work before frequently changing source code

```
FROM eclipse-temurin:17-jdk WORKDIR /app COPY pom.xml . COPY mvnw . COPY .mvn .mvn RUN ./mvnw dependency:go-offline COPY src ./src RUN ./mvnw clean package -DskipTests
```

Des ign goal: fas ter, more predictable rebuilds - not merely a success ful build.

S TAB L E

## pom.xml + wrapper files

Dependencies can often be reused if these inputs have not changed.

![Image](images/exam-revision-1-maven-tutorial-m-r985302/image-008.png)

## CHANGES OFTEN

s rc/

Source changes should invalidate only the later build layers where possible.

## Maven recap

| 1 Maven                   | Coordinates the Java build and dependency resolution                                                                                 |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| 2 pom.xml                 | Describes the project, dependencies and build configuration                                                                          |
| 3 mvn package             | Runs the lifecycle up to packaging and produces the artifact                                                                         |
| 4 mvnw                    | Project wrapper that invokes Maven in a controlled, portable way                                                                     |
| 5 Docker ordering Explain | Files must exist before RUN uses them; stable inputs should come first what exists → what Maven does → why the design choice matters |
