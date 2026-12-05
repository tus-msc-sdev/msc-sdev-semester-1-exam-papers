# SFTW09053-29420 Microservices Architecture: Summer Examinations 2021/2022

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Jul 11, 2022 - 21:08        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202021-2022%20Sem%202/SFTW09053-29420%20-%20Microservices%20Architecture..pdf>
[p-link]: <../pdf/2021-2022-microservices-architecture-sftw09053-paper.pdf>
[s-link]: <2021-2022-microservices-architecture-sftw09053-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2021-2022-microservices-architecture-sftw09053-paper.md>

---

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

### Question 1.b [7 Marks]

With the help of a diagram, explain how a monolithic application (Figure 1) is scaled. List three advantages and three disadvantages associated with scaling the monolith.

### Question 1.c [4 Marks]

Explain why "The use of a monolithic approach is an obstacle to scaling the size of the development teams."

### Question 1.d [10 Marks]

Draw the architectural diagram to show how the application in Figure 1 could be implemented using a microservice based architectural style.

## Question 2 [25 Marks]

### Question 2.a [5 Marks]

"REST APIs use a stateless request model". Explain this statement and describe the advantage of the stateless request model.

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

### Question 2.c [10 Marks]

Using the HATEOAS principle, provide a possible solution (sample data and explanation) that shows how an order would be represented in JSON format. The order has a relationship with a customer as well as an "orderID", "productId", "quantity" and "orderValue". GET By id and DELETE operations are available for both the customer and the order.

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

### Question 3.c [7 Marks]

Spring Data JPA uses a mechanism known as "derived queries". Explain how this mechanism is used in Springboot, providing code snippets to support your answer.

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

### Question 4.b [10 Marks]

Taking the scenario where a consumer needs to invoke two services A and B as an example. Discuss the limitations of a traditional load balancer and DNS approach when it comes to service discovery and why DNS and standard Load Balancers won't always work with a microservice based application.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
