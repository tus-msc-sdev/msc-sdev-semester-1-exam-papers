# SFTW08054-23857 Networks and Cloud Architecture: Summer Examinations 2024/2025: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Aug 1, 2025 - 14:58            |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/HDip%20in%20Science%20in%20Agile%20Software%20Design/Higher%20Diploma%20in%20Agile%20Software%20Design%20Year%201%202024-2025%20Sem%202/Summer/SFTW08054-23857%20-%20Networks%20and%20Cloud%20Architecture.pdf>
[p-link]: <../pdf/2024-2025-networks-and-cloud-architecture-sftw08054-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2024-2025-networks-and-cloud-architecture-sftw08054-paper.md>
[q-link]: <2024-2025-networks-and-cloud-architecture-sftw08054-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

Define and discuss the four sources of delay that may be experienced by a packet traversing from a sending host to a receiving host over a fixed link. Include a diagram in support of your answer.

### Answer 1.a

At each router (node) along the path, a packet suffers four delays; the total nodal delay is their sum:

*d*<sub>nodal</sub> = *d*<sub>proc</sub> + *d*<sub>queue</sub> + *d*<sub>trans</sub> + *d*<sub>prop</sub>

```mermaid
flowchart LR
    A["Sending host"] -->|"link"| R1
    subgraph R1["Router A"]
        direction LR
        P["1. Processing: check header, bit errors, choose output link"] --> Q["2. Queueing: wait in output buffer"] --> T["3. Transmission: push all L bits onto the link, L/R"]
    end
    T -->|"4. Propagation: bits travel the link at ~2x10^8 m/s, d/s"| R2["Router B"] --> B["Receiving host"]
```

| Delay                                | What causes it                                                                                                                                                         | Size                                                                 |
|--------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| **Processing** *d*<sub>proc</sub>    | Examining the packet header, checking for bit errors, looking up the forwarding table to decide the output link                                                        | Microseconds or less                                                 |
| **Queueing** *d*<sub>queue</sub>     | Waiting in the output buffer for packets ahead to be transmitted; depends on congestion (traffic intensity *La/R*); if the buffer is full the packet is dropped (loss) | Zero to milliseconds, varies packet by packet                        |
| **Transmission** *d*<sub>trans</sub> | Time to push all the packet's bits onto the link: *L*/*R* (packet length ÷ link rate)                                                                                  | e.g. 1500 bytes at 100 Mbps = 0.12 ms                                |
| **Propagation** *d*<sub>prop</sub>   | Time for a bit to travel the physical link: *d*/*s* (distance ÷ propagation speed, about 2×10⁸ m/s in fibre or copper)                                                 | Microseconds on a LAN to ~100 ms on long-distance or satellite links |

Transmission depends on the packet and link **rate**, not distance; propagation depends on **distance**, not the packet's size. The car-caravan analogy: tollbooth service time is transmission, the drive between tollbooths is propagation.

### Question 1.b [6 Marks]

What is a protocol? Describe two examples of protocols used within the Internet protocol stack.

### Answer 1.b

A **protocol** defines the **format and order of messages** exchanged between two or more communicating entities, and the **actions** taken on sending or receiving a message or other event. Every activity on the Internet that involves communicating remote entities is governed by protocols, organised in layers (application, transport, network, link, physical).

Two examples:

- **HTTP (application layer):** a request-response protocol between web browsers and servers. The client sends a request (method such as `GET` or `POST`, URL, headers); the server replies with a status code (`200 OK`, `404 Not Found`), headers and the resource. It runs over TCP, port 80 (443 for HTTPS over TLS).
- **TCP (transport layer):** provides reliable, ordered, connection-oriented delivery between processes. It sets up a connection with a three-way handshake (SYN, SYN-ACK, ACK), numbers bytes with sequence numbers, acknowledges and retransmits lost segments, and applies flow and congestion control.

(IP, which addresses and routes datagrams between hosts, DNS and UDP are equally good examples.)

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

#### Answer 1.c.1

Each pair's throughput is limited by the slowest link on its path:

- Server link: *R*<sub>s</sub> = 10 Mbps
- Shared middle link, divided equally: *R*/4 = 100/4 = 25 Mbps
- Client link: *R*<sub>c</sub> = 20 Mbps

Throughput = min(10, 25, 20) = **10 Mbps** for each of the four pairs.

#### Question 1.c.2

Which link is the bottleneck link for each session?

#### Answer 1.c.2

The **server access link** (*R*<sub>s</sub> = 10 Mbps) is the bottleneck link for every session.

## Question 2 [20 Marks]

### Question 2.a [8 Marks]

Define and compare the two primary Transport Layer protocols used in networking. Discuss their characteristics, connection-oriented services, and how they ensure reliable or unreliable data delivery. Provide examples of Application layer protocols that rely on these Transport layer protocols in support of your answer.

### Answer 2.a

The two transport protocols are **TCP** and **UDP**.

|                             | TCP (Transmission Control Protocol)                                                                                            | UDP (User Datagram Protocol)                                                                                        |
|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| Connection                  | **Connection-oriented**: three-way handshake (SYN, SYN-ACK, ACK) before data, and a teardown (FIN) after                       | **Connectionless**: just sends datagrams                                                                            |
| Reliability                 | **Reliable**: sequence numbers, acknowledgements, retransmission of lost segments, checksums, in-order delivery, no duplicates | **Unreliable** (best effort): checksum only; datagrams may be lost, duplicated or arrive out of order               |
| Flow and congestion control | Yes: receive window (flow control) and congestion control (slow start, AIMD)                                                   | None: sends as fast as the application wants                                                                        |
| Header                      | 20+ bytes                                                                                                                      | 8 bytes                                                                                                             |
| Data unit                   | Byte stream (segments)                                                                                                         | Messages (datagrams)                                                                                                |
| Speed                       | More overhead and latency                                                                                                      | Low overhead and latency                                                                                            |
| Application protocols       | HTTP/HTTPS, SMTP, FTP, SSH, IMAP                                                                                               | DNS, DHCP, SNMP, VoIP/RTP, online games, video streaming (and QUIC/HTTP/3, which builds its own reliability on UDP) |

TCP suits applications where every byte must arrive correctly (web pages, email, file transfer); UDP suits applications that prefer speed and can tolerate some loss (voice, live video, games) or that are simple query-response (DNS).

### Question 2.b [8 Marks]

Define DNS. Describe the steps involved in a typical DNS lookup process. Include a diagram in support of your answer.

### Answer 2.b

**DNS (Domain Name System)** is the Internet's distributed, hierarchical directory that translates human-friendly host names (`www.example.com`) into IP addresses (`93.184.215.14`). It's an application-layer protocol, normally over UDP port 53, run by a hierarchy of root, top-level domain (TLD) and authoritative name servers, with caching at every level.

```mermaid
sequenceDiagram
    participant H as Host (stub resolver)
    participant L as Local DNS server (resolver)
    participant Root as Root server
    participant TLD as .com TLD server
    participant Auth as Authoritative server for example.com
    H->>L: 1. Query www.example.com (recursive)
    Note over L: checks its cache first
    L->>Root: 2. Query www.example.com
    Root-->>L: 3. Referral: ask the .com TLD servers
    L->>TLD: 4. Query
    TLD-->>L: 5. Referral: ask ns1.example.com
    L->>Auth: 6. Query
    Auth-->>L: 7. Answer: A record 93.184.215.14 (with TTL)
    L-->>H: 8. Answer (and cache it for the TTL)
```

1. The application asks the host's resolver, which checks its own cache and then sends a **recursive** query to the local DNS server (ISP or company).
2. If the local server hasn't cached the answer, it queries **iteratively**: a root server refers it to the `.com` TLD servers.
3. The TLD server refers it to the authoritative name server for `example.com`.
4. The authoritative server returns the A (IPv4) or AAAA (IPv6) record.
5. The local server returns the address to the host and caches it for the record's TTL, so later lookups are answered immediately.

### Question 2.c [4 Marks]

Describe the types of addressing used in the Network layer and Application layer of the TCP/IP Internet stack to facilitate communication between two endpoints. How do these addresses help in data transmission?

### Answer 2.c

| Layer                                 | Addressing                                                                             | Identifies                                                | Example                                                  |
|---------------------------------------|----------------------------------------------------------------------------------------|-----------------------------------------------------------|----------------------------------------------------------|
| **Network layer**                     | **IP address** (32-bit IPv4 or 128-bit IPv6), hierarchical: network prefix + host part | A host's network interface, anywhere on the Internet      | `192.168.1.10`, `2001:db8::1`                            |
| **Transport layer** (between the two) | **Port number** (16-bit)                                                               | A process/socket on that host; IP address + port = socket | `443` for HTTPS, `53` for DNS                            |
| **Application layer**                 | **Host names / URLs** (and email addresses), resolved to IP addresses by DNS           | A resource or service by a human-readable name            | `https://www.example.com/index.html`, `mary@example.com` |

**How they help:** the application names what it wants with a URL; DNS turns the host name into an IP address; the **IP address** lets routers forward each datagram hop by hop to the right destination host (routing uses the network prefix); the **port** then delivers the data to the right application process on that host (demultiplexing). (At the link layer, MAC addresses deliver frames on each individual link, found with ARP.)

## Question 3 [20 Marks]

### Question 3.a [8 Marks]

Consider a switching network in which there are 3 hops between the sending host and the receiving host. All links operate at 9000 bps and the propagation delay across each hop is 0.001 seconds. A 2800-bit message is to be sent from the sending host to the receiving host. Processing delays at the nodes are negligible and there are no acknowledgements. Determine the following:

#### Question 3.a.1

Calculate the end-to-end data transfer delay for message switching, assuming an additional 16-bit header is required.

#### Answer 3.a.1

**Message switching:** the whole message plus header (2800 + 16 = **2816 bits**) is stored and forwarded at each node.

- Transmission time per hop = 2816 ÷ 9000 = **0.31289 s**
- Over 3 hops: 3 × 0.31289 = 0.93867 s
- Propagation: 3 × 0.001 = 0.003 s
- **Total = 0.93867 + 0.003 ≈ 0.9417 s**

#### Question 3.a.2

Calculate the end-to-end data transfer delay for datagram packet switching, assuming fixed size packets of 1024-bits that include a 16-bit header.

Include the derived calculations in support of your answer.

#### Answer 3.a.2

**Datagram packet switching:** each packet is 1024 bits including a 16-bit header, so it carries 1024 − 16 = 1008 data bits.

- Number of packets = 2800 ÷ 1008 = 2.78 → **3 packets** (fixed size, so the last is padded to 1024 bits)
- Transmission time per packet per hop = 1024 ÷ 9000 = **0.11378 s**
- Packets are pipelined: the first packet takes 3 transmission times to cross the 3 hops, and each of the other 2 arrives one transmission time later, so the time is (hops + packets − 1) × *t*<sub>packet</sub> = (3 + 3 − 1) × 0.11378 = 5 × 0.11378 = 0.56889 s
- Propagation: 3 × 0.001 = 0.003 s
- **Total = 0.56889 + 0.003 ≈ 0.5719 s**

```mermaid
gantt
    title Packet switching: packets pipelined across 3 hops (units of 0.11378 s)
    dateFormat X
    axisFormat %s
    section Hop 1
    P1 :0, 1
    P2 :1, 2
    P3 :2, 3
    section Hop 2
    P1 :1, 2
    P2 :2, 3
    P3 :3, 4
    section Hop 3
    P1 :2, 3
    P2 :3, 4
    P3 :4, 5
```

Packet switching is faster (0.572 s against 0.942 s) because the nodes transmit different packets in parallel, despite carrying more header bits.

### Question 3.b [6 Marks]

What is a private network address? Should a datagram with a private network address ever be present in the larger public Internet? Explain.

### Answer 3.b

A **private network address** is an IP address from the ranges reserved by RFC 1918 for use inside private networks (homes, companies), not globally unique and not routed on the public Internet:

| Range                         | Prefix         |
|-------------------------------|----------------|
| 10.0.0.0 – 10.255.255.255     | 10.0.0.0/8     |
| 172.16.0.0 – 172.31.255.255   | 172.16.0.0/12  |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 |

**Should such a datagram appear on the public Internet? No.** Thousands of networks use the same private addresses, so a private address doesn't identify a unique host and routers on the public Internet don't route them (ISPs filter them). Before a datagram leaves the private network, a **NAT** router replaces the private source address (and port) with its own public address and keeps a translation table so replies can be mapped back. A private-addressed datagram seen on the Internet indicates a misconfiguration or a spoofed packet.

### Question 3.c [6 Marks]

Compare the two main functions of the Network layer.

### Answer 3.c

|           | Forwarding                                                                     | Routing                                                                                                                              |
|-----------|--------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| What      | Moving a packet from a router's **input link to the appropriate output link**  | Determining the **end-to-end path** packets take from source to destination                                                          |
| Plane     | **Data plane**                                                                 | **Control plane**                                                                                                                    |
| Scope     | Local to one router                                                            | Network-wide                                                                                                                         |
| Timescale | Nanoseconds, done in hardware for every packet                                 | Seconds, done in software                                                                                                            |
| How       | Look up the destination address (longest prefix match) in the forwarding table | Routing algorithms (link-state/OSPF, distance-vector/RIP, BGP between networks), or an SDN controller, compute the forwarding tables |
| Analogy   | Getting through one motorway junction                                          | Planning the whole trip                                                                                                              |

Routing fills in the forwarding tables; forwarding uses them.

## Question 4 [20 Marks]

### Question 4.a [6 Marks]

Compare a Cloud-native application with a Cloud-based application.

### Answer 4.a

|              | Cloud-native application                                                                      | Cloud-based application                                                                           |
|--------------|-----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| Definition   | **Designed and built for the cloud** from the start                                           | An existing (often monolithic) application **moved to or hosted in** the cloud ("lift and shift") |
| Architecture | Microservices, containers, orchestration (Kubernetes), serverless functions, managed services | Usually a monolith on cloud virtual machines, much as it ran on premises                          |
| Scaling      | Horizontal, automatic, per service; stateless instances                                       | Often vertical (bigger VM) or whole-application cloning                                           |
| Resilience   | Designed for failure: replicas, self-healing, circuit breakers                                | Relies on the VM and infrastructure staying up                                                    |
| Delivery     | CI/CD, DevOps, frequent independent releases                                                  | Less frequent, whole-application releases                                                         |
| Benefits     | Takes full advantage of elasticity, pay-per-use and managed services                          | Quick to migrate, little re-engineering; some cloud benefits (no hardware, easier backup)         |
| Drawbacks    | Higher complexity, needs new skills                                                           | Doesn't fully exploit the cloud; can cost more than expected                                      |

Example: a streaming service built as containerised microservices on Kubernetes (cloud-native) versus a company's existing payroll system moved onto an Azure VM (cloud-based).

### Question 4.b [6 Marks]

Define "Hypervisor". Describe two types of "Hypervisors". Include a diagram in support of your answer.

### Answer 4.b

A **hypervisor** (virtual machine monitor) is software that creates and runs **virtual machines**, sharing out the physical host's CPU, memory, storage and network among several guest operating systems while keeping them isolated from each other.

```mermaid
flowchart TB
    subgraph T1["Type 1: bare-metal"]
        direction TB
        A1["VM: guest OS + apps"] ~~~ A2["VM: guest OS + apps"]
        A1 --> H1["Hypervisor (ESXi, Hyper-V, KVM, Xen)"]
        A2 --> H1
        H1 --> HW1["Physical hardware"]
    end
    subgraph T2["Type 2: hosted"]
        direction TB
        B1["VM: guest OS + apps"] ~~~ B2["VM: guest OS + apps"]
        B1 --> H2["Hypervisor (VirtualBox, VMware Workstation)"]
        B2 --> H2
        H2 --> OS2["Host operating system (Windows, macOS, Linux)"]
        OS2 --> HW2["Physical hardware"]
    end
```

|             | Type 1 (bare-metal / native)             | Type 2 (hosted)                                  |
|-------------|------------------------------------------|--------------------------------------------------|
| Runs on     | Directly on the hardware                 | As an application on a host OS                   |
| Performance | High: no host OS in the way              | Lower: calls pass through the host OS            |
| Security    | Smaller attack surface                   | Host OS vulnerabilities affect all VMs           |
| Use         | Data centres and cloud providers (IaaS)  | Desktops, developers, testing, labs              |
| Examples    | VMware ESXi, Microsoft Hyper-V, KVM, Xen | Oracle VirtualBox, VMware Workstation, Parallels |

### Question 4.c [4 Marks]

Define and describe four advantages of Cloud computing.

### Answer 4.c

Cloud computing is the on-demand delivery of computing resources (servers, storage, databases, software) over the Internet, provisioned by self-service and paid for as used.

1. **Cost efficiency (pay as you go):** no up-front capital spending on hardware or data centres; operating expense only for what is used.
2. **Scalability and elasticity:** resources scale up for peaks and down again automatically, in minutes rather than weeks.
3. **Global reach and accessibility:** deploy in regions around the world close to users; access services from anywhere with an Internet connection.
4. **Reliability and disaster recovery:** providers replicate across availability zones and regions, with managed backups, giving better availability than most companies could build themselves.

(Others: faster time to market, security expertise of the provider, focus on the business instead of infrastructure, automatic updates.)

### Question 4.d [4 Marks]

List and discuss four challenges to Cloud computing.

### Answer 4.d

1. **Security and privacy:** data is held by a third party on shared infrastructure; misconfiguration, weak identity management and insecure APIs cause breaches; the shared responsibility model must be understood.
2. **Compliance and data sovereignty:** regulations such as GDPR may restrict where data is stored and processed; audit and legal requirements are harder to satisfy.
3. **Vendor lock-in:** proprietary services, APIs and data formats make moving to another provider costly; egress charges add to this.
4. **Dependence on connectivity and the provider (availability):** an Internet outage or provider outage stops access; latency can affect performance.

(Others: unpredictable or runaway costs, skills shortage, limited control and visibility, migrating legacy applications.)

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

Requirements for this paper:

1. Print in Colour
