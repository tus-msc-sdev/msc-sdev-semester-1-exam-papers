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

## Masters of Science in Software Design - Cloud Native

Container Design and Deployment

Dr. Mary Giblin (Mary.Giblin@tus.ie)

## Kubernetes Services, Configuration and State

Stable access, environment-specific settings and persistent data

## Key question

What must the platform manage when containers become a system?

## Course thread

Images + state + networking now become orchestrated workloads.

## Evidence mindset

Observe behaviour, not just configuration.

## Why Services Exist

Pods are replaceable; clients need stable endpoints

![Image](images/lecture-7-3-kubernetes-m-r987579/image-001.png)

## Service Types: Keep It Practical

Expose only what needs to be reached

## ClusterIP

Internal access within the cluster. Good for Product → Coupon.

## NodePort

Exposes service on each node. Useful in local labs.

## LoadBalancer

Cloud provider creates external load balancer. Good for public entry points.

Default design principle: internal by default; publish deliberately.

## Product to Coupon Communication

Service names replace hard-coded machine addresses

![Image](images/lecture-7-3-kubernetes-m-r987579/image-002.png)

COUPON\_URL=http://coupon:9091

## ConfigMaps: Configuration Outside the Image

Same image, different environment

![Image](images/lecture-7-3-kubernetes-m-r987579/image-003.png)

## ConfigMap

service URLs profiles feature flags

![Image](images/lecture-7-3-kubernetes-m-r987579/image-004.png)

Do not rebuild images because an endpoint changed.

![Image](images/lecture-7-3-kubernetes-m-r987579/image-005.png)

## Secrets: Sensitive Configuration Needs Care

Do not bake credentials into images or plain code repositories

## Avoid

Passwords in Dockerfiles Credentials in Git Hard-coded DB URLs

## Use Secrets

Inject at runtime Limit who can read Rotate when needed

## Still design carefully

Secrets are not magic. Access control and operational practice matter.

## State: Containers Are Still Disposable

Kubernetes does not make local container files durable by default

## Pod filesystem

Temporary runtime layer Lost when Pod is replaced

## PersistentVolumeClaim

Request for durable storage independent of Pod lifecycle

## Database choice

In-cluster stateful app or managed database

The data lifecycle should not depend on one Pod staying alive.

## In-Cluster Database or Managed Database?

The deployment choice changes operational responsibility

## Managed database

Offloads much of the state operation. Still requires security, config and dependency design.

## In-cluster database

Good for labs and learning. Requires storage, backup, recovery and upgrade design.

Kubernetes runs workloads; it does not remove data-management responsibility.

## Readiness and Dependencies

A service endpoint should only include Pods ready to serve

![Image](images/lecture-7-3-kubernetes-m-r987579/image-006.png)

Readiness protects clients from half-started services.

## Troubleshooting Service Access

## Follow the path instead of guessing

![Image](images/lecture-7-3-kubernetes-m-r987579/image-007.png)

```
kubectl get svc,endpoints,pods
```

```
kubectl describe svc coupon kubectl logs deploy/coupon kubectl describe pod <pod>
```

## Lecture 7.3 Takeaways

- Services provide stable access to changing Pods
- Expose internal and external access deliberately
- ConfigMaps and Secrets keep environment decisions outside images
- Persistent data must outlive disposable Pods
- Troubleshooting follows the request path
