# SFTW09061-29433 Container Design and Deployment: Winter Examinations 2022/2023

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Dec 11, 2023 - 14:06        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202022-2023%20Sem%201/Winter/SFTW09061-29433%20-%20Container%20Design%20and%20Deployment.pdf>
[p-link]: <../pdf/2022-2023-container-design-and-deployment-sftw09061-paper.pdf>
[s-link]: <2022-2023-container-design-and-deployment-sftw09061-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2022-2023-container-design-and-deployment-sftw09061-paper.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [4 Marks]

What is a hypervisor and what is the main task of a hypervisor?

### Question 1.b [6 Marks]

With the aid of a diagram, describe the types of hypervisors.

### Question 1.c [10 Marks]

Discuss how containerisation is different from virtualisation? Use a diagram to support your answer. Discuss the main advantages of containerisation over virtualisation. Use a diagram to show how memory utilisation differs between virtualisation and containerisation.

## Question 2 [20 Marks]

### Question 2.a [4 Marks]

Infrastructure as a Service (IaaS) is a cloud category based on a service model. IaaS provides a platform of operating system, compute services, memory and persistence storage. AWS EC2 or Azure VM are examples of IaaS services hosted on public clouds. Briefly describe four other cloud categories or classifications and for each classification, give one example of a service provided by service providers on public clouds.

### Question 2.b [8 Marks]

Describe in detail the Docker architecture. Use a diagram showing the main components in the architecture and how they interact. Give a description of each component.

### Question 2.c [8 Marks]

Outline the full sequence of actions that will take place when the following docker command is run. The interaction that will occur between the main docker architectural components, the docker objects created, the allocation of read-write file system and network interface creation should form part of your answer. State the significance of the flags used in the command.

```bash
$ docker run -i -t ubuntu /bin/bash
```

## Question 3 [20 Marks]

### Question 3.a [8 Marks]

You are a website developer and you want to use an Nginx container to test your website on your desktop computer. There are two available approaches:

1. Start the Nginx container on the command line with `docker run`
2. Start the Nginx with the `docker-compose up` and a preconfigured YAML file.

Your team members feel that a `docker run` is sufficient in this case. The `docker run` command to start the Nginx container with parameters to configure memory, CPU limits, port exposure and a volume mapping on Windows, looks like this:

```bash
docker run -d --rm --name=my-website --cpus=1.5 --memory=2048m -p 80:80 -v ./website:/usr/share/nginx/html/ nginx:latest
```

Which of the two approachs would you choose and why (stating any assumptions you make)? Provide an example of a `docker-compose.yml` file that is equivalent to the `docker run` command. Outline three situations in which docker-compose is a suitable alternative to `docker run`.

### Question 3.b [6 Marks]

"Don't use docker-compose in production" is a statement that is motivated by hidden assumptions which are not necessarily valid for everybody and propagated by unclear communication. List three assumptions that are behind this recommendation.

### Question 3.c [6 Marks]

Explain how the "Union File System" (UFS) works in Docker. Use a diagram to support your answer.

## Question 4 [20 Marks]

### Question 4.a [12 Marks]

The two primary orchestration tools in the container world are Kubernetes and Docker Swarm. Compare and contrast Kubernetes and Docker Swarm in terms of

- Installation and learning curve,
- Application deployment capabilities,
- Availability and scaling,
- Monitoring features,
- Security
- Load balancing.

### Question 4.b [8 Marks]

Using diagrams to support your answer, describe the main components and their purpose in a Kubernetes Master Node and a Kubernetes Worker Node.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
