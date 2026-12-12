# Exam_Revision#4_Horizontal Scaling

| File             | [![pdf] Exam_Revision#4_Horizontal Scaling][o-link] | [![moodle]][m-link] |
|------------------|-----------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                     |                     |
| **Author**       | OpenAI                                              |                     |
| **Created**      | Nov 19, 2026 - 13:14:12                             |                     |
| **Modification** | Nov 19, 2026 - 13:14:12                             |                     |
|                  |                                                     |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=988264>
[o-link]: <../original/088-exam-revision-4-horizontal-scaling-m-r988264.pdf>
[i-link]: <../md-png/088-exam-revision-4-horizontal-scaling-m-r988264.md>

---

## Exam Revision Tutorial (AWS, ALB and Auto-Scaling)

Does Horizontal Scaling Actually Improve the Application?

Baseline → controlled workload → measure → scale → repeat → compare → find the bottleneck

AWS · ALB · EC2 Auto Scaling · Product / Coupon / RDS

Start with the architecture

## Product is the tier being changed; Coupon and RDS remain shared dependencies

Product #1

![Image](images/exam-revision-4-horizontal-m-r988264/image-001.png)

Scaling Product changes only one part of the end-to-end reques t path.

A tier can scale while the whole application plateaus.

## Establish a baseline before scaling

## If we do not measure one instance, we cannot evaluate two

## Define the workload

- Same request or request mix
- Known duration
- Known concurrency / user count
- Same application version

## Measure the application

- Response time
- Throughput
- Error rate

## Measure the architecture

- Product CPU / resources
- ALB target health
- Coupon behaviour
- RDS behaviour

Baseline → change one thing → repeat the same tes t → compare

## Load testing is an experiment

## Generate demand to reveal behaviour - not simply to make CPU high

1. DEFINE What request? How many users? How long?

![Image](images/exam-revision-4-horizontal-m-r988264/image-002.png)

![Image](images/exam-revision-4-horizontal-m-r988264/image-003.png)

A stress tool creates load; engineering begins when we interpret the evidence.

2. OBSERVE Latency · throughput · errors CPU · target health

3. INTERPRET Where did saturation occur? What evidence supports that?

## Metrics to collect

## Use both client-visible and infrastructure evidence

| Metric / observation             | Why it is useful                                             |
| -------------------------------- | ------------------------------------------------------------ |
| Throughput                       | Shows how much useful work the application completes         |
| Response time                    | Shows whether requests complete faster under the same demand |
| Error rate                       | Shows whether added capacity reduces failures/timeouts       |
| Product CPU / resources          | Shows whether the Product tier is under pressure             |
| ALB target health / distribution | Confirms multiple Product instances are healthy and serving  |
| Coupon / RDS behaviour           | Shows whether the bottleneck moves downstream                |

## Response time

Did requests become faster under the same workload?

![Image](images/exam-revision-4-horizontal-m-r988264/image-004.png)

## Interpret carefully

- Lower latency is evidence of improvement only if the workload and test conditions are comparable.
- Average alone can hide slow-tail behaviour; percentile latency is even stronger evidence if available.
- If latency stops improving while Product CPU falls, look downstream.

## Throughput

How much work can the system complete over time?

![Image](images/exam-revision-4-horizontal-m-r988264/image-005.png)

Scaling does not have to double throughput to be useful -but the improvement should be meas urable.

Ask: by how much did useful capacity increase?

## Error rate

## More throughput is not useful if failures rise

| Deployment | Throughput | Response time | Errors |
| ---------- | ---------- | ------------- | ------ |
| 1 Product  | 1 00 req/s | 800 ms        | 8%     |
| 2 Products | 1 70 req/s | 430 ms        | 2%     |

The combination of higher throughput, lower response time and fewer errors is much s tronger evidence than " two EC2 ins tances are running."

## Product CPU and ALB target health

Use infrastructure evidence to explain what happened

## Product CPU

- High baseline CPU may suggest Product is constrained.
- After scale-out, lower per-instance CPU suggests pressure has been distributed.
- CPU alone does not prove end-to-end improvement.

## ALB observations

- Are all Product targets healthy?
- Are requests reaching multiple instances?
- Is one instance receiving most traffic?
- A running instance that is not a healthy target adds no useful capacity.

2 EC2 instances running ≠ 2 EC2 instances serving correctly

## Make the comparison fair and repeatable

Change the Product instance count -keep the rest controlled

| Keep cons tant               | Why                                     |
| ---------------------------- | --------------------------------------- |
| Request type / mix           | Avoid changing the work being performed |
| Test duration                | Make totals and rates comparable        |
| Concurrency / user count     | Apply equivalent demand                 |
| Application version / config | Avoid introducing a second change       |
| Coupon and RDS setup         | Keep downstream capacity comparable     |

Independent variable: number of Product ins tances

## Compare the evidence

Do not judge scaling from one metric

| Metric          | 1 Product | Multiple Product | Interpretation                      |
| --------------- | --------- | ---------------- | ----------------------------------- |
| Throughput      |           |                  | Did useful capacity increase?       |
| Response time   |           |                  | Did requests become faster?         |
| Error rate      |           |                  | Did reliability under load improve? |
| Product CPU     |           |                  | Was pressure distributed?           |
| Healthy targets |           |                  | Were all instances serving?         |
| Coupon / RDS    |           |                  | Did pressure move downstream?       |

## Does scaling Product scale the whole system?

A tier can improve while the end-to-end system plateaus

![Image](images/exam-revision-4-horizontal-m-r988264/image-006.png)

## Interpretation

- Product pressure fell, so Product scaling had an effect.
- End-to-end throughput improved only slightly.
- Coupon became highly utilised: the bottleneck likely moved downstream.

## Revision scenario

Interpret the evidence, not just the configuration

| Measure       | 1 Product | 3 Product |
| ------------- | --------- | --------- |
| Throughput    | 120 req/s | 145 req/s |
| Response time | 650 ms    | 590 ms    |
| Product CPU   | 94%       | 38%       |
| Coupon CPU    | 52%       | 96%       |
| Errors        | 5%        | 4%        |

## Questions to answer

- Did Product scaling reduce Product pressure?
- Did application throughput scale proportionally?
- Which component now looks constrained?
- What would you investigate next?

Likely conclusion: Product is no longer the main bottleneck; Coupon now limits the system.

## Horizontal scaling versus Auto Scaling

Do not confuse the capacity change with the automation mechanism

## Horizontal scaling

- Add or remove Product instances.
- Question: does extra Product capacity improve behaviour?
- Can be tested manually first.

## Auto Scaling Group

- Automates minimum, desired and maximum capacity.
- Launch template creates repeatable Product instances.
- Scaling policy decides when desired capacity changes.

Auto Scaling manages Product capacity; the ALB manages reques t dis tribution.

## Scaling has a timeline

New capacity cannot serve traffic instantly

![Image](images/exam-revision-4-horizontal-m-r988264/image-007.png)

Measure scaling latency as well as the final s teady s tate: what happened to latency and errors while capacity was being added?

## CloudWatch - evidence for the scaling story

Connect the scaling event to workload and outcome

## Before

- CPU / request level
- Latency / errors
- Healthy targets
- Desired capacity

## During

- Metric crosses target
- Scaling activity
- Instance launch
- Health transition

## After

- New steady state
- Did latency recover?
- Did throughput improve?
- What did it cost?

A screenshot of "three instances" is not enough.

## Weak answer versus strong answer

## Show the difference between describing AWS and designing an experiment

## Weak answer

- "Create an Auto Scaling Group."
- "Add more EC2 instances."
- "Monitor CPU."
- "See whether performance improves."

## Strong answer

- Establish a single-instance baseline.
- Apply the same defined workload before and after scale-out.
- Compare throughput, response time, errors, Product CPU and ALB health.
- Inspect Coupon and RDS to determine whether the bottleneck moved.

## Final revision message

![Image](images/exam-revision-4-horizontal-m-r988264/image-008.png)

Then ask: did Product improve - and what is the next bottleneck?

The conclusion must be evidence-based and architecture-specific - not "Auto Scaling is better".
