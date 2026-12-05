# SFTW09053-29420 Microservices Architecture: Summer Examinations 2025/2026

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Sep 25, 2026 - 12:45        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202025-2026%20Sem%202/Summer/SFTW09053-29420%20-%20Microservices%20Architecture-JoW-qnZ.pdf>
[p-link]: <../pdf/2025-2026-microservices-architecture-sftw09053-paper.pdf>
[s-link]: <2025-2026-microservices-architecture-sftw09053-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-microservices-architecture-sftw09053-paper.md>

---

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

### Question 2.b [4 Marks]

With reference to the domain model in Q.2 (a), the model contains `ArrayList<Order>` and `ArrayList<OrderItem>`. Discuss the additional complications that collections introduce when storing this data in relational tables. Consider ordering, indexing, duplicates, and how collections are represented.

### Question 2.c [4 Marks]

With reference to the domain model in Q.2 (a), the model contains an inheritance hierarchy (`Product`, `PhysicalProduct`, `DigitalProduct`). Discuss why inheritance does not naturally correspond to relational schemas. Suggest at least two possible mapping approaches and their trade-offs.

### Question 2.d [4 Marks]

Draw a possible relational table structure for the domain model outlined in Q.2 (a).

Your answer should include:

- Identify table names
- Show primary keys
- Show foreign keys
- Show how inheritance could be represented
- Show how the `Address` object might be stored.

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

### Question 3.b [5 Marks]

With reference to the example in Q.3 (a), redesign the classes in outline form to show how Spring's IoC would manage dependencies using `@Component` and `@Autowired`.

You do NOT need to write full compilable code.

Explain:

1. The role of the Spring IoC container
2. How dependency injection reduces tight coupling
3. Why this improves unit testing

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

### Question 4.b [6 Marks]

With reference to the example in Q.4(a), with service discovery configured and multiple Cards Service instances in existence.

1. Describe how client-side load balancing occurs
2. Compare client-side load balancing with server-side load balancing (e.g. API Gateway or reverse proxy)
3. Identify one advantage and one potential drawback of client-side load balancing.

### Question 4.c [8 Marks]

With reference to the example in Q.4(a), assume one Cards Service becomes slow or unavailable.

1. Describe the likely system behaviour when
   - Some resilience mechanism is configured.
   - No resilience is configured
2. Discuss how the fallback attribute improves system robustness.
3. Outline the purpose of:
   - Timeouts
   - Circuit breakers

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
