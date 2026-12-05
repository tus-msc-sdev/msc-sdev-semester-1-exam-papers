# SFTW09053-29420 Microservices Architecture: Summer Examinations 2023/2024: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Jan 18, 2025 - 11:23           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202023-2024%20Sem%202/Summer/SFTW09053-29420%20-%20Microservices%20Architecture.pdf>
[p-link]: <../pdf/2023-2024-microservices-architecture-sftw09053-paper.pdf>
[q-link]: <2023-2024-microservices-architecture-sftw09053-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2023-2024-microservices-architecture-sftw09053-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [5 Marks]

Explain the conceptual mismatches between how data is stored in relational database tables and how it is modelled in object-oriented programming languages like Java that leverages inheritance to establish a class hierarchy and ArrayLists or other collections to dynamically manage groups of objects. Provide an example of a framework that can be used to bridge these mismatches.

### Answer 1.a

Objects and relational tables organise data differently (the **object-relational impedance mismatch**):

- **Identity:** a Java object's identity is its memory reference (`==`), with `equals()` for equality; a row's identity is its primary key. The same row loaded twice could become two objects unless an ORM manages it.
- **Relationships:** objects hold **references** to other objects (one direction unless you add both); tables use **foreign keys** on the "many" side, navigable both ways through joins. Many-to-many needs a join table.
- **Inheritance:** Java builds class hierarchies (`Employee extends Person`) with polymorphism; tables have no inheritance, so a hierarchy must be mapped (single table with a discriminator, joined tables, or table per class), each with trade-offs between nulls, joins and duplication.
- **Collections:** an `ArrayList` grows and shrinks dynamically, keeps order and allows duplicates; a table has no collection type. A list becomes rows in a child table with an FK, plus an index column to keep order.
- **Navigation:** objects are navigated one reference at a time (`course.getModules().get(0)`); SQL works with sets and joins. Lazy navigation can cause the N+1 select problem.
- **Types and encapsulation:** rich types and value objects versus flat scalar columns; methods and private state versus public data only.

**Framework that bridges these:** **JPA with Hibernate** (via Spring Data JPA). It is an object-relational mapper: annotations (`@Entity`, `@Id`, `@OneToMany`, `@JoinTable`, `@Inheritance`, `@MappedSuperclass`) describe the mapping, and Hibernate generates the schema and SQL and keeps objects and rows in step.

### Question 1.b [5 Marks]

Given the extracts from the classes `Person.java` and `Employee.java` in Listing 1 and Listing 2 in a Springboot application, show the database table(s) and schema(s) that will be created when the application starts.

**Listing 1**

```java
@MappedSuperclass
public class Person {

    @Id
    private long personId;
    private String name;

    // constructor, getters, setters
}
```

**Listing 2**

```java
@Entity
public class Employee extends Person {
    private String company;
    // constructor, getters, setters
}
```

### Answer 1.b

`@MappedSuperclass` means `Person` is **not an entity and has no table**: its mapped fields are inherited into each entity subclass's table. Only `Employee` is an `@Entity`, so **one table** is created, containing the `Person` fields plus `company`:

```sql
CREATE TABLE employee (
    person_id BIGINT       NOT NULL,   -- @Id from Person (long → NOT NULL)
    name      VARCHAR(255),            -- from Person
    company   VARCHAR(255),            -- from Employee
    PRIMARY KEY (person_id)
);
```

```mermaid
erDiagram
    EMPLOYEE {
        bigint person_id PK
        varchar name
        varchar company
    }
```

There is no `person` table, and you can't query `Person` polymorphically or have a relationship to `Person`. There's no `@GeneratedValue`, so the application must set `personId` itself.

### Question 1.c [5 Marks]

Given the extracts from the classes `Course.java` and `Module.java` in Listing 3 and Listing 4 in a Springboot application, show the database table(s) and schema(s) that will be created when the application starts.

**Listing 3**

```java
@Entity
@Table(name = "courses")
public class Course
{
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id")
    private Long id;

    @Column(name = "course_name")
    private String courseName;
    private String department;

    @OneToMany(cascade = CascadeType.ALL)
    @JoinTable(name = "course_modules",
            joinColumns = @JoinColumn(name = "course_id"),
            inverseJoinColumns = @JoinColumn(name = "module_id"))
    private List<Module> modules;

    //Constructor, Setters and Getters
}
```

**Listing 4**

```java
@Entity
@Table(name = "modules")
public class Module
{
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id")
    private Long id;

    @Column(name = "module_name")
    private String moduleName;
    private int credits;

    //Constructor, Getter and Setters
}
```

### Answer 1.c

Three tables are created: `courses`, `modules`, and the join table `course_modules` named by `@JoinTable`.

```sql
CREATE TABLE courses (
    id          BIGINT AUTO_INCREMENT NOT NULL,   -- IDENTITY
    course_name VARCHAR(255),
    department  VARCHAR(255),
    PRIMARY KEY (id)
);

CREATE TABLE modules (
    id          BIGINT AUTO_INCREMENT NOT NULL,
    module_name VARCHAR(255),
    credits     INT NOT NULL,                     -- primitive int → NOT NULL
    PRIMARY KEY (id)
);

CREATE TABLE course_modules (
    course_id BIGINT NOT NULL,
    module_id BIGINT NOT NULL,
    CONSTRAINT uk_module UNIQUE (module_id),      -- @OneToMany: a module belongs to one course
    FOREIGN KEY (course_id) REFERENCES courses(id),
    FOREIGN KEY (module_id) REFERENCES modules(id)
);
```

```mermaid
erDiagram
    COURSES {
        bigint id PK
        varchar course_name
        varchar department
    }
    MODULES {
        bigint id PK
        varchar module_name
        int credits
    }
    COURSE_MODULES {
        bigint course_id FK
        bigint module_id FK "unique"
    }
    COURSES ||--o{ COURSE_MODULES : has
    MODULES ||--|| COURSE_MODULES : "belongs via"
```

Because the relationship is a unidirectional `@OneToMany` with `@JoinTable`, Hibernate uses a join table (rather than a `course_id` column in `modules`) and adds a unique constraint on `module_id`, since each module can belong to only one course. `CascadeType.ALL` means saving or deleting a course saves or deletes its modules too; it doesn't change the schema.

### Question 1.d [5 Marks]

Given the extracts from the classes `Product.java`, `Book.java` and `Pen.java` in a Springboot application in Listing 5, Listing 6 and Listing 7, show the database table(s) and schema(s) that will be created when the application starts.

**Listing 5**

```java
@Entity
@Inheritance
public class Product {
    @Id
    private long productId;
    private String name;

    // Constructor, Getters, Setters
}
```

**Listing 6**

```java
@Entity
public class Book extends Product {
    private String author;

    // Constructor, Getters, Setters
}
```

**Listing 7**

```java
@Entity
public class Pen extends Product {
    private String color;

    //Constructor, Getters, Setters
}
```

### Answer 1.d

`@Inheritance` with no strategy uses the default, **`InheritanceType.SINGLE_TABLE`**: the whole hierarchy goes into **one table** named after the root entity, with a **discriminator column** `DTYPE` holding the entity name (`Product`, `Book`, `Pen`).

```sql
CREATE TABLE product (
    dtype      VARCHAR(31)  NOT NULL,   -- discriminator: 'Product', 'Book' or 'Pen'
    product_id BIGINT       NOT NULL,
    name       VARCHAR(255),
    author     VARCHAR(255),            -- Book only, NULL for Pen/Product rows
    color      VARCHAR(255),            -- Pen only, NULL for Book/Product rows
    PRIMARY KEY (product_id)
);
```

```mermaid
erDiagram
    PRODUCT {
        varchar dtype "Product | Book | Pen"
        bigint product_id PK
        varchar name
        varchar author "Book only"
        varchar color "Pen only"
    }
```

| dtype | product_id | name       | author        | color |
|-------|------------|------------|---------------|-------|
| Book  | 1          | Clean Code | Robert Martin | NULL  |
| Pen   | 2          | Biro       | NULL          | blue  |

No `book` or `pen` tables are created. Polymorphic queries are fast (no joins), but subclass columns must be nullable.

## Question 2 [20 Marks]

### Question 2.a [4 Marks]

Briefly describe the Richardson Maturity Model, including its levels from 0 to 3.

### Answer 2.a

The **Richardson Maturity Model** grades HTTP APIs by how much of REST they use:

| Level | Name                          | Description                                                                                                                                                                  |
|-------|-------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **0** | The swamp of POX              | HTTP is just a transport: one endpoint URI, usually only `POST`, with the action and data in the body (RPC/SOAP style).                                                      |
| **1** | Resources                     | Separate URIs for individual resources (`/appointments/1234`), but one HTTP method is still used for everything.                                                             |
| **2** | HTTP verbs                    | Resources plus correct HTTP methods (`GET` to read, `POST` to create, `PUT`/`PATCH` to update, `DELETE` to remove) and meaningful status codes (`200`, `201`, `404`, `409`). |
| **3** | Hypermedia controls (HATEOAS) | Responses contain links to related resources and to the actions now possible, so clients discover the API by following links.                                                |

Each level builds on the previous one; level 3 is what Fielding regards as truly RESTful.

### Question 2.b [6 Marks]

Assign a maturity level to each of the API defined in Table 1and Table 2 based on your understanding of the Richardson Maturity Model. Justify your reasoning for each API's assigned level.

| Request                                | Description                                                                                                        |
|----------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| `POST/ http://host/appointmentService` | To get appointments, the following payload is used `<getAppointmentRequest date = "2021-01-01" doctor = "Eslam"/>` |

**Table 1**

| Request                               | Description                                                |
|---------------------------------------|------------------------------------------------------------|
| `POST/ http://host/appointments/1234` | This URL is used for getting the appointment number "1234" |

**Table 2**

### Answer 2.b

**Table 1 (`POST /appointmentService` with `<getAppointmentRequest …/>`): Level 0.** There is a single service endpoint, not a resource; the operation ("get appointment") is named in the XML body; and `POST` is used to *read* data. HTTP is only a tunnel for remote procedure calls (the "swamp of POX", plain old XML).

**Table 2 (`POST /appointments/1234` to get appointment 1234): Level 1.** The appointment is now an individually addressable **resource** with its own URI, which is the step up from level 0. But it still uses `POST` to retrieve data instead of `GET`, so it doesn't use HTTP verbs correctly (reads aren't safe, idempotent or cacheable) and doesn't reach level 2. To reach level 2 it should be `GET /appointments/1234` returning `200 OK` (or `404 Not Found`).

### Question 2.c [6 Marks]

A REST API for a book management system provides end points for

- Retrieving details about a specific book
- Updating a books details
- Deleting a book
- Listing all reviews associated with a book
- Adding a new review to a book

Create a sample response for a Level 3 endpoint according to the Richardson Maturity Model. The endpoint is for retrieving details about a specific book identified by its ID. Your response should be formatted as a JSON object, demonstrating how the REST API conforms to Level 3 of the Richardson Maturity Model

Include in your response: Assume the request is `GET /books/123`, where 123 is the book's ID. The book's details should include at least the title, author, and publication year.

### Answer 2.c

`GET /books/123` → `200 OK`

```json
{
  "id": 123,
  "title": "Building Microservices",
  "author": "Sam Newman",
  "publicationYear": 2021,
  "isbn": "978-1492034025",
  "_links": {
    "self":       { "href": "/books/123",         "method": "GET" },
    "update":     { "href": "/books/123",         "method": "PUT" },
    "delete":     { "href": "/books/123",         "method": "DELETE" },
    "reviews":    { "href": "/books/123/reviews", "method": "GET" },
    "add-review": { "href": "/books/123/reviews", "method": "POST" },
    "all-books":  { "href": "/books",             "method": "GET" }
  }
}
```

How it shows level 3:

- It is still level 2: `/books/123` is a resource fetched with `GET`, and status codes are used.
- It adds **hypermedia controls**: the `_links` section tells the client, for this book, every action available (update, delete, list reviews, add a review) and the URI and method for each. The client doesn't build URIs or need out-of-band documentation; it follows links by relation name.
- The server can change URIs or withhold links (e.g. no `delete` link if the user lacks permission or the book has orders), and well-behaved clients adapt automatically.

### Question 2.d [4 Marks]

Explain what idempotent operations are within the framework of RESTful APIs and list the key HTTP methods that are considered idempotent and why.

### Answer 2.d

An operation is **idempotent** if making the same request once or many times leaves the server in the **same state**; repeats have no further effect (the response may differ, e.g. `204` then `404`). This matters in distributed systems because clients and proxies can **safely retry** after a timeout or network failure without causing duplicates.

| Method            | Idempotent?        | Why                                                                                                       |
|-------------------|--------------------|-----------------------------------------------------------------------------------------------------------|
| `GET`             | Yes (and **safe**) | Only reads; doesn't change state.                                                                         |
| `HEAD`, `OPTIONS` | Yes (safe)         | Read metadata only.                                                                                       |
| `PUT`             | Yes                | Replaces the resource at a known URI with the given representation; sending it again sets the same state. |
| `DELETE`          | Yes                | Once deleted, deleting again leaves it deleted (the second call may return `404`).                        |
| `POST`            | **No**             | Creates a new subordinate resource or triggers processing each time: two POSTs create two orders.         |
| `PATCH`           | Not guaranteed     | Depends on the patch: "set price = 10" is idempotent; "increment stock by 1" isn't.                       |

## Question 3 [20 Marks]

### Question 3.a [5 Marks]

How do derived queries in JPA work, and what advantages do they offer for data access in Java applications? Provide examples of derived query methods within a Spring Data JPA repository interface for a hypothetical `Employee` entity (Listing 8), focusing on operations such as finding employees by department, listing employees who joined after a specific date, and retrieving employees by their role and salary range.

**Listing 8**

```java
@Entity
public class Employee {
    @Id
    @GeneratedValue(strategy = GenerationType.AUTO)
    private Long id;

    private String name;
    private String department;
    private LocalDate joinDate;
    private String role;
    private BigDecimal salary;

    // Constructors, Getters, and Setters
}
```

### Answer 3.a

**How derived queries work:** in a repository interface extending `JpaRepository<Employee, Long>`, you declare methods whose **names describe the query**. At start-up Spring Data parses each name: the subject (`find…By`, `count…By`, `exists…By`, `delete…By`), then property expressions joined by `And`/`Or` with keywords (`After`, `Between`, `LessThan`, `Like`, `Containing`, `In`, `OrderBy`…), binds the method parameters in order, and generates the JPQL query and the implementation. Property names are validated against the entity at start-up.

**Advantages:** no query code or implementation class to write; quick to develop; checked against the entity at start-up, so typos fail fast; readable for simple queries; database-independent; supports paging and sorting through `Pageable` and `Sort` parameters.

```java
public interface EmployeeRepository extends JpaRepository<Employee, Long> {

    // WHERE department = ?1
    List<Employee> findByDepartment(String department);

    // WHERE joinDate > ?1 ORDER BY joinDate
    List<Employee> findByJoinDateAfterOrderByJoinDateAsc(LocalDate date);

    // WHERE role = ?1 AND salary BETWEEN ?2 AND ?3
    List<Employee> findByRoleAndSalaryBetween(String role, BigDecimal min, BigDecimal max);

    // Extras
    long countByDepartment(String department);
    List<Employee> findByNameContainingIgnoreCase(String fragment);
    Page<Employee> findByDepartment(String department, Pageable pageable);
}
```

### Question 3.b [8 Marks]

Discuss the four principles of cloud application configuration management—Segregate, Abstract, Centralize, and Harden. Explain how each principle contributes to effective configuration management in a cloud environment, and provide examples illustrating their application in designing and maintaining cloud-based applications.

### Answer 3.b

The four principles (from *Spring Microservices in Action*) for managing configuration of cloud applications:

| Principle      | What it means                                                                                                       | How it helps                                                                                                                                  | Example                                                                                                                                                          |
|----------------|---------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Segregate**  | Completely separate configuration from the deployed code.                                                           | The same immutable artefact (JAR, Docker image) runs in dev, test and production; only configuration changes. No rebuild to change a setting. | No database URLs in the code or baked into the image; supplied at start-up per environment.                                                                      |
| **Abstract**   | Access configuration through an interface (a service, REST endpoint or abstraction), not by reading files directly. | The application doesn't care where configuration is stored (Git, Vault, database), so the storage can change.                                 | Services read properties via Spring's `Environment`/`@Value`, backed by Spring Cloud Config Server's REST API.                                                   |
| **Centralise** | Keep configuration for all services and environments in as few repositories as possible.                            | Hundreds of service instances get consistent configuration from one place; changes are made once, are version controlled and auditable.       | A Git repository of `accounts-prod.yml`, `cards-dev.yml` served by a Config Server; `/actuator/refresh` or Spring Cloud Bus pushes changes.                      |
| **Harden**     | Make the configuration management solution highly available, redundant and secure.                                  | Config is a critical dependency: if it's down, services can't start. Secrets must be protected.                                               | Run several Config Server instances behind a load balancer; encrypt secrets (`{cipher}`) or keep them in HashiCorp Vault / AWS Secrets Manager; restrict access. |

### Question 3.c [7 Marks]

How does Spring Boot facilitate the management of configuration data, and what are the limitations of relying solely on Spring Boot for configuration data management?

### Answer 3.c

**How Spring Boot manages configuration:**

- **Externalised configuration:** `application.properties`/`application.yml`, read automatically, with a defined order of precedence. Command-line arguments, environment variables and system properties override file values, so the same JAR can be configured per environment.
- **Profiles:** `application-dev.yml`, `application-prod.yml`, activated with `spring.profiles.active`, for environment-specific values.
- **Binding:** `@Value("${…}")` for single values and type-safe `@ConfigurationProperties` classes (with validation) for groups of settings.
- **Sensible defaults and auto-configuration** that can be overridden by properties.
- **Actuator** endpoints to inspect the effective configuration (`/actuator/env`).

**Limitations of relying only on Spring Boot:**

- Configuration files are usually **packaged inside the JAR or on each server**, so changing a value means rebuilding or redeploying, breaking the "segregate" principle.
- **No centralisation:** with many microservices and many instances each has its own copy, so values drift and are hard to keep consistent and audit.
- **No dynamic refresh:** changes need a restart (unless you add Spring Cloud Config with `@RefreshScope` and the Bus).
- **Secrets** (passwords, API keys) end up in plain-text files or environment variables; there's no built-in encryption or secret store.
- **No versioning, history or access control** of configuration changes beyond whatever the file system offers.
- Tied to Spring; services written in other languages can't share it.

These are solved by Spring Cloud Config Server (backed by Git), Vault, Kubernetes ConfigMaps and Secrets, or cloud configuration services.

## Question 4 [20 Marks]

### Question 4.a [6 Marks]

Why is service discovery important to any cloud-based application environment?

### Answer 4.a

In a cloud-based microservice environment, service instances are **ephemeral and dynamic**: they start and stop as they autoscale, get replaced when unhealthy, and are given IP addresses dynamically by containers and orchestration. Clients therefore can't use fixed host names or IPs. **Service discovery** solves this:

- **Location transparency:** consumers call a logical name (`cards`) and the discovery mechanism resolves it to a current, healthy instance, so services can move without configuration changes.
- **Horizontal scaling:** new instances register themselves and immediately receive traffic; removed ones are dropped. Scaling up and down needs no manual reconfiguration.
- **Resilience:** health checks and heartbeats remove failed instances from the registry, so traffic isn't sent to dead nodes.
- **Load balancing:** with the list of instances, the client (or a gateway) can spread requests across them.
- **Reduced coupling and operations work:** no hard-coded addresses and no manual load balancer updates.

Examples: Netflix Eureka with Spring Cloud LoadBalancer, Consul, Kubernetes Services and DNS.

### Question 4.b [8 Marks]

Illustrate, with the help a diagram, the challenges and issues associated with utilising traditional DNS and load balancers, especially when applied to modern microservices architectures?

### Answer 4.b

The traditional approach puts a **load balancer** in front of each service, with **DNS** names pointing at it; the load balancer has a statically configured routing table of service instance IPs.

```mermaid
flowchart LR
    Client["Service consumer"] -->|"accounts.example.com"| DNS["DNS server"]
    DNS -->|"IP of load balancer (cached, TTL)"| Client
    Client --> LB["Load balancer<br/>(static routing table,<br/>primary + secondary)"]
    LB --> I1["Accounts instance 1<br/>10.0.0.5"]
    LB --> I2["Accounts instance 2<br/>10.0.0.6"]
    LB -.->|"new instance not in table"| I3["Accounts instance 3<br/>10.0.0.9 (autoscaled)"]
    LB -.-x|"still routed until table updated"| I4["Instance 4 (crashed)"]
```

Challenges with microservices:

| Issue                              | Explanation                                                                                                                                                   |
|------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Single point of failure**        | Every request goes through the load balancer; if it fails, the services behind it are unreachable, even with a secondary (failover is often slow and manual). |
| **Limited horizontal scalability** | One (or a few) load balancers carry all traffic, and licensing or hardware caps how far they scale. They become bottlenecks.                                  |
| **Statically managed**             | Routing tables are set up by hand or by tickets to the networks team. They can't keep up with instances that start and stop every minute in the cloud.        |
| **Stale DNS**                      | DNS caching and TTLs mean clients keep using old addresses after changes; DNS has no idea whether an instance is healthy.                                     |
| **Complex and not service-aware**  | Health checks are coarse; they don't integrate with the application's own registration, and load balancers proxy traffic, adding a hop and latency.           |
| **Many services**                  | Dozens of microservices, each needing its own load balancer and DNS entry, is costly and operationally heavy.                                                 |

Cloud-native alternatives: client-side discovery with a registry (Eureka plus Spring Cloud LoadBalancer), or platform discovery (Kubernetes Services), where instances register themselves and are removed automatically.

### Question 4.c [6 Marks]

With the aid of a diagram, describe the "circuit breaker" pattern as implemented in Resilience4j.

### Answer 4.c

The **circuit breaker** pattern stops a service repeatedly calling a dependency that is failing or slow, much like an electrical circuit breaker. **Resilience4j** implements it as a finite state machine around each protected call (e.g. `@CircuitBreaker(name = "cards", fallbackMethod = "cardsFallback")`):

```mermaid
stateDiagram-v2
    [*] --> CLOSED
    CLOSED --> OPEN: failure rate or slow-call rate ≥ threshold<br/>(over the sliding window, after minimum calls)
    OPEN --> HALF_OPEN: waitDurationInOpenState elapsed
    HALF_OPEN --> CLOSED: permitted trial calls succeed<br/>(failure rate below threshold)
    HALF_OPEN --> OPEN: trial calls fail
```

| State         | Behaviour                                                                                                                                                                                                                                                                                                                |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CLOSED**    | Normal operation: calls go through. Resilience4j records outcomes in a **sliding window** (count-based, e.g. last 10 calls, or time-based, e.g. last 60 s). Once `minimumNumberOfCalls` have been made, if the failure rate (`failureRateThreshold`, e.g. 50%) or slow-call rate is exceeded, the breaker trips to OPEN. |
| **OPEN**      | Calls are **rejected immediately** with `CallNotPermittedException` (and the fallback method runs) without contacting the dependency. This fails fast, frees threads and gives the dependency time to recover. Stays open for `waitDurationInOpenState` (e.g. 10 s).                                                     |
| **HALF_OPEN** | A limited number of trial calls (`permittedNumberOfCallsInHalfOpenState`) are allowed. If they succeed, back to CLOSED; if they fail, back to OPEN.                                                                                                                                                                      |

There are also DISABLED and FORCED_OPEN states for operations use.

```yaml
resilience4j:
  circuitbreaker:
    instances:
      cards:
        slidingWindowType: COUNT_BASED
        slidingWindowSize: 10
        minimumNumberOfCalls: 5
        failureRateThreshold: 50
        waitDurationInOpenState: 10s
        permittedNumberOfCallsInHalfOpenState: 3
```

Benefits: prevents cascading failures, keeps the caller responsive, allows graceful degradation with fallbacks, and exposes its state through Actuator metrics for monitoring.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
