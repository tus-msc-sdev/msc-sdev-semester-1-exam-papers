# Masters of Science in Software Design - Cloud Native

| File             | [![pdf] Module Overview and Assessment][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                 |                     |
| **Author**       | mgiblin                                         |                     |
| **Created**      | Sep 15, 2026 - 11:55:54                         |                     |
| **Modification** | Sep 15, 2026 - 11:55:54                         |                     |
|                  |                                                 |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=961856>
[o-link]: <../original/013-module-overview-and-assessment-m-r961856.pdf>
[i-link]: <../md-png/013-module-overview-and-assessment-m-r961856.md>

---

<!-- -->

**Container Design and Deployment**  

Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Container Design and Deployment

---

## The Problem

- Your application works perfectly on your laptop.
- Now 50,000 people want to use it.
  - How do we deploy it?
  - How do we scale it?
  - What happens when a server dies?
  - Where does state live?
  - How do we update it safely?
  - How do we know something is wrong?

- VMs → Containers → Orchestration

---

## Learning Outcomes

- **Critically evaluate** containerization and virtualization architectures and justify their suitability for different cloud native workloads.
- **Design, build, secure and optimise** container images and multi-container applications.
- **Architect and deploy** scalable containerized applications using appropriate orchestration technologies.
- **Analyse and debug** failures in containerized environments using monitoring and trouble shooting techniques
- **Critically evaluate and justify** deployment architectures with respect to scalability, resilience, security, portability, operational complexity, sustainability and cost.

---

## How will we learn?

![How will we learn](images/module-overview-and-assessment-m-r961856/image-001.png)

---

## Course Outline/Journey

1. **Cloud Foundations**
   - How are cloud-native applications deployed?
2. **Deploying a Microservice**
   - What does an application need to run reliably?
3. **Compute and Infrastructure**
   - AWS EC2 and Linux
4. **Scalability & Resilience**
   - Load balancing, horizontal scaling, monitoring, failure
5. **Container Design**
   - Docker, Images, Storage, Networking, Security
6. **Multi-container Systems**
   - Compose, Service Dependencies, Scaling
7. **Container Orchestration**
   - Kubernetes, Workloads, Services, Configuration, Storage, Scaling, Helm

---

## Assessment

### Continuous Assessment 60%

#### CA1 - Cloud Scalability & Resilience Challenge 20%

- **Design, implement and evaluate a scalable deployment for a microservice on AWS.**
- **Design → Deploy → Load Test → Scale → Break → Observe → Evaluate**
- Evidence:
  Technical report + 5-minute engineering demonstration - screencast
- Available wk3 and upload 28th Oct. wk8

#### CA2 - Container Design & Orchestration 40%

- **Design and deploy a production-oriented containerised application using Docker and Kubernetes.**
- Emphasis on: Architecture, Container Design, Orchestration, Resilience, Security, Troubleshooting, Critical Evaluation
- Evidence:
  Technical report + engineering demonstration - screencast

### Final Written Exam 40%

- December - see exam timetable

---

## Engineering Decisions Matter

**Through the module you will be asked:**

- Why this architecture?
- Why this scaling policy?
- Why this container design?
- What happens when something fails?
- What are the security implications?
- What does it cost?
- What would you change for production?

---

## Required Software

- **Application Development**
  - Java 17+
  - Maven
  - IDE of your choice
  - Postman
- **Containers**
  - Docker
  - Docker Hub
- **Orchestration**
  - kubectl
  - Minikube
- **Cloud**
  - AWS
- **Supporting Technologies**
  - MySQL

Detailed installation/setup instructions are available on Moodle.

---

## Books and Recommended Reading

1. Justin Domingus and John Arundel, (2022). Cloud Native DevOpS with Kubernetes. O Reilly Publications
2. Rajiv Srivastava, Cloud Native Microservices with Spring and Kubernetes

![Cloud Native DevOpS with Kubernetes](images/module-overview-and-assessment-m-r961856/image-002.png)

![Cloud Native Microservices with Spring and Kubernetes](images/module-overview-and-assessment-m-r961856/image-003.png)

- Links to any additional reading material and video content of interest will be provided each week through Moodle.
