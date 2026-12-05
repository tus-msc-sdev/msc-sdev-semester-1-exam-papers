# SFTW09061-29433 Container Design and Deployment: Winter Examinations 2024/2025

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Jul 3, 2025 - 10:36         |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202024-2025%20Sem%201/Winter/SFTW09061-29433%20-%20Container%20Design%20and%20Deployment.pdf>
[p-link]: <../pdf/2024-2025-container-design-and-deployment-sftw09061-paper.pdf>
[s-link]: <2024-2025-container-design-and-deployment-sftw09061-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2024-2025-container-design-and-deployment-sftw09061-paper.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [4 Marks]

**Platform as a Service (PaaS)** is a cloud service category where providers offer a platform that includes operating systems, development frameworks, and databases, enabling developers to build, test, and deploy applications without managing the underlying infrastructure. Examples include AWS Elastic Beanstalk and Google App Engine. Briefly describe four other cloud service models or categories, and for each, provide an example of a service offered by a major cloud provider.

### Question 1.b [4 Marks]

In a scenario where you are running several microservices that need to communicate with each other, provide at least four reasons why using a **Service Mesh** could enhance your microservices architecture.

### Question 1.c [12 Marks]

In relation to Kubernetes, explain what a **Namespace** is and how it is used in organizing resources. Your answer should cover the following Kubernetes concepts: Namespace, ConfigMap, PersistentVolume, PersistentVolumeClaim, HorizontalPodAutoscaler, and ResourceQuota. For each concept, describe its purpose and how it contributes to managing applications in Kubernetes.

## Question 2 [20 Marks]

### Question 2.a [6 Marks]

Explain the lifecycle of a Docker container, from the moment a container is created to when it is removed. Describe each state a Docker container can be in (and the primary commands used to transition between these states). Use a diagram to illustrate the lifecycle transitions of a Docker container.

### Question 2.b [6 Marks]

Consider the following Docker command:

```bash
docker container run --rm ubuntu ls /tmp
```

#### Question 2.b.1

What will be the state of the container immediately after this command is executed and why?

#### Question 2.b.2

Explain the purpose of the `--rm` flag in this command. Discuss its importance in resource management.

#### Question 2.b.3

Which Docker command can you use to verify the container's state after execution? Explain how you would interpret the output to verify the command's effect on container clean-up.

### Question 2.c [8 Marks]

Docker images can be built on top of different **base images** to provide a foundational environment for applications.

#### Question 2.c.1

**Explain what a base image is** in the context of Docker, and why it is often necessary when creating Docker images for applications.

#### Question 2.c.2

**Compare the `alpine` and `ubuntu` base images:**

- Describe the key characteristics of each.
- Discuss the advantages and disadvantages of using `alpine` versus `ubuntu` as a base image.

#### Question 2.c.3

**Explain why developers might choose one base image over another** when building Docker images for production. Include considerations such as image size, security, and compatibility.

## Question 3 [20 Marks]

### Question 3.a [8 Marks]

Docker uses a Copy-on-Write (CoW) file system to manage the storage layers of containers efficiently.

**Explain the Copy-on-Write (CoW) mechanism** and how it works within Docker containers. Describe how CoW enables Docker containers to share base image layers without duplicating storage.

**Describe the advantages of the Copy-on-Write mechanism** in terms of resource management, startup speed, and storage efficiency for containers. **Consider a scenario** where multiple containers are created from the same base image. Explain what happens to the storage layers when:

- The base image layers remain unchanged across containers.
- A container modifies a file within one of the shared layers.

Discuss how Docker's CoW mechanism handles this modification without affecting the original layer or other containers.

### Question 3.b [12 Marks]

Consider the following Dockerfile used to create a Docker image for a Node.js web application:

**Listing 1**

```dockerfile
# Dockerfile
FROM node:14
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
```

#### Question 3.b.1

**Identify and explain each layer in this Dockerfile.** For each command, describe the layer it creates and its purpose in the context of this Docker image.

#### Question 3.b.2

**Explain how Docker's layered architecture helps with storage efficiency and caching** when building this Docker image.

#### Question 3.b.3

**Suggest a modification** that could reduce the number of layers or improve build efficiency.

## Question 4 [20 Marks]

### Question 4.a [7 Marks]

Given the following `docker-compose.yml` file, **identify and explain the purpose of each service and configuration**. Describe how Docker Compose manages networking between these services.

**Listing 2**

```yaml
version: '3'
services:
 web:
   image: nginx
   ports:
     - "80:80"
 app:
   build: .
   depends_on:
     - db
 db:
   image: mysql:5.7
   environment:
     MYSQL_ROOT_PASSWORD: example
```

### Question 4.b [6 Marks]

**Explain the `depends_on` keyword** in Docker Compose. What limitations does it have, and how can you manage service startup dependencies more reliably?

### Question 4.c [7 Marks]

**Explain the purpose of Helm and Helm charts in Kubernetes**. Why might a developer or DevOps engineer choose to use Helm charts instead of manually managing Kubernetes YAML files?

**Describe the structure of a typical Helm chart**. Explain the purpose of each of the following files or directories commonly found in a Helm chart:

- `Chart.yaml`
- `values.yaml`
- `templates/`
- `requirements.yaml`

Given the following `values.yaml` snippet, explain how it affects a Helm chart's configuration:

**Listing 3**

```yaml
replicaCount: 3
image:
 repository: nginx
 tag: 1.19.3
service:
 type: LoadBalancer
 port: 80
```

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
