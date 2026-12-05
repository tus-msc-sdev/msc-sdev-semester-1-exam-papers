# SFTW09061-29433 Container Design and Deployment: Winter Examinations 2025/2026

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Apr 22, 2026 - 11:01        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202025-2026%20Sem%201/Winter/SFTW09061-29433%20-%20Container%20Design%20and%20Deployment-FZXyT1m.pdf>
[p-link]: <../pdf/2025-2026-container-design-and-deployment-sftw09061-paper.pdf>
[s-link]: <2025-2026-container-design-and-deployment-sftw09061-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-container-design-and-deployment-sftw09061-paper.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

You have been asked to advise a company that currently hosts all of its applications on **virtual machines (VMs)** in an on-premises environment. The company plans to modernise its infrastructure and development practices to adopt **cloud-native technologies**.

- Describe the key differences between **virtualization** and **containerisation**, and explain how adopting container-based solutions could benefit the organisation.
- Discuss how the use of **cloud platforms** and **DevOps methodologies** can improve the **deployment, scalability, and reliability** of applications in this modernized environment.
- Explain the purpose of **container orchestration tools** in a cloud-native architecture, and discuss how such tools contribute to the **efficiency and resilience** of distributed applications.
- Outline two strategic or operational reasons why an organisation might decide to adopt a **cloud-native approach**.

### Question 1.b [6 Marks]

A cloud-based web application is experiencing unpredictable spikes in traffic, leading to performance issues during peak demand and wasted resources during off-peak periods. Explain how **AWS Auto Scaling** can help address this problem. Describe the role of an **Elastic Load Balancer (ELB)** in improving application performance and availability and outline how **Auto Scaling Groups**, **Launch Configurations**, and **Health Checks** work together to maintain application reliability.

### Question 1.c [4 Marks]

Describe one scenario where **Docker Swarm** would be more suitable than **Kubernetes** for container orchestration, and give two reasons to support your answer.

## Question 2 [20 Marks]

### Question 2.a [5 Marks]

Explain the relationship between a **Docker image** and a **Docker container**, and describe how the **Docker Engine** and **Docker Daemon** work together to manage these components.

### Question 2.b [5 Marks]

Explain how **Docker image layers** work and discuss two advantages of Docker's layered architecture when creating and managing container images.

### Question 2.c [4 Marks]

Explain the purpose of a **Docker image registry** and describe how **namespaces** are used to organize and manage images within a registry.

### Question 2.d [6 Marks]

Explain the purpose of **Docker volumes** and distinguish them from **bind mounts**. In your answer, describe how volumes support **data persistence and sharing** between containers, and give one example command that demonstrates how a volume is created or used.

## Question 3 [20 Marks]

### Question 3.a [10 Marks]

Given the two Dockerfiles shown below.

**Figure 1: Dockerfile 1**

```dockerfile
FROM ubuntu:22.04

RUN apt-get update
RUN apt-get install -y python3 python3-pip

WORKDIR /app
COPY . /app

RUN pip install -r requirements.txt

CMD ["python3", "app.py"]
```

**Figure 2: Dockerfile 2**

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Only copy dependencies first to maximize caching
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Now copy application code
COPY . .

CMD ["python", "app.py"]
```

#### Question 3.a.1

Discuss how the **order of `COPY` and `RUN` instructions** affects Docker's **build caching mechanism**.

#### Question 3.a.2

Explain how the choice of **base image** (e.g., `ubuntu:22.04` vs `python:3.11-slim`) influences **build time, image size, and security**.

#### Question 3.a.3

Describe why **chaining `apt-get update` and `apt-get install`** into a single `RUN` command is recommended.

#### Question 3.a.4

Explain what happens to the **build cache** when `requirements.txt` changes versus when only `app.py` changes.

### Question 3.b [5 Marks]

Explain the purpose of **Docker Compose** and describe how it simplifies the management of multi-container applications.

In your answer, outline at least **two advantages** of using Docker Compose and include an example of a **YAML configuration** that defines a simple multi-service setup.

### Question 3.c [5 Marks]

Consider the following Docker command:

```bash
docker container run alpine echo "Hello from Docker"
```

What will be the **state of the container** immediately after this command completes, and **why** does this happen?

## Question 4 [20 Marks]

### Question 4.a [10 Marks]

Your company is migrating from manually managed Docker containers to a **Kubernetes-based deployment** to improve scalability and consistency. As part of this process, the DevOps team is introducing **Helm charts** to automate deployment and configuration management.

#### Question 4.a.1

Explain the role of **Kubernetes** in managing containerised applications and describe how it differs from Docker Compose in terms of scalability and orchestration.

#### Question 4.a.2

Define what a **Helm chart** is and explain how it simplifies the deployment and management of applications in Kubernetes.

#### Question 4.a.3

Describe how **Helm values files** and **templates** work together to support reusability and environment-specific customisation.

### Question 4.b [10 Marks]

A software development company is deploying a cloud-native microservices application on **Kubernetes**.

#### Question 4.b.1

Describe the main components of the **Kubernetes architecture** and explain the role of the **control plane** and the **worker nodes**.

#### Question 4.b.2

Explain the function of key Kubernetes objects such as **Pods**, **Deployments**, and **Services**, and how they interact to deliver scalable and reliable applications.

#### Question 4.b.3

Outline two benefits of using Kubernetes for managing containerised workloads compared to traditional deployment methods.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
