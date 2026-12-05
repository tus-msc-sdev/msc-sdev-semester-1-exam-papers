# SFTW09053-29420 Microservices Architecture: Summer Examinations 2025/2026: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Sep 25, 2026 - 12:45           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202025-2026%20Sem%202/Summer/SFTW09053-29420%20-%20Microservices%20Architecture-JoW-qnZ.pdf>
[p-link]: <../pdf/2025-2026-microservices-architecture-sftw09053-paper.pdf>
[q-link]: <2025-2026-microservices-architecture-sftw09053-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-microservices-architecture-sftw09053-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

You are tasked with designing a HTTP-based API for a pet kennel management system. The system manages pets, owners, kennel stays, and services (such as feeding and grooming).

Task:

For each of the operations listed below, specify:

- The HTTP method
- The complete URL path

Do not include request bodies, response bodies or explanations. Assume the base path is `/api/v1`.

Your design must reflect good API design principles and comply with Level 2 of the Richardson Maturity Model.

1. Retrieve all pets
2. Retrieve a single pet
3. Create a new pet
4. Update an existing pet
5. Delete a pet
6. Retrieve all pets belonging to a specific owner
7. Create a kennel stay for a pet
8. Retrieve all kennel stays for a pet
9. Add a service to a kennel stay
10. Retrieve all services associated with a kennel stay

### Answer 1.a

| #   | Operation                                           | Method   | URL path                          |
|-----|-----------------------------------------------------|----------|-----------------------------------|
| 1   | Retrieve all pets                                   | `GET`    | `/api/v1/pets`                    |
| 2   | Retrieve a single pet                               | `GET`    | `/api/v1/pets/{petId}`            |
| 3   | Create a new pet                                    | `POST`   | `/api/v1/pets`                    |
| 4   | Update an existing pet                              | `PUT`    | `/api/v1/pets/{petId}`            |
| 5   | Delete a pet                                        | `DELETE` | `/api/v1/pets/{petId}`            |
| 6   | Retrieve all pets belonging to a specific owner     | `GET`    | `/api/v1/owners/{ownerId}/pets`   |
| 7   | Create a kennel stay for a pet                      | `POST`   | `/api/v1/pets/{petId}/stays`      |
| 8   | Retrieve all kennel stays for a pet                 | `GET`    | `/api/v1/pets/{petId}/stays`      |
| 9   | Add a service to a kennel stay                      | `POST`   | `/api/v1/stays/{stayId}/services` |
| 10  | Retrieve all services associated with a kennel stay | `GET`    | `/api/v1/stays/{stayId}/services` |

### Question 1.b [5 Marks]

You are developing a Spring Boot REST API using Spring Data JPA.

Consider the following repository method in Listing 1.

**Listing 1**

```java
List<Task> findByPriorityAndTargetDateBeforeOrderByTargetDateAsc(
    int priority,
    LocalDate targetDate);
```

Describe the approach being used by Spring Data JPA. In your answer:

- Describe how the framework interprets the method signature
- Identify one advantage and one limitation of the approach used in this example
- Suggest one alternative approach

### Answer 1.b

The method uses **Spring Data JPA derived queries** (query derivation from the method name). There is no implementation: at start-up Spring creates a proxy for the repository interface and builds the query by parsing the method name.

**How the framework reads the signature:**

| Part of the name       | Meaning                                                              |
|------------------------|----------------------------------------------------------------------|
| `find…By`              | A select query returning entities (`List<Task>` means many results). |
| `Priority`             | `WHERE priority = ?1`, bound to the first parameter `int priority`.  |
| `And`                  | Combine conditions with `AND`.                                       |
| `TargetDateBefore`     | `targetDate < ?2`, bound to `LocalDate targetDate`.                  |
| `OrderByTargetDateAsc` | `ORDER BY targetDate ASC`.                                           |

The generated JPQL is roughly:

```sql
SELECT t FROM Task t
WHERE t.priority = ?1 AND t.targetDate < ?2
ORDER BY t.targetDate ASC
```

Property names are checked against the `Task` entity when the application starts, so a typo fails fast at start-up rather than at run time.

- **Advantage:** no query code to write or maintain. It's type-safe against the entity and readable for simple queries.
- **Limitation:** names become long and unreadable as conditions grow (as here), and you can't express joins with complex conditions, aggregates, sub-queries or dynamic optional filters.
- **Alternative:** a `@Query` annotation with JPQL (or native SQL), with a shorter method name:

```java
@Query("SELECT t FROM Task t WHERE t.priority = :p AND t.targetDate < :d ORDER BY t.targetDate")
List<Task> findUrgent(@Param("p") int priority, @Param("d") LocalDate date);
```

The Criteria API / JPA Specifications or Querydsl are other options for dynamic queries.

### Question 1.c [5 Marks]

A controller exposes the following endpoint:

**Listing 2**

```text
GET /tasks/urgent
```

The controller calls the repository method in Listing 1 directly. Critically evaluate this design.

In your answer, consider:

- Architectural issues that may arise from this interaction between the layers
- The impact on maintainability if the business rules associated with the endpoint change.

### Answer 1.c

Calling the repository straight from the controller skips the **service layer** of the layered (controller → service → repository) architecture.

**Architectural issues:**

- **Business rules leak into the controller.** What "urgent" means (priority 1? due within 3 days?) has to be decided somewhere. If the controller computes the priority and date and calls the repository, it mixes HTTP handling with business logic, breaking separation of concerns and the single-responsibility principle.
- **Tight coupling to persistence.** The web layer depends directly on JPA and on the exact repository method, so the API is tied to the data model; entities may be returned straight to clients, exposing the internal schema.
- **No home for transactions, validation, security checks or combining several repositories.** These belong in a `@Service`.
- **Harder to test.** Testing the "urgent" rule needs the web layer or a database, rather than a plain unit test of a service.
- **No reuse.** Another endpoint, a scheduled job or a message listener that needs "urgent tasks" must duplicate the logic.

**Impact on maintainability if the rules change:** if "urgent" changes (say, to also include overdue tasks of any priority), the change has to be made in every controller that uses the rule, and possibly the repository method name changes too, so the controller changes again. With a `TaskService.getUrgentTasks()` method, the rule lives in one place; the controller and its API contract stay the same, and only the service (and perhaps the query) changes.

```java
@RestController
@RequestMapping("/tasks")
public class TaskController {
    private final TaskService taskService;
    public TaskController(TaskService taskService) { this.taskService = taskService; }

    @GetMapping("/urgent")
    public List<TaskDto> urgent() { return taskService.getUrgentTasks(); }
}

@Service
public class TaskService {
    private final TaskRepository repo;
    public TaskService(TaskRepository repo) { this.repo = repo; }

    public List<TaskDto> getUrgentTasks() {               // business rule in one place
        return repo.findByPriorityAndTargetDateBeforeOrderByTargetDateAsc(
                1, LocalDate.now().plusDays(3))
            .stream().map(TaskDto::from).toList();
    }
}
```

## Question 2 [20 Marks]

### Question 2.a [8 Marks]

You are designing a microservice for a digital marketplace using Spring Data JPA and a relational database. The domain model is designed using object-oriented principles:

- A `Customer` has an `ArrayList<Order>`
- An `Order` has an `ArrayList<OrderItem>`
- Each `OrderItem` refers to a `Product`
- `Product` is an abstract class
  - `PhysicalProduct` extends `Product` and has weight and shipping dimensions.
  - `DigitalProduct` extends `Product` and has `downloadUrl` and `fileSize`
- Each `Order` contains a value object `Address`
- A `Customer` can retrieve their full order history through navigation of the object graph – See Listing 3.

In Java

**Listing 3**

```java
customer.getOrders().get(0).getOrderItems().get(2).getProduct();
```

Outline why this object-oriented model does not map cleanly to a relational database schema. Your answer must address:

- Object references vs. foreign keys
- Object identity vs. primary keys
- Object graphs vs. joins
- Lifecycle differences between objects and rows

### Answer 2.a

This is the **object-relational impedance mismatch**: objects and relational tables model data in fundamentally different ways.

| Aspect                         | Object model (Java)                                                                                                                                                                   | Relational model                                                                                                                                 | Why it doesn't map cleanly                                                                                                                                                                                                         |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **References vs foreign keys** | An `Order` holds a direct memory reference to its `Address` and a list of `OrderItem`s; an `OrderItem` references a `Product`. Navigation is one-way unless you add a back reference. | Relationships are foreign key columns, and always on the "many" side (`order_item.order_id`). Navigation works in both directions through joins. | The direction and location of the link differ: `Customer` holds `List<Order>`, but the table has `orders.customer_id`. The ORM must translate between them.                                                                        |
| **Identity vs primary keys**   | Identity is the object's memory address (`==`), and equality is `equals()`. Two copies of the same row can be two different objects.                                                  | Identity is the primary key value.                                                                                                               | The ORM must make sure one row maps to one object per session (persistence context), choose key generation, and keep `equals`/`hashCode` consistent with the key.                                                                  |
| **Object graphs vs joins**     | `customer.getOrders().get(0).getOrderItems().get(2).getProduct()` walks a graph in memory, one hop at a time.                                                                         | Data is fetched with set-based SQL `JOIN`s across `customer`, `orders`, `order_item` and `product`.                                              | Walking the graph lazily causes the **N+1 select problem**; loading it eagerly loads too much. Neither matches what a single join would do.                                                                                        |
| **Lifecycle**                  | Objects are created with `new`, live in memory and are garbage collected when unreachable.                                                                                            | Rows are inserted, updated and deleted explicitly, inside transactions, and persist until deleted.                                               | Removing an `OrderItem` from a list doesn't delete its row unless cascade/orphan removal is configured. Objects can be new, managed, detached or removed, and the ORM must synchronise their state with rows at flush/commit time. |

Inheritance (`Product` → `PhysicalProduct`, `DigitalProduct`) and value objects (`Address`) are further mismatches, covered in Answers 2.c and 2.d.

### Question 2.b [4 Marks]

With reference to the domain model in Q.2 (a), the model contains `ArrayList<Order>` and `ArrayList<OrderItem>`. Discuss the additional complications that collections introduce when storing this data in relational tables. Consider ordering, indexing, duplicates, and how collections are represented.

### Answer 2.b

Relational tables have no concept of a collection; a list has to become **rows in a child table** linked by a foreign key (or a join table for many-to-many).

- **Representation:** `Customer.orders` becomes rows in `orders` with `customer_id`; `Order.orderItems` becomes rows in `order_item` with `order_id`. The ORM has to rebuild the `ArrayList` from these rows on load.
- **Ordering:** an `ArrayList` has a defined order, but SQL rows have none unless you `ORDER BY`. To keep list order you need an extra index column (`@OrderColumn`, e.g. `item_index`) or sort by a field (`@OrderBy("createdAt")`), and inserting in the middle of a list means updating the index of every later row.
- **Indexing:** `get(2)` means "third element"; in the database that's a position column or an offset query. Database indexes are also needed on the foreign key (`order_id`) so loading a collection is fast.
- **Duplicates:** a `List` allows the same object twice, but a table with a primary key or unique constraint doesn't, and a join table without its own key can't distinguish two identical rows. A `Set` matches tables more naturally.
- **Loading and changes:** large collections must be fetched lazily, and the ORM must track additions and removals (dirty checking) to issue the right `INSERT`s and `DELETE`s. Removing an item from the list must delete or orphan its row.

### Question 2.c [4 Marks]

With reference to the domain model in Q.2 (a), the model contains an inheritance hierarchy (`Product`, `PhysicalProduct`, `DigitalProduct`). Discuss why inheritance does not naturally correspond to relational schemas. Suggest at least two possible mapping approaches and their trade-offs.

### Answer 2.c

Relational schemas have **no inheritance**: a table has one fixed set of columns, and there's no "is-a" relationship or polymorphic query. A `List<Product>` can hold both `PhysicalProduct` and `DigitalProduct` objects, but a table can't hold rows of different shapes. JPA offers three mapping strategies (`@Inheritance(strategy = …)`):

| Strategy                                         | Tables                                                                                                                                         | Advantages                                                                     | Disadvantages                                                                                                                          |
|--------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **Single table** (`SINGLE_TABLE`, the default)   | One `product` table with all columns of all subclasses plus a discriminator column (`product_type`).                                           | Fastest: polymorphic queries need no joins; simple schema.                     | Subclass columns must be nullable, so `NOT NULL` can't be enforced on `weight` or `download_url`. Wide, sparse table; less normalised. |
| **Joined** (`JOINED`)                            | `product` holds the common columns; `physical_product` and `digital_product` hold their own columns with a PK that is also an FK to `product`. | Normalised, no null columns, constraints enforceable; matches the class model. | Every load needs a join; polymorphic queries join every subclass table. Slower with deep hierarchies.                                  |
| **Table per concrete class** (`TABLE_PER_CLASS`) | Separate full tables `physical_product` and `digital_product`, each repeating the common columns. No `product` table.                          | Simple, fast queries on one subclass; constraints enforceable.                 | Polymorphic queries need `UNION`s; common columns are duplicated; IDs must be unique across tables; FKs to "a product" are hard.       |

`@MappedSuperclass` is a further option when `Product` is never queried polymorphically: its fields are just copied into each subclass's table.

### Question 2.d [4 Marks]

Draw a possible relational table structure for the domain model outlined in Q.2 (a).

Your answer should include:

- Identify table names
- Show primary keys
- Show foreign keys
- Show how inheritance could be represented
- Show how the `Address` object might be stored.

### Answer 2.d

Using the **joined** strategy for the products and an **embedded** `Address`:

```mermaid
erDiagram
    CUSTOMER {
        bigint customer_id PK
        varchar name
        varchar email
    }
    ORDERS {
        bigint order_id PK
        bigint customer_id FK
        timestamp order_date
        varchar ship_street
        varchar ship_city
        varchar ship_county
        varchar ship_postcode
    }
    ORDER_ITEM {
        bigint order_item_id PK
        bigint order_id FK
        bigint product_id FK
        int quantity
        decimal unit_price
        int item_index
    }
    PRODUCT {
        bigint product_id PK
        varchar name
        decimal price
        varchar product_type
    }
    PHYSICAL_PRODUCT {
        bigint product_id PK, FK
        decimal weight
        decimal length
        decimal width
        decimal height
    }
    DIGITAL_PRODUCT {
        bigint product_id PK, FK
        varchar download_url
        bigint file_size
    }
    CUSTOMER ||--o{ ORDERS : places
    ORDERS ||--|{ ORDER_ITEM : contains
    PRODUCT ||--o{ ORDER_ITEM : "ordered as"
    PRODUCT ||--o| PHYSICAL_PRODUCT : "is a"
    PRODUCT ||--o| DIGITAL_PRODUCT : "is a"
```

- **Tables:** `customer`, `orders` (not `order`, a reserved word), `order_item`, `product`, `physical_product`, `digital_product`.
- **Primary keys:** a surrogate `*_id` on each table; the subclass tables reuse `product_id`.
- **Foreign keys:** `orders.customer_id`, `order_item.order_id`, `order_item.product_id`, and `physical_product.product_id` / `digital_product.product_id` → `product`.
- **Inheritance:** joined strategy. `product_type` is an optional discriminator; with single table, all the subclass columns would sit in `product` instead.
- **Address:** a value object with no identity of its own, so it is **embedded** (`@Embeddable` / `@Embedded`) as `ship_*` columns in `orders`. If addresses were shared or needed history, a separate `address` table with an FK would be the alternative.
- `item_index` keeps the `ArrayList` order (`@OrderColumn`).

## Question 3 [20 Marks]

### Question 3.a [5 Marks]

You are developing a Spring Boot microservice for a payment system. The application contains the following classes:

- `PaymentController`
- `PaymentService`
- `PaymentRepository`
- `PaymentGateway` (used to communicate with an external payment provider)

Initially the code in the `PaymentService` is written as shown in Listing 4.

**Listing 4**

```java
public class PaymentService {

    private PaymentRepository repository = new PaymentRepository();
    private PaymentGateway gateway = new PaymentGateway();

    public void processPayment(Payment payment) {
        gateway.charge(payment);
        repository.save(payment);
    }
}
```

With reference to the example above:

1. Explain why the `PaymentService` class is tightly coupled.
2. Discuss the consequences of tight coupling in terms of:
   - Maintainability
   - Testability
   - Flexibility

### Answer 3.a

**1. Why `PaymentService` is tightly coupled.** It creates its own dependencies with `new PaymentRepository()` and `new PaymentGateway()`:

- It depends on **concrete classes**, not abstractions (interfaces).
- It **controls their creation and lifetime**, so it must know how to construct them, and every `PaymentService` gets its own instances.
- Nothing outside the class can supply a different implementation.

**2. Consequences:**

| Concern             | Consequence                                                                                                                                                                                                                                                         |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Maintainability** | A change to how the repository or gateway is constructed (constructor arguments, configuration, credentials) forces a change to `PaymentService`. The effects of change ripple between classes.                                                                     |
| **Testability**     | `processPayment` can't be unit tested in isolation: every test calls the **real** external payment provider (charging money, needing network access) and the real database. You can't substitute a mock or stub, so tests are slow, fragile and potentially costly. |
| **Flexibility**     | You can't switch to a different provider (Stripe vs PayPal), use a sandbox gateway in test, or a different repository, without editing and recompiling the class. Configuration per environment is impossible.                                                      |

### Question 3.b [5 Marks]

With reference to the example in Q.3 (a), redesign the classes in outline form to show how Spring's IoC would manage dependencies using `@Component` and `@Autowired`.

You do NOT need to write full compilable code.

Explain:

1. The role of the Spring IoC container
2. How dependency injection reduces tight coupling
3. Why this improves unit testing

### Answer 3.b

```java
public interface PaymentGateway { void charge(Payment payment); }

@Component                       // or @Service: a Spring-managed bean
public class StripePaymentGateway implements PaymentGateway {
    public void charge(Payment payment) { /* call external provider */ }
}

@Repository                      // specialisation of @Component
public interface PaymentRepository extends JpaRepository<Payment, Long> { }

@Service                         // specialisation of @Component
public class PaymentService {
    private final PaymentRepository repository;
    private final PaymentGateway gateway;

    @Autowired                   // optional with a single constructor
    public PaymentService(PaymentRepository repository, PaymentGateway gateway) {
        this.repository = repository;
        this.gateway = gateway;
    }

    public void processPayment(Payment payment) {
        gateway.charge(payment);
        repository.save(payment);
    }
}

@RestController
public class PaymentController {
    private final PaymentService service;
    @Autowired
    public PaymentController(PaymentService service) { this.service = service; }
}
```

1. **Role of the IoC container:** at start-up Spring scans for `@Component` (and `@Service`, `@Repository`, `@Controller`) classes and creates them as **beans**. It works out their dependencies, constructs them in the right order, **injects** them where `@Autowired` asks, and manages their lifecycle and scope (singleton by default). Control over object creation is inverted: the framework, not the class, creates and wires the objects.
2. **How DI reduces coupling:** `PaymentService` declares *what* it needs (a `PaymentGateway`, a `PaymentRepository`), usually as interfaces, and never *how* to create it. Implementations can be swapped through configuration (`@Primary`, `@Qualifier`, `@Profile("test")`) without changing the service.
3. **Why unit testing improves:** a test can pass mocks or stubs into the constructor (`new PaymentService(mockRepo, mockGateway)`), so `processPayment` is tested quickly and in isolation, without charging real money or needing a database. It can verify that `charge` and `save` were called, and in that order.

### Question 3.c [10 Marks]

With reference to the example in Q.3 (a):

1. Show (in outline form) how field injection would be implemented.
2. Show (in outline form) how constructor injection would be implemented.
3. Compare the two approaches in terms of
   - Visibility of dependencies
   - Immutability
   - Risk of null values
   - Ease of unit testing (outside the container)

State which approach you would recommend and justify your answer.

### Answer 3.c

**1. Field injection:**

```java
@Service
public class PaymentService {
    @Autowired
    private PaymentRepository repository;
    @Autowired
    private PaymentGateway gateway;

    public void processPayment(Payment payment) {
        gateway.charge(payment);
        repository.save(payment);
    }
}
```

**2. Constructor injection:**

```java
@Service
public class PaymentService {
    private final PaymentRepository repository;
    private final PaymentGateway gateway;

    public PaymentService(PaymentRepository repository, PaymentGateway gateway) {
        this.repository = Objects.requireNonNull(repository);
        this.gateway = Objects.requireNonNull(gateway);
    }
    // processPayment as before
}
```

**3. Comparison:**

| Criterion                              | Field injection                                                                                                                               | Constructor injection                                                                                                           |
|----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| **Visibility of dependencies**         | Hidden in private fields. The class's public API doesn't show what it needs, and it's easy to keep adding dependencies unnoticed.             | Explicit in the constructor signature. A long constructor is a visible warning that the class does too much.                    |
| **Immutability**                       | Fields can't be `final` (Spring sets them by reflection after construction).                                                                  | Fields can be `final`, so the object is fully initialised and can't be changed: safer, thread-safe.                             |
| **Risk of null values**                | The object can exist with `null` dependencies (if created with `new`, or used before injection), causing `NullPointerException`s at run time. | The object can't be created without its dependencies; missing beans fail at start-up. Circular dependencies are detected early. |
| **Unit testing outside the container** | Needs Spring, or reflection (`ReflectionTestUtils`) or Mockito's `@InjectMocks`, to set private fields.                                       | Plain Java: `new PaymentService(mockRepo, mockGateway)`. No framework needed.                                                   |

**Recommendation: constructor injection.** It makes dependencies explicit, allows immutable `final` fields, guarantees a valid object, and makes unit tests simple. It is the approach the Spring team recommends; since Spring 4.3 a single constructor doesn't even need `@Autowired`. Field injection is acceptable only in places like test classes.

## Question 4 [20 Marks]

### Question 4.a [6 Marks]

You are developing a Spring Boot microservice called Accounts Service. Service Discovery is configured with Eureka. The following Feign Client is used to call the Cards Service.

**Listing 5**

```java
@FeignClient(name="cards", fallback=CardsFallback.class)
public interface CardsFeignClient {

    @GetMapping(value="/api/cards", consumes="application/json")
    public ResponseEntity<CardsDto> fetchCardDetails(
            @RequestHeader("tusbank-correlation-id") String correlationId,
            @RequestParam String mobileNumber);
}
```

Assume multiple instances of the Cards Service are running. With reference to the interface in Listing 5:

1. Outline what a Feign Client is and how Spring creates its implementation at runtime.
2. Compare this approach with manually using `RestTemplate`
3. Discuss how Feign promotes loose coupling between microservices.

### Answer 4.a

**1. What a Feign client is.** Spring Cloud OpenFeign is a **declarative HTTP client**: you write only a Java interface annotated with `@FeignClient` and Spring MVC annotations (`@GetMapping`, `@RequestParam`, `@RequestHeader`), and Feign generates the code that makes the HTTP call. With `@EnableFeignClients` on the application, Spring scans for these interfaces at start-up and, for each one, creates a **dynamic proxy** bean that implements it. When `fetchCardDetails(...)` is called, the proxy:

1. resolves `name = "cards"` to a real instance through Eureka and the load balancer;
2. builds `GET http://<instance>/api/cards?mobileNumber=…` with the `tusbank-correlation-id` header;
3. sends it, then decodes the JSON response into `ResponseEntity<CardsDto>`;
4. on failure, calls the `CardsFallback` implementation (when a circuit breaker is enabled).

**2. Compared with `RestTemplate`:**

|                                    | Feign                                                       | `RestTemplate`                                                                                |
|------------------------------------|-------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| Code                               | Declarative: an interface only.                             | Imperative: build URL, headers, `HttpEntity`, call `exchange()`, handle the response by hand. |
| Service discovery / load balancing | Built in through the service name.                          | Needs a `@LoadBalanced` `RestTemplate` bean and the service name in the URL string.           |
| Readability / testing              | Reads like a local method call; easy to mock the interface. | More boilerplate, URLs as strings, errors only found at run time.                             |
| Fallbacks                          | `fallback` attribute.                                       | Must be coded around each call.                                                               |
| Status                             | Widely used in Spring Cloud.                                | In maintenance mode (replaced by `RestClient` / `WebClient`).                                 |

**3. How Feign promotes loose coupling:** the Accounts Service depends only on an interface describing the Cards API contract, and on a **logical service name** (`cards`), not a host, port or URL. Cards instances can move, scale or be replaced without changing Accounts. The HTTP details are hidden behind the interface, so callers code against the contract, and the fallback isolates Accounts from Cards failures.

### Question 4.b [6 Marks]

With reference to the example in Q.4(a), with service discovery configured and multiple Cards Service instances in existence.

1. Describe how client-side load balancing occurs
2. Compare client-side load balancing with server-side load balancing (e.g. API Gateway or reverse proxy)
3. Identify one advantage and one potential drawback of client-side load balancing.

### Answer 4.b

**1. How client-side load balancing happens:**

```mermaid
sequenceDiagram
    participant C1 as Cards instance 1
    participant E as Eureka Server
    participant A as Accounts Service<br/>(Feign + Spring Cloud LoadBalancer)
    participant C2 as Cards instance 2
    C1->>E: register "CARDS" (host:port), heartbeats
    C2->>E: register "CARDS" (host:port), heartbeats
    A->>E: fetch registry (cached locally, refreshed ~30s)
    E-->>A: CARDS = [instance 1, instance 2]
    A->>A: fetchCardDetails() → load balancer picks an instance (round robin)
    A->>C1: GET /api/cards?mobileNumber=…
    C1-->>A: CardsDto
    A->>A: next call → next instance
    A->>C2: GET /api/cards?mobileNumber=…
    C2-->>A: CardsDto
```

Each Cards instance registers with Eureka and sends heartbeats. The Accounts Service's Eureka client downloads and caches the list of healthy `CARDS` instances. For each Feign call, **Spring Cloud LoadBalancer**, running inside the Accounts Service, chooses one instance (round robin by default, or random) and the request goes **directly** to it.

**2. Client-side vs server-side:**

|                            | Client-side                                        | Server-side (API Gateway, reverse proxy, AWS ELB)    |
|----------------------------|----------------------------------------------------|------------------------------------------------------|
| Where the decision is made | In each calling service, from its cached registry. | In a central component every request passes through. |
| Network hops               | One: caller → instance.                            | Two: caller → balancer → instance.                   |
| Single point of failure    | None central.                                      | The balancer (unless made highly available).         |
| Language/platform          | Every client needs the library (Java/Spring here). | Transparent to clients in any language.              |
| Control                    | Spread across clients.                             | Central policy, TLS termination, logging.            |

**3. One advantage and one drawback:**

- **Advantage:** no extra hop and no central bottleneck or single point of failure, so lower latency and better scalability; the client can also make smart choices (avoid failing instances, zone affinity).
- **Drawback:** the registry copy in each client can be **stale** (an instance that died may still be chosen until the cache refreshes), and every client must embed and configure the load-balancing library, which ties services to one technology stack.

### Question 4.c [8 Marks]

With reference to the example in Q.4(a), assume one Cards Service becomes slow or unavailable.

1. Describe the likely system behaviour when
   - Some resilience mechanism is configured.
   - No resilience is configured
2. Discuss how the fallback attribute improves system robustness.
3. Outline the purpose of:
   - Timeouts
   - Circuit breakers

### Answer 4.c

**1. Likely behaviour when one Cards instance is slow or down:**

- **No resilience configured:** calls routed to the bad instance hang until the (possibly long, default) socket timeout or fail with an error. The Accounts request threads waiting on them pile up, the thread pool is exhausted, and Accounts itself becomes slow or unresponsive to *all* requests. That is a **cascading failure**: one bad Cards instance can take down Accounts and anything that calls Accounts. Users see long waits and 500 errors.
- **Resilience configured** (timeouts, retries, circuit breaker with Resilience4j): slow calls are cut off after a short timeout; a retry may go to another, healthy instance through the load balancer. If failures pass a threshold, the circuit breaker **opens** and further calls fail fast without waiting. The fallback returns a default response. Accounts stays responsive, threads are freed, and the failing instance gets time to recover; Eureka eventually removes it from the registry if its heartbeats stop.

**2. How the `fallback` attribute improves robustness.** `fallback = CardsFallback.class` names a class that implements `CardsFeignClient`. When the call fails, times out, or the circuit is open, Feign calls `CardsFallback.fetchCardDetails(...)` instead, which returns a safe default (for example `null` or an empty `CardsDto` with a "card details unavailable" message). The Accounts Service can still return the account details without the cards section: **graceful degradation** instead of an error, and the failure is contained.

```java
@Component
public class CardsFallback implements CardsFeignClient {
    @Override
    public ResponseEntity<CardsDto> fetchCardDetails(String correlationId, String mobileNumber) {
        return ResponseEntity.ok(null);   // accounts response is built without card details
    }
}
```

(Fallbacks need `spring.cloud.openfeign.circuitbreaker.enabled=true` and a circuit breaker implementation such as Resilience4j.)

**3. Purpose of:**

- **Timeouts:** put an upper limit on how long a caller waits for a response (connect and read timeouts). They stop threads being blocked indefinitely by a slow service, make failure detection quick, and turn a slow service into a fast, handleable failure.
- **Circuit breakers:** watch the results of calls to a dependency. **Closed:** calls pass and failures are counted. When the failure (or slow-call) rate passes a threshold the breaker goes **open**: calls fail immediately (or go to the fallback) for a wait period, giving the service time to recover and protecting the caller's resources. Then it goes **half-open**: a few trial calls are let through; if they succeed it closes, otherwise it opens again.

```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Open: failure rate ≥ threshold
    Open --> HalfOpen: wait duration elapsed
    HalfOpen --> Closed: trial calls succeed
    HalfOpen --> Open: trial calls fail
```

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
