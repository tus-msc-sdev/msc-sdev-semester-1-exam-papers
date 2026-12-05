# SFTW09053-29420 Microservices Architecture: Summer Examinations 2022/2023: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Dec 14, 2023 - 16:25           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202022-2023%20Sem%202/Summer/SFTW09053-29420%20-%20Microservices%20Architecture..pdf>
[p-link]: <../pdf/2022-2023-microservices-architecture-sftw09053-paper.pdf>
[q-link]: <2022-2023-microservices-architecture-sftw09053-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2022-2023-microservices-architecture-sftw09053-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [25 Marks]

### Question 1.a [15 Marks]

You are working as a software architect. The product under development is a CRM (Customer Relationship Management) System. The CRM System will provide a central place where a business can store customer data, data on investment funds, and has a data warehousing component. The System also has a User Interface component. You task is to make a high level design choice on the architecture and framework to use to develop the CRM System.. Describe the system architecture for

1. The CRM System developed as a monolithic application using the Spring framework and deployed on a Java Application server such as JBoss or Tomcat.
2. The CRM System developed using a MicroServices Architecture

Pay attention to the storage of data. Discuss how the choice of either architecture would impact the organisation of the software developments teams, the codebase and the continuous integration pipeline. You must provide diagrams as part of your answer.

### Answer 1.a

**1. Monolithic CRM with Spring on a Java application server**

```mermaid
flowchart LR
    Users["Browser / mobile users"] --> LB["Load balancer"]
    LB --> AS1
    LB --> AS2
    subgraph AS1["Tomcat / JBoss node 1"]
        WAR1["crm.war<br/>UI (Spring MVC) · Customer · Funds ·<br/>Data warehousing · shared services"]
    end
    subgraph AS2["Tomcat / JBoss node 2 (clone)"]
        WAR2["crm.war (identical copy)"]
    end
    WAR1 --> DB[("Single shared<br/>relational database<br/>customers, funds, warehouse tables")]
    WAR2 --> DB
```

- All components (User Interface, Customer management, Investment Funds, Data Warehousing) are layered Spring components in **one codebase**, built into **one WAR** and deployed to the application server. Components call each other in-process.
- **Data:** one large shared relational database (one schema) used by all components, with ACID transactions across everything. The data warehouse tables (heavy analytical queries) compete with the transactional customer tables.
- Scaling means cloning the whole WAR behind a load balancer.

**2. CRM as microservices**

```mermaid
flowchart LR
    Users["Browser / mobile users"] --> UI["UI (single-page app)"]
    UI --> GW["API Gateway"]
    GW --> CS["Customer service"]
    GW --> FS["Funds service"]
    GW --> DW["Data warehouse service"]
    CS --> CDB[("Customer DB<br/>PostgreSQL")]
    FS --> FDB[("Funds DB<br/>MySQL")]
    DW --> WDB[("Warehouse<br/>columnar store")]
    CS -- "events (Kafka)" --> DW
    FS -- "events (Kafka)" --> DW
    REG["Service registry<br/>Config server"] -.-> CS
    REG -.-> FS
    REG -.-> DW
```

- Each business capability is a separate, independently deployable Spring Boot service (running in containers), exposing a REST API through an API Gateway, with service discovery and centralised configuration.
- **Data:** **database per service**: each service owns its data and no other service touches its tables. Each can use the most suitable store (relational for customers and funds, a columnar or analytical store for the warehouse). Data is shared through APIs and **events**, so consistency across services is eventual, and cross-service transactions need sagas.

**Impact on teams, codebase and CI**

| Area            | Monolith                                                                                                                                                                                | Microservices                                                                                                                                                                                                       |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Teams**       | Organised by technical layer (UI team, back-end team, DBA team); every change needs coordination between them; large teams share one code base. Conway's law gives a monolithic system. | Small cross-functional "two-pizza" teams each own one or a few services end to end (code, data, deployment, operations): "you build it, you run it". Teams work in parallel with little coordination.               |
| **Codebase**    | One large repository; one language and framework version; tight coupling grows; long build times; merge conflicts; hard for new developers to understand.                               | Many small codebases (one repository per service, or a monorepo with clear boundaries); each is easy to understand; technology can differ per service; contracts (APIs) must be versioned.                          |
| **CI pipeline** | One pipeline builds, tests and deploys everything. Any change re-tests and redeploys the whole application, so releases are infrequent and risky, often in scheduled windows.           | One pipeline per service: build, unit and contract tests, container image, deploy on its own, many times a day, with blue-green or canary releases. Needs mature automation, infrastructure as code and monitoring. |

### Question 1.b [10 Marks]

Discuss the customer expectations that are driving software development to move from a monolithic to a microservices approach.

### Answer 1.b

Customers' expectations have changed, and monoliths struggle to meet them:

- **Faster delivery of new features:** customers expect continual improvement, not a big release once or twice a year. Microservices let small teams release independently and frequently.
- **High availability, "always on":** users expect 24/7 service with no maintenance windows. With microservices one service can fail, or be upgraded, without taking the whole application down, and patterns like circuit breakers contain failures.
- **Performance and scalability on demand:** traffic is spiky (sales, campaigns, month end) and global. Customers expect consistent response times; microservices let the busy parts scale independently and elastically in the cloud, cost-effectively.
- **Access from any channel:** web, mobile apps, partners' systems and IoT devices all expect APIs. A microservice API layer serves many clients.
- **Personalisation and new technology:** customers expect AI-driven recommendations, real-time analytics and integrations. Microservices allow the right technology for each capability and fast experimentation.
- **Resilience and security:** failures in one area (e.g. recommendations) shouldn't stop core functions (checkout).
- **Lower cost / pay-per-use:** cloud-native services can scale down when idle.

These drive the move from monoliths (slow, all-or-nothing releases and scaling) to microservices: small, independent, scalable and resilient services.

## Question 2 [25 Marks]

### Question 2.a [10 Marks]

"Microservices are more than just writing code". Discuss five guidelines you would use for writing a microservice.

### Answer 2.a

Five guidelines for writing a microservice:

1. **Right-size it around a single business capability (bounded context).** A service should do one thing and own it completely ("Customer", "Funds"), not be split by technical layer. Too coarse and it's a mini-monolith; too fine and it becomes chatty and hard to manage. Use domain-driven design to find the boundaries.
2. **Own its data; have a well-defined contract.** Each service has its own database that nobody else accesses directly. It exposes a versioned, well-designed API (REST following the Richardson Maturity Model, with JSON, correct verbs and status codes, maybe HATEOAS), so it can change internally without breaking consumers.
3. **Make it independently deployable and stateless.** Package it as a self-contained executable (Spring Boot fat JAR in a container image), with its own CI/CD pipeline, so it can be released without coordinating with other teams. Keep no session state in memory so any instance can serve any request, which is what allows horizontal scaling.
4. **Externalise configuration and make it discoverable.** Follow the twelve-factor approach: no environment-specific values in the code; read configuration from a config server or environment. Register with service discovery rather than relying on fixed addresses.
5. **Design for failure and make it observable.** Assume calls to other services will fail or be slow: use timeouts, retries, circuit breakers, fallbacks and bulkheads. Expose health endpoints (Actuator), metrics, centralised structured logs and distributed tracing with correlation IDs, so the service can be monitored and debugged in production.

Also: secure every endpoint (OAuth2/JWT), and automate testing (unit, contract, integration). The point of "more than just writing code" is that operations, deployment, monitoring and resilience are part of the service's design.

### Question 2.b [9 Marks]

The Scale Cube in Figure 1 is a model for scaling technology products. How is scalability of services achieved in the microservice architectural style? Show how the scalability of a monolithic application and the scalability of a microservices application is modelled using the Scale Cube.

**Figure 1**

```mermaid
flowchart LR
    O(("Starting point:<br/>one instance")) -->|"X axis – horizontal duplication<br/>Scale by cloning"| X["X"]
    O -->|"Y axis – functional decomposition<br/>Scale by splitting different things"| Y["Y"]
    O -->|"Z axis – data partitioning<br/>Scale by splitting similar things"| Z["Z"]
```

Notes on the diagram: the paper draws a cube with the three labelled axes along its edges.

### Answer 2.b

The **Scale Cube** (from *The Art of Scalability*) has three axes, three ways of scaling:

| Axis  | Name                                                            | How                                                                                         |
|-------|-----------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| **X** | Horizontal duplication: "scale by cloning"                      | Run N identical copies behind a load balancer; each handles 1/N of the load.                |
| **Y** | Functional decomposition: "scale by splitting different things" | Split the application into services by function or business capability.                     |
| **Z** | Data partitioning: "scale by splitting similar things"          | Each copy of the same code handles a subset of the data (sharding by customer ID, region…). |

**How microservices achieve scalability:** the microservice style *is* Y-axis scaling: the application is decomposed into independent services. Each service can then be scaled **independently** on the X axis (more instances only of the busy services, autoscaled in containers), and where needed on the Z axis (sharding a service's own database). Statelessness, service discovery, load balancing and database-per-service make this possible.

**Modelling the two on the cube:**

```mermaid
quadrantChart
    title Scale Cube positions, X cloning and Y decomposition
    x-axis Single instance --> Many clones on X
    y-axis One application --> Many services on Y
    quadrant-1 Microservices, each cloned
    quadrant-2 Microservices, single instances
    quadrant-3 Single monolith
    quadrant-4 Cloned monolith
    Monolith: [0.15, 0.1]
    Scaled monolith: [0.8, 0.1]
    Microservices app: [0.8, 0.85]
```

- **Monolith:** can only move along the **X axis**: clone the entire application behind a load balancer (and possibly Z by sharding the whole database). Every clone carries all functions, so scaling the busy part means scaling everything, and the shared database limits it.
- **Microservices:** moves along the **Y axis** first (decomposition into services), then each service moves along **X** independently (e.g. 10 × Product, 2 × Billing) and, if needed, **Z** (sharded data per service). It occupies the far corner of the cube: scaling in all three dimensions.

### Question 2.c [6 Marks]

Review the following RESTful API for a job-portal end point. Recommend changes/re-write to ensure a unified URI standard. Your organisation specifies that all APIs should be versioned.

**job-portal-controller: End Point for Job Portal Application**

| Method | Path                            | Operation                     |
|--------|---------------------------------|-------------------------------|
| POST   | `/normal/webapi/add`            | `createJobDescription`        |
| GET    | `/normal/webapi/all`            | `getAllJobDescription`        |
| GET    | `/normal/webapi/find`           | `findJobDescription`          |
| DELETE | `/normal/webapi/remove/{id}`    | `deleteJobDescriptionUsingId` |
| PUT    | `/normal/webapi/update`         | `updateJobDescription`        |
| PATCH  | `/normal/webapi/update/details` | `updateJobDetails`            |

### Answer 2.c

**Problems with the current API:**

| Problem                                                                             | Example                                  |
|-------------------------------------------------------------------------------------|------------------------------------------|
| No version in the URI (the organisation requires versioning)                        | `/normal/webapi/…`                       |
| Meaningless prefixes instead of a resource name                                     | `normal/webapi`                          |
| Verbs in URIs; the HTTP method should be the verb                                   | `add`, `all`, `find`, `remove`, `update` |
| Resource not identified by ID for find, update and patch                            | `/find`, `/update`, `/update/details`    |
| Collection isn't a plural noun                                                      | no `/jobs` resource at all               |
| `find` takes criteria in the body or unclear; filtering should use query parameters | `/find`                                  |

**Re-written, versioned, unified API:**

| Method   | URI                                        | Operation                                                             |
|----------|--------------------------------------------|-----------------------------------------------------------------------|
| `POST`   | `/api/v1/jobs`                             | `createJobDescription` → `201 Created`, `Location: /api/v1/jobs/{id}` |
| `GET`    | `/api/v1/jobs`                             | `getAllJobDescription` (supports `?page=&size=`)                      |
| `GET`    | `/api/v1/jobs/{id}`                        | `findJobDescription` by ID                                            |
| `GET`    | `/api/v1/jobs?title=java&location=athlone` | search / filter                                                       |
| `DELETE` | `/api/v1/jobs/{id}`                        | `deleteJobDescriptionUsingId` → `204 No Content`                      |
| `PUT`    | `/api/v1/jobs/{id}`                        | `updateJobDescription` (full replace)                                 |
| `PATCH`  | `/api/v1/jobs/{id}`                        | `updateJobDetails` (partial update)                                   |

Rules applied: `/api/v{n}/` versioning prefix; plural lower-case nouns; resource IDs in the path; HTTP methods for the action with correct semantics and status codes; query parameters for filtering; one consistent pattern across all endpoints.

## Question 3 [25 Marks]

### Question 3.a [10 Marks]

Using the HATEOAS principle, provide a possible solution (sample data and explanation) that shows how an order would be represented in JSON format. The order has a relationship with a customer as well as an "orderID", "productId", "quantity" and "orderValue". GET By id and DELETE operations are available for both the customer and the order

### Answer 3.a

`GET /api/v1/orders/5001` → `200 OK`

```json
{
  "orderID": 5001,
  "productId": "P-2233",
  "quantity": 3,
  "orderValue": 149.97,
  "customer": {
    "customerId": 42,
    "name": "Aoife Byrne"
  },
  "_links": {
    "self":            { "href": "/api/v1/orders/5001",   "method": "GET" },
    "delete-order":    { "href": "/api/v1/orders/5001",   "method": "DELETE" },
    "customer":        { "href": "/api/v1/customers/42",  "method": "GET" },
    "delete-customer": { "href": "/api/v1/customers/42",  "method": "DELETE" },
    "customer-orders": { "href": "/api/v1/customers/42/orders", "method": "GET" }
  }
}
```

**Explanation:**

- The order's own data (`orderID`, `productId`, `quantity`, `orderValue`) is returned with a summary of the related customer.
- **HATEOAS** (Hypermedia As The Engine Of Application State) means the response also carries **links** describing what the client can do next, so it isn't hard-coded with URI knowledge:
  - `self`: the canonical URI to GET this order again.
  - `delete-order`: how to delete it (omitted by the server when deletion isn't allowed, e.g. once the order is shipped).
  - `customer` and `delete-customer`: navigate to, or delete, the related customer resource.
  - `customer-orders`: discover the customer's other orders.
- Clients follow links by their relation names; the server can change its URI scheme without breaking them. This is Level 3 of the Richardson Maturity Model. In Spring, `EntityModel.of(order).add(linkTo(methodOn(OrderController.class).getOrder(id)).withSelfRel())` produces this HAL format.

### Question 3.b [8 Marks]

OAuth2 is a token-based security authentication and authorization framework that breaks security down into four components. Describe each of the four components.

### Answer 3.b

OAuth2's four components (roles):

| Component                                        | Description                                                                                                                                                                                                      | Example                                                |
|--------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|
| **Protected resource**                           | The resource (a microservice and its data) you want to protect, which only authenticated users with the right authorisation can access.                                                                          | The Customer service's `/customers` API.               |
| **Resource owner**                               | Defines which applications can call the service, which users can access it and what they can do. It grants access, usually the end user who owns the data.                                                       | A bank customer allowing an app to read their account. |
| **Application (client)**                         | The application that calls the service on behalf of the user. It must be registered with the authorisation server and gets a client ID and secret.                                                               | A mobile banking app or a web front end.               |
| **OAuth2 authentication (authorisation) server** | Sits between the application and the services. Authenticates the user (and client), and issues **access tokens** (often JWTs) and refresh tokens with scopes. The user never gives credentials to every service. | Keycloak, Okta, Spring Authorization Server, Azure AD. |

The flow: the client sends the user to the authorisation server, the user authenticates and consents, the server issues a token, and the client presents the token to the protected resource, which validates it (signature, expiry, scopes) before responding.

### Question 3.c [7 Marks]

What is the difference between authentication and authorization?

Provide a solution that allows a user to authenticate without having to present credentials constantly to access a service. You must use a diagram showing the interactions.

### Answer 3.c

**Authentication** answers **"who are you?"**: verifying identity, e.g. with a password, certificate or MFA. **Authorisation** answers **"what are you allowed to do?"**: checking the authenticated user's permissions (roles, scopes) for the requested resource or action. Authentication comes first; authorisation uses its result.

**Solution: token-based authentication with OAuth2 / OpenID Connect and JWTs.** The user presents credentials once to the authorisation server and receives a signed **access token** (JWT) and a **refresh token**. Every later request carries the token (`Authorization: Bearer …`), and services validate it locally (signature and expiry) without seeing credentials. When the access token expires, the refresh token gets a new one silently, so the user doesn't log in again.

```mermaid
sequenceDiagram
    actor U as User
    participant C as Client app
    participant AS as Authorisation server<br/>(Keycloak)
    participant GW as API Gateway
    participant S as Order service
    U->>C: open app
    C->>AS: redirect to login (authorisation code + PKCE)
    U->>AS: username + password (once)
    AS-->>C: authorisation code
    C->>AS: exchange code for tokens
    AS-->>C: access token (JWT, 15 min) + refresh token
    loop every request while token valid
        C->>GW: GET /orders (Authorization: Bearer JWT)
        GW->>GW: validate signature, expiry, scopes
        GW->>S: forward with token
        S-->>C: 200 OK data
    end
    Note over C,AS: access token expires
    C->>AS: refresh token
    AS-->>C: new access token (no user login)
```

## Question 4 [25 Marks]

### Question 4.a [6 Marks]

When a service crashes, it is easy to detect that it is no longer there. Why is it more difficult to detect when a service is running slow with poor performance?

### Answer 4.a

A crash is a **binary, obvious** failure: the process is gone, connections are refused immediately, health checks and heartbeats stop, and the service registry removes it. Clients get a fast error and can react.

Slow performance is harder to detect because:

- **The service still appears healthy.** It accepts connections, answers health checks and keeps sending heartbeats, so discovery and load balancers keep sending it traffic.
- **There's no clear threshold.** What counts as "slow"? Latency varies naturally with load, and a slow response is still a *successful* response, so error-rate monitoring doesn't catch it.
- **Degradation is often gradual and intermittent:** memory leaks, GC pauses, connection pool exhaustion, a slow database query or a slow downstream dependency. It may affect only some requests or instances.
- **It hides in the caller.** Callers wait without timeouts, their threads block, and the problem shows up somewhere else as resource exhaustion, which makes the root cause hard to find.
- **It causes cascading failures:** a slow service ties up resources in every caller up the chain, so one slow service can bring down the whole application, whereas a crashed one fails fast.

Detecting it needs timeouts, latency percentiles (p95/p99) and slow-call metrics, distributed tracing, and circuit breakers that count slow calls as failures.

### Question 4.b [3 Marks]

What does the term "client-side resiliency software patterns" mean?

### Answer 4.b

**Client-side resiliency patterns** are techniques implemented **in the client** (the service *calling* a remote resource) to protect it when the remote service or resource fails or performs poorly. Instead of relying on the remote service to behave, the client detects problems and fails fast, retries, or degrades gracefully, so it doesn't use up its own resources (threads, connections) waiting, and failures don't cascade. The four classic patterns are **client-side load balancing**, **circuit breaker**, **fallback** and **bulkhead** (with retries, timeouts and rate limiting), implemented in Spring with Resilience4j and Spring Cloud LoadBalancer.

### Question 4.c [16 Marks]

Describe the Circuit breaker and Fallback patterns in detail, including how they work and using diagrams where appropriate to illustrate your answer.

### Answer 4.c

**Circuit breaker**

The circuit breaker wraps calls from a service to a remote dependency and monitors them. Like an electrical breaker, it "trips" when there are too many problems and stops further calls, so the caller fails fast instead of waiting, and the struggling dependency gets time to recover.

```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Closed: call succeeds / failure below threshold
    Closed --> Open: failure or slow-call rate ≥ threshold
    Open --> Open: calls rejected immediately → fallback
    Open --> HalfOpen: wait duration elapsed
    HalfOpen --> Closed: trial calls succeed
    HalfOpen --> Open: trial calls fail
```

How it works (Resilience4j):

1. **Closed:** calls pass through. Outcomes are recorded in a sliding window (last N calls or last N seconds). Failures include exceptions and calls slower than a configured threshold.
2. When the failure (or slow-call) rate exceeds the threshold, e.g. 50% of the last 10 calls, the breaker **opens**.
3. **Open:** every call is rejected immediately (`CallNotPermittedException`) without contacting the dependency. Threads aren't blocked and the dependency isn't hammered.
4. After a wait duration it goes **half-open**, allowing a few trial calls. Success closes the breaker; failure reopens it.

```java
@CircuitBreaker(name = "cardsService", fallbackMethod = "cardsFallback")
public CardsDto getCards(String mobileNumber) {
    return cardsClient.fetchCardDetails(mobileNumber);
}
```

**Fallback**

A fallback provides an **alternative course of action** when a remote call fails, times out, or is rejected by an open circuit, instead of throwing an error to the user.

```mermaid
sequenceDiagram
    participant A as Accounts service
    participant CB as Circuit breaker
    participant C as Cards service
    participant F as Fallback method
    A->>CB: getCards(mobile)
    alt circuit closed and call succeeds
        CB->>C: GET /api/cards
        C-->>CB: CardsDto
        CB-->>A: CardsDto
    else call fails / times out / circuit open
        CB->>F: cardsFallback(mobile, exception)
        F-->>A: cached or default CardsDto ("card details unavailable")
    end
```

Typical fallbacks: return cached data, a default or empty result, data from an alternative source, or queue the request for later processing.

```java
public CardsDto cardsFallback(String mobileNumber, Throwable t) {
    log.warn("Cards unavailable for {}: {}", mobileNumber, t.getMessage());
    return CardsDto.unavailable();     // accounts page still loads, without card details
}
```

**Together:** the circuit breaker decides *whether* to call the dependency (protecting the system from cascading failure and wasted resources), and the fallback decides *what to return* when the call doesn't happen or fails (protecting the user experience through graceful degradation).

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
