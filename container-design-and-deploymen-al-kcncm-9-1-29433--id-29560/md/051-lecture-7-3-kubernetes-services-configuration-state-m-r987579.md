# Lecture#7.3 Kubernetes_Services_Configuration_State

| File             | [![pdf] Lecture#7.3 Kubernetes_Services_Configuration_State][o-link] | [![moodle]][m-link] |
|------------------|----------------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                      |                     |
| **Author**       | Mary Giblin                                                          |                     |
| **Created**      | Oct 24, 2026 - 15:56:33                                              |                     |
| **Modification** | Oct 24, 2026 - 15:56:33                                              |                     |
|                  |                                                                      |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=987579>
[o-link]: <../original/051-lecture-7-3-kubernetes-services-configuration-state-m-r987579.pdf>
[i-link]: <../md-png/051-lecture-7-3-kubernetes-services-configuration-state-m-r987579.md>

---

Masters of Science in Software Design – Cloud Native

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Kubernetes Services, Configuration and State

Stable access, environment-specific settings and persistent data

| ❓ **Key question** | 🧵 **Course thread** | 🔎 **Evidence mindset** |
|---|---|---|
| What must the platform manage when containers become a system? | Images + state + networking now become orchestrated workloads. | Observe behaviour, not just configuration. |

---

## Why Services Exist

Pods are replaceable; clients need stable endpoints

```mermaid
flowchart LR
    P["🔄 <b>Pods change</b><br/>New Pods get new IPs<br/>Failed Pods are replaced"]
    S{{"🌐 <b>Service stays</b><br/>Stable name and virtual endpoint<br/>selects matching Pods"}}
    C(["💻 <b>Client uses</b><br/>http://coupon<br/>instead of Pod IPs"])
    P ==> S ==> C

    classDef p fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef s fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class P p
    class S s
    class C c
```

---

## Service Types: Keep It Practical

Expose only what needs to be reached

| 🔒 **ClusterIP** | 🚪 **NodePort** | ☁️ **LoadBalancer** |
|---|---|---|
| Internal access within the cluster. Good for Product → Coupon. | Exposes service on each node. Useful in local labs. | Cloud provider creates external load balancer. Good for public entry points. |

> [!IMPORTANT]
> **Default design principle:** internal by default; publish deliberately.

---

## Product to Coupon Communication

Service names replace hard-coded machine addresses

```mermaid
flowchart LR
    P["🛒 <b>Product Pod</b><br/>calls COUPON_URL"]
    S{{"🎟️ <b>Coupon Service</b><br/>stable DNS name<br/>coupon"}}
    CP(["🔷 <b>Coupon Pods</b><br/>selected by labels"])
    P ==> S ==> CP

    classDef p fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef s fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class P p
    class S s
    class CP c
```

```properties
COUPON_URL=http://coupon:9091
```

---

## ConfigMaps: Configuration Outside the Image

Same image, different environment

```mermaid
flowchart LR
    I[["📦 <b>Image</b><br/>product:v1<br/>application code<br/>runtime dependencies"]]
    C[/"📝 <b>ConfigMap</b><br/>service URLs<br/>profiles<br/>feature flags"/]
    R(["🚀 <b>Pod runtime</b><br/>container starts with<br/>provided settings"])
    I ==> C ==> R

    classDef i fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef c fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef r fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    class I i
    class C c
    class R r
```

> [!TIP]
> Do not rebuild images because an endpoint changed.

---

## Secrets: Sensitive Configuration Needs Care

Do not bake credentials into images or plain code repositories

| 🚫 **Avoid** | 🔐 **Use Secrets** | ⚠️ **Still design carefully** |
|---|---|---|
| Passwords in Dockerfiles | Inject at runtime | Secrets are not magic. |
| Credentials in Git | Limit who can read | Access control and operational practice matter. |
| Hard-coded DB URLs | Rotate when needed | |

---

## State: Containers Are Still Disposable

Kubernetes does not make local container files durable by default

| 🗑️ **Pod filesystem** | 💾 **PersistentVolumeClaim** | 🗄️ **Database choice** |
|---|---|---|
| Temporary runtime layer. Lost when Pod is replaced. | Request for durable storage independent of Pod lifecycle. | In-cluster stateful app or managed database. |

> [!IMPORTANT]
> The data lifecycle should not depend on one Pod staying alive.

---

## In-Cluster Database or Managed Database?

The deployment choice changes operational responsibility

| 🧪 **In-cluster database** | ☁️ **Managed database** |
|---|---|
| Good for labs and learning. Requires storage, backup, recovery and upgrade design. | Offloads much of the state operation. Still requires security, config and dependency design. |

**Kubernetes runs workloads; it does not remove data-management responsibility.**

---

## Readiness and Dependencies

A service endpoint should only include Pods ready to serve

```mermaid
flowchart LR
    E["🔷 <b>Pod exists</b><br/>Container created<br/>Process starting"]
    W["⏳ <b>App warms up</b><br/>Connects to DB<br/>Loads config"]
    R(["✅ <b>Ready</b><br/>Endpoint receives<br/>service traffic"])
    E ==> W ==> R

    classDef e fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef w fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef r fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    class E e
    class W w
    class R r
```

**Readiness protects clients from half-started services.**

---

## Troubleshooting Service Access

Follow the path instead of guessing

```mermaid
flowchart LR
    A(["💻 <b>Client</b><br/>request"])
    B{{"🌐 <b>Service</b><br/>selector"}}
    C["📋 <b>Endpoints</b><br/>ready pods"]
    D["🔷 <b>Pod</b><br/>logs/status"]
    E["⚙️ <b>Process</b><br/>port/health"]
    F[("🗄️ <b>Dependency</b><br/>DB/config")]
    A ==> B ==> C ==> D ==> E ==> F

    classDef a fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef b fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef c fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef d fill:#ede9fe,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
    classDef e fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
    classDef f fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-width:2px
    class A a
    class B b
    class C c
    class D d
    class E e
    class F f
```

```bash
kubectl get svc,endpoints,pods
kubectl describe svc coupon
kubectl logs deploy/coupon
kubectl describe pod <pod>
```

---

## Lecture 7.3 Takeaways

- Services provide stable access to changing Pods
- Expose internal and external access deliberately
- ConfigMaps and Secrets keep environment decisions outside images
- Persistent data must outlive disposable Pods
- Troubleshooting follows the request path
