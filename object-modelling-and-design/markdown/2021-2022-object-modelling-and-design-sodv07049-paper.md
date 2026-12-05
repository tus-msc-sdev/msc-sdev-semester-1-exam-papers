# SODV07049 Object Modelling and Design: Spring Examinations 2022

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                   | [![png]][png-link] |
|------------------|---------------------------------------------------------------|--------------------|
|                  | [![md] Solution][s-link]                                      |                    |
| **Modification** | Feb 9, 2022 - 09:38                                           |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07049 - Object Modelling (3).pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2021-2022-object-modelling-and-design-sodv07049-paper.pdf>
[s-link]: <2021-2022-object-modelling-and-design-sodv07049-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2021-2022-object-modelling-and-design-sodv07049-paper.md>

---

**Time Allowed:** 3 Hours

**Instructions:** Answer any 4 questions. All questions carry equal marks, marks will be scaled to 100.

## Question 1 [25 Marks]

"The hardest part of building a software system is deciding precisely what to build. No other part of the conceptual work is as difficult as establishing the detailed technical requirements, including all of the interfaces to people, to machines, and to other software systems. No other part of the work so cripples the resulting system if done wrong. No other part is more difficult to rectify later" Brooks 1995. Mythical man-month.

### Question 1.a [12 Marks]

Do you think Brook's observation above is still as relevant today? Explain your answer.

### Question 1.b [13 Marks]

Explain how you are equipped to handle the challenges that Brook's poses above justifying your answer with examples of work you undertook for this module or for the group project module.

## Question 2 [25 Marks]

### Question 2.a [10 Marks]

Examine the case documentation in Appendix A and do the following for the View Lecturer Details assigned to a Department use case: Develop an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations, appropriate relationships and a screen mockup.

### Question 2.b [15 Marks]

Explain what sequence diagrams show. Develop and explain a UML sequence diagram modelling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

## Question 3 [25 Marks]

Examine Figure 1 below which is a partial class diagram for a system which utilizes the Model View pattern (which is a variation on the MVC pattern) and do the following:

**Figure 1**

```mermaid
classDiagram
    namespace ClientLayer {
        class FormContainer {
            -theModel : IModel
            +getModel() IModel
        }
        class FormLogin {
            -theModel : IModel
        }
        class FormAdministrator {
            -theModel : IModel
        }
    }
    namespace BusinessRules {
        class IModel {
            <<interface>>
        }
        class Model {
            -userList : List~IUser~
            -dataLayer : IDataLayer
            +getDataLayer() IDataLayer
            +addUser(theUser : IUser)
            +login(aUserName : String, aPass : String) Boolean
        }
    }
    namespace BusinessEntities {
        class IHseUser {
            <<interface>>
        }
        class IPerson {
            <<interface>>
        }
        class ICovidVaccination {
            <<interface>>
        }
        class HSEUser {
            -UserName : String
            -Password : String
            -EmployeeNumber : String
        }
        class Person {
            -name : String
            -Address : String
            -SocialSecurityNumber : String
            -DateOfBirth : Date
            -PhoneNumber : String
        }
        class CovidVaccination {
            -Name : String
            -Manufacturer : String
            -DateAdministered : Date
            -DosageInML : Integer
        }
    }
    FormContainer ..> FormLogin : instantiate
    FormLogin ..> FormAdministrator : instantiate
    Model ..|> IModel
    FormLogin --> IModel
    FormAdministrator --> IModel
    HSEUser ..|> IHseUser
    Person ..|> IPerson
    CovidVaccination ..|> ICovidVaccination
    Model --> IHseUser
    Model --> IPerson
    Model --> ICovidVaccination
    Person "1" -- "0..*" CovidVaccination : is administered
```

Notes on the diagram:

- Three packages: **Client Layer**, and a **Business Layer** containing the **Business Rules** and **Business Entities** packages.
- The interfaces (`IModel`, `IHseUser`, `IPerson`, `ICovidVaccination`) are drawn as lollipops; the forms and `Model` use them through plain lines.

### Question 3.a [10 Marks]

Draw an updated class diagram making appropriate changes to support implementation of the following three use cases: Administer Covid Vaccine to Person, Display Person's Details, Search for un-vaccinated people. Explain the changes you made to the class diagram including an explanation of how you resolved the association between the `Person` and `CovidVaccination` classes. Show the type of any attributes and the signature of any methods you add.

### Question 3.b [7 Marks]

Assuming that the Search for un-vaccinated people use case displays details on any people who have never been administered a Covid Vaccination when the search button is clicked, develop and explain commented C# code (or pseudocode) for the Search for un-vaccinated people on the Search for un-vaccinated people form.

### Question 3.c [8 Marks]

Do your answers for Question 3 parts a) and b) support high frequency use of the Search for un-vaccinated people use case. Explain your answer. Explain how link traversal frequency impacts the way associations are resolved.

## Question 4 [25 Marks]

### Question 4.a [5 Marks]

The application of design patterns is becoming more prevalent in modern software development. State what design patterns are and what they are composed of.

### Question 4.b [8 Marks]

Explain four advantages of application of design patterns.

### Question 4.c [12 Marks]

Describe a design pattern of your choice stating clearly it's purpose and description. Describe what you consider would be a situation in which the design pattern could be usefully applied and develop and explain UML diagram(s) showing application of the design pattern.

## Question 5 [25 Marks]

### Question 5.a [11 Marks]

Give a definition of Software Engineering in your own words and explain what problems you think led to the development of the software engineering discipline.

### Question 5.b [14 Marks]

Explain both modelling and problem-solving activities in relation to Software Engineering. Explain how these activities applied to a software project such as the work you undertook for the group project module.

## Appendix A

**Use Case Name:** View Lecturer Details assigned to a Department

**Participating Actor:** TUS President

**Entry Conditions:**

1. The TUS President wants to view details on any Lecturer who is assigned to a Department.
2. The View Lecturer Details assigned to a Department function of the system has been invoked.

**Flow of Events:**

1. The system responds by displaying the View Lecturer Details assigned to a Department form which displays a list of all of the department names (in a scrollable manner) in the Technological University of the Shannon: Midlands MidWest and requests the TUS president to double click a department and to click Finish when finished.
2. For each department The TUS president double clicks:
   1. (2.1) The system responds by displaying all the lecturer names and their employee numbers (in a scrollable manner) who are assigned to the department and requests the TUS president to double click a Lecturer.
   2. (2.2) The TUS president double clicks a Lecturer.
   3. (2.3) The system responds by displaying the Lecturer's details – lecturer's name, employee number, lecturer's office number, date hired, date assigned to department, lecturer's qualifications.
3. The TUS president clicks finish.

**Exit Conditions:**

1. Lecturer's details assigned to a department have been displayed.

## Exam Notices

**Appendices:** Appendix A – Use Case Documentation
