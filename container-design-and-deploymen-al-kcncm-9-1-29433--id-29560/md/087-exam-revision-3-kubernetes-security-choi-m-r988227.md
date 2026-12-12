# Exam_Revision#3_Kubernetes_Security_Choi

| File             | [![pdf] Exam_Revision#3_Kubernetes_Security_Choi][o-link] | [![moodle]][m-link] |
|------------------|-----------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                           |                     |
| **Author**       | mary                                                      |                     |
| **Created**      | Nov 19, 2026 - 11:43:48                                   |                     |
| **Modification** | Nov 19, 2026 - 11:43:48                                   |                     |
|                  |                                                           |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=988227>
[o-link]: <../original/087-exam-revision-3-kubernetes-security-choi-m-r988227.pdf>
[i-link]: <../md-png/087-exam-revision-3-kubernetes-security-choi-m-r988227.md>

---

## Kubernetes Security

Misconfigured Container Components in the Wild

Exam revision based on Choi et al. (2024): exposure → weakness → attack → impact → mitigation

## Paper summary

Internet-scale measurement plus a real-world institutional case study

## Scale of the study

1,003,947 Internetexposed misconfigured container components were identified.

The majority used default configurations and/or outdated software.

The study examined both Docker and Kubernetes management components.

## What they found

Information leakage was feasible from exposed management components.

Remote code execution was demonstrated in the institutional case study.

Known vulnerable versions created opportunities for 1-day attacks.

## Why it matters

Management interfaces control workloads and cluster data.

A compromised component can become a stepping stone to wider compromise.

Exposure amplifies the consequences of weak authentication or old software.

## Management components studied

These are not ordinary application endpoints

| Component           | Security significance                                                  |
| ------------------- | ---------------------------------------------------------------------- |
| kube-apiserver      | Central Kubernetes API; exposes cluster state and management functions |
| Kubelet             | Node agent; manages Pods/containers on each worker node                |
| etcd                | Backing store for cluster configuration and sensitive data             |
| Docker daemon       | Controls containers and images on a Docker host                        |
| Docker Registry API | Stores and serves container images                                     |

Higher control authority → higher impact if compromised

## The core security chain

Exposure alone is not the whole story

![Image](images/exam-revision-3-kubernetes-m-r988227/image-001.png)

The paper's strongest message: exposure + weak configuration + excessive privilege or vulnerable software creates a credible attack path.

## Risk 1 - Information leakage

Confidentiality can be lost before code execution ever occurs

## Examples reported in the paper

Container and image names / versions Environment variables

Internal Pod IP addresses and running applications

Cluster configuration, secret values and authentication data

## Why leakage matters

Direct confidentiality loss

Reveals internal topology and software versions

Supports reconnaissance for a later exploit

May expose credentials or sensitive configuration

Leaked information can be both the damage and the preparation for the next attack.

## Risk 2 -Remote code execution

The most direct route from exposure to active compromise

## Paper-based examples

A misconfigured Kubelet can provide an execution path into containers.

The institutional case study demonstrated RCE through a Docker daemon.

The affected container was privileged, increasing the potential impact.

## Potential consequences

Read data or credentials → confidentiality

Modify workloads or files → integrity

Stop workloads or exhaust resources → availability

Privileged execution can widen the compromise

## Risk 3 - Image or resource manipulation

A management-plane compromise can undermine trusted deployment artifacts

![Image](images/exam-revision-3-kubernetes-m-r988227/image-002.png)

## Security effect

Integrity: a trusted artifact can be replaced or altered.

Availability: legitimate images or resources may be deleted.

Confidentiality can later be affected if the malicious image executes attackercontrolled code.

## Default and outdated configurations increase exploitability

Attackers benefit when predictable defaults meet known vulnerabilities

## Default configuration risk

Anonymous access can expose cluster information if permissions are too broad.

Default ports make discovery easier.

'Default' does not mean appropriate for every deployment context.

## Outdated software risk

Known CVEs may already have public technical details.

Attackers can fingerprint versions and select a suitable exploit.

The paper describes these as opportunities for 1-day attacks.

Internet exposure + known vulnerable version = a much easier target.

## Worked attack path

Example: exposed Docker daemon

![Image](images/exam-revision-3-kubernetes-m-r988227/image-003.png)

## Map the attack to CIA

Make the security consequence explicit

| CIA property    | Examples in this scenario                                                          |
| --------------- | ---------------------------------------------------------------------------------- |
| Confidentiality | Read environment variables, secrets, images, internal topology or application data |
| Integrity       | Modify workloads, images, configuration or data                                    |
| Availability    | Delete resources, stop workloads, consume resources or disrupt services            |

One weakness can affect more than one CIA property.

## Mitigation 1 -Reduce network exposure

The strongest control is often to remove the direct Internet attack path

## Practical controls

Do not expose kube-apiserver, Kubelet, etcd or Docker management endpoints unnecessarily.

Use firewall rules and trusted management networks.

Use segmentation, private addressing, DMZs or isolated environments where appropriate.

## Why it works

Reduces reachable attack surface.

Prevents unauthorised Internet clients from directly interacting with management APIs.

Makes authentication mistakes or old vulnerabilities harder to exploit remotely.

## Mitigation 2 -Enforce authentication and least privilege

Reachability should not imply authority

![Image](images/exam-revision-3-kubernetes-m-r988227/image-004.png)

## Recommendation

Reject anonymous or unauthenticated requests to sensitive management components.

Grant each role only the permissions required for its function.

Treat authentication and authorisation as separate security controls.

## Mitigation 3 -Patch supported versions

A strong alternative or complementary recommendation

## Why patching matters

The study found many exposed components using old versions with known vulnerabilities.

Known CVEs are easier for attackers to select and target after version fingerprinting.

Regular updates remove known weaknesses and reduce attack surface.

## But patching is not enough

A fully patched management API should still not be unnecessarily public.

Strong authentication and least privilege are still required.

Security works as layered controls, not a single fix.

## Final revision points

What to remember without memorising the whole paper

## Risks

Information leakage Remote code execution Image / resource manipulation

## Attack story

Public management endpoint Weak authentication or vulnerable version Attacker gains capability Explain CIA impact

## Controls

Restrict managementplane exposure

Authentication + leastprivilege RBAC Patching is a strong

supporting control

Exposure + weak configuration + vulnerable software = credible attack path

## Source

## Paper used for this tutorial

D. Choi et al., "Uncovering Threats in Container Systems: A Study on Misconfigured Container Components in the Wild," IEEE Access, vol. 12, 2024.

DOI: 10.1109/ACCESS.2024.3514751

Key paper themes used here: Internet exposure, default/anonymous access, outdated software, information leakage, remote code execution, and mitigation.

Use the paper as evidence; use the exam structure to turn evidence into evaluation.
