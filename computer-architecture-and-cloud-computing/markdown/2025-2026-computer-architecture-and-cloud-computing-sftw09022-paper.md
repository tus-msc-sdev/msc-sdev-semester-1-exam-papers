# SFTW09022-12568 Computer Architecture and Cloud Computing: Winter Examinations 2025/2026

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Apr 22, 2026 - 09:56        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Applied%20Software%20Engineering/MSc%20in%20Applied%20Software%20Engineering%202025-2026%20Sem%201/Winter/SFTW09022-12568%20-%20Computer%20Architecture%20and%20Cloud%20Computing-q22lmGP.pdf>
[p-link]: <../pdf/2025-2026-computer-architecture-and-cloud-computing-sftw09022-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-computer-architecture-and-cloud-computing-sftw09022-paper.md>
[s-link]: <2025-2026-computer-architecture-and-cloud-computing-sftw09022-solution.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [25 Marks]

### Question 1.a [3 Marks]

Briefly explain pipelining and how it can affect microprocessor speeds?

### Question 1.b [6 Marks]

In Computer Architecture, what do the terms 'structure' and 'function' refer to? In addition, list and describe 3 logical computer architecture structures?

### Question 1.c [10 Marks]

Briefly describe the purpose of the following registers: IR, PC, MAR, MBR, I/OAR and I/OBR.

### Question 1.d [6 Marks]

A non-pipelined processor has a clock rate of 2.5 GHz and an average CPI (cycles Per instruction) of 4. An upgrade to the processor introduces a five-stage pipeline. However, due to internal pipeline delays, such as latch delay, the clock rate of the new processor has to be reduced to 2 GHz. What is the throughput (in MIPS) for the pipelined and non-pipelined processors?

## Question 2 [25 Marks]

### Question 2.a [5 Marks]

What is a race condition and discuss how we can avoid them?

### Question 2.b [7 Marks]

Briefly discuss SMP and Clustering as approaches to providing high performance multiprocessor configurations. Contrast each in terms of scalability and availability?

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

### Question 2.d [5 Marks]

If students working at individual PCs in a computer laboratory send their files to be printed by a server which spools the files on its hard disk. Under what conditions may a deadlock occur if the disk space for the print spool is limited? How may the deadlock be avoided?

## Question 3 [25 Marks]

### Question 3.a [4 Marks]

You are a system administrator working on Ubuntu 14.10. Your supervisor wants you to configure permissions so that only line managers have access to staff performance reports whereas everyone in the office has access to the performance review template document? Show with commands, how this is achieved.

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

### Question 3.c [6 Marks]

Compare paging and segmentation as two approaches to achieve memory protection. Explain the term page fault and outline how it is handled.

### Question 3.d [7 Marks]

You are required to define the size of the page in bytes so that the program will fit into the address space for the following: a computer that provides each process with 65,536 bytes of address space. Each page is currently 4096 bytes. A program has a text size of 32,768 bytes, a data size of 16,386 bytes and a stack size of 15,870 bytes. Will this program fit in a 4096 address space or would you recommend a page size of 512 bytes? Explain your answer depending which you recommend.

## Question 4 [25 Marks]

### Question 4.a [4 Marks]

Define paging and explain the relationship between page faults and page thrashing. Discuss how each of these issues impacts CPU performance.

### Question 4.b [8 Marks]

Define cloud computing and identify five key components associated with it. You are a technical consultant tasked with advising a company that is contemplating a migration to the cloud. This company offers a high-quality video streaming service to its expanding customer base and collects considerable client information, including personal and financial details, during the registration process. Propose a solution that identifies the most appropriate cloud delivery model, taking into account security and scalability. Additionally, recommend a specific streaming solution that you believe would be the most suitable.

### Question 4.c [6 Marks]

What is the SPI model? As part of your answer, discuss how a cloud computing offering compares with traditional / pre-cloud offerings from IaaS, PaaS and SaaS perspectives using an application area of your choice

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

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

Requirements for this paper:

1. Print in Colour
