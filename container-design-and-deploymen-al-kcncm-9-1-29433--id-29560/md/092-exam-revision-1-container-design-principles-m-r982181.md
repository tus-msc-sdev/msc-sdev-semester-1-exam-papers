
# Exam Revision Tutorial Container Design Principles

| File             | [![pdf] Exam_Revision#1_Container Design Principles][o-link] | [![moodle]][m-link] |
|------------------|--------------------------------------------------------------|---------------------|
| **Author**       | OpenAI                                                       |                     |
| **Created**      | Nov 3, 2026 - 19:14:01                                       |                     |
| **Modification** | Nov 3, 2026 - 19:14:01                                       |                     |
|                  |                                                              |                     |

<!-- Reusable icon and file link references -->

[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=982181>
[o-link]: <../original/092-exam-revision-1-container-design-principles-m-r982181.pdf>

<!-- -->

---

## Exam Revision Tutorial — Container Design Principles

Deployment unit • environment assumptions • replaceability • diagnosis

| 🔵 **1 Deployment unit** | 🟢 **2 Environment assumptions** | 🟣 **3 Replaceability** |
|---|---|---|
| What exactly are we deploying? | What changes between environments? | Can we recreate the container cleanly? |

> [!IMPORTANT]
> **Revision focus:** explain the engineering consequence, not just the Docker feature.

---

## What should you be able to do?

By the end of the tutorial

| 🔵 **Explain** | 🟢 **Evaluate** | 🟠 **Diagnose** | 🟣 **Justify** |
|---|---|---|---|
| How containerisation changes the deployment model | Benefits and limitations rather than list advantages | Environment-specific assumptions and deployment failures | Better approaches to configuration, state and change |

> [!TIP]
> **Exam mindset:** Issue → consequence → improvement
>
> A good answer explains the relationship between the design decision and the observed behaviour.

---

## From VM deployment to container deployment

What changes is the deployment unit

```mermaid
flowchart LR
    subgraph VM["🖥️ Traditional VM-style deployment"]
        V["<b>Virtual Machine</b><br/>• Operating system<br/>• Java runtime<br/>• Libraries<br/>• Configuration<br/>• application.jar"]
        VN["Configure a machine and install the app"]
        V ~~~ VN
    end
    subgraph CT["🐳 Containerised deployment"]
        C["<b>Container Image</b><br/>• Application<br/>• Runtime<br/>• Required libraries<br/>• Startup behaviour"]
        CN["Build a known artifact and instantiate it"]
        C ~~~ CN
    end
    VM ==> CT

    classDef box fill:#ffffff,stroke:#94a3b8,color:#0f172a
    classDef vn fill:#f1f5f9,stroke:#f1f5f9,color:#475569
    classDef cn fill:#dbeafe,stroke:#dbeafe,color:#1e3a8a
    class V,C box
    class VN vn
    class CN cn
    style VM fill:#f1f5f9,stroke:#64748b,stroke-width:2px
    style CT fill:#dbeafe,stroke:#2563eb,stroke-width:2px
    linkStyle 2 stroke:#ea580c,stroke-width:4px
```

**The image becomes the repeatable deployment artifact.**

---

## Containerisation is a trade-off

Avoid "containers are always better" answers

| 🟢 Potential benefit | | 🟠 Engineering condition / limitation |
|---|---|---|
| Consistent deployment artifact | ➡️ | Image must be designed correctly |
| Faster startup than a full VM | ➡️ | Still consumes host resources |
| Lower infrastructure overhead | ➡️ | Shares the host kernel |
| Easy replication | ➡️ | App must support equivalent instances |
| Portability | ➡️ | External dependencies may vary |
| Isolation | ➡️ | Isolation differs from a VM |

> [!IMPORTANT]
> Critical evaluation = benefit + condition + trade-off

---

## The image as a deployment contract

What belongs inside — and what should stay outside

| 🔵 **Inside the image** | 🟢 **Supplied at runtime** |
|---|---|
| Application code | Database address |
| Required runtime | Service endpoint |
| Required libraries | Credentials / secrets |
| Known startup behaviour | Environment-specific settings |
| **Image = what the application is** | **Runtime configuration = where/how it runs** |

> [!TIP]
> Build once. Configure appropriately at deployment time.

---

## "It works on my laptop"

Diagnose the hidden assumptions

**Scenario: the same container image works locally but fails after deployment.**

```mermaid
block-beta
  columns 3
  a["🟠 <b>Hard-coded URL</b><br/>Only valid in development"]
  b["🔴 <b>localhost</b><br/>Points back to the current container"]
  c["🟣 <b>Credentials</b><br/>Different or unavailable elsewhere"]
  d["🔵 <b>Host files</b><br/>Path/file may not exist"]
  e["🟢 <b>Fixed ports</b><br/>Mapping may differ"]
  f["🟩 <b>Startup assumptions</b><br/>Dependency may not be ready"]

  classDef o fill:#ffedd5,stroke:#ea580c,color:#7c2d12
  classDef r fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
  classDef p fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
  classDef b fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
  classDef t fill:#ccfbf1,stroke:#0d9488,color:#134e4a
  classDef g fill:#dcfce7,stroke:#16a34a,color:#14532d
  class a o
  class b r
  class c p
  class d b
  class e t
  class f g
```

> [!NOTE]
> There may be several valid causes. The important skill is to identify the assumption and explain its consequence.

---

## Externalise environment-specific configuration

Same image, different environments

🟠 Environment-specific configuration:

```yaml
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/servicedb
    username: root
    password: password123
```

🟢 Runtime-supplied configuration:

```yaml
spring:
  datasource:
    url: ${DB_URL}
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}
```

```mermaid
flowchart LR
    I[["📦 One image"]]
    D(["🔵 Development"])
    T(["🟣 Test"])
    P(["🟢 Production"])
    I ==> D & T & P

    classDef i fill:#0f172a,stroke:#0f172a,color:#ffffff,stroke-width:2px
    classDef d fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef t fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class I i
    class D d
    class T t
    class P p
```

**One image → different runtime values**

---

## Understand localhost inside a container

Each container has its own network context

```mermaid
flowchart LR
    subgraph PC["🛒 Product container"]
        PA["localhost → Product<br/><br/>To reach Coupon:<br/>http://coupon:9091"]
    end
    subgraph CC["🎟️ Coupon container"]
        CA["localhost → Coupon<br/><br/>To reach database:<br/>jdbc:mysql://db:3306/servicedb"]
    end
    PC == "Service names /<br/>discovery" ==> CC

    classDef n fill:#ffffff,stroke:#cbd5e1,color:#0f172a
    class PA,CA n
    style PC fill:#dbeafe,stroke:#1e40af,stroke-width:2px
    style CC fill:#ccfbf1,stroke:#0d9488,stroke-width:2px
    linkStyle 0 stroke:#ea580c,stroke-width:4px
```

> [!IMPORTANT]
> localhost means "this container", not "the other service".

---

## Container lifetime is not data lifetime

Disposable compute needs independent persistent state

```mermaid
flowchart LR
    A["📦 <b>Application container</b><br/>Application<br/>Temporary runtime files<br/>Writable container layer<br/><br/>🗑️ Removed / replaced"]
    P[("💾 <b>Persistent storage</b><br/>Business data survives<br/>container replacement")]
    A ==> P

    classDef a fill:#f8fafc,stroke:#64748b,color:#1e3a8a,stroke-width:2px
    classDef p fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class A a
    class P p
```

**Compute lifetime ≠ data lifetime**

---

## Containers should be replaceable

Manual repair creates configuration drift

**After a manual production fix…**

```mermaid
flowchart LR
    A["🔧 <b>Container A</b><br/>Manually modified<br/>Unique state"]
    B["📦 <b>Container B</b><br/>Original image<br/>Known state"]
    C["📦 <b>Container C</b><br/>Original image<br/>Known state"]
    A ~~~ B ~~~ C

    classDef a fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef k fill:#dbeafe,stroke:#1e40af,color:#1e3a8a,stroke-width:2px
    class A a
    class B,C k
```

**Now the deployment is no longer reproducible.**

If Container A disappears, the manual fix disappears with it.

> [!TIP]
> Known artifact > unique hand-repaired instance

---

## Change the artifact — not the running instance

A repeatable container workflow

```mermaid
flowchart LR
    A["🚨 Problem<br/>identified"] ==> B["✏️ Change source<br/>/ config"] ==> C["🏗️ Build new image"] ==> D["🏷️ Version image"] ==> E["🚀 Redeploy"]

    classDef a fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef b fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef c fill:#dbeafe,stroke:#1e40af,color:#1e3a8a,stroke-width:2px
    classDef d fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef e fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class A a
    class B b
    class C c
    class D d
    class E e
```

```text
coupon:1.0   →   coupon:1.1
```

> [!NOTE]
> Repeatability comes from being able to recreate the same state from source, configuration and a versioned image.

---

## Diagnostic exercise

Use: issue → consequence → improvement

> [!NOTE]
> Product worked in development. After deployment it cannot contact Coupon, a configuration file is missing, and a developer fixes the running container manually.

| 🔴 Issue | 🟠 Why is it a problem? | 🟢 Better design |
|---|---|---|
| Cannot contact Coupon | ? | ? |
| Configuration file missing | ? | ? |
| Container manually repaired | ? | ? |

**Do not hunt for one "magic" answer. Justify a technically valid diagnosis.**

---

## Exam technique

Turn a technical point into an explained answer

```mermaid
flowchart LR
    I["🔴 <b>1. Identify</b><br/>“The application uses a fixed<br/>service address.”"]
    E["🟠 <b>2. Explain</b><br/>“That address may only be valid<br/>in development, so the dependency<br/>cannot be located elsewhere.”"]
    M["🟢 <b>3. Improve</b><br/>“Externalise the endpoint and<br/>supply the correct value at<br/>deployment time.”"]
    I ==> E ==> M

    classDef i fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef e fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef m fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class I i
    class E e
    class M m
```

> [!TIP]
> **Weak:** "Use environment variables."
>
> **Stronger:** explain what assumption is removed and why that improves deployment reliability.

---

## Critical evaluation

Move beyond a list of container advantages

```mermaid
flowchart LR
    subgraph W["❌ Weak answer — Containers are…"]
        WL["✓ faster<br/>✓ smaller<br/>✓ portable<br/>✓ scalable"]
    end
    subgraph S["✅ Stronger answer — Evaluation pattern"]
        direction TB
        S1["Claim"] --> S2["Why it helps"] --> S3["Condition / limitation"] --> S4["Engineering implication"]
    end
    W ~~~ S

    classDef w fill:#ffffff,stroke:#dc2626,color:#7f1d1d
    classDef s fill:#ffffff,stroke:#16a34a,color:#14532d
    class WL w
    class S1,S2,S3,S4 s
    style W fill:#fee2e2,stroke:#dc2626,stroke-width:2px
    style S fill:#dcfce7,stroke:#16a34a,stroke-width:2px
```

**Example:** consistency improves because the same image can be used across environments — but behaviour can still differ if configuration or dependencies vary.

---

## Practice question

> [!NOTE]
> A company currently installs its Java application and dependencies directly onto manually configured servers. It plans to move to container-based deployment.
>
> The first container image works in development but fails elsewhere. Engineers also regularly modify running containers to correct production issues.
>
> Discuss the important container-design principles the team should consider when redesigning its deployment process.

```mermaid
mindmap
  root((🐳 Container design principles))
    🔵 Deployment artifact
    🔵 Environment assumptions
    🔵 Configuration
    🔵 Networking
    🟢 Persistent state
    🟢 Replaceability
    🟢 Repeatability
    🟢 Operational consistency
```

**Aim to connect the concepts — not simply name them.**

---

## Final revision model

Five questions to ask about any container design

1. What is packaged into the image?
2. What varies between environments?
3. How does the application locate dependencies?
4. Where does important state live?
5. Can the container be destroyed and recreated without manual repair?

> [!TIP]
> If you can answer these five questions and explain the consequences, you are ready for scenario-based container design questions.

---

## Marking scheme

| Area | Marks | Key points with context |
|---|---|---|
| **Change in deployment unit** | 2 | The deployment unit changes from an application installed and configured directly on a VM to a **container image** that packages the application, runtime and required dependencies. The image becomes a **repeatable deployment artifact** that can be instantiated consistently across environments. |
| **Benefits of containerisation** | 3 | Improves **consistency and repeatability** because development, test and production can use the same image. Containers are generally lighter than separate VMs, can start faster, use resources more efficiently, and are easier to replicate and redeploy. They also improve portability by reducing dependence on the configuration of a particular VM. |
| **Limitations / design implications** | 3 | Containerisation requires good application design. **Configuration should be externalised**, important data should not depend on the container's writable layer, and applications should be designed so containers can be replaced safely. Containers also share the host kernel, so security, isolation and resource controls still require careful management. External dependencies such as databases and other services may remain bottlenecks or failure points. |
| **Critical evaluation** | 2 | Containerisation can improve portability, repeatability and deployment efficiency, but it is **not automatically a solution to poor application design**. Hard-coded configuration, poor state management, insecure images or unreliable dependencies will remain problems. The benefits therefore depend on appropriate image design, configuration, persistence and operational controls. |
