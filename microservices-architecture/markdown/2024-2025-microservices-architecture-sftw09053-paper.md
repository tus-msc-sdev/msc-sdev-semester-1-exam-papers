# SFTW09053-29420 Microservices Architecture: Summer Examinations 2024/2025

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Aug 1, 2025 - 14:51         |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202024-2025%20Sem%202/Summer/SFTW09053-29420%20-%20Microservices%20Architecture.pdf>
[p-link]: <../pdf/2024-2025-microservices-architecture-sftw09053-paper.pdf>
[s-link]: <2024-2025-microservices-architecture-sftw09053-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2024-2025-microservices-architecture-sftw09053-paper.md>

---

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

### Question 2.b [10 Marks]

Your organisation is implementing HATEOAS (Hypermedia as the Engine f Application State) in its RESTful APIs to improve discoverability and navigation.

Design a HATEOAS-compliant JSON representation for a shipment resource, which has a relationship with an order and includes the following attributes:

- `shipmentId`
- `orderID`
- `trackingNumber`
- `carrierName`
- `status` (e.g. "In Transit", "Delivered")

The API should support GET by ID and DELETE operations for both the shipment and the associated order. Provide a sample JSON response that follows HATEOAS principles, along with an explanation of how the embedded links enable API consumers to navigate the related resources.

### Question 2.c [4 Marks]

Briefly describe the Richardson Maturity Model (RMM) and its four levels. How does it help evaluate the maturity or RESTful APIs?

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

### Question 3.b [6 Marks]

Describe the key conceptual mismatches between relational databases and object-oriented programming languages like Java. Focus on how relational databases use tables, primary keys and foreign keys whereas OOP relies on objects, inheritance and collections. Explain one major issue that arises when persisting Java objects with inheritance into a relational database with the use of an example. Finally, provide an example of a Java framework that helps bridge this mismatch and briefly describe how it addresses these challenges.

### Question 3.c [6 Marks]

Describe the concept of JPA derived queries and explain how they are used in Spring Data JPA. Provide an example of a derived query method, using a custom entity of your choice and explain how the method translates into a database query. Discuss at least two advantages and two limitations of using derived queries in JPA compared with custom JPQL or native queries.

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

### Question 4.b [10 Marks]

Modern distributed systems are prone to various types of failures, requiring the implementation of resiliency patterns to maintain system stability and reliability.

1. Analyse the common failure scenarios in distributed systems and evaluate their impact on system performance.
2. Compare and contrast the Circuit breaker, Fallback and Bulkhead patterns, explaining how each pattern migrates failure in microservices using the headings: - How it works, Failure Scenario it mitigates, Key Differences
3. Critically assess the trade-offs of using rate-limiting in a distributed system, particularly in relation to user experience and system availability.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
