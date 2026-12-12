# Lecture#7.4Kubernetes_Scaling_Updates_Resilience

| File             | [![pdf] Lecture#7.4Kubernetes_Scaling_Updates_Resilience][o-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                   |                     |
| **Author**       | Mary Giblin                                                       |                     |
| **Created**      | Nov 17, 2026 - 19:21:18                                           |                     |
| **Modification** | Nov 17, 2026 - 19:21:18                                           |                     |
|                  |                                                                   |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=987580>
[o-link]: <../original/052-lecture-7-4kubernetes-scaling-updates-resilience-m-r987580.pdf>
[i-link]: <../md-png/052-lecture-7-4kubernetes-scaling-updates-resilience-m-r987580.md>

---

## Masters of Science in Software Design - Cloud Native

Container Design and Deployment Dr. Mary Giblin (Mary.Giblin@tus.ie)

## Kubernetes Scaling, Updates and Resilience

Capacity, safe change, failure response and evidence

## Key question

What must the platform manage when containers become a system?

## Course thread

Images + state + networking now become orchestrated workloads.

## Evidence mindset

Observe behaviour, not just configuration.

## Scaling: Capacity and Resilience

Replicas serve two related but different goals

## Capacity

More replicas can serve more concurrent work - if the bottleneck is that tier.

## Resilience

More than one replica can allow service to continue after one Pod fails.

Evidence must show what actually improved.

## Manual Scaling Change the desired number of replicas

![Image](images/lecture-7-4kubernetes-scaling-m-r987580/image-001.png)

Do not stop at "it scaled". Ask what happened to latency, throughput and errors.

## Autoscaling Needs Metrics

HPA changes replicas based on observed pressure

![Image](images/lecture-7-4kubernetes-scaling-m-r987580/image-002.png)

Autoscaling is only as meaningful as the metric selected.

## Rolling Updates

Change the running version without replacing everything at once

![Image](images/lecture-7-4kubernetes-scaling-m-r987580/image-003.png)

A rollout is a controlled change experiment.

## Rollback: Recovery From a Bad Change

Rollback depends on deployment history and observable failure

![Image](images/lecture-7-4kubernetes-scaling-m-r987580/image-004.png)

kubectl rollout undo deployment/product

## Failure Experiment

Kill work while requests are running and record behaviour

## Workload active

Client sends repeated requests

![Image](images/lecture-7-4kubernetes-scaling-m-r987580/image-005.png)

1

## Failure introduced

Delete one Product Pod

1

## Observe platform

Replacement Pod, events, readiness

![Image](images/lecture-7-4kubernetes-scaling-m-r987580/image-006.png)

1

## Observe client

Errors? latency? recovery time?

## Cost and Sustainability in Scaling

More replicas are not free

## Over-provisioning

Unused replicas consume resources and cost.

## Right-sizing

Requests and limits should reflect measured need.

## Cleanup

Old images, unused volumes and test clusters also matter.

Operational efficiency is part of engineering quality.

## What Kubernetes Solves - and What It Cannot

## Kubernetes helps with

Replica maintenance Traffic to ready Pods Controlled rollouts Failure detection Scheduling decisions

## You still design

Application health endpoints State and backups Security and secrets Capacity tests Dependency resilience

## Lecture 7.4 Takeaways

- Scaling should be evaluated with workload evidence
- Autoscaling requires meaningful metrics and sensible limits
- Rolling updates depend on readiness and observability
- Resilience is demonstrated by controlled failure experiments
- Cost, resource use and remaining bottlenecks must be evaluated
