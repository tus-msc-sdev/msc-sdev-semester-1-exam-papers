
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
[o-link]: <../original/043-exam-revision-1-container-design-principles-m-r982181.pdf>

<!-- -->

1  Deployment unit  
What exactly are we deploying?

2  Environment assumptions  
What changes between environments?

3  Replicability  
Can we recreate the container cleanly?

Revision focus: explain the engineering consequence, not just the Docker feature.

---

## What should you be able to do?

By the end of the tutorial

Explain

Evaluate

Diagnose

Justify

How containerisation
changes the deployment
model

Benefits and limitations
rather than list
advantages

Environment-specific
assumptions and
deployment failures

Better approaches to
configuration, state and
change

Exam mindset

Issue  →  consequence  →  improvement

A good answer explains the relationship between the design decision and the observed behaviour.

---

## From VM deployment to container deployment

What changes is the deployment unit

Traditional VM-style deployment

Containerised deployment

Virtual Machine

- Operating system
- Java runtime
- Libraries
- Configuration
- application.jar

Container Image

- Application
- Runtime
- Required libraries
- Startup behaviour

Configure a machine and install the app

Build a known artifact and instantiate it

The image becomes the repeatable deployment artifact.

---

## Containerisation is  a trade-off

Avoid “containers are always better” answers

Potential benefit

Engineering condition / limitation

Consistent deployment artifact

Image must be designed correctly

Faster startup than a full VM

Still consumes host resources

Lower infrastructure overhead

Shares the host kernel

Easy replication

App must support equivalent instances

Portability

Isolation

External dependencies may vary

Isolation differs from a VM

Critical evaluation = benefit + condition + trade-off

---

## The image as  a deployment contract

What belongs inside — and what should stay outside

Inside the image

Supplied at runtime

Application code
Required runtime
Required libraries
Known startup behaviour

Database address
Service endpoint
Credentials / secrets
Environment-specific settings

Image = what the application is

Runtime configuration = where/how it
runs

Build once. Configure appropriately at deployment time.

---

## "It works  on my laptop"

Diagnose the hidden assumptions

Scenario: the same container image works locally but fails after deployment.

Hard-coded URL

localhost

Credentials

Only valid in development

Points back to the current container

Different or unavailable elsewhere

Host files

Fixed ports

Startup assumptions

Path/file may not exist

Mapping may differ

Dependency may not be ready

There may be several valid causes. The important skill is to identify the assumption and explain its
consequence.

---

## Externalise environment-specific configuration

Same image, different environments

Environment-specific configuration

Runtime-supplied configuration

spring:

datasource:

url:

jdbc:mysql://localhost:3306/service-db

username: root
password: password123

spring:

datasource:

url: ${DB_URL}
username: ${DB_USERNAME}
password: ${DB_PASSWORD}

Development

Test

Production

One image → different runtime values

---

## Understand localhost inside a container

Each container has its own network context

Product container

Coupon container

localhost → Product

To reach Coupon:
<http://coupon:9091>

Service names /
discovery

localhost → Coupon

To reach database:
jdbc:mysql://db:3306/service-db

localhost means “this container”, not “the other service”.

---

## Container lifetime is  not data lifetime

Disposable compute needs independent persistent state

Application container

Application
Temporary runtime files
Writable container layer

Removed / replaced

Persistent storage

Business data survives container
replacement

Compute lifetime ≠ data lifetime

---

## Containers  should be replaceable

Manual repair creates configuration drift

After a manual production fix…

Container A

Container B

Container C

Manually modified
Unique state

Original image
Known state

Original image
Known state

Now the deployment is no longer reproducible.

If Container A disappears, the manual fix disappears with it.

Known artifact > unique hand-repaired instance

---

## Change the artifact — not the running instance

A repeatable container workflow

Problem
identified

Change source
/ config

Build new image

Version image

Redeploy

coupon:1.0   →   coupon:1.1

Repeatability comes from being able to recreate the same state from source, configuration
and a versioned image.

---

## Diagnostic exercise

Use: issue → consequence → improvement

Product worked in development. After deployment it cannot contact Coupon, a configuration file is
missing, and a developer fixes the running container manually.

Issue

Why is it a problem?

Better design

Cannot contact Coupon

Configuration file missing

Container manually repaired

?

?

?

?

?

?

Do not hunt for one “magic” answer. Justify a technically valid diagnosis.

---

## Exam technique

Turn a technical point into an explained answer

1. Identify

2. Explain

3. Improve

“The application uses a fixed
service address.”

“That address may only be valid
in development, so the
dependency cannot be located
elsewhere.”

“Externalise the endpoint and
supply the correct value at
deployment time.”

Weak: “Use environment variables.”

Stronger: explain what assumption is removed and why
that improves deployment reliability.

---

## Critical evaluation

Move beyond a list of container advantages

Weak answer

Stronger answer

Containers are…

Evaluation pattern

✓ faster
✓ smaller
✓ portable
✓ scalable

Claim
↓
Why it helps
↓
Condition / limitation
↓
Engineering implication

Example: consistency improves because the same image can be used across environments — but
behaviour can still differ if configuration or dependencies vary.

---

## Practice question

A company currently installs its Java application and dependencies directly onto manually configured
servers. It plans to move to container-based deployment.

The first container image works in development but fails elsewhere. Engineers also regularly modify
running containers to correct production issues.

Discuss the important container-design principles the team should consider when redesigning its
deployment process.

Deployment artifact

Environment
assumptions

Configuration

Networking

Persistent state

Replicability

Repeatability

Operational consistency

Aim to connect the concepts — not simply name them.

---

## Final revision model

Five questions to ask about any container design

1. What is packaged into the image?

2. What varies between environments?

3. How does the application locate dependencies?

4. Where does important state live?

5. Can the container be destroyed and recreated without manual repair?

If you can answer these five questions and explain the consequences, you are ready for scenario-based container design questions.

---

Area

Marks Key points with context

Change in deployment unit

Benefits of containerisation

Limitations / design implications

Critical evaluation

2

3

3

2

The deployment unit changes from an application installed and
configured directly on a VM to a container image that packages the
application, runtime and required dependencies. The image becomes
a repeatable deployment artifact that can be instantiated
consistently across environments.
Improves consistency and repeatability because development, test
and production can use the same image. Containers are generally
lighter than separate VMs, can start faster, use resources more
efficiently, and are easier to replicate and redeploy. They also improve
portability by reducing dependence on the configuration of a particular
VM.

Containerisation requires good application design. Configuration
should be externalised, important data should not depend on the
container's writable layer, and applications should be designed so
containers can be replaced safely. Containers also share the host
kernel, so security, isolation and resource controls still require careful
management. External dependencies such as databases and other
services may remain bottlenecks or failure points.

Containerisation can improve portability, repeatability and deployment
efficiency, but it is not automatically a solution to poor application
design. Hard-coded configuration, poor state management, insecure
images or unreliable dependencies will remain problems. The benefits
therefore depend on appropriate image design, configuration,
persistence and operational controls.
