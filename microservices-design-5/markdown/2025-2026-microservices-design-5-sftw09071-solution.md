# SFTW09071-37793 Microservices Design 5: Winter Examinations 2025/2026: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Apr 24, 2026 - 12:14           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Engineering/MSc%20in%20Software%20Engineering%202025-2026%20Sem%201/Winter/SFTW09071-37793%20-%20Microservices%20Design%205-SJbQi-W.pdf>
[p-link]: <../pdf/2025-2026-microservices-design-5-sftw09071-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-microservices-design-5-sftw09071-paper.md>
[q-link]: <2025-2026-microservices-design-5-sftw09071-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [8 Marks]

Critically assess the differences between monolithic and microservices architecture styles. In your discussion, compare four key advantages and disadvantages of each approach, considering factors such as scalability, maintainability, deployment, and fault tolerance.

### Answer 1.a

A **monolith** builds the whole application (UI, business logic, data access) as one deployable unit sharing one database. A **microservices** architecture splits it into small, independently deployable services, each owning one business capability and its own data, talking over the network (REST, messaging).

```mermaid
flowchart LR
    subgraph Mono["Monolith: one process, one database"]
        UI1["UI"] --- Orders1["Orders"] --- Pay1["Payments"] --- Stock1["Stock"]
    end
    Mono --- DB1[("Shared DB")]
    subgraph Micro["Microservices"]
        GW["API Gateway"] --> OS["Order service"] --> ODB[("Orders DB")]
        GW --> PS["Payment service"] --> PDB[("Payments DB")]
        GW --> SS["Stock service"] --> SDB[("Stock DB")]
    end
```

| Factor              | Monolith                                                                                                                                                                                                       | Microservices                                                                                                                                                                                                                                        |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Scalability**     | Advantage: easy to scale by cloning the whole app behind a load balancer. Disadvantage: can't scale one busy part on its own, so every copy carries everything and the shared database becomes the bottleneck. | Advantage: scale only the service under load (e.g. 10 copies of Search, 2 of Billing). Disadvantage: needs orchestration, service discovery and load balancing to do it.                                                                             |
| **Maintainability** | Advantage: one codebase, simple to debug and test end to end while small. Disadvantage: as it grows, boundaries erode into a "big ball of mud"; one technology stack for everything.                           | Advantage: small codebases with clear boundaries, owned by small teams, each free to choose its stack. Disadvantage: the system as a whole is distributed and harder to understand; contracts between services must be versioned.                    |
| **Deployment**      | Advantage: one artefact, one pipeline. Disadvantage: any change redeploys everything, so releases are big, risky and infrequent.                                                                               | Advantage: deploy one service many times a day without touching the others. Disadvantage: many pipelines, artefacts and versions to manage; impossible without CI/CD and containers.                                                                 |
| **Fault tolerance** | Advantage: no network between modules, so no partial network failures. Disadvantage: a memory leak or crash in one module takes the whole application down.                                                    | Advantage: failures are isolated; with circuit breakers and fallbacks the rest keeps working. Disadvantage: many more failure points (network, timeouts), and distributed data needs eventual consistency and sagas instead of one ACID transaction. |

**Assessment:** a monolith suits a small team and a new product whose boundaries aren't known yet; microservices pay off when the system and the organisation are big enough that independent scaling, deployment and team autonomy outweigh the operational cost.

### Question 1.b [8 Marks]

In a microservices architecture, velocity is crucial for rapid feature deployment and bug fixes. Describe the mechanism for building and deploying microservices.

### Answer 1.b

Velocity comes from making each service **independently buildable and deployable through an automated pipeline**, so a fix goes from commit to production in minutes without coordinating with other teams.

```mermaid
flowchart LR
    C["Commit to the service's repo"] --> B["CI build: compile, unit tests, static analysis"]
    B --> I["Build a container image (Dockerfile)"]
    I --> R[("Image registry, tagged with version")]
    R --> T["Deploy to test: integration and contract tests"]
    T --> P["Deploy to production: Kubernetes rolling, blue-green or canary"]
    P --> M["Monitor: health checks, metrics, logs, tracing"]
    M -. "rollback if unhealthy" .-> P
```

1. **One repository and one pipeline per service**, so building one service never waits for the others.
2. **Continuous integration:** every commit is built and tested automatically (unit tests, then consumer-driven contract tests so a change can't break the services that call it).
3. **Immutable artefacts:** the build produces a container image, versioned and pushed to a registry; the same image moves through every environment, with configuration injected from outside (environment variables, a config server).
4. **Continuous delivery/deployment:** infrastructure as code and an orchestrator (Kubernetes) roll the new version out with zero downtime, using rolling updates, blue-green or canary releases, and feature flags to separate deploying from releasing.
5. **Monitoring and automatic rollback:** health checks, metrics and distributed tracing show whether the new version is healthy; if not, the platform rolls back.

### Question 1.c [4 Marks]

Define microservices design's impact on system scalability and performance.

### Answer 1.c

- **Scalability:** each service scales horizontally and independently according to its own load, and stateless services make adding instances trivial; each service can also pick the database that suits it. Capacity is spent only where it's needed.
- **Performance:** calls that were in-process method calls become network calls, adding latency, serialisation cost and the risk of chains of slow calls; data that was a single join may need several service calls. This is managed with caching, asynchronous messaging, API composition at a gateway and careful service boundaries (keep chatty parts together).
- In short: microservices improve **throughput and elasticity** under load, at some cost in **per-request latency** and complexity.

## Question 2 [20 Marks]

### Question 2.a [8 Marks]

Critically analyse the implementation and use of namespaces in XML instance documents and schemas. Discuss the rationale for adhering to URI syntax for namespaces and provide an example to illustrate your answer.

### Answer 2.a

A **namespace** gives XML element and attribute names a globally unique identity, so two vocabularies that both define, say, `<title>` (a book title and a job title) can be mixed in one document without clashing.

- **In instance documents:** a namespace is declared with `xmlns:prefix="URI"` (or a default `xmlns="URI"`) and applies to that element and its descendants. The **prefix** is only a local shorthand; what identifies the name is the URI it's bound to.
- **In schemas:** `targetNamespace` says which namespace the schema's components belong to; `elementFormDefault="qualified"` makes local elements belong to it too; `xs:import` brings in components from other namespaces. A validator matches the instance's namespace URIs against the schemas' target namespaces.
- **Why URI syntax:** URIs are already a global, hierarchical naming scheme. An organisation that owns a domain (`example.com`) can create unique names under it without any central registry, so names from different organisations won't collide. The URI is an **identifier, not a location**: it doesn't have to resolve to anything, though by convention it often points at documentation. Using URIs also makes versioning possible (`.../order/v2`).
- **Critically:** namespaces solve name clashes cleanly but add verbosity and confusion (prefixes, default namespace rules, unqualified attributes not inheriting the default namespace), and developers often mistake the URI for a download location.

```xml
<?xml version="1.0"?>
<ord:order xmlns:ord="http://example.com/schemas/order"
           xmlns:cust="http://example.com/schemas/customer">
    <cust:name>Ann Byrne</cust:name>   <!-- customer's name -->
    <ord:name>Spring order</ord:name>  <!-- the order's name -->
</ord:order>
```

```xml
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"
           targetNamespace="http://example.com/schemas/order"
           xmlns="http://example.com/schemas/order"
           elementFormDefault="qualified">
    <xs:element name="name" type="xs:string"/>
</xs:schema>
```

### Question 2.b [6 Marks]

Create a new data type called `scoreType` that restricts a base string to return a pattern value of (A-B, A-B, A-B) where A is 0-7 and B is 0-6 (i.e.: `7-6, 6-4, 6-1`) separated by commas (`,`) with a single space.

Secondly include a commented-out alternative pattern that incorrectly repeats a comma at the end of the series (i.e.: using `{3}`) and explain briefly why it fails.

### Answer 2.b

```xml
<xs:simpleType name="scoreType">
    <xs:restriction base="xs:string">
        <!-- one set "A-B", then exactly two more ", A-B" sets: 7-6, 6-4, 6-1 -->
        <xs:pattern value="[0-7]-[0-6](, [0-7]-[0-6]){2}"/>

        <!-- WRONG alternative:
        <xs:pattern value="([0-7]-[0-6], ){3}"/>
        -->
    </xs:restriction>
</xs:simpleType>

<xs:element name="score" type="scoreType"/>
```

- `[0-7]` matches A (0 to 7) and `[0-6]` matches B (0 to 6); the first set is written once and `(, [0-7]-[0-6]){2}` adds exactly two more, each preceded by a comma and one space.
- **Why the commented-out pattern fails:** `([0-7]-[0-6], ){3}` repeats "set, comma, space" three times, so it demands a comma and space **after the last set** too (`7-6, 6-4, 6-1, `). XSD patterns are implicitly anchored to the whole value, so the correct value `7-6, 6-4, 6-1` is rejected, and only the version with a trailing comma is accepted.

### Question 2.c [6 Marks]

Compare XML, JSON and YAML in terms of their structure, characteristics and use cases. Incorporate the strengths and limitations of each format and an example of each type in support of your discussion.

### Answer 2.c

|                     | XML                                                                                                     | JSON                                                                         | YAML                                                                                                                 |
|---------------------|---------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| **Structure**       | Tree of elements with attributes, opening and closing tags                                              | Objects `{}` and arrays `[]` of key-value pairs                              | Indentation-based maps and lists                                                                                     |
| **Characteristics** | Verbose; namespaces; mixed content; strong validation (XSD), transformation (XSLT) and querying (XPath) | Compact; native to JavaScript; typed values (string, number, boolean, null)  | Most human-readable; supports comments, anchors and references; a superset of JSON                                   |
| **Strengths**       | Rigorous schemas and validation, document markup, mature enterprise tooling (SOAP, config in Java EE)   | Lightweight and fast to parse; the default for REST APIs and NoSQL documents | Ideal for hand-written configuration (Kubernetes, Docker Compose, Spring `application.yml`, CI pipelines)            |
| **Limitations**     | Verbose, slower to parse, larger payloads                                                               | No comments; weaker schema story (JSON Schema is optional); no date type     | Indentation errors are easy to make and hard to see; implicit typing surprises (`no` read as false); slower to parse |
| **Use cases**       | Document formats, SOAP services, regulated data exchange                                                | Web and mobile APIs, messaging between microservices                         | Configuration and infrastructure as code                                                                             |

```xml
<player id="7"><name>Ann</name><wins>12</wins></player>
```

```json
{ "id": 7, "name": "Ann", "wins": 12 }
```

```yaml
id: 7
name: Ann   # comments are allowed
wins: 12
```

## Question 3 [20 Marks]

### Question 3.a [8 Marks]

REST (Representational State Transfer) mandates that messages between intermediaries are "self-describing". Critically discuss how this constraint is applied today.

### Answer 3.a

The **self-descriptive messages** constraint (part of REST's uniform interface) says each message must carry everything an intermediary or recipient needs to understand and process it, without shared hidden state or out-of-band knowledge. How it's applied today:

- **Standard methods with known semantics:** `GET` is safe and cacheable, `PUT` and `DELETE` are idempotent, so proxies, gateways and caches know what they may cache or retry.
- **Media types:** `Content-Type` and `Accept` say how to parse the body (`application/json`, `application/hal+json`, vendor types such as `application/vnd.example.order.v2+json`), allowing content negotiation and versioning.
- **Standard headers for intermediaries:** `Cache-Control`, `ETag`, `Last-Modified` for caching and conditional requests; `Authorization` carries credentials (e.g. a JWT) in every request, since there is no server session; status codes (`201`, `304`, `404`, `429`) describe the outcome.
- **Statelessness:** every request is complete in itself, which is what lets load balancers send it to any instance.
- **Hypermedia (HATEOAS):** links in the response describe what the client can do next.

**Critically:** most "REST" APIs today apply this only partly. `application/json` says how to parse the body but not what it *means*, so clients still depend on out-of-band documentation (OpenAPI specs), and hypermedia is rarely used. Profiles, JSON-LD and HAL improve this; gRPC and GraphQL trade self-description for efficiency and flexible queries. Even so, caching, API gateways and service meshes all rely on standard methods, status codes and headers, which is the constraint working.

### Question 3.b [8 Marks]

In a microservice architecture, how do routing patterns like service discovery and service routing enable efficient communication between clients and microservices? Why is it beneficial to abstract IP addresses and establish a single-entry point for service calls?

### Answer 3.b

In a microservice system, instances come and go (autoscaling, failures, redeploys) and their IP addresses change, so clients can't hard-code locations.

- **Service discovery:** each instance registers itself (name, address, health) with a registry such as Eureka, Consul or Kubernetes' own DNS and endpoints; unhealthy instances are removed after failed heartbeats. Callers look a service up by **logical name** (`order-service`) and a client-side or server-side load balancer picks a healthy instance.
- **Service routing:** an **API gateway** (Spring Cloud Gateway, Kong, an ingress controller) is the single entry point. It maps external paths to logical service names (`/api/orders/** → lb://order-service`) and applies cross-cutting concerns once: authentication, rate limiting, logging, CORS, TLS termination, request aggregation.

```mermaid
flowchart LR
    Client --> GW["API Gateway: single entry point"]
    GW -- "lookup order-service" --> Reg[("Service registry")]
    O1["order-service 10.0.0.5"] -. register / heartbeat .-> Reg
    O2["order-service 10.0.0.9"] -. register / heartbeat .-> Reg
    GW -- "load-balanced call" --> O1
    GW --> O2
```

**Why abstract IP addresses:** instances can scale, move or be replaced without any client changing; load balancing and failover come free; the same names work across environments.

**Why a single entry point:** clients have one stable URL and don't need to know the internal topology; internal services can be split, merged or versioned behind it; security and policies are enforced in one place; fewer services are exposed to the internet.

### Question 3.c [4 Marks]

The Spring framework is based on Dependency Injection (DI) as a fundamental concept. Explain Dependency Injection and its importance in the development of microservice applications.

### Answer 3.c

**Dependency Injection** means an object doesn't create the objects it depends on; it declares them (usually as constructor parameters) and the **Spring IoC container** creates and supplies ("injects") them. Control of object creation is inverted from the class to the framework.

```java
@Service
public class OrderService {
    private final PaymentClient payments;          // a dependency, not created here

    public OrderService(PaymentClient payments) {  // Spring injects a bean at startup
        this.payments = payments;
    }
}
```

**Why it matters for microservices:**

- **Loose coupling:** code depends on interfaces, so implementations can be swapped (a real REST client, a Feign client, a mock) without changing the class.
- **Testability:** dependencies can be replaced with mocks in unit tests.
- **Configuration per environment:** profiles and properties choose which beans are created in dev, test and production, which suits containers and externalised configuration.
- **Less boilerplate:** Spring Boot auto-configures and injects data sources, HTTP clients, circuit breakers and discovery clients, so each small service stays small.

## Question 4 [20 Marks]

### Question 4.a [12 Marks]

Cloud computing facilitates the concept of delivering everything as a service (XaaS). Define and evaluate the various classifications relevant to the provisioning of distributed microservice applications. Incorporate used case examples as part of your evaluation.

### Answer 4.a

**XaaS** means any capability (infrastructure, platforms, software, functions, databases) is delivered on demand over the network, metered and paid for as used. The main classifications, from most control to least:

```mermaid
flowchart TB
    subgraph IaaS["IaaS: you manage OS and up"]
        direction TB
        A1["Application"] --- A2["Runtime"] --- A3["OS"]
    end
    subgraph CaaS["CaaS: you manage containers"]
        B1["Application"] --- B2["Container image"]
    end
    subgraph PaaS["PaaS: you manage the code"]
        C1["Application"]
    end
    subgraph FaaS["FaaS: you manage functions"]
        D1["Function"]
    end
    subgraph SaaS["SaaS: you just use it"]
        E1["Finished software"]
    end
    IaaS --> CaaS --> PaaS --> FaaS --> SaaS
```

| Model                        | What the provider runs              | Fit for distributed microservices                                                                                                                                 | Use case examples                                                            |
|------------------------------|-------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| **IaaS**                     | Virtual machines, networks, storage | Full control (any OS, any runtime) but you patch, scale and orchestrate everything yourself; good for lift-and-shift and unusual requirements                     | AWS EC2, Azure VMs running a self-managed Kubernetes cluster                 |
| **CaaS**                     | Managed container orchestration     | The natural home for microservices: each service is a container, the platform schedules, scales, heals and load-balances them; you still own images and manifests | Amazon EKS/ECS, Azure AKS, Google GKE                                        |
| **PaaS**                     | Runtime, scaling, OS, middleware    | Fastest to deliver: push code and the platform builds and runs it; less control and some lock-in                                                                  | Azure App Service, Heroku, Google App Engine for a Spring Boot service       |
| **FaaS / serverless**        | Everything; runs code per event     | Event-driven, scales to zero, pay per invocation; limits on execution time and cold starts; suits glue and spiky workloads                                        | AWS Lambda resizing uploaded images; Azure Functions handling queue messages |
| **DBaaS / backend services** | Managed databases, queues, caches   | Each microservice gets its own managed datastore without running it                                                                                               | Amazon RDS, DynamoDB, Azure Cosmos DB, managed Kafka                         |
| **SaaS**                     | The complete application            | Bought, not built; microservices integrate with it through APIs                                                                                                   | Auth0/Okta for identity, Stripe for payments, Salesforce                     |

**Evaluation:** moving down the list trades **control** for **speed and lower operational burden**. A typical microservice system mixes them: services on CaaS, a few event handlers on FaaS, managed databases (DBaaS) and SaaS for identity and payments, with IaaS only where something needs full control.

### Question 4.b [4 Marks]

The Cloud infrastructure is built on several core principles. Critically evaluate four of these principles in relation to the implementation of microservice applications.

### Answer 4.b

| Principle                                         | Meaning                                                                                                                 | Relation to microservices                                                                                                             |
|---------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **On-demand self-service and elasticity**         | Resources are provisioned automatically and scale out and in with demand                                                | Each service can autoscale independently (Kubernetes HPA); services must be stateless so instances can be added or removed freely.    |
| **Resource pooling and multi-tenancy**            | The provider's resources are shared among many customers and allocated dynamically                                      | Many small containers pack efficiently onto shared nodes; noisy neighbours and isolation (namespaces, quotas) have to be managed.     |
| **Measured service (pay as you go)**              | Usage is metered and billed                                                                                             | Cost follows each service's real load, so the cost of a feature is visible; uncontrolled scaling can also make bills grow quickly.    |
| **Broad network access and resilience by design** | Services are reached over the network; the infrastructure is designed to tolerate failure (regions, availability zones) | Services communicate over the network, so they must expect failures: replicas across zones, health checks, retries, circuit breakers. |
| **Automation (infrastructure as code)**           | Infrastructure is defined and changed by code and APIs                                                                  | Makes the many environments and pipelines of a microservice system repeatable (Terraform, Helm, CI/CD).                               |

(Any four, critically evaluated, answer the question.)

### Question 4.c [4 Marks]

Compare Authentication and Authorization implemented as part of the microservice security patterns.

### Answer 4.c

|                        | Authentication                                                                                                                      | Authorization                                                                                                                              |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Question it answers    | *Who are you?*                                                                                                                      | *What are you allowed to do?*                                                                                                              |
| When                   | First                                                                                                                               | After authentication                                                                                                                       |
| Result                 | A verified identity, usually as a token (JWT)                                                                                       | Allow or deny (HTTP 403 if denied)                                                                                                         |
| Mechanisms             | Username and password, MFA, OAuth2/OpenID Connect via an identity provider (Keycloak, Azure AD, Auth0), mutual TLS between services | Roles and scopes in the token, RBAC/ABAC policies, Spring Security `@PreAuthorize`, OAuth2 scopes                                          |
| Where in microservices | Centralised: the identity provider issues the token; the **API gateway** validates it once at the edge                              | Distributed: each service checks the token's scopes and roles for its own resources (fine-grained), and the gateway may apply coarse rules |

```mermaid
sequenceDiagram
    participant U as Client
    participant IdP as Identity provider
    participant GW as API Gateway
    participant S as Order service
    U->>IdP: log in (authentication)
    IdP-->>U: access token (JWT with roles/scopes)
    U->>GW: GET /orders + Bearer token
    GW->>GW: validate token signature and expiry
    GW->>S: forward request + token
    S->>S: check scope orders:read (authorization)
    S-->>U: 200 OK or 403 Forbidden
```

Security patterns for microservices combine them: an **access token** pattern (OAuth2/JWT) so services don't share sessions, a **gateway** that authenticates at the edge, **service-to-service authentication** (mTLS, client credentials), and **authorization close to the data** in each service.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
