# SFTW09061-29433 Container Design and Deployment: Winter Examinations 2023/2024

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Jul 10, 2024 - 12:17        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202023-2024%20Sem%201/Winter/SFTW09061-29433%20-%20Container%20Design%20and%20Deployment.pdf>
[p-link]: <../pdf/2023-2024-container-design-and-deployment-sftw09061-paper.pdf>
[s-link]: <2023-2024-container-design-and-deployment-sftw09061-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2023-2024-container-design-and-deployment-sftw09061-paper.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

Explain the primary motivation behind the creation of Docker. Specifically, discuss how Docker facilitates the adoption of microservices architecture and how it helps in reducing resource overhead compared to traditional virtualization methods. What other problems or set of problems was Docker designed to address, and how does it provide solutions to these issues?

### Question 1.b [6 Marks]

Explain the lifecycle of a Docker container from creation to termination. What are the various states a Docker container can be in, and what are the primary commands used to transition between these states? Use a diagram to support your answer.

### Question 1.c [4 Marks]

In the context of the docker command below, what will be the state of the container immediately after the command execution and why? How can you confirm the state of the container using Docker commands?

```bash
docker run ubuntu echo "Hello, World!"
```

## Question 2 [20 Marks]

### Question 2.a [10 Marks]

What distinguishes volumes from bind mounts in Docker in terms of definition, file location, performance, portability, use cases, ease of backup and recovery, and configuration?".

### Question 2.b [10 Marks]

Outline in detail the full sequence of actions that will transpire when the following Docker command is executed. Discuss the interaction among the main Docker architectural components, the Docker objects created, the allocation of read-write file system, and network interface creation as part of your response. Explain the significance of the flags used in the command.

```bash
$ docker run -d -p 8080:80 --name webserver nginx
```

## Question 3 [20 Marks]

### Question 3.a [6 Marks]

Docker Compose is widely used for defining and running multi-container Docker applications. However, it may not be the ideal solution in certain scenarios. Can you name a disadvantage of Docker Compose and explain a scenario where this disadvantage might impact the deployment of a Dockerized application?

### Question 3.b [8 Marks]

In Docker Compose, there are mechanisms to control the order of service startup and ensure service readiness in multi-container applications. Two such mechanisms are `depends_on` and `WAIT_HOSTS`. Can you describe the differences between these two mechanisms in terms of functionality, configuration, use cases, and implementation? How do they contribute to managing service dependencies and readiness in a Dockerized environment?

### Question 3.c [6 Marks]

You are the cloud architect for a company that hosts a high-traffic e-commerce website on AWS. The website experiences significant variations in traffic, with substantial increases during holiday sales. To ensure that the application remains responsive during high traffic periods while keeping costs low during off-peak times, you decide to implement a solution for dynamically adjusting the number of EC2 instances based on the current load.

Describe the steps to set up a mechanism to automatically adjust the number of EC2 instances according to the varying traffic load.

## Question 4 [20 Marks]

### Question 4.a [6 Marks]

You are a newly appointed Lead DevOps Engineer at a tech company that is transitioning to a microservices architecture using Kubernetes. Your team is new to Kubernetes, and you are tasked with explaining some core Kubernetes concepts to them.

#### Question 4.a.1

Describe the role of a Pod in Kubernetes and explain how it differs from a container.

#### Question 4.a.2

Explain what a Service is in Kubernetes, and how it helps in managing network communication within and outside the Kubernetes cluster.

#### Question 4.a.3

Describe the purpose of ConfigMaps in Kubernetes and provide an example of how they can be used to manage configuration data in a Kubernetes cluster.

### Question 4.b [2 Marks]

In Kubernetes, how would you design a Pod manifest for an application that requires a Redis cache and a PostgreSQL database, ensuring they share the same network namespace?

### Question 4.c [2 Marks]

Describe a scenario where you would use a Blue-Green deployment strategy over a Rolling update in Kubernetes. How would you implement it?

### Question 4.d [2 Marks]

Explain how you would set up a service to expose a set of replicas of a Pod to network traffic in a Kubernetes cluster. What types of services would you consider and why?

### Question 4.e [8 Marks]

You are the head of operations for a growing startup that has been utilizing standalone Docker containers to handle its workloads. As the company grows, so does the complexity and scale of its operations. You have identified a need to ensure high availability, efficient orchestration, and seamless scaling of your applications.

#### Question 4.e.1

Explain why Docker Swarm might be a suitable choice for transitioning from standalone Docker containers to a more orchestrated environment.

#### Question 4.e.2

Describe the key features of Docker Swarm that would address the challenges of high availability, orchestration, and scaling in your operations.

#### Question 4.e.3

Provide an example scenario where Docker Swarm would significantly improve the operational efficiency and reliability of your company's applications as compared to using standalone Docker containers.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

The page footers of this paper say "Winter Examinations 2022/2023"; its front page says 2023/2024.
