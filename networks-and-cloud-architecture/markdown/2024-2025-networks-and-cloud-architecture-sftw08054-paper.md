# SFTW08054-23857 Networks and Cloud Architecture: Summer Examinations 2024/2025

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Aug 1, 2025 - 14:58         |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/HDip%20in%20Science%20in%20Agile%20Software%20Design/Higher%20Diploma%20in%20Agile%20Software%20Design%20Year%201%202024-2025%20Sem%202/Summer/SFTW08054-23857%20-%20Networks%20and%20Cloud%20Architecture.pdf>
[p-link]: <../pdf/2024-2025-networks-and-cloud-architecture-sftw08054-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2024-2025-networks-and-cloud-architecture-sftw08054-paper.md>
[s-link]: <2024-2025-networks-and-cloud-architecture-sftw08054-solution.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

Define and discuss the four sources of delay that may be experienced by a packet traversing from a sending host to a receiving host over a fixed link. Include a diagram in support of your answer.

### Question 1.b [6 Marks]

What is a protocol? Describe two examples of protocols used within the Internet protocol stack.

### Question 1.c [4 Marks]

Consider the scenario in Figure 1, with four different servers connected to four different clients. The four pairs share a common middle hop with a transmission capacity of R = 100Mbps. The four links from the servers to the shared link have a transmission capacity of R<sub>s</sub> = 10Mbps. Each of the four links from the shared middle link to a client has a transmission capacity of R<sub>c</sub> = 20Mbps.

**Figure 1**

```mermaid
flowchart TB
    S1["Server"] -- "Rs = 10 Mbps" --> A
    S2["Server"] -- "Rs = 10 Mbps" --> A
    S3["Server"] -- "Rs = 10 Mbps" --> A
    S4["Server"] -- "Rs = 10 Mbps" --> A
    A(("Router")) == "R = 100 Mbps (shared middle hop)" ==> B(("Router"))
    B -- "Rc = 20 Mbps" --> C1["Client"]
    B -- "Rc = 20 Mbps" --> C2["Client"]
    B -- "Rc = 20 Mbps" --> C3["Client"]
    B -- "Rc = 20 Mbps" --> C4["Client"]
```

#### Question 1.c.1

What is the maximum achievable end-to-end throughput (in Mbps) for each of the four client-to-server pairs, assuming that the middle link divides its transmission rate equally among the four pairs?

#### Question 1.c.2

Which link is the bottleneck link for each session?

## Question 2 [20 Marks]

### Question 2.a [8 Marks]

Define and compare the two primary Transport Layer protocols used in networking. Discuss their characteristics, connection-oriented services, and how they ensure reliable or unreliable data delivery. Provide examples of Application layer protocols that rely on these Transport layer protocols in support of your answer.

### Question 2.b [8 Marks]

Define DNS. Describe the steps involved in a typical DNS lookup process. Include a diagram in support of your answer.

### Question 2.c [4 Marks]

Describe the types of addressing used in the Network layer and Application layer of the TCP/IP Internet stack to facilitate communication between two endpoints. How do these addresses help in data transmission?

## Question 3 [20 Marks]

### Question 3.a [8 Marks]

Consider a switching network in which there are 3 hops between the sending host and the receiving host. All links operate at 9000 bps and the propagation delay across each hop is 0.001 seconds. A 2800-bit message is to be sent from the sending host to the receiving host. Processing delays at the nodes are negligible and there are no acknowledgements. Determine the following:

#### Question 3.a.1

Calculate the end-to-end data transfer delay for message switching, assuming an additional 16-bit header is required.

#### Question 3.a.2

Calculate the end-to-end data transfer delay for datagram packet switching, assuming fixed size packets of 1024-bits that include a 16-bit header.

Include the derived calculations in support of your answer.

### Question 3.b [6 Marks]

What is a private network address? Should a datagram with a private network address ever be present in the larger public Internet? Explain.

### Question 3.c [6 Marks]

Compare the two main functions of the Network layer.

## Question 4 [20 Marks]

### Question 4.a [6 Marks]

Compare a Cloud-native application with a Cloud-based application.

### Question 4.b [6 Marks]

Define "Hypervisor". Describe two types of "Hypervisors". Include a diagram in support of your answer.

### Question 4.c [4 Marks]

Define and describe four advantages of Cloud computing.

### Question 4.d [4 Marks]

List and discuss four challenges to Cloud computing.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

Requirements for this paper:

1. Print in Colour
