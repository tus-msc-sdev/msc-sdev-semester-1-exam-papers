# Masters of Science in Software Design – Cloud Native

| File             | [![pdf] Lecture#3 :Deploying and Testing a Cloud Microservice][o-link] | [![moodle]][m-link] |
|------------------|------------------------------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                                        |                     |
| **Author**       | mgiblin                                                                |                     |
| **Created**      | Sep 17, 2026 - 16:05:35                                                |                     |
| **Modification** | Sep 17, 2026 - 16:05:35                                                |                     |
|                  |                                                                        |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=964214>
[o-link]: <../original/018-lecture-3-deploying-and-testing-a-cloud-microservice-m-r964214.pdf>
[i-link]: <../md-png/018-lecture-3-deploying-and-testing-a-cloud-microservice-m-r964214.md>

---

Container Design and Deployment  
Dr. Mary Giblin (<Mary.Giblin@tus.ie>)

---

## Lecture #3 Deploying and Testing a Cloud Microservice

Driving question: ***What does a microservice need to run, communicate and be verified in a cloud environment?***

Learning Outcomes

- Explain the role of a microservice within a cloud-native application.
- Interpret HTTP requests and responses sufficiently to test and troubleshoot a deployed API.
- Identify runtime, configuration, networking and data dependencies required by a microservice.
- Deploy and run a provided Java microservice on EC2.
- Verify and diagnose a deployment using curl, Postman, logs and process/network inspection.
- Explain how an AMI supports repeatable deployment of additional instances.

Basic Web Communication

- The web is a two-tiered architecture. 
1. A web browser displays information content, 
1. A Web server that transfers information to the client.

   ![](images/lecture-3-deploying-and-m-r964214/image-001.jpeg)

3. This back and forth communication is via HTTP Requests and HTTP Responses

From Lecture #2: The Host Is Ready![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.003.png)

We provisioned and verified Linux compute. What comes next?

**PROVISION OPERATE VERIFY**

EC2 SSH ss

Linux Packages curl Network access Processes logs Security Group Services evidence

**Now we place an application onto that compute environment.**

5

What Are We Deploying?![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.004.png)

**PROVIDED WORKLOAD**

Java microservice Maven-built JAR

REST API

JSON messages

TCP port

Database/config dependencies

**You are not being asked to develop this service.**

Treat it as a workload you have been asked to deploy, expose, verify and troubleshoot.

**Deployment engineering starts with understanding the workload requirements.**

What Is a Microservice?![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.005.png)

Enough definition to understand the deployment target.

**FOCUSED**

Implements a focused business capability.

**INDEPENDENTLY DEPLOYABLE**

Can be packaged and released without redeploying an entire monolith.

**COMMUNICATES**

Uses a defined interface— commonly an API—to interact with clients or other services.

**Small does not mean simple: deployment introduces runtime, network and operational dependencies**

**.**

The Name “REST”

![](images/lecture-3-deploying-and-m-r964214/image-002.png)

What is a RESTful Web Service?

–REST-based Web services are resource-

centric services.

–Endpoints (URIs) represent resources –Endpoints are accessible by standard HTTP –Endpoints can be represented in a variety of 

formats(e.g. XML, JSON, HTML, plain text)

JSON

- JSON is a lightweight, text-based format for representing and exchanging structured data
- Data encoded with JSON can be read into a variable which creates an object.
- *www.**json**.org*

  JSON - Syntax

- Data is represented in name/value pairs
- Curly braces hold objects and each name is followed by ':‘ (colon), the name/value pairs are separated by , (comma).

  JSON - Example

![](images/lecture-3-deploying-and-m-r964214/image-003.png)

JSON – Collections of Objects

- Array

![](images/lecture-3-deploying-and-m-r964214/image-004.png)

Monolith vs Microservice — Deployment View![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.009.png)

**MONOLITH**

One deployable unit

Shared runtime/process boundary Changes often released together Operationally simpler topology

**MICROSERVICES**

Multiple deployable units Independent processes/endpoints Can scale/release independently More distributed-system complexity

**Architecture changes what we have to deploy, connect, observe and secure.**

How Do We Communicate With the Service?![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.010.png)

**CLIENT HTTP MICROSERVICE** Browser Request → REST endpoint Postman ← Response Business capability curl

**An endpoint gives us a concrete place to test whether deployment is working.**

1

6

HTTP — Only What We Need![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.011.png)


**GET**

Retrieve a resource

Useful for checking whether an endpoint responds.

**POST** Send/create data

Useful for exercising application behaviour.

**2xx**

Request succeeded

Evidence that the service handled the request.

**4xx / 5xx**

Client/request issue or server/application issue.


**Status codes are diagnostic evidence—not just API theory.**


HTTP Status Codes as Diagnostic Evidence![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.012.png)

- **200 / 201**: the service received and successfully handled the request.
- **400-series**: the service is reachable, but the request, authentication or requested resource may be the issue.
- **500-series**: the request reached the service, but the application failed while processing it.
- **Timeout / connection refused**: investigate process, port, binding and network before blaming the API logic.

**Different symptoms point us toward different layers of the system.** 1

9

JSON — The Data We Send and Receive![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.013.png)

For deployment, you only need to 

{ recognise the structure well enough to 

"code": "SAVE20", send a request and interpret the "discount": 20 response.

}

**JSON is the payload; HTTP is the transport; the deployment must make both reachable.**

11 11

REST Architecture with use case

![](images/lecture-3-deploying-and-m-r964214/image-005.png)


Deployment Specification![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.015.png)

Requirement Example value

Artifact couponservice.jar Runtime Java 17+

Interface REST / JSON

Port TCP 8080

Database MySQL

Configuration Properties / environment Verification Known GET/POST requests

**Before deployment, convert application knowledge into operational requirements.**

2 0

What Does This Microservice Need to Run?![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.016.png)

**APPLICATION**

JAR

**RUNTIME**

Java

**CONFIGURATION**

properties / environment

**DATA**

database

**OS**

Linux process + files

**NETWORK**

port + access rules

**A JAR file alone is not a deployment.**

Build Artifact: Maven → JAR![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.017.png)

**SOURCE MAVEN JAR**

Build + 

Provided project Deployable artifact

dependencies

**The artifact is what we deploy. The source code is not the operational unit.**

2 2

Configuration Is Part of Deployment![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.018.png)


**APPLICATION**

Which port?

Which profile? Which service URL?

**DATABASE**

Host

Port Credentials Schema

**ENVIRONMENT**

Development ≠ test ≠ production

Avoid hard-coding deployment-specific values.


**Same artifact; different environment-specific configuration.**


Database Dependency![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.019.png)

4 4

**MICROSERVICE**

Java process TCP 8080

**NETWORK**

Can the service reach the database?

**MYSQL**

Host + port credentials



**A healthy process can still be an unhealthy application if a dependency is unavailable.**

Deployment Architecture — First Version![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.020.png)

**EC2 INSTANCE**

**CLIENT DATABASE**

Linux

Java runtime MySQL/Amazon RDS Postman / curl ap

Microservice process plication data

TCP 8080

**Simple first deployment: one host, one application process, explicit dependencies.**

Artifact Storage with Amazon S3![](Aspose.Words.f7008779-6d85-414f-8a4b-226689177501.021.png)

**BUILD S3 BUCKET EC2**

Store deployment  Retrieve artifact

Create JAR

artifact and run it

**S3 is object storage; it is not the filesystem on which the application runs.**

Private S3 + IAM Role![](images/lecture-3-deploying-and-m-r964214/image-006.png)

How should EC2 retrieve the artifact?

7 7

**OPTION A**

Make the object public

Easy, but broadens exposure.

**OPTION B**

Give EC2 an IAM role with only required S3 access.

**PRINCIPLE**

Keep the bucket private. Grant identity-based access only where needed.



**Least privilege applies to cloud identities as well as network rules.**

Deploy the JAR to EC2![](images/lecture-3-deploying-and-m-r964214/image-006.png)

**Example deployment sequence**

aws s3 cp s3://<bucket>/couponservice.jar . java -version

java -jar couponservice.jar

**Deployment is a sequence of assumptions we can verify.**

Run the Application — Foreground vs Service![](images/lecture-3-deploying-and-m-r964214/image-006.png)

9 9

**FOREGROUND**

java -jar app.jar

Useful for first-run testing and seeing console output.

Stops when the session/process ends.

**MANAGED SERVICE**

systemd / service manager

Suitable for a long-running host workload. Status and logs become easier to inspect.



**A deployment is not reliable merely because it started once.**



Is the Process Running?![](images/lecture-3-deploying-and-m-r964214/image-006.png)

3 0

ps

systemctl status <service> journalctl -u <service>

**Evidence questions**

- Did it start?
- Did it crash?
- What error was recorded?

` `0

**Status tells us what happened; logs help explain why.**

4 0

Is the Port Listening?![](images/lecture-3-deploying-and-m-r964214/image-006.png)

1 1

**ss -lntp**

**EXPECTED**

0\.0.0.0:8080

or appropriate interface

**WARNING**

127\.0.0.1:8080 means localhost only



**A running process is not necessarily reachable on the expected network interface.**

Test Locally with curl![](images/lecture-3-deploying-and-m-r964214/image-006.png)

curl http://localhost:8080/<endpoint>

**LOCAL TEST FAILS LOCAL TEST WORKS**

Stay inside the host: process, logs, port,  Move outward: binding, Security configuration. Group, route, address.

**Local curl is a powerful fault-boundary test.**

Test Remotely with Postman![](images/lecture-3-deploying-and-m-r964214/image-006.png)

**POSTMAN PUBLIC ENDPOINT MICROSERVICE**

Send known EC2 address HTTP status GET / POST request + TCP port + JSON response

**Postman verifies the deployment from the client’s perspective.**

Deployment Verification Challenge![](images/lecture-3-deploying-and-m-r964214/image-006.png)

4 4

**TEST 1 — CREATE** Can you create a coupon?

Record request, status code and response.

**TEST 2 — RETRIEVE** Can you retrieve the coupon?

Confirm persistence and endpoint behaviour.

**TEST 3 — DEPENDENCY**

Can the product flow use the coupon?

What does failure tell you about dependencies?



**A successful deployment is demonstrated with evidence, not assumed.**

Something Does Not Work — Diagnose It![](images/lecture-3-deploying-and-m-r964214/image-006.png)

**1 Instance reachable?**

**2 Process running?**

**3 Expected port listening?**

**4 curl works locally?**

**5 Dependency reachable?**

**6 AWS rules permit remote access?**

From Manual Deployment to Repeatability![](images/lecture-3-deploying-and-m-r964214/image-006.png)

**1. MANUAL 2. SCRIPT 3. IMAGE 4. SCALE**

SSH

Repeatable Capture a Launch

install

commands known state more

configure

**If deployment cannot be repeated reliably, scaling will amplify inconsistency.**

Create an AMI — A Repeatable Starting Point![](images/lecture-3-deploying-and-m-r964214/image-006.png)

7 7

**CONFIGURED EC2**

Linux

Runtime Application setup

**CREATE AMI**

Capture a reusable machine image

**NEW INSTANCES**

Launch additional consistent hosts



**AMI → EC2 instance now; later, container image → container.**

Next: One Instance Is Not Enough![](images/lecture-3-deploying-and-m-r964214/image-006.png)

**Our microservice is running successfully on one EC2 instance.**

8 8

**LOAD**

What happens when demand increases?

**FAILURE**

What happens when the instance fails?

**RESPONSE**

How can traffic be distributed and capacity added?



**Lecture #4 — Designing for Scalability and Resilience**



Application
