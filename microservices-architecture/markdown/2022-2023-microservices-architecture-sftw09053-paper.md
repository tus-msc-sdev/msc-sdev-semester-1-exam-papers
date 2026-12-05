# SFTW09053-29420 Microservices Architecture: Summer Examinations 2022/2023

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Dec 14, 2023 - 16:25        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202022-2023%20Sem%202/Summer/SFTW09053-29420%20-%20Microservices%20Architecture..pdf>
[p-link]: <../pdf/2022-2023-microservices-architecture-sftw09053-paper.pdf>
[s-link]: <2022-2023-microservices-architecture-sftw09053-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2022-2023-microservices-architecture-sftw09053-paper.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [25 Marks]

### Question 1.a [15 Marks]

You are working as a software architect. The product under development is a CRM (Customer Relationship Management) System. The CRM System will provide a central place where a business can store customer data, data on investment funds, and has a data warehousing component. The System also has a User Interface component. You task is to make a high level design choice on the architecture and framework to use to develop the CRM System.. Describe the system architecture for

1. The CRM System developed as a monolithic application using the Spring framework and deployed on a Java Application server such as JBoss or Tomcat.
2. The CRM System developed using a MicroServices Architecture

Pay attention to the storage of data. Discuss how the choice of either architecture would impact the organisation of the software developments teams, the codebase and the continuous integration pipeline. You must provide diagrams as part of your answer.

### Question 1.b [10 Marks]

Discuss the customer expectations that are driving software development to move from a monolithic to a microservices approach.

## Question 2 [25 Marks]

### Question 2.a [10 Marks]

"Microservices are more than just writing code". Discuss five guidelines you would use for writing a microservice.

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

## Question 3 [25 Marks]

### Question 3.a [10 Marks]

Using the HATEOAS principle, provide a possible solution (sample data and explanation) that shows how an order would be represented in JSON format. The order has a relationship with a customer as well as an "orderID", "productId", "quantity" and "orderValue". GET By id and DELETE operations are available for both the customer and the order

### Question 3.b [8 Marks]

OAuth2 is a token-based security authentication and authorization framework that breaks security down into four components. Describe each of the four components.

### Question 3.c [7 Marks]

What is the difference between authentication and authorization?

Provide a solution that allows a user to authenticate without having to present credentials constantly to access a service. You must use a diagram showing the interactions.

## Question 4 [25 Marks]

### Question 4.a [6 Marks]

When a service crashes, it is easy to detect that it is no longer there. Why is it more difficult to detect when a service is running slow with poor performance?

### Question 4.b [3 Marks]

What does the term "client-side resiliency software patterns" mean?

### Question 4.c [16 Marks]

Describe the Circuit breaker and Fallback patterns in detail, including how they work and using diagrams where appropriate to illustrate your answer.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
