# SFTW09053-29420 Microservices Architecture: Summer Examinations 2021/2022: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Jul 11, 2022 - 21:08           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202021-2022%20Sem%202/SFTW09053-29420%20-%20Microservices%20Architecture..pdf>
[p-link]: <../pdf/2021-2022-microservices-architecture-sftw09053-paper.pdf>
[q-link]: <2021-2022-microservices-architecture-sftw09053-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2021-2022-microservices-architecture-sftw09053-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [25 Marks]

### Question 1.a [4 Marks]

Figure 1 show a monolithic Approach to Enterprise Application Development for a typical retail application. Given that an organisation already has an established team of developers working on the application, discuss the merits of continuing with the monolithic approach.

**Figure 1**

```mermaid
flowchart LR
    Browser["Browser UI"] <--> Apache
    Mobile["Mobile App"] <--> Apache
    PC["PC"] <--> Apache
    Apache <--> WAR
    subgraph Server["Java Application Server (JBoss, WebSphere, WebLogic, Tomcat)"]
        subgraph WAR["Application WAR: Typical Enterprise Application"]
            UI["User Interface"]
            PB["Product Browser"]
            SC["Shopping Cart"]
            SH["Shipping"]
            BI["Billing"]
            DA["Database Access"]
        end
    end
    WAR <--> DB[("Database")]
```

### Answer 1.a

With an established team that already knows the application, continuing with the monolith has real merits:

- **Team knowledge and productivity:** developers know the codebase, tools and domain; they can deliver features now, without months of retraining in containers, service discovery and distributed systems.
- **Simplicity of development and testing:** one codebase, one IDE project, easy debugging and end-to-end testing; in-process calls instead of network calls.
- **Simple deployment and operations:** one WAR on a familiar application server; no need for orchestration, gateways, registries, distributed tracing or a DevOps platform.
- **Performance and consistency:** in-process calls are fast; one database gives ACID transactions across Cart, Billing and Shipping with no eventual consistency or sagas.
- **Lower cost and risk:** no expensive, risky rewrite; existing infrastructure and licences reused.
- **It works:** for a moderate, predictable load the monolith can be scaled by cloning; "don't fix what isn't broken". A well-modularised monolith can still be split later if needed.

### Question 1.b [7 Marks]

With the help of a diagram, explain how a monolithic application (Figure 1) is scaled. List three advantages and three disadvantages associated with scaling the monolith.

### Answer 1.b

A monolith is scaled **horizontally by cloning** (X axis of the Scale Cube): run several identical copies of the whole WAR on several application servers behind a load balancer, all sharing one database. It can also be scaled **vertically** (a bigger server).

```mermaid
flowchart LR
    Clients["Browser / Mobile / PC"] --> LB["Load balancer<br/>(Apache / hardware LB, sticky sessions)"]
    LB --> S1["App server 1<br/>full WAR: UI, Product Browser,<br/>Cart, Billing, Shipping, DB access"]
    LB --> S2["App server 2<br/>full WAR (clone)"]
    LB --> S3["App server 3<br/>full WAR (clone)"]
    S1 --> DB[("Single shared database")]
    S2 --> DB
    S3 --> DB
```

| Advantages                                                            | Disadvantages                                                                                                                                          |
|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| Simple: deploy the same artefact more times; no code change.          | Must scale **everything** even if only one module (e.g. Product Browser) is busy, wasting memory, CPU and licences.                                    |
| Load balancing and failover improve availability (one node can fail). | The **shared database** becomes the bottleneck and a single point of failure; it doesn't scale with the app servers.                                   |
| Well understood: existing tools, skills and app-server clustering.    | Large WAR means slow start-up and large memory per instance; session state needs sticky sessions or replication; whole-app redeploys for every change. |

### Question 1.c [4 Marks]

Explain why "The use of a monolithic approach is an obstacle to scaling the size of the development teams."

### Answer 1.c

In a monolith all developers work on **one codebase that is built, tested and deployed as a single unit**, so adding people doesn't add proportional output:

- **Coordination overhead:** every team's changes go into the same code and the same release. Teams must coordinate merges, schedules and release windows; communication paths grow roughly as n² (Brooks' law).
- **No clear ownership:** modules are tightly coupled, so a change by one team can break another team's feature; developers step on each other's toes and merge conflicts multiply.
- **Slow feedback:** a large codebase means long builds and test runs; one team's broken build blocks everyone.
- **Release bottleneck:** all teams wait for the single deployment; one team's unfinished or buggy feature delays everyone's release.
- **Cognitive load:** new developers must understand a huge codebase before contributing, and everyone is locked into one technology stack.

So teams can't work autonomously. Microservices address this by giving each small team its own independently deployable service and codebase.

### Question 1.d [10 Marks]

Draw the architectural diagram to show how the application in Figure 1 could be implemented using a microservice based architectural style.

### Answer 1.d

```mermaid
flowchart LR
    Browser["Browser UI"] --> GW
    Mobile["Mobile App"] --> GW
    PC["PC"] --> GW
    GW["API Gateway<br/>(Spring Cloud Gateway:<br/>routing, security, rate limiting)"]
    GW --> UI["UI / BFF service"]
    GW --> PB["Product Browser service"]
    GW --> SC["Shopping Cart service"]
    GW --> BI["Billing service"]
    GW --> SH["Shipping service"]
    PB --> PDB[("Product DB")]
    SC --> CDB[("Cart store<br/>Redis")]
    BI --> BDB[("Billing DB")]
    SH --> SDB[("Shipping DB")]
    SC -- "order placed event" --> MQ{{"Message broker<br/>Kafka / RabbitMQ"}}
    MQ --> BI
    MQ --> SH
    REG["Eureka service registry"] -.-> PB
    REG -.-> SC
    REG -.-> BI
    REG -.-> SH
    CFG["Config server"] -.-> PB
    CFG -.-> SC
    CFG -.-> BI
    CFG -.-> SH
```

Explanation:

- Each module of the WAR (Product Browser, Shopping Cart, Billing, Shipping, UI) becomes an **independent Spring Boot service**, deployed in its own container and scaled independently (several Product Browser instances, fewer Billing).
- The **Database Access** module disappears as a shared layer: each service has **its own database** (database per service), chosen to suit it (Redis for the cart, relational for billing).
- An **API Gateway** replaces Apache as the single entry point for all clients, routing requests and handling security and rate limiting.
- Services register with a **service registry** (Eureka) and find each other by name with client-side load balancing; a **config server** provides externalised configuration.
- Services communicate synchronously via REST for queries, and asynchronously via a **message broker** for business events (an order placed triggers billing and shipping), which keeps them loosely coupled. Resilience patterns (circuit breakers) protect the synchronous calls.

## Question 2 [25 Marks]

### Question 2.a [5 Marks]

"REST APIs use a stateless request model". Explain this statement and describe the advantage of the stateless request model.

### Answer 2.a

"Stateless" means **each request from the client must contain all the information the server needs to process it**. The server keeps no client session state between requests: it doesn't remember previous requests. Any context (authentication token, IDs, page numbers) travels with every request, and any state that must persist is held by the client or stored as **resource state** in a database, not in server memory.

**Advantages:**

- **Scalability:** any instance can handle any request, so you can add instances behind a load balancer freely, with no sticky sessions or session replication. This is essential for microservices autoscaling.
- **Reliability and resilience:** if an instance crashes, nothing is lost; the next request simply goes to another instance.
- **Simplicity:** the server doesn't manage session lifecycles or memory per client.
- **Cacheability and visibility:** each request is self-describing, so proxies and caches can understand and cache responses, and monitoring is easier.

The cost is slightly larger requests (e.g. sending a token every time), which is a small price.

### Question 2.b [5 Marks]

Review the following microservice API that was designed by your team members. Your organisation mandates that all API's should comply with a unified URI standard.

| Action                    | HTTP Method | Example URI                       |
|---------------------------|-------------|-----------------------------------|
| Return all employees      | GET         | `/api/v1/employee`                |
| Return one employee by id | GET         | `/api/v1/employee/123`            |
| Create a new employee     | PUT         | `/api/v1/employee/updateEmployee` |
| Delete an employee        | DELETE      | `/api/v1/employee/deleteEmployee` |
| Replace all employees     | PUT         | `/api/v1/employees/`              |
| Get employee by name      | GET         | `/api/v1/employee/joe`            |

**Table 1**

### Answer 2.b

**Problems:**

| Row                                             | Problem                                                                                                       |
|-------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Return all employees `GET /api/v1/employee`     | Collection should be plural: `/employees`. Mixing `/employee` and `/employees` across rows is inconsistent.   |
| Return one employee `GET /api/v1/employee/123`  | Fine apart from the singular noun.                                                                            |
| Create `PUT /api/v1/employee/updateEmployee`    | Wrong verb (create is `POST` on the collection) and a verb in the URI, which also misleadingly says "update". |
| Delete `DELETE /api/v1/employee/deleteEmployee` | Verb in URI, and no ID: which employee?                                                                       |
| Replace all `PUT /api/v1/employees/`            | Trailing slash and inconsistent noun; replacing a whole collection is risky but valid if needed.              |
| Get by name `GET /api/v1/employee/joe`          | Ambiguous with the ID path (`/employee/{id}`); filtering by an attribute should be a query parameter.         |

**Unified version:**

| Action                    | Method   | URI                          |
|---------------------------|----------|------------------------------|
| Return all employees      | `GET`    | `/api/v1/employees`          |
| Return one employee by id | `GET`    | `/api/v1/employees/123`      |
| Create a new employee     | `POST`   | `/api/v1/employees`          |
| Delete an employee        | `DELETE` | `/api/v1/employees/123`      |
| Replace all employees     | `PUT`    | `/api/v1/employees`          |
| Get employee by name      | `GET`    | `/api/v1/employees?name=joe` |

Rules: versioned base path; plural lower-case nouns; no verbs (the HTTP method is the action); IDs in the path; query parameters for filters; no trailing slashes; correct status codes (`201` with `Location`, `204`, `404`).

### Question 2.c [10 Marks]

Using the HATEOAS principle, provide a possible solution (sample data and explanation) that shows how an order would be represented in JSON format. The order has a relationship with a customer as well as an "orderID", "productId", "quantity" and "orderValue". GET By id and DELETE operations are available for both the customer and the order.

### Answer 2.c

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

- The order's data (`orderID`, `productId`, `quantity`, `orderValue`) is returned with a summary of the related customer.
- Under **HATEOAS** the response also includes **links** to the actions and related resources available from this state, so the client needs no hard-coded URI knowledge:
  - `self` re-fetches this order;
  - `delete-order` deletes it (the server omits this link when deletion isn't allowed, e.g. after dispatch);
  - `customer` and `delete-customer` navigate to or delete the related customer;
  - `customer-orders` discovers the customer's other orders.
- Clients navigate by following relation names; the server can change URIs without breaking them. This is Level 3 of the Richardson Maturity Model (Spring HATEOAS produces this HAL format).

### Question 2.d [5 Marks]

The following example is based on a service for a health system. Figure 2 shows the interaction for getting a list of available slots for a doctor on a particular date and Figure 3 shows the API for booking a slot. Based on the example, map the API to a level on the Richardson maturity model, giving reasons for your answer.

**Figure 2**

```text
GET /doctors/mjones/slots?date=20100104&status=open HTTP/1.1
Host: royalhope.nhs.uk


<openSlotList>
  <slot id = "1234" doctor = "mjones" start = "1400" end = "1450"/>
  <slot id = "5678" doctor = "mjones" start = "1600" end = "1650"/>
</openSlotList>
```

**Figure 3**

```text
POST /slots/1234 HTTP/1.1
[various other headers]

<appointmentRequest>
  <patient id = "jsmith"/>
</appointmentRequest>


HTTP/1.1 201 Created
Location: slots/1234/appointment
[various headers]

<appointment>
  <slot id = "1234" doctor = "mjones" start = "1400" end = "1450"/>
  <patient id = "jsmith"/>
</appointment>
```

### Answer 2.d

The API is at **Level 2** of the Richardson Maturity Model:

- **Level 1 (resources) – yes:** distinct resources have their own URIs: `/doctors/mjones/slots`, `/slots/1234`, and the new `slots/1234/appointment`.
- **Level 2 (HTTP verbs) – yes:** `GET` is used to retrieve the open slots (a safe, cacheable read with query parameters for date and status); `POST` is used to create an appointment on a slot. The response uses proper status codes: **`201 Created`** with a **`Location`** header giving the URI of the new appointment resource.
- **Level 3 (hypermedia) – no:** the responses contain only data. There are no links telling the client how to book a slot, cancel the appointment, or update it. The client must already know to `POST` to `/slots/{id}`. To reach level 3, each `<slot>` would carry a `<link rel="/linkrels/slot/book" uri="/slots/1234"/>` and the appointment response links for cancel, change time and patient details.

(This is the example from Martin Fowler's article on the Richardson Maturity Model, where it appears as the level 2 stage.)

## Question 3 [25 Marks]

### Question 3.a [8 Marks]

The most important feature of the Spring Framework is Dependency Injection or IOC (Inversion of Control). What is Dependency Injection and why is Dependency Injection important?

Given the code outline for a "WelcomeService", show how Dependency Injection can be achieved with the Spring framework. Assume that `WelcomeService.java` contains the `retrieveWelcomeMessage` method. Show how you would modify the code and describe the purpose of any annotations that you use.

**Listing 1**

```java
@RestController
public class WelcomeController {

    private WelcomeService service = new WelcomeService();

        @RequestMapping("/welcome")
        public String welcome() {
                return service.retrieveWelcomeMessage();
        }
}
```

**Listing 2**

```java
public class WelcomeService {
    //Bla Bla Bla
}
```

### Answer 3.a

**Dependency Injection (DI)** is a form of **Inversion of Control**: instead of a class creating the objects it depends on (`new WelcomeService()`), those dependencies are **supplied from outside**. In Spring, the **IoC container** creates the objects (beans), works out their dependencies and injects them. The class only declares what it needs.

**Why it's important:**

- **Loose coupling:** classes depend on abstractions, not on how to build concrete classes; implementations can be swapped through configuration (e.g. a different service in test or production).
- **Testability:** dependencies can be replaced by mocks or stubs in unit tests.
- **Lifecycle and resource management:** Spring manages creation, scope (singletons) and destruction centrally.
- **Cleaner, more maintainable code** following the single-responsibility principle; cross-cutting features (transactions, security) can be applied to beans.

**Modified code:**

```java
@Service                                    // marks WelcomeService as a Spring bean (a @Component)
public class WelcomeService {
    public String retrieveWelcomeMessage() {
        return "Welcome to TUS";
    }
}

@RestController                             // @Controller + @ResponseBody: a bean handling REST requests
public class WelcomeController {

    private final WelcomeService service;   // no "new": Spring supplies it

    @Autowired                              // ask Spring to inject the WelcomeService bean
    public WelcomeController(WelcomeService service) {   // constructor injection
        this.service = service;
    }

    @RequestMapping("/welcome")             // maps HTTP requests on /welcome to this method
    public String welcome() {
        return service.retrieveWelcomeMessage();
    }
}
```

| Annotation                                   | Purpose                                                                                                                                                                                                                                                                |
|----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `@Service` / `@Component`                    | Tells Spring's component scan to create a bean of this class and manage it in the application context.                                                                                                                                                                 |
| `@RestController`                            | A bean that handles web requests; return values are written to the response body (JSON or text).                                                                                                                                                                       |
| `@Autowired`                                 | Asks the container to inject a matching bean (here on the constructor; optional when there's only one constructor). Could also be placed on a field (field injection), but constructor injection is preferred: `final` fields, explicit dependencies, easy unit tests. |
| `@RequestMapping("/welcome")`                | Maps the URL to the handler method (`@GetMapping` is the more specific modern form).                                                                                                                                                                                   |
| `@SpringBootApplication` (on the main class) | Enables component scanning that finds these beans.                                                                                                                                                                                                                     |

### Question 3.b [10 Marks]

Given the classes `Task` and `Employee` (See Listing 3 and Listing 4) where a `Task` can be assigned to one or more employees, discuss the conceptual mismatch that exists between the Object Oriented Programming domain and the Relational Database domain. Include also the handling of Inheritance in your discussion.

**Listing 3**

```java
public class Task
{
    private int id;
    private String desc;
    private Date targetDate;
    private boolean isComplete;
    private List<Employee> assignedEmployees;
}
```

**Listing 4**

```java
public class Employee
{
    //Some other fields/code
    private List<Task> tasks;
}
```

### Answer 3.b

`Task` holds a `List<Employee>` and `Employee` holds a `List<Task>`: a **bi-directional many-to-many** relationship in the object model. Mapping it to tables shows the **object-relational impedance mismatch**:

| Object world                                                                              | Relational world                                                                                                                | Mismatch                                                                                              |
|-------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| Each object holds a collection of references to the other (`assignedEmployees`, `tasks`). | Tables can't hold lists. Many-to-many needs a **third join table** `task_employee(task_id, employee_id)` with two foreign keys. | A relationship that's two collections in Java becomes an extra table with no class of its own.        |
| Both sides hold the link; they must be kept in step in memory.                            | The link is stored once, as a row in the join table.                                                                            | One side must be the owner (`@JoinTable`) and the other `mappedBy`, or the ORM writes the rows twice. |
| Identity is the object reference (`==`) and `equals()`.                                   | Identity is the primary key (`task.id`, `employee.id`).                                                                         | One row must map to one object; `equals`/`hashCode` must be consistent with the key.                  |
| Navigation by walking references (`task.getAssignedEmployees().get(0).getTasks()`).       | Navigation with SQL joins across three tables.                                                                                  | Lazy navigation leads to N+1 queries; eager loading can load the whole graph.                         |
| `List` has order and allows duplicates.                                                   | Rows have no order; a PK on the join table forbids duplicates.                                                                  | Order needs an extra column; `Set` maps more naturally.                                               |
| Types: `Date`, `boolean isComplete`.                                                      | SQL types: `DATE`/`TIMESTAMP`, `BOOLEAN` or `BIT`.                                                                              | Type conversion is needed.                                                                            |
| Lifecycle: objects garbage collected.                                                     | Rows must be inserted and deleted explicitly.                                                                                   | Removing an employee from the list must delete the join row.                                          |

```mermaid
erDiagram
    TASK {
        int id PK
        varchar description
        date target_date
        boolean is_complete
    }
    EMPLOYEE {
        int id PK
        varchar name
    }
    TASK_EMPLOYEE {
        int task_id PK, FK
        int employee_id PK, FK
    }
    TASK ||--o{ TASK_EMPLOYEE : "assigned to"
    EMPLOYEE ||--o{ TASK_EMPLOYEE : "works on"
```

**Inheritance.** Java supports class hierarchies (say `Employee` with subclasses `Manager` and `Contractor`) and polymorphism (`List<Employee>` holding both). Relational tables have no inheritance. The hierarchy must be mapped with one of:

- **Single table:** one `employee` table with all subclass columns and a discriminator. Fast, but subclass columns are nullable.
- **Joined:** `employee` plus `manager` and `contractor` tables joined on the PK. Normalised, but needs joins.
- **Table per concrete class:** a full table per subclass. Polymorphic queries need `UNION`s.

An ORM such as JPA/Hibernate resolves these mismatches with annotations (`@ManyToMany`, `@JoinTable`, `mappedBy`, `@Inheritance`), generating the join table, the SQL and the object graph.

### Question 3.c [7 Marks]

Spring Data JPA uses a mechanism known as "derived queries". Explain how this mechanism is used in Springboot, providing code snippets to support your answer.

### Answer 3.c

**Derived queries** let Spring Data JPA build a query from the **name of a repository method**. You create an interface extending `JpaRepository<Entity, ID>` and declare methods following the naming convention; Spring generates the implementation at start-up by parsing the name: a subject (`find…By`, `read…By`, `count…By`, `exists…By`, `delete…By`), then property names joined with `And`/`Or` and keywords (`Between`, `LessThan`, `After`, `Like`, `Containing`, `IgnoreCase`, `In`, `IsNull`, `OrderBy…Asc/Desc`, `First`/`Top`).

```java
@Entity
public class Task {
    @Id @GeneratedValue
    private int id;
    private String desc;
    private Date targetDate;
    private boolean isComplete;
}

public interface TaskRepository extends JpaRepository<Task, Integer> {

    // SELECT t FROM Task t WHERE t.isComplete = false
    List<Task> findByIsCompleteFalse();

    // ... WHERE t.targetDate < ?1 ORDER BY t.targetDate ASC
    List<Task> findByTargetDateBeforeOrderByTargetDateAsc(Date date);

    // ... WHERE LOWER(t.desc) LIKE LOWER('%' || ?1 || '%')
    List<Task> findByDescContainingIgnoreCase(String text);

    long countByIsCompleteTrue();
}

@Service
public class TaskService {
    private final TaskRepository repo;
    public TaskService(TaskRepository repo) { this.repo = repo; }

    public List<Task> overdue() {
        return repo.findByTargetDateBeforeOrderByTargetDateAsc(new Date());
    }
}
```

Points to make:

- No implementation is written; Spring creates a proxy bean that runs the generated JPQL through Hibernate.
- Names are validated against the entity's properties at start-up, so mistakes fail fast.
- Paging and sorting are supported by adding `Pageable` or `Sort` parameters.
- For complex queries (joins, aggregates) use `@Query("SELECT … JPQL")` or native SQL instead, since derived names become unwieldy.

## Question 4 [25 Marks]

### Question 4.a [15 Marks]

Conceptually consider a number of RESTful web services communicating with each other via REST APIs in a basic Microservice architecture as shown in Figure 4.

- In this context, explain what is meant by the term "Cloud enabled"
- Discuss why Configuration Management becomes essential is this context. Consider how the scaling of microservices contributes to the need for configuration management and use diagrams to support your answer.
- Describe one solution for dealing with Configuration Management in the Springboot ecosystem. Use a diagram to illustrate your answer.

**Figure 4**

```mermaid
flowchart LR
    A["Service A<br/>(Java)"] <-->|REST Api| B["Service B<br/>(.NET Core)"]
    B <-->|REST Api| C["Service C<br/>(Java)"]
    C <-->|REST Api| D["Service D<br/>(.NET Core)"]
```

### Answer 4.a

**"Cloud enabled"** means an application that can run in a cloud environment and take advantage of it. It has been adapted (perhaps from a traditional application) so that it:

- is packaged to run on cloud infrastructure (containers, VMs, PaaS);
- has **externalised configuration**, not hard-coded environment details;
- is **stateless** so instances can be added and removed (elastic scaling);
- finds other services dynamically (service discovery) rather than through fixed addresses;
- tolerates failure of individual instances.

(Compare **cloud native**: designed from the start for the cloud, as microservices with containers, orchestration and DevOps.) In Figure 4 the Java and .NET services talk over REST, so each can be deployed, moved and scaled independently in the cloud.

**Why configuration management becomes essential.** Each service needs configuration: database URLs and credentials, URLs of the services it calls, feature flags, timeouts, logging levels. These differ per environment (dev, test, prod). In a microservice system:

- there are **many services** (A, B, C, D) in **several languages**, each with its own configuration;
- each is **scaled to many instances**, which start and stop automatically and must all receive the same correct configuration at start-up;
- the same immutable artefact (container image) must run in every environment, so configuration can't be baked in;
- a change (e.g. a new database password) would otherwise mean editing, rebuilding and redeploying every instance by hand: error-prone, slow, and leading to configuration drift.

```mermaid
flowchart TB
    subgraph Without["Without central configuration"]
        A1["Service A ×3<br/>own application.yml"] 
        B1["Service B ×5<br/>own appsettings.json"]
        C1["Service C ×4<br/>own application.yml"]
    end
    Note1["12 copies to edit and redeploy<br/>for one change; drift between instances"]
    Without --- Note1
```

**One solution in the Spring Boot ecosystem: Spring Cloud Config Server.**

```mermaid
flowchart LR
    Git[("Git repository<br/>accounts-dev.yml<br/>accounts-prod.yml<br/>cards-prod.yml")] --> CS["Spring Cloud Config Server<br/>(REST API, encryption)"]
    CS -->|"GET /accounts/prod at start-up"| A["Service A instances"]
    CS --> B["Service B instances"]
    CS --> C["Service C instances"]
    Bus{{"Spring Cloud Bus<br/>(RabbitMQ / Kafka)"}} -.->|"refresh event"| A
    Bus -.-> B
    Bus -.-> C
    Git -.->|"webhook on commit"| Bus
```

- Configuration for every service and profile is stored centrally in a **Git repository**: versioned, auditable, with rollback.
- The **Config Server** (a Spring Boot app with `@EnableConfigServer`) serves it over REST: `/{application}/{profile}`.
- Each service includes `spring-cloud-starter-config` and sets `spring.config.import=configserver:http://config:8071` plus its name and profile; at start-up it fetches its configuration. Non-Java services can call the same REST endpoints.
- Secrets can be encrypted (`{cipher}…`) or held in Vault.
- Changes are picked up without a rebuild: `@RefreshScope` beans reload on `/actuator/refresh`, and **Spring Cloud Bus** broadcasts the refresh to all instances (triggered by a Git webhook).
- Run several Config Server instances for high availability.

### Question 4.b [10 Marks]

Taking the scenario where a consumer needs to invoke two services A and B as an example. Discuss the limitations of a traditional load balancer and DNS approach when it comes to service discovery and why DNS and standard Load Balancers won't always work with a microservice based application.

### Answer 4.b

Scenario: a consumer needs to call Service A and Service B, each running several instances.

```mermaid
flowchart LR
    Consumer -->|"servicea.example.com"| DNS["DNS"]
    DNS -->|"cached IP of LB-A (TTL)"| Consumer
    Consumer --> LBA["Load balancer A<br/>static routing table"]
    Consumer --> LBB["Load balancer B<br/>static routing table"]
    LBA --> A1["A instance 1"]
    LBA --> A2["A instance 2"]
    LBA -.->|"not in table until<br/>manually added"| A3["A instance 3 (new)"]
    LBB --> B1["B instance 1"]
    LBB -.-x B2["B instance 2 (crashed,<br/>still in table)"]
```

**Limitations of DNS plus traditional load balancers:**

| Limitation                                      | Why it matters for microservices                                                                                                                                                                                                                   |
|-------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Single point of failure**                     | All traffic for A goes through LB-A. If it fails, A is unreachable even though its instances are healthy. Secondary load balancers fail over slowly.                                                                                               |
| **Centralised bottleneck, limited scalability** | A handful of load balancers carry all inter-service traffic; hardware and licences limit capacity. Every call takes an extra hop.                                                                                                                  |
| **Static, manual configuration**                | Routing tables are maintained by hand (often by a separate network team). Microservice instances start and stop constantly with autoscaling and redeployments, so tables are always out of date: new instances get no traffic, dead ones still do. |
| **DNS caching and TTL**                         | Clients and resolvers cache DNS answers, so changes take time to take effect; DNS returns addresses with no knowledge of instance health.                                                                                                          |
| **Not service-aware**                           | Load balancers do coarse health checks and know nothing about service versions, zones or application-level health.                                                                                                                                 |
| **Cost and complexity**                         | With dozens of services, each needs its own load balancer and DNS entry: expensive and operationally heavy.                                                                                                                                        |
| **Dynamic IPs**                                 | Containers get new IPs every time they start, which fixed DNS records can't track.                                                                                                                                                                 |

**Why they won't always work:** microservices need discovery that is **dynamic** (instances register and deregister themselves automatically), **highly available and peer-to-peer** (no single point of failure), **load balanced** across the current healthy instances, and **resilient** (unhealthy instances removed quickly, clients cache the registry so they keep working even if the registry is briefly down). That is what a service registry such as **Eureka** with client-side load balancing (Spring Cloud LoadBalancer), or Kubernetes' built-in service discovery, provides.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
