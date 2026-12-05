# SFTW09022-12568 Computer Architecture and Cloud Computing: Winter Examinations 2025/2026: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Apr 22, 2026 - 09:56           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Applied%20Software%20Engineering/MSc%20in%20Applied%20Software%20Engineering%202025-2026%20Sem%201/Winter/SFTW09022-12568%20-%20Computer%20Architecture%20and%20Cloud%20Computing-q22lmGP.pdf>
[p-link]: <../pdf/2025-2026-computer-architecture-and-cloud-computing-sftw09022-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-computer-architecture-and-cloud-computing-sftw09022-paper.md>
[q-link]: <2025-2026-computer-architecture-and-cloud-computing-sftw09022-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [25 Marks]

### Question 1.a [3 Marks]

Briefly explain pipelining and how it can affect microprocessor speeds?

### Answer 1.a

**Pipelining** overlaps the execution of instructions: the instruction cycle is split into stages (e.g. fetch, decode, execute, memory access, write back) and, like an assembly line, a different instruction is in each stage at the same time.

```mermaid
gantt
    title Five-stage pipeline: one instruction finishes every cycle once full
    dateFormat X
    axisFormat %s
    section Instr 1
    IF :0, 1
    ID :1, 2
    EX :2, 3
    MEM :3, 4
    WB :4, 5
    section Instr 2
    IF :1, 2
    ID :2, 3
    EX :3, 4
    MEM :4, 5
    WB :5, 6
    section Instr 3
    IF :2, 3
    ID :3, 4
    EX :4, 5
    MEM :5, 6
    WB :6, 7
```

- **Effect on speed:** each instruction still takes the same time (latency), but **throughput** rises, ideally to one instruction per clock cycle, up to *k* times faster for *k* stages. Shorter stages also allow a higher clock rate.
- **Limits:** **hazards** stall the pipeline: data hazards (an instruction needs a result not yet written), control hazards (branches; handled by branch prediction), structural hazards (two stages need the same unit). Latch delays between stages and pipeline flushes after mispredicted branches mean the real speed-up is less than *k*.

### Question 1.b [6 Marks]

In Computer Architecture, what do the terms 'structure' and 'function' refer to? In addition, list and describe 3 logical computer architecture structures?

### Answer 1.b

- **Structure** is the way the components of the computer are interrelated: which parts exist and how they're connected.
- **Function** is the operation of each individual component as part of the structure. The four basic functions are data processing, data storage, data movement and control.

Logical structures of a computer:

| Structure                         | Description                                                                                                               |
|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Central Processing Unit (CPU)** | Controls the computer and processes data: control unit, ALU, registers and internal interconnection                       |
| **Main memory**                   | Stores the program's instructions and data while it runs                                                                  |
| **I/O**                           | Moves data between the computer and its external environment (disks, network, keyboard, display)                          |
| **System interconnection (bus)**  | Provides communication among the CPU, main memory and I/O (the fourth structure; any three described answer the question) |

```mermaid
flowchart LR
    CPU["CPU: control unit, ALU, registers"] <--> BUS{{"System bus"}}
    MEM["Main memory"] <--> BUS
    IO["I/O modules"] <--> BUS
```

### Question 1.c [10 Marks]

Briefly describe the purpose of the following registers: IR, PC, MAR, MBR, I/OAR and I/OBR.

### Answer 1.c

| Register                          | Purpose                                                                                                         |
|-----------------------------------|-----------------------------------------------------------------------------------------------------------------|
| **IR** (Instruction Register)     | Holds the instruction just fetched from memory while it's decoded and executed                                  |
| **PC** (Program Counter)          | Holds the address of the next instruction to fetch; incremented after each fetch, changed by jumps and branches |
| **MAR** (Memory Address Register) | Holds the memory address to be read from or written to next                                                     |
| **MBR** (Memory Buffer Register)  | Holds the data word just read from memory, or about to be written to it                                         |
| **I/OAR** (I/O Address Register)  | Specifies which I/O device (port) is being accessed                                                             |
| **I/OBR** (I/O Buffer Register)   | Holds data being exchanged between an I/O module and the CPU                                                    |

In the fetch cycle: PC → MAR, memory read → MBR → IR, then PC is incremented.

### Question 1.d [6 Marks]

A non-pipelined processor has a clock rate of 2.5 GHz and an average CPI (cycles Per instruction) of 4. An upgrade to the processor introduces a five-stage pipeline. However, due to internal pipeline delays, such as latch delay, the clock rate of the new processor has to be reduced to 2 GHz. What is the throughput (in MIPS) for the pipelined and non-pipelined processors?

### Answer 1.d

MIPS = clock rate ÷ (CPI × 10⁶).

- **Non-pipelined:** 2.5 × 10⁹ ÷ (4 × 10⁶) = **625 MIPS**.
- **Pipelined:** once the five-stage pipeline is full, one instruction completes every cycle, so CPI = 1: 2 × 10⁹ ÷ (1 × 10⁶) = **2000 MIPS**.

Speed-up = 2000 ÷ 625 = **3.2**, less than the ideal 5 because the clock had to be slowed from 2.5 GHz to 2 GHz for the latch delays (and real hazards would lower it further).

## Question 2 [25 Marks]

### Question 2.a [5 Marks]

What is a race condition and discuss how we can avoid them?

### Answer 2.a

A **race condition** happens when two or more processes or threads read and write shared data and the final result depends on the exact order in which they happen to run. Example: two threads both execute `count = count + 1`; both read 5, both write 6, and one increment is lost.

Avoid them by making sure only one process at a time is in its **critical section** (mutual exclusion), using:

- Locks/mutexes and semaphores around the shared data; monitors (`synchronized` in Java).
- Atomic hardware instructions (test-and-set, compare-and-swap) and atomic variables.
- Message passing or immutable data instead of shared mutable state.

A good solution also guarantees progress (no process outside its critical section blocks others) and bounded waiting (no starvation), without assumptions about speed or number of CPUs.

### Question 2.b [7 Marks]

Briefly discuss SMP and Clustering as approaches to providing high performance multiprocessor configurations. Contrast each in terms of scalability and availability?

### Answer 2.b

|                  | SMP (Symmetric Multiprocessing)                                                                                                                         | Clustering                                                                                                                                                                 |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **What it is**   | Two or more similar processors in **one computer**, sharing main memory and I/O over a common bus, controlled by one OS; any processor can run any task | A group of **interconnected whole computers (nodes)** working together as one system, each with its own memory and OS, linked by a high-speed network and cluster software |
| **Scalability**  | Limited: the shared bus and memory become a bottleneck, and cache coherence traffic grows; practical limits of tens of processors                       | High (absolute and incremental): add more nodes, potentially hundreds or thousands; scales to supercomputers and cloud data centres                                        |
| **Availability** | Better than a uniprocessor (failure of one CPU need not halt the machine), but the shared memory, bus and OS are single points of failure               | High: each node is independent, so if one fails others take over (failover); nodes can be serviced while the cluster runs                                                  |
| **Other**        | Easier to program and manage (one OS, shared memory); less space and power                                                                              | Better price/performance with commodity servers; needs software for load balancing and fault management                                                                    |

### Question 2.c [8 Marks]

Explain the operation of Peterson's solution to the mutual exclusion problem as shown below. Does it work when process scheduling is preemptive and when it is non-premptive?

```c
#define FALSE   0
#define TRUE    1
#define N       2                               /*number of processes*/

int turn;                                       /*whose turn is it? */
int interested[N];                              /*all values initially 0 (FALSE) */

void enter_region(int process);                 /*process is 0 or 1 */
{
int other;                                      /*number of other processes*/
other = 1 - process;                            /*the opposite of process */
interested[process] = TRUE;                     /*show that you are interested */
turn = process;                                 /*set flag */

while (turn == process & intersted[other] == TRUE)
}

void leave_region(int process)                  /*process: who is leaving */
{
interested[process] = FALSE;                    /*indicate leaving critical region */
}
```

Notes on the listing:

- It is printed as it appears on the paper, slips included: the `;` after `enter_region(int process)`, `intersted` for `interested`, a single `&` in the `while` test, and no empty statement (`;`) after the `while`.

### Answer 2.c

Peterson's solution lets two processes (0 and 1) share a critical region using only shared memory:

1. A process calls `enter_region(process)` before its critical region. It sets `interested[process] = TRUE` to say it wants to enter, and sets `turn = process`.
2. It then **busy-waits** while `turn == process && interested[other] == TRUE`, i.e. while the other process is also interested and this process was the *last* to write `turn`.
3. If both call `enter_region` at almost the same time, both set `interested`, but `turn` keeps only the **last** value written. The process that wrote last waits; the other enters. So only one is ever in the critical region (**mutual exclusion**), a process not interested never blocks the other (**progress**), and a waiting process gets in as soon as the other leaves (**bounded waiting**).
4. On leaving, `leave_region(process)` sets `interested[process] = FALSE`, which releases a waiting process.

(As printed, the listing has slips: the `while` loop needs `&&`, `interested`, and an empty body `;`, and `enter_region` shouldn't have a `;` before its body.)

- **Preemptive scheduling:** it **works**. A process spinning in the `while` loop is eventually preempted, so the process in the critical region gets the CPU, finishes and calls `leave_region`.
- **Non-preemptive scheduling (single CPU):** it can **fail (hang)**. If the process in its critical region blocks or yields, and the other process then enters `enter_region` and spins, the spinning process never gives up the CPU, so the first can never run to call `leave_region`: both are stuck. Busy waiting relies on preemption; with non-preemptive scheduling a waiting process would have to block (sleep) instead.

### Question 2.d [5 Marks]

If students working at individual PCs in a computer laboratory send their files to be printed by a server which spools the files on its hard disk. Under what conditions may a deadlock occur if the disk space for the print spool is limited? How may the deadlock be avoided?

### Answer 2.d

**When deadlock occurs:** the spooler writes each student's file to the spool disk and the printer daemon only starts printing a file once it's **completely** spooled. If many students send large files at once, the spool space can fill with **partially spooled** files. No file is complete, so nothing is printed and no space is freed; each spooling process holds the space it has and waits for more. All four Coffman conditions hold: mutual exclusion (disk blocks), hold and wait, no preemption, circular wait.

**Avoidance:**

- Require each job to declare its size and only accept it if there's room for the **whole** file (reserve space up front: removes hold-and-wait).
- Start printing a file before it is fully spooled, or print the file that is furthest along first.
- Preempt: when the spool is full, abort and discard one partially spooled file (asking the student to resend), freeing its space.
- Give each user a quota and make the spool area large enough for the worst case; reject files larger than a limit.

## Question 3 [25 Marks]

### Question 3.a [4 Marks]

You are a system administrator working on Ubuntu 14.10. Your supervisor wants you to configure permissions so that only line managers have access to staff performance reports whereas everyone in the office has access to the performance review template document? Show with commands, how this is achieved.

### Answer 3.a

Create groups, put users in them, and set ownership and permissions (`r` = read, `w` = write, `x` = enter a directory):

```bash
# groups for the two audiences
sudo groupadd linemanagers
sudo groupadd office

# add users (managers are also office staff)
sudo usermod -aG linemanagers,office mary
sudo usermod -aG office john

# staff performance reports: line managers only
sudo mkdir -p /srv/hr/reports
sudo chown root:linemanagers /srv/hr/reports
sudo chmod 770 /srv/hr/reports            # rwx owner and line managers, nothing for others
sudo chmod 660 /srv/hr/reports/*          # files read/write for line managers only

# performance review template: everyone in the office can read it
sudo chown root:office /srv/hr/review-template.docx
sudo chmod 644 /srv/hr/review-template.docx   # or 640 to limit it to the office group

ls -l /srv/hr                              # check the result
```

Fine-grained alternatives: access control lists, e.g. `setfacl -m g:linemanagers:rwx /srv/hr/reports`.

### Question 3.b [8 Marks]

Identify the proposed mutual exclusion solution below. Explain its approach highlighting any particular strength or weakness. Does this solution work when two processes are running on a shared memory multi-processor i.e. two CPUs share a common memory?

**(a)**

```c
while (TRUE) {
    while (turn != 0)    /* loop */ ;
    critical_region();
    turn = 1;
    noncritical_region();
}
```

**(b)**

```c
while (TRUE) {
    while (turn != 1)    /* loop */ ;
    critical_region();
    turn = 0;
    noncritical_region();
}
```

### Answer 3.b

This is **strict alternation**: a shared variable `turn` says whose turn it is to enter the critical region. Process 0 (listing a) busy-waits while `turn != 0`, enters, then sets `turn = 1`; process 1 (listing b) does the mirror image.

- **Strength:** it guarantees **mutual exclusion**, using only an ordinary shared variable and no special hardware.
- **Weaknesses:**
  - **Busy waiting** wastes CPU time spinning in the loop (a spin lock).
  - It **violates progress**: the processes must take turns. If process 0 leaves its critical region (`turn = 1`) and then wants to enter again while process 1 is busy in its long non-critical region, process 0 is blocked by a process that isn't in its critical region. It's unsuitable when one process is much slower than the other.
- **Shared-memory multiprocessor:** yes, it still provides mutual exclusion, because the only shared state is `turn`, which each process sets after leaving, and on two CPUs spinning is acceptable for short waits. It relies on reads and writes of `turn` being atomic and immediately visible to the other CPU; on modern processors with caches and reordering, `turn` must be declared `volatile`/atomic with memory barriers. The strict-alternation (progress) problem remains.

### Question 3.c [6 Marks]

Compare paging and segmentation as two approaches to achieve memory protection. Explain the term page fault and outline how it is handled.

### Answer 3.c

|                           | Paging                                                                                                                               | Segmentation                                                                                                                                                                    |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Division of memory        | Fixed-size **pages** (logical) and **frames** (physical)                                                                             | Variable-size **segments** matching logical units (code, data, stack, functions)                                                                                                |
| Visible to the programmer | No                                                                                                                                   | Yes                                                                                                                                                                             |
| Fragmentation             | Internal (last page part-empty), no external                                                                                         | External, no internal                                                                                                                                                           |
| Protection                | Bits per page table entry (read/write/execute, valid/invalid, user/kernel); each process can only reach frames in its own page table | Each segment has a base, a **limit** (checked on every access) and access rights, so protection matches logical units (e.g. code read-only and executable, data not executable) |
| Sharing                   | Shared pages                                                                                                                         | Shared segments, more natural                                                                                                                                                   |

**Page fault:** an access to a page that is valid in the process's address space but **not currently in physical memory** (present bit = 0). Handling:

1. The MMU raises a trap to the OS.
2. The OS checks the reference is legal (otherwise it's a segmentation fault and the process is terminated).
3. It finds a free frame, or chooses a victim page with a replacement algorithm (LRU, clock), writing it to disk if it's dirty.
4. It reads the needed page from disk into the frame (the process is blocked meanwhile).
5. It updates the page table (frame number, present bit) and restarts the faulting instruction.

### Question 3.d [7 Marks]

You are required to define the size of the page in bytes so that the program will fit into the address space for the following: a computer that provides each process with 65,536 bytes of address space. Each page is currently 4096 bytes. A program has a text size of 32,768 bytes, a data size of 16,386 bytes and a stack size of 15,870 bytes. Will this program fit in a 4096 address space or would you recommend a page size of 512 bytes? Explain your answer depending which you recommend.

### Answer 3.d

Address space = 65,536 bytes.

|                    | 4096-byte pages                      | 512-byte pages                        |
|--------------------|--------------------------------------|---------------------------------------|
| Pages available    | 65,536 ÷ 4096 = **16**               | 65,536 ÷ 512 = **128**                |
| Text 32,768 bytes  | 32,768 ÷ 4096 = **8** pages          | 32,768 ÷ 512 = **64** pages           |
| Data 16,386 bytes  | 16,386 ÷ 4096 = 4.0005 → **5** pages | 16,386 ÷ 512 = 32.004 → **33** pages  |
| Stack 15,870 bytes | 15,870 ÷ 4096 = 3.87 → **4** pages   | 15,870 ÷ 512 = 30.996 → **31** pages  |
| Total needed       | **17** pages > 16: **does not fit**  | **128** pages = 128: **fits exactly** |

Text, data and stack must each occupy whole pages (they're in separate pages because of their different protection), so partial pages are rounded up. The data segment is just 2 bytes over 4 pages, so with 4096-byte pages it needs a fifth page and the program needs 17 pages, one more than the 16 available. With 512-byte pages the wasted space (internal fragmentation) in each segment's last page is much smaller, and the program needs exactly 128 pages.

**Recommendation: use a 512-byte page size.** The cost is a larger page table (128 entries instead of 16) and more page faults/TLB misses, but the program fits.

## Question 4 [25 Marks]

### Question 4.a [4 Marks]

Define paging and explain the relationship between page faults and page thrashing. Discuss how each of these issues impacts CPU performance.

### Answer 4.a

**Paging** divides a process's logical address space into fixed-size pages and physical memory into frames of the same size; pages are loaded into any free frames and mapped through a page table, and with virtual memory only the pages currently needed have to be in RAM.

- A **page fault** occurs when a referenced page isn't in memory and must be loaded from disk (see 3.c). Occasional faults are normal.
- **Thrashing** is the extreme: when processes don't have enough frames for their working sets, every page brought in forces out a page that's needed again almost immediately, so the page-fault rate becomes very high and the system spends more time swapping pages than executing.

**Impact on CPU performance:** each page fault costs milliseconds of disk I/O (millions of CPU cycles) during which the process is blocked, so frequent faults slow programs down. In thrashing, CPU utilisation collapses because processes are all waiting for paging I/O; a naive scheduler may see low utilisation and admit more processes, making it worse. Remedies: working-set or page-fault-frequency control, reducing the degree of multiprogramming, and more RAM.

### Question 4.b [8 Marks]

Define cloud computing and identify five key components associated with it. You are a technical consultant tasked with advising a company that is contemplating a migration to the cloud. This company offers a high-quality video streaming service to its expanding customer base and collects considerable client information, including personal and financial details, during the registration process. Propose a solution that identifies the most appropriate cloud delivery model, taking into account security and scalability. Additionally, recommend a specific streaming solution that you believe would be the most suitable.

### Answer 4.b

**Cloud computing** (NIST): a model for enabling convenient, on-demand network access to a shared pool of configurable computing resources (networks, servers, storage, applications, services) that can be rapidly provisioned and released with minimal management effort or service provider interaction.

Five key components / characteristics: **on-demand self-service**, **broad network access**, **resource pooling** (multi-tenancy, via virtualisation in data centres), **rapid elasticity**, and **measured service** (pay per use).

**Proposal for the video streaming company: a hybrid cloud.**

```mermaid
flowchart LR
    V["Viewers worldwide"] --> CDN["CDN edge locations (e.g. Amazon CloudFront)"]
    CDN --> OS[("Object storage with encoded video renditions")]
    V --> APP["Streaming app and catalogue: public cloud, autoscaling"]
    APP <-->|"VPN / private link, encrypted"| PRIV["Private cloud or dedicated, compliant environment: customer personal and payment data"]
    PAY["PCI-DSS payment provider (tokenised card data)"] --- PRIV
```

- **Public cloud for streaming and the application tier:** video demand is huge and spiky (new releases, evenings), so the elasticity, global reach and pay-per-use of a public cloud fit; capacity scales automatically.
- **Private cloud (or a dedicated, single-tenant, compliant environment) for personal and financial data:** keeps sensitive data under tighter control to meet GDPR and PCI DSS: encryption at rest and in transit, strict IAM, data kept in EU regions, card numbers tokenised by a payment provider so they are never stored.
- Connected securely (VPN/private link), with central identity management and monitoring.
- **Recommended streaming solution:** a managed pipeline such as **AWS Elemental MediaConvert** to transcode uploads into adaptive bitrate renditions (HLS/DASH), stored in **Amazon S3** and delivered through the **Amazon CloudFront CDN**, with DRM for protected content. Adaptive bitrate streaming adjusts quality to each viewer's bandwidth, and the CDN caches video close to viewers for low latency at scale. (Equivalent services from Azure or Google Cloud with their CDNs are reasonable alternatives.)

### Question 4.c [6 Marks]

What is the SPI model? As part of your answer, discuss how a cloud computing offering compares with traditional / pre-cloud offerings from IaaS, PaaS and SaaS perspectives using an application area of your choice

### Answer 4.c

The **SPI model** names the three cloud service models: **S**oftware as a Service, **P**latform as a Service and **I**nfrastructure as a Service.

Application area: a college's student records and online learning system.

| Model    | Traditional / pre-cloud                                                                                                                                                        | Cloud offering                                                                                                                                                           |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **IaaS** | The college buys servers, storage and network equipment, houses them in its own server room, and sizes them for the peak (enrolment week); weeks to provision; capital expense | Rents virtual machines and storage (e.g. AWS EC2, Azure VMs) on demand; scale up for enrolment and down afterwards; pay per hour; provider manages the hardware          |
| **PaaS** | IT staff install and patch the OS, web server, database and runtime themselves before developers can deploy                                                                    | Developers deploy the student portal code to a managed platform (e.g. Azure App Service with a managed database); the provider handles OS, patching, scaling and backups |
| **SaaS** | The college buys licences, installs the learning system on its own servers, and upgrades it every year                                                                         | Uses a hosted service through a browser (e.g. Moodle as a hosted service, Microsoft 365); subscription per user, always up to date, nothing to install                   |

Moving from IaaS to SaaS, the college manages less and the provider more (the shared responsibility model), costs move from capital to operating expense, and elasticity increases, at the cost of control and some lock-in.

### Question 4.d [7 Marks]

The Cloud Security Alliance (CSA) has launched the Security, Trust & Assurance Registry (STAR) initiative at the end of 2011. The CSA STAR is the first step in improving transparency and assurance in the cloud. The CSA Security, Trust & Assurance Registry (STAR) is a publicly accessible registry that documents the security controls provided by various cloud computing offerings, thereby helping users assess the security of cloud providers they currently use or are considering contracting with. The table below is a part of this registry, as answered by four cloud providers (CPs). The first user would like to choose between CP1 and CP2 which have the same costs. The second client would like to compare CP3 and CP4. For each of these cloud providers, calculate the **trust proportion *t*** and **certainty *c*** to help the two clients to do the required trust assessment. If these tests are not enough to compare them, calculate the trust value ***E***

| Information security                    |                                                                                                                                                                                                | CP1 | CP2 | CP3 | CP4 |
|-----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:---:|:---:|:---:|:---:|
| Incident Response Metrics               | Do you monitor and quantify the types, volumes, and impacts on all information security incidents?                                                                                             | Yes |  -  |  No |  No |
| Policy                                  | Do you have agreements which ensure your providers adhere to your information security and privacy policies?                                                                                   |  No | Yes |  -  |  No |
| User Access Restriction / Authorization | Do you document how you grant and approve access to tenant data?                                                                                                                               |  No |  -  |  -  |  No |
| Encryption                              | Do you have a capability to allow creation of unique encryption keys per tenant?                                                                                                               |  No |  -  |  No | Yes |
| Encryption Key Management               | Do you leverage encryption to protect data and virtual machine images during transport across and between networks and hypervisor instances?                                                   | Yes |  -  |  -  |  No |
| Antivirus / Malicious Software          | Do you ensure that security threat detection systems which use signatures, lists, or behavioral patterns are updated across all infrastructure components within industry accepted timeframes? |  No |  -  | Yes |  No |
| Incident Management                     | Do you have a documented security incident response plan?                                                                                                                                      | Yes |  No |  No |  -  |
| Audit Tools Access                      | Do you restrict, log, and monitor access to your information security management systems? (Ex. Hypervisors, firewalls, vulnerability scanners, network sniffers, APIs, etc.)                   | Yes |  -  | Yes |  -  |

### Answer 4.d

Using the trust model for the CSA STAR answers: each **Yes** is positive evidence *r*, each **No** negative evidence *s*, and "-" (unanswered) is no evidence. With *N* = 8 questions:

- trust proportion: *t* = *r* ÷ (*r* + *s*)
- certainty: *c* = *N*(*r* + *s*) ÷ [2(*N* − (*r* + *s*)) + *N*(*r* + *s*)]
- trust value (expectation): *E* = *t* × *c* + (1 − *c*) × *f*, with initial expectation *f* = 0.5

| Provider | Yes (*r*) | No (*s*) | Unanswered |       *t*       |        *c*        |            *E*            |
|----------|:---------:|:--------:|:----------:|:---------------:|:-----------------:|:-------------------------:|
| CP1      |     4     |    4     |     0      |  4/8 = **0.5**  |  64/64 = **1.0**  |   0.5 × 1 + 0 = **0.5**   |
| CP2      |     1     |    1     |     6      |  1/2 = **0.5**  | 16/28 = **0.571** |  0.286 + 0.214 = **0.5**  |
| CP3      |     2     |    3     |     3      |  2/5 = **0.4**  | 40/46 = **0.870** | 0.348 + 0.065 = **0.413** |
| CP4      |     1     |    5     |     2      | 1/6 = **0.167** | 48/52 = **0.923** | 0.154 + 0.038 = **0.192** |

**First client (CP1 vs CP2):** both have the same trust proportion *t* = 0.5 (and the same *E* = 0.5), but CP1 answered every question, so its certainty is 1.0 against CP2's 0.571. Same trust, more certainty: **choose CP1**.

**Second client (CP3 vs CP4):** CP3 has the higher *t* (0.4 vs 0.167) but CP4 has the higher *c* (0.923 vs 0.870), so *t* and *c* alone don't settle it. Calculating *E*: CP3 = 0.413, CP4 = 0.192. **Choose CP3.**

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

Requirements for this paper:

1. Print in Colour
