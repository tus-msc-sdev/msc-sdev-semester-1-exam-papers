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

### From Deployment to Engineering

> [!NOTE]
> **This module is not just about learning tools and commands.** You will design, build, test and evaluate real-world containerised systems.

```mermaid
flowchart LR
    subgraph CYCLE["Real-world problems · Practical solutions · Critical thinking"]
        direction LR
        D(["💡 <b>DESIGN</b><br/>Choose an appropriate<br/>architecture and technologies."])
        B(["⚙️ <b>BUILD</b><br/>Implement and<br/>deploy it."])
        T(["📋 <b>TEST</b><br/>Apply load and<br/>controlled failure."])
        O(["📊 <b>OBSERVE</b><br/>Collect and<br/>analyse evidence."])
        E(["🔍 <b>EVALUATE</b><br/>Identify limitations<br/>and trade-offs."])
        J(["📄 <b>JUSTIFY</b><br/>Defend your<br/>engineering decisions."])
        D ==> B ==> T ==> O ==> E ==> J
        J -. "and round again" .-> D
    end

    classDef design fill:#bbf7d0,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef build fill:#bfdbfe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef test fill:#fed7aa,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef observe fill:#e9d5ff,stroke:#9333ea,color:#581c87,stroke-width:2px
    classDef evaluate fill:#fef08a,stroke:#ca8a04,color:#713f12,stroke-width:2px
    classDef justify fill:#fecdd3,stroke:#e11d48,color:#881337,stroke-width:2px
    class D design
    class B build
    class T test
    class O observe
    class E evaluate
    class J justify
    style CYCLE fill:#f0f9ff,stroke:#0284c7,stroke-width:2px,color:#0c4a6e
    linkStyle 0,1,2,3,4 stroke:#0f172a,stroke-width:3px
    linkStyle 5 stroke:#0284c7,stroke-width:2px
```

| Step     | What you do                                                                                  |
|----------|----------------------------------------------------------------------------------------------|
| Design   | Consider requirements, constraints and trade-offs. Justify your design decisions.            |
| Build    | Use contemporary tools and best practices. Focus on quality, security and maintainability.  |
| Test     | Experiment with real scenarios: scaling, failure, and recovery.                              |
| Observe  | Use monitoring, logs and metrics to understand system behaviour.                             |
| Evaluate | Assess performance, cost, security, sustainability and operational complexity.               |
| Justify  | Communicate your findings clearly. Make evidence-based recommendations.                      |

**Learn. Experiment. Make decisions. Evaluate. Think like a cloud engineer.** From theory to practice. From tools to solutions.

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
