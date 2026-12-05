# SFTW09053-29420 Microservices Architecture: Summer Examinations 2024/2025: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Aug 1, 2025 - 14:51            |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202024-2025%20Sem%202/Summer/SFTW09053-29420%20-%20Microservices%20Architecture.pdf>
[p-link]: <../pdf/2024-2025-microservices-architecture-sftw09053-paper.pdf>
[q-link]: <2024-2025-microservices-architecture-sftw09053-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2024-2025-microservices-architecture-sftw09053-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

Senior management has requested a report on future-proofing the organisations retail application. The application architecture is shown in Figure 1. The current system follows a monolithic architecture, and the company has an established team of developers who are well-versed in the existing codebase. However, there is minimal DevOps integration, limited automation, and deployment processes remain largely manual. Given these factors, leadership seeks an evaluation of whether to continue with the monolithic structure or transition to a microservices-based approach. The report should analyse the pros and cons of both options, considering scalability, performance, development efficiency, deployment complexity, operational costs and long term maintainability. Additionally, the report should provide recommendations on optimising the existing monolithic architecture if a full migration is not immediately feasible. The report must conclude with a clear and well-justified recommendation on whether to maintain the monolithic approach, migrate to microservices, or adopt a hybrid strategy. Finally, the report should outline possible practical steps to achieve a phased transition.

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

## Answer 1

**Report: Future-proofing the retail application**

**1. Current position.** The application in Figure 1 is a classic monolith: one WAR (User Interface, Product Browser, Shopping Cart, Billing, Shipping, Database Access) on a Java application server behind Apache, sharing one database and serving browser, mobile and PC clients. The team knows the code well, but DevOps is minimal, automation is limited and deployments are largely manual.

**2. Option A: keep the monolith**

|                           | Pros                                                                                            | Cons                                                                                                                                                                                     |
|---------------------------|-------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Scalability               | Can scale by cloning the whole WAR behind a load balancer (X axis).                             | Can't scale one busy module (e.g. Product Browser at Black Friday) independently; every clone carries everything, wasting memory and licences. One shared database becomes a bottleneck. |
| Performance               | In-process method calls are fast; no network latency between modules; simple ACID transactions. | A memory leak or CPU spike in one module affects the whole application.                                                                                                                  |
| Development efficiency    | The existing team is productive now; one codebase, simple debugging and IDE support.            | As the codebase grows, changes become risky, builds slow, merge conflicts frequent; hard to scale the number of teams. Locked into one technology stack.                                 |
| Deployment complexity     | One artefact to deploy.                                                                         | Any small change means redeploying everything; manual releases are slow and risky, so releases become infrequent.                                                                        |
| Operational cost          | One server environment, simple monitoring.                                                      | Over-provisioning to scale everything; outages affect all functions.                                                                                                                     |
| Long-term maintainability | Fine while small and modular.                                                                   | Tends towards a "big ball of mud" as module boundaries erode; technical debt grows.                                                                                                      |

**3. Option B: migrate to microservices**

|                           | Pros                                                                                                       | Cons                                                                                                                                     |
|---------------------------|------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Scalability               | Scale each service independently (Product Browser ×10, Billing ×2); choose the right database per service. | Needs orchestration (Kubernetes), service discovery and load balancing.                                                                  |
| Performance               | Busy services get exactly the resources they need.                                                         | Network calls between services add latency; distributed transactions (sagas) and eventual consistency.                                   |
| Development efficiency    | Small autonomous teams own services end to end; independent releases; technology choice per service.       | Steep learning curve for a team used to the monolith; contract testing and versioning needed.                                            |
| Deployment complexity     | Small, frequent, low-risk deployments of single services.                                                  | Impossible without CI/CD, containers and automation, which the company doesn't have yet. Many artefacts to manage.                       |
| Operational cost          | Pay for what each service uses (cloud, autoscaling).                                                       | More infrastructure: gateway, registry, config server, centralised logging, tracing, monitoring. Higher cost and skills needed up front. |
| Long-term maintainability | Clear boundaries; services can be rewritten individually.                                                  | A distributed system is harder to debug; risk of a "distributed monolith" if boundaries are badly drawn.                                 |

**4. Optimising the monolith if full migration isn't feasible now**

- **Modularise internally (a "modular monolith"):** enforce clear module boundaries (separate packages/Maven modules for Cart, Billing, Shipping) with interfaces between them, and separate their database schemas. This makes later extraction easy.
- **Introduce DevOps first:** version control discipline, automated build and tests (CI pipeline), automated deployment, infrastructure as code. This is needed whatever the decision.
- **Containerise the monolith** (Docker) for repeatable deployments, and scale horizontally behind a load balancer.
- **Caching** (Redis, CDN for static content) and database tuning (indexes, read replicas) to relieve the shared database.
- **Monitoring and logging** to find the real hot spots.

**5. Recommendation: a hybrid, phased strategy.** A big-bang rewrite is too risky given the lack of DevOps maturity and the team's monolith expertise. Keep the monolith as the core, improve it as above, and **incrementally extract** the services where independent scaling or frequent change gives clear business value, using the **Strangler Fig** pattern. This keeps the team's knowledge productive, delivers value early, and avoids taking on microservices' operational cost before the organisation can support it.

**6. Practical phased steps**

| Phase               | Steps                                                                                                                                                                                                                           |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1. Foundations      | CI/CD pipeline, automated tests, containerise the monolith, centralised logging and monitoring; train the team in Docker, Spring Boot and Kubernetes.                                                                           |
| 2. Modularise       | Refactor into a modular monolith with clear domain boundaries (domain-driven design bounded contexts); split the database schema per module.                                                                                    |
| 3. Edge             | Put an API Gateway in front of the monolith (replacing Apache's role) so traffic can be routed to new services transparently.                                                                                                   |
| 4. First extraction | Extract one low-risk, high-value service (e.g. Product Browser, read-heavy and needing to scale) with its own database; route its URLs to it through the gateway. Add service discovery, config server and resilience patterns. |
| 5. Iterate          | Extract further services (Shopping Cart, Shipping, then Billing) one at a time, measuring benefits; use events/messaging for data consistency.                                                                                  |
| 6. Review           | Stop when the remaining monolith is small and stable; not everything has to become a microservice.                                                                                                                              |

```mermaid
flowchart LR
    Clients["Browser / Mobile / PC"] --> GW["API Gateway"]
    GW --> PB["Product Browser service"]
    GW --> MONO["Remaining monolith<br/>(UI, Cart, Billing, Shipping)"]
    PB --> PBDB[("Product DB")]
    MONO --> DB[("Monolith DB")]
    PB -.-> REG["Eureka / Config Server"]
```

## Question 2 [20 Marks]

### Question 2.a [6 Marks]

Review the following microservice API designed by your team members. Evaluate the API and identify any violations or areas for improvement in URI structure, HTTP method usage and resource naming conventions. Provide a revised version of the API following best practices, and justify your modifications.

| Action                            | HTTP Method | URI                             |
|-----------------------------------|-------------|---------------------------------|
| Retrieve all products             | GET         | `/api/v1/product`               |
| Retrieve a specific product by ID | GET         | `/api/v1/product/456`           |
| Create a new product              | PUT         | `/api/v1/product/addProduct`    |
| Delete a product                  | DELETE      | `/api/v1/product/removeProduct` |
| Update product                    | POST        | `/api/v1/product/modifyProduct` |
| Retrieve products by category     | GET         | `/api/v1/product/electronics`   |

**Table 1**

### Answer 2.a

**Problems with Table 1:**

| Problem                    | Where                                          | Why it's wrong                                                                                                                              |
|----------------------------|------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Singular collection name   | `/product`                                     | Collections should be plural nouns: `/products`.                                                                                            |
| Verbs in URIs              | `addProduct`, `removeProduct`, `modifyProduct` | The HTTP method is the verb; URIs should name resources only.                                                                               |
| Wrong method for create    | `PUT …/addProduct`                             | Creating a resource whose ID the server assigns is `POST` on the collection. `PUT` is idempotent replace at a known URI.                    |
| Wrong method for update    | `POST …/modifyProduct`                         | Updating a known resource is `PUT` (full replace) or `PATCH` (partial) on that resource's URI.                                              |
| No ID on delete and update | `removeProduct`, `modifyProduct`               | Which product? The resource must be identified in the path: `/products/{id}`.                                                               |
| Category as a path segment | `/product/electronics`                         | Clashes with `/product/{id}` (is `electronics` an ID?). Filtering a collection should use a query parameter, or a sub-resource of category. |
| Mixed naming style         | camelCase action names                         | Use lower-case, hyphenated nouns consistently.                                                                                              |

**Revised API:**

| Action                        | Method             | URI                                                                                    |
|-------------------------------|--------------------|----------------------------------------------------------------------------------------|
| Retrieve all products         | `GET`              | `/api/v1/products`                                                                     |
| Retrieve a product by ID      | `GET`              | `/api/v1/products/456`                                                                 |
| Create a new product          | `POST`             | `/api/v1/products`                                                                     |
| Delete a product              | `DELETE`           | `/api/v1/products/456`                                                                 |
| Update a product              | `PUT` (or `PATCH`) | `/api/v1/products/456`                                                                 |
| Retrieve products by category | `GET`              | `/api/v1/products?category=electronics` (or `/api/v1/categories/electronics/products`) |

Justification: resource-oriented, plural nouns; HTTP methods carry the meaning with their correct semantics (safe `GET`, idempotent `PUT`/`DELETE`, non-idempotent `POST`); each resource has one URI; filtering uses query parameters; versioning (`/v1`) is kept. Responses should use proper status codes (`201 Created` with `Location`, `204 No Content`, `404 Not Found`). That is Level 2 of the Richardson Maturity Model.

### Question 2.b [10 Marks]

Your organisation is implementing HATEOAS (Hypermedia as the Engine f Application State) in its RESTful APIs to improve discoverability and navigation.

Design a HATEOAS-compliant JSON representation for a shipment resource, which has a relationship with an order and includes the following attributes:

- `shipmentId`
- `orderID`
- `trackingNumber`
- `carrierName`
- `status` (e.g. "In Transit", "Delivered")

The API should support GET by ID and DELETE operations for both the shipment and the associated order. Provide a sample JSON response that follows HATEOAS principles, along with an explanation of how the embedded links enable API consumers to navigate the related resources.

### Answer 2.b

`GET /api/v1/shipments/789`

```json
{
  "shipmentId": 789,
  "orderID": 1001,
  "trackingNumber": "1Z999AA10123456784",
  "carrierName": "DHL Express",
  "status": "In Transit",
  "_links": {
    "self": {
      "href": "https://api.example.com/api/v1/shipments/789",
      "method": "GET"
    },
    "delete-shipment": {
      "href": "https://api.example.com/api/v1/shipments/789",
      "method": "DELETE"
    },
    "order": {
      "href": "https://api.example.com/api/v1/orders/1001",
      "method": "GET"
    },
    "delete-order": {
      "href": "https://api.example.com/api/v1/orders/1001",
      "method": "DELETE"
    },
    "all-shipments-for-order": {
      "href": "https://api.example.com/api/v1/orders/1001/shipments",
      "method": "GET"
    }
  }
}
```

**How the links let consumers navigate:**

- **`self`** is the canonical URI of this shipment, used to refresh it or to bookmark it.
- **`delete-shipment`** tells the client the shipment can be deleted and exactly how. If the shipment were already "Delivered", the server would leave this link out, so the client learns what is allowed **from the response** rather than hard-coding business rules.
- **`order`** and **`delete-order`** link the related order resource, so the client follows the relationship without building the URL from `orderID` itself.
- The client only needs the entry-point URI; the server can change URI structures without breaking clients that follow links by their **relation names** (`rel`). This is the "Hypermedia As The Engine Of Application State" constraint, and Level 3 of the Richardson Maturity Model.
- The format follows HAL (`_links`, as Spring HATEOAS produces with `EntityModel` and `linkTo(methodOn(...))`).

### Question 2.c [4 Marks]

Briefly describe the Richardson Maturity Model (RMM) and its four levels. How does it help evaluate the maturity or RESTful APIs?

### Answer 2.c

The **Richardson Maturity Model** (Leonard Richardson, popularised by Martin Fowler) grades how fully an HTTP API uses the elements of REST, in four levels:

| Level | Name                          | Description                                                                                                                                 | Example                                                     |
|-------|-------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| **0** | The swamp of POX              | One URI, one method (usually `POST`), with the operation in the body: HTTP used only as a transport (RPC, SOAP-style).                      | `POST /appointmentService` with `<getAppointmentRequest…/>` |
| **1** | Resources                     | Individual resources have their own URIs, but one method is still used for everything.                                                      | `POST /appointments/1234` to read                           |
| **2** | HTTP verbs                    | Resources plus the proper HTTP methods (`GET`, `POST`, `PUT`, `DELETE`) and status codes (`201`, `404`, `409`). Most "REST" APIs stop here. | `GET /appointments/1234` → `200 OK`                         |
| **3** | Hypermedia controls (HATEOAS) | Responses include links telling the client what it can do next.                                                                             | Response with `_links` to `cancel`, `patient`               |

**How it helps evaluate maturity:** it gives a simple, shared yardstick to assess an API and to plan improvements step by step. Each level adds a REST constraint that brings benefits: level 1 manages complexity by splitting into resources; level 2 adds standard, cacheable, safe and idempotent semantics; level 3 adds discoverability and decoupling of clients from URI structures. It doesn't measure security, performance or documentation quality, and level 3 isn't always necessary.

## Question 3 [20 Marks]

### Question 3.a [8 Marks]

In the Spring Framework, `@Autowired` was commonly used for dependency injection, but recent best practices discourage its use in field injection.

1. Explain why field injection using `@Autowired` is discouraged in modern Spring applications.
2. Provide an alternative approach to inject dependencies into a Spring component without using `@Autowired` at the field level.
3. Modify the following `UserService` class to use the recommended approach instead of `@Autowired` field Injection.

**Listing 1**

```java
@Service
public class UserService {

    @Autowired
    private UserRepository userRepository;

    public List<User> getAllUsers() {
        return userRepository.findAll();
    }
}
```

### Answer 3.a

**1. Why field injection with `@Autowired` is discouraged:**

- **Hidden dependencies:** they aren't visible in the constructor or public API, so it's easy to add too many and miss that the class breaks the single-responsibility principle.
- **No immutability:** fields can't be `final`, since Spring sets them by reflection after construction.
- **Null risk:** an object created with `new` (in a test, or outside Spring) has `null` dependencies, leading to `NullPointerException`s at run time instead of failing at start-up.
- **Hard to unit test:** private fields need reflection, Mockito's `@InjectMocks` or the Spring container to set; you can't just pass mocks in.
- **Ties the class to Spring:** it can't be used without a DI container.

**2. Alternative:** **constructor injection** (dependencies as constructor parameters stored in `final` fields). Since Spring 4.3 a class with a single constructor needs no `@Autowired` at all. Setter injection is an option for genuinely optional dependencies. Lombok's `@RequiredArgsConstructor` can generate the constructor.

**3. Modified `UserService`:**

```java
@Service
public class UserService {

    private final UserRepository userRepository;   // immutable, never null

    // Single constructor: Spring injects UserRepository automatically
    public UserService(UserRepository userRepository) {
        this.userRepository = userRepository;
    }

    public List<User> getAllUsers() {
        return userRepository.findAll();
    }
}
```

In a unit test: `new UserService(mock(UserRepository.class))`, with no Spring context needed.

### Question 3.b [6 Marks]

Describe the key conceptual mismatches between relational databases and object-oriented programming languages like Java. Focus on how relational databases use tables, primary keys and foreign keys whereas OOP relies on objects, inheritance and collections. Explain one major issue that arises when persisting Java objects with inheritance into a relational database with the use of an example. Finally, provide an example of a Java framework that helps bridge this mismatch and briefly describe how it addresses these challenges.

### Answer 3.b

**Key conceptual mismatches (object-relational impedance mismatch):**

| OOP (Java)                                                       | Relational database                                                  | Mismatch                                                                                                 |
|------------------------------------------------------------------|----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| Objects with identity (memory reference) and equality (`equals`) | Rows identified by primary key values                                | Must map one row to one object; choose key generation.                                                   |
| Object references between objects                                | Foreign key columns                                                  | References are directional and live on either side; FKs are on the "many" side and joins work both ways. |
| Collections (`List`, `Set`, `Map`)                               | No collections: child rows with FKs, or join tables for many-to-many | Ordering, duplicates and indexes of collections must be mapped explicitly.                               |
| Inheritance and polymorphism                                     | No inheritance: flat tables                                          | Hierarchies must be mapped with a strategy.                                                              |
| Encapsulation and behaviour (methods)                            | Data only, public columns                                            | Business logic isn't stored.                                                                             |
| Graph navigation (`a.getB().getC()`)                             | Set-based queries with joins                                         | Lazy navigation causes the N+1 select problem.                                                           |
| Rich types, value objects                                        | Scalar SQL types                                                     | Value objects (e.g. `Address`) must be embedded or put in their own table.                               |

**Major issue: inheritance, with an example.** Take `Vehicle` (`id`, `make`) with subclasses `Car` (`numDoors`) and `Truck` (`payload`). A query for "all vehicles" should return both kinds polymorphically, but a table has fixed columns. Options:

- **Single table:** `vehicle(id, make, num_doors, payload, vehicle_type)`. Simple and fast, but `num_doors` is null for trucks, so `NOT NULL` can't be enforced.
- **Joined:** `vehicle`, `car`, `truck` tables joined on `id`. Normalised, but every load needs joins.
- **Table per class:** `car` and `truck` each with all columns. Polymorphic queries need `UNION`.

None is perfect; each trades performance against normalisation and integrity.

**A framework that bridges it: JPA with Hibernate** (used through Spring Data JPA). It is an **ORM** (object-relational mapper): annotations (`@Entity`, `@Id`, `@OneToMany`, `@ManyToMany`, `@Embedded`, `@Inheritance(strategy = …)`) describe how classes map to tables. Hibernate generates the SQL, maintains one object per row in the persistence context, handles lazy and eager loading, cascades, dirty checking and inheritance strategies, so developers work with objects while it handles the tables.

### Question 3.c [6 Marks]

Describe the concept of JPA derived queries and explain how they are used in Spring Data JPA. Provide an example of a derived query method, using a custom entity of your choice and explain how the method translates into a database query. Discuss at least two advantages and two limitations of using derived queries in JPA compared with custom JPQL or native queries.

### Answer 3.c

**Derived queries** in Spring Data JPA are repository methods whose **query is derived from the method name**. You declare the method in an interface that extends `JpaRepository`; at start-up Spring parses the name (`find…By`, `count…By`, `exists…By`, `delete…By` followed by property names and keywords such as `And`, `Or`, `Between`, `LessThan`, `After`, `Like`, `Containing`, `In`, `IsNull`, `OrderBy`) and generates the JPQL query. It is validated against the entity when the application starts.

**Example entity and repository:**

```java
@Entity
public class Book {
    @Id @GeneratedValue
    private Long id;
    private String title;
    private String author;
    private int publicationYear;
    private BigDecimal price;
}

public interface BookRepository extends JpaRepository<Book, Long> {
    List<Book> findByAuthorAndPublicationYearGreaterThanOrderByTitleAsc(String author, int year);
}
```

Translates to:

```sql
SELECT b FROM Book b
WHERE b.author = ?1 AND b.publicationYear > ?2
ORDER BY b.title ASC
-- Hibernate then issues SQL such as:
-- select ... from book b where b.author=? and b.publication_year>? order by b.title asc
```

**Advantages:**

1. **No boilerplate:** no JPQL, SQL or implementation class to write, so development is quick.
2. **Checked at start-up and type-safe:** a misspelt property or wrong parameter type fails when the application starts, not when the query first runs.
3. Database-independent and readable for simple queries.

**Limitations:**

1. **Unwieldy names** for complex conditions (`findByStatusAndCreatedAfterAndCustomerRegionInOrderByTotalDesc`), which hurts readability.
2. **Limited expressiveness:** no complex joins, sub-queries, aggregates (`SUM`, `GROUP BY`), database-specific functions or truly dynamic criteria. For those you need `@Query` with JPQL or native SQL, Specifications/Criteria API, or Querydsl. Native queries can also use database-specific optimisations.

## Question 4 [20 Marks]

### Question 4.a [10 Marks]

Spring Cloud Gateway is an essential component in microservices architecture, providing a centralised entry point for managing requests to various services.

1. Discuss the role of an API Gateway in a microservices architecture in relation to at least three cross-cutting concerns.
2. Explain the process of route mapping in Spring Cloud Gateway and justify its importance.
3. Construct an example that illustrates how the `@Bean` annotation and the `RouteLocatorBuilder` are utilized to define custom routes in Spring cloud Gateway.
4. Design a custom routing configuration that meets the following criteria
   - Matches requests for `/bank/accounts/**`
   - Re-writes the incoming path to `/accounts/**`
   - Adds a custom response header `X-Request-ID`
   - Forwards the request to a load-balanced `ACCOUNTS` service registered in Eureka
5. Critically assess the benefits and limitations of using an API Gateway as a single entry point for microservices in relation to scalability and reliability.

### Answer 4.a

**1. API Gateway and cross-cutting concerns.** An API Gateway is the **single entry point** between external clients and the microservices: it receives every request, applies common policies, and routes it to the right service. Cross-cutting concerns it centralises:

| Concern                             | What the gateway does                                                                                                          |
|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| **Security**                        | Authenticates requests (validates OAuth2/JWT tokens), enforces authorisation, terminates TLS, so each service doesn't need to. |
| **Routing and load balancing**      | Maps external paths to internal services and balances across instances via service discovery.                                  |
| **Logging, monitoring, tracing**    | Adds correlation IDs, logs every request, collects metrics.                                                                    |
| **Rate limiting and throttling**    | Protects services from overload and abuse (e.g. Redis rate limiter).                                                           |
| **Resilience**                      | Timeouts, retries and circuit breakers with fallbacks per route.                                                               |
| **Request/response transformation** | Rewrites paths, adds or removes headers, aggregates responses, protocol translation.                                           |

**2. Route mapping in Spring Cloud Gateway.** A **route** has an ID, a destination **URI**, **predicates** (conditions on the request: path, host, method, header, query) and **filters** (changes to the request or response). When a request arrives, the gateway's handler mapping finds the first route whose predicates match, runs its filter chain (pre-filters), forwards to the URI (`lb://SERVICE` resolves through Eureka with load balancing), then runs post-filters on the response. It matters because it decouples the public API from internal service locations and structure: services can move, split or be versioned without clients noticing, and policies are applied per route.

**3. `@Bean` with `RouteLocatorBuilder`:**

```java
@SpringBootApplication
public class GatewayServerApplication {
    public static void main(String[] args) {
        SpringApplication.run(GatewayServerApplication.class, args);
    }

    @Bean   // Spring registers the returned RouteLocator with the gateway
    public RouteLocator tusBankRoutes(RouteLocatorBuilder builder) {
        return builder.routes()
            .route("cards-route", r -> r
                .path("/bank/cards/**")                         // predicate
                .filters(f -> f.rewritePath("/bank/cards/(?<segment>.*)", "/cards/${segment}"))
                .uri("lb://CARDS"))                              // destination
            .route("loans-route", r -> r
                .path("/bank/loans/**")
                .filters(f -> f.stripPrefix(1))
                .uri("lb://LOANS"))
            .build();
    }
}
```

**4. Custom routing configuration for the accounts service:**

```java
@Bean
public RouteLocator accountsRoute(RouteLocatorBuilder builder) {
    return builder.routes()
        .route("accounts-route", r -> r
            .path("/bank/accounts/**")                                      // matches /bank/accounts/**
            .filters(f -> f
                .rewritePath("/bank/accounts/(?<segment>.*)", "/accounts/${segment}") // → /accounts/**
                .addResponseHeader("X-Request-ID", UUID.randomUUID().toString()))     // custom response header
            .uri("lb://ACCOUNTS"))                                          // load-balanced via Eureka
        .build();
}
```

(For a unique ID per request rather than per route build, a small custom `GlobalFilter` would generate the UUID on each exchange.) The equivalent YAML:

```yaml
spring:
  cloud:
    gateway:
      routes:
        - id: accounts-route
          uri: lb://ACCOUNTS
          predicates:
            - Path=/bank/accounts/**
          filters:
            - RewritePath=/bank/accounts/(?<segment>.*), /accounts/${segment}
            - AddResponseHeader=X-Request-ID, ${random.uuid}
```

**5. Benefits and limitations of a single entry point:**

|             | Benefits                                                                                                                                                                   | Limitations                                                                                                                                                                                                                           |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Scalability | Services scale independently behind it; the gateway load-balances across instances; rate limiting protects them; it is stateless, so it can itself be scaled horizontally. | Every request passes through it, so it can become a **bottleneck**; it adds a network hop and latency; it must be scaled ahead of the busiest service.                                                                                |
| Reliability | Central resilience (timeouts, circuit breakers, fallbacks) and health-aware routing; clients don't depend on individual service locations.                                 | It is a potential **single point of failure**, so it needs multiple instances behind a load balancer across zones. A misconfiguration affects every service. Too much logic in it creates a "gateway monolith" that's hard to change. |

### Question 4.b [10 Marks]

Modern distributed systems are prone to various types of failures, requiring the implementation of resiliency patterns to maintain system stability and reliability.

1. Analyse the common failure scenarios in distributed systems and evaluate their impact on system performance.
2. Compare and contrast the Circuit breaker, Fallback and Bulkhead patterns, explaining how each pattern migrates failure in microservices using the headings: - How it works, Failure Scenario it mitigates, Key Differences
3. Critically assess the trade-offs of using rate-limiting in a distributed system, particularly in relation to user experience and system availability.

### Answer 4.b

**1. Common failure scenarios and their impact:**

| Failure                                                         | Impact                                                                                                                                                  |
|-----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| Service crash or instance down                                  | Requests fail with connection errors; reduced capacity.                                                                                                 |
| Slow responses (degraded performance, GC pauses, overloaded DB) | The worst case: callers' threads block waiting, thread pools fill, and latency spreads upstream into cascading failures. Harder to detect than a crash. |
| Network problems (latency, packet loss, partitions)             | Timeouts and partial failures; inconsistent data views.                                                                                                 |
| Resource exhaustion (threads, connections, memory)              | The service stops serving all requests, not just the failing ones.                                                                                      |
| Dependency failure (database, third-party API)                  | Errors propagate to every service relying on it.                                                                                                        |
| Traffic spikes / overload                                       | Saturation, rising latency, then failure.                                                                                                               |
| Cascading failure                                               | One failing service brings down its callers and so on, until the whole system is unavailable.                                                           |

Overall impact on performance: higher latency, lower throughput, wasted resources on doomed requests, and loss of availability far beyond the original fault.

**2. Circuit breaker, Fallback and Bulkhead:**

|                                   | Circuit breaker                                                                                                                                                                                                                                           | Fallback                                                                                                                                                   | Bulkhead                                                                                                                                                                        |
|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **How it works**                  | Wraps calls to a dependency and tracks failures and slow calls. Closed → passes calls; past a failure-rate threshold → **open**, calls fail fast without contacting the service; after a wait → **half-open**, trial calls decide whether to close again. | When a call fails (error, timeout, open circuit), an alternative path runs instead: cached data, a default value, a reduced response, or a queued request. | Partitions resources (separate thread pools or semaphores with limits) per dependency, like the watertight compartments of a ship, so one dependency can't consume all of them. |
| **Failure scenario it mitigates** | A dependency that is down or consistently slow: stops repeated wasted calls and gives it time to recover; prevents cascading failure.                                                                                                                     | Any failed call: the user still gets a useful (degraded) response instead of an error.                                                                     | One slow dependency exhausting the shared thread pool and blocking calls to healthy dependencies.                                                                               |
| **Key differences**               | Decides **whether** to call at all, based on recent history.                                                                                                                                                                                              | Decides **what to return** when a call doesn't succeed; usually used together with a circuit breaker.                                                      | Limits **how many** concurrent calls each dependency can use; isolation, not detection.                                                                                         |

(Resilience4j provides all three: `@CircuitBreaker(name, fallbackMethod)`, `@Bulkhead`, plus `@Retry`, `@TimeLimiter`, `@RateLimiter`.)

**3. Trade-offs of rate limiting:**

- **System availability (benefits):** protects services from overload, traffic spikes and abuse (DDoS, runaway clients); keeps latency predictable for everyone; enforces fair use between clients or tenants; controls the cost of autoscaling and paid downstream APIs.
- **User experience (costs):** legitimate users can be rejected with `429 Too Many Requests` during real peaks (a sale, exam results day), which is frustrating and can lose revenue. Limits set too low waste capacity; too high and they don't protect.
- **Design trade-offs:** global versus per-user/per-IP limits (per-IP penalises users behind shared NAT); fixed window versus token bucket (bursts); distributed limiters need shared state (Redis), which adds latency and is itself a dependency. Good practice: return `Retry-After` headers, give priority tiers to critical traffic, combine with autoscaling and queueing, and monitor and tune the limits.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
