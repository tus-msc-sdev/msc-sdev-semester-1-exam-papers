# SFTW09053-29420 Microservices Architecture: Summer Examinations 2023/2024

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Jan 18, 2025 - 11:23        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202023-2024%20Sem%202/Summer/SFTW09053-29420%20-%20Microservices%20Architecture.pdf>
[p-link]: <../pdf/2023-2024-microservices-architecture-sftw09053-paper.pdf>
[s-link]: <2023-2024-microservices-architecture-sftw09053-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2023-2024-microservices-architecture-sftw09053-paper.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [5 Marks]

Explain the conceptual mismatches between how data is stored in relational database tables and how it is modelled in object-oriented programming languages like Java that leverages inheritance to establish a class hierarchy and ArrayLists or other collections to dynamically manage groups of objects. Provide an example of a framework that can be used to bridge these mismatches.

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

## Question 2 [20 Marks]

### Question 2.a [4 Marks]

Briefly describe the Richardson Maturity Model, including its levels from 0 to 3.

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

### Question 2.c [6 Marks]

A REST API for a book management system provides end points for

- Retrieving details about a specific book
- Updating a books details
- Deleting a book
- Listing all reviews associated with a book
- Adding a new review to a book

Create a sample response for a Level 3 endpoint according to the Richardson Maturity Model. The endpoint is for retrieving details about a specific book identified by its ID. Your response should be formatted as a JSON object, demonstrating how the REST API conforms to Level 3 of the Richardson Maturity Model

Include in your response: Assume the request is `GET /books/123`, where 123 is the book's ID. The book's details should include at least the title, author, and publication year.

### Question 2.d [4 Marks]

Explain what idempotent operations are within the framework of RESTful APIs and list the key HTTP methods that are considered idempotent and why.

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

### Question 3.b [8 Marks]

Discuss the four principles of cloud application configuration management—Segregate, Abstract, Centralize, and Harden. Explain how each principle contributes to effective configuration management in a cloud environment, and provide examples illustrating their application in designing and maintaining cloud-based applications.

### Question 3.c [7 Marks]

How does Spring Boot facilitate the management of configuration data, and what are the limitations of relying solely on Spring Boot for configuration data management?

## Question 4 [20 Marks]

### Question 4.a [6 Marks]

Why is service discovery important to any cloud-based application environment?

### Question 4.b [8 Marks]

Illustrate, with the help a diagram, the challenges and issues associated with utilising traditional DNS and load balancers, especially when applied to modern microservices architectures?

### Question 4.c [6 Marks]

With the aid of a diagram, describe the "circuit breaker" pattern as implemented in Resilience4j.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
