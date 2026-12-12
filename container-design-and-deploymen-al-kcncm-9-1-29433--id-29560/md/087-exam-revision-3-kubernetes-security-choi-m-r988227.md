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

> [!IMPORTANT]
> Exam revision based on Choi et al. (2024): **exposure → weakness → attack → impact → mitigation**

---

## Paper summary

Internet-scale measurement plus a real-world institutional case study

| 🔵 **Scale of the study** | 🟡 **What they found** | 🔴 **Why it matters** |
|---|---|---|
| 1,003,947 Internet-exposed misconfigured container components were identified. | Information leakage was feasible from exposed management components. | Management interfaces control workloads and cluster data. |
| The majority used default configurations and/or outdated software. | Remote code execution was demonstrated in the institutional case study. | A compromised component can become a stepping stone to wider compromise. |
| The study examined both Docker and Kubernetes management components. | Known vulnerable versions created opportunities for 1-day attacks. | Exposure amplifies the consequences of weak authentication or old software. |

---

## Management components studied

These are not ordinary application endpoints

| Component | Security significance |
|---|---|
| 🧠 kube-apiserver | Central Kubernetes API; exposes cluster state and management functions |
| ⚙️ Kubelet | Node agent; manages Pods/containers on each worker node |
| 🛢️ etcd | Backing store for cluster configuration and sensitive data |
| 🐳 Docker daemon | Controls containers and images on a Docker host |
| 📦 Docker Registry API | Stores and serves container images |

> [!NOTE]
> Higher control authority → higher impact if compromised

---

## The core security chain

Exposure alone is not the whole story

```mermaid
flowchart LR
    A["🌐 <b>Publicly<br/>reachable</b>"]
    B["⚙️ <b>Weak/default<br/>configuration</b>"]
    C["🐞 Known<br/>vulnerability or<br/>anonymous access"]
    D["🗝️ <b>Attacker<br/>gains useful<br/>capability</b>"]
    E["💥 <b>Broader<br/>cluster<br/>impact</b>"]
    A ==> B ==> C ==> D ==> E

    classDef a fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef c fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef d fill:#ede9fe,stroke:#7c3aed,color:#5b21b6,stroke-width:2px
    classDef e fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class A a
    class B b
    class C c
    class D d
    class E e
```

> [!CAUTION]
> **The paper's strongest message:** exposure + weak configuration + excessive privilege or vulnerable software creates a credible attack path.

---

## Risk 1 — Information leakage

Confidentiality can be lost before code execution ever occurs

| 🔵 **Examples reported in the paper** | 🔴 **Why leakage matters** |
|---|---|
| Container and image names / versions | Direct confidentiality loss |
| Environment variables | Reveals internal topology and software versions |
| Internal Pod IP addresses and running applications | Supports reconnaissance for a later exploit |
| Cluster configuration, secret values and authentication data | May expose credentials or sensitive configuration |

> [!WARNING]
> Leaked information can be both the damage and the preparation for the next attack.

---

## Risk 2 — Remote code execution

The most direct route from exposure to active compromise

| 🔴 **Paper-based examples** | 🟣 **Potential consequences** |
|---|---|
| A misconfigured Kubelet can provide an execution path into containers. | Read data or credentials → confidentiality |
| The institutional case study demonstrated RCE through a Docker daemon. | Modify workloads or files → integrity |
| The affected container was privileged, increasing the potential impact. | Stop workloads or exhaust resources → availability |
| | Privileged execution can widen the compromise |

---

## Risk 3 — Image or resource manipulation

A management-plane compromise can undermine trusted deployment artifacts

```mermaid
flowchart LR
    A["🗑️ <b>Delete legitimate<br/>image</b>"]
    B["☠️ <b>Upload malicious<br/>replacement</b>"]
    C["🚀 <b>Malicious image<br/>may be deployed</b>"]
    A ==> B ==> C

    classDef a fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef c fill:#ede9fe,stroke:#7c3aed,color:#5b21b6,stroke-width:2px
    class A a
    class B b
    class C c
```

### Security effect

- **Integrity:** a trusted artifact can be replaced or altered.
- **Availability:** legitimate images or resources may be deleted.
- **Confidentiality** can later be affected if the malicious image executes attacker-controlled code.

---

## Default and outdated configurations increase exploitability

Attackers benefit when predictable defaults meet known vulnerabilities

| 🟡 **Default configuration risk** | 🔴 **Outdated software risk** |
|---|---|
| Anonymous access can expose cluster information if permissions are too broad. | Known CVEs may already have public technical details. |
| Default ports make discovery easier. | Attackers can fingerprint versions and select a suitable exploit. |
| 'Default' does not mean appropriate for every deployment context. | The paper describes these as opportunities for 1-day attacks. |

> [!CAUTION]
> Internet exposure + known vulnerable version = a much easier target.

---

## Worked attack path

Example: exposed Docker daemon

```mermaid
flowchart LR
    A["🔍 <b>Discover<br/>exposed daemon</b>"]
    B["🔓 <b>Weak<br/>authentication</b>"]
    C["📋 <b>Enumerate<br/>images /<br/>containers</b>"]
    D["⚡ <b>Execute<br/>command</b>"]
    E["💥 <b>Read / modify<br/>/ disrupt</b>"]
    A ==> B ==> C ==> D ==> E

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#fef3c7,stroke:#d97706,color:#92400e,stroke-width:2px
    classDef c fill:#ede9fe,stroke:#7c3aed,color:#5b21b6,stroke-width:2px
    classDef d fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-width:2px
    classDef e fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class A a
    class B b
    class C c
    class D d
    class E e
```

---

## Map the attack to CIA

Make the security consequence explicit

| CIA property | Examples in this scenario |
|---|---|
| 🔒 Confidentiality | Read environment variables, secrets, images, internal topology or application data |
| ✏️ Integrity | Modify workloads, images, configuration or data |
| ⏯️ Availability | Delete resources, stop workloads, consume resources or disrupt services |

> [!NOTE]
> One weakness can affect more than one CIA property.

---

## Mitigation 1 — Reduce network exposure

The strongest control is often to remove the direct Internet attack path

| 🟢 **Practical controls** | 🔵 **Why it works** |
|---|---|
| Do not expose kube-apiserver, Kubelet, etcd or Docker management endpoints unnecessarily. | Reduces reachable attack surface. |
| Use firewall rules and trusted management networks. | Prevents unauthorised Internet clients from directly interacting with management APIs. |
| Use segmentation, private addressing, DMZs or isolated environments where appropriate. | Makes authentication mistakes or old vulnerabilities harder to exploit remotely. |

---

## Mitigation 2 — Enforce authentication and least privilege

Reachability should not imply authority

```mermaid
flowchart LR
    A["🪪 <b>Authenticate identity</b><br/>Who are you?"]
    R["📜 <b>RBAC authorisation</b><br/>What may you do?"]
    L["🔐 <b>Least privilege</b><br/>Only what is<br/>necessary"]
    A ==> R ==> L

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef r fill:#ede9fe,stroke:#7c3aed,color:#5b21b6,stroke-width:2px
    classDef l fill:#dcfce7,stroke:#16a34a,color:#166534,stroke-width:2px
    class A a
    class R r
    class L l
```

> [!TIP]
> **Recommendation**
>
> - Reject anonymous or unauthenticated requests to sensitive management components.
> - Grant each role only the permissions required for its function.
> - Treat authentication and authorisation as separate security controls.

---

## Mitigation 3 — Patch supported versions

A strong alternative or complementary recommendation

| 🔴 **Why patching matters** | 🟢 **But patching is not enough** |
|---|---|
| The study found many exposed components using old versions with known vulnerabilities. | A fully patched management API should still not be unnecessarily public. |
| Known CVEs are easier for attackers to select and target after version fingerprinting. | Strong authentication and least privilege are still required. |
| Regular updates remove known weaknesses and reduce attack surface. | Security works as layered controls, not a single fix. |

---

## Final revision points

What to remember without memorising the whole paper

```mermaid
mindmap
  root((🛡️ Choi et al. 2024))
    🔴 Risks
      Information leakage
      Remote code execution
      Image / resource manipulation
    🔵 Attack story
      Public management endpoint
      Weak authentication or vulnerable version
      Attacker gains capability
      Explain CIA impact
    🟢 Controls
      Restrict management-plane exposure
      Authentication + least-privilege RBAC
      Patching is a strong supporting control
```

> [!IMPORTANT]
> Exposure + weak configuration + vulnerable software = credible attack path

---

## Source

### Paper used for this tutorial

D. Choi et al., "Uncovering Threats in Container Systems: A Study on Misconfigured Container Components in the Wild," *IEEE Access*, vol. 12, 2024.

DOI: [10.1109/ACCESS.2024.3514751](https://doi.org/10.1109/ACCESS.2024.3514751)

Key paper themes used here: Internet exposure, default/anonymous access, outdated software, information leakage, remote code execution, and mitigation.

**Use the paper as evidence; use the exam structure to turn evidence into evaluation.**
