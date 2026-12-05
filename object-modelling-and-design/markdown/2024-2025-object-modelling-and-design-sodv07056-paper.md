# SODV07056 Object Modelling and Design: Winter Examinations 2024

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                              | [![png]][png-link] |
|------------------|--------------------------------------------------------------------------|--------------------|
|                  | [![md] Solution][s-link]                                                 |                    |
| **Modification** | Oct 29, 2024 - 20:53                                                     |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07056 - Object Modelling and Design (1).pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2024-2025-object-modelling-and-design-sodv07056-paper.pdf>
[s-link]: <2024-2025-object-modelling-and-design-sodv07056-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2024-2025-object-modelling-and-design-sodv07056-paper.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer any 3 questions. All questions carry equal marks, marks will be scaled to 100.

## Question 1 [33 Marks]

### Question 1.a [20 Marks]

Describe any four requirements elicitation activities. Can these activities be fully completed during the requirements elicitation phase? Justify your answer.

### Question 1.b [13 Marks]

Explain how you applied the activities you described in answering Q.1 a) in work you undertook for this module or for the group project module, describe the problems you encountered and explain how you overcame problems you encountered when trying to apply the requirements elicitation activities.

## Question 2 [33 Marks]

### Question 2.a [14 Marks]

Examine the case documentation in Appendix A and do the following for the View Customer Order History Detail:

Develop an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations, appropriate relationships and a screen mockup.

### Question 2.b [19 Marks]

Explain clearly why you would spend time developing sequence diagrams during a software development project? Develop and explain a UML sequence diagram modelling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

## Question 3 [33 Marks]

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
        class IMedicalTeam {
            <<interface>>
        }
        class IMedicalStaff {
            <<interface>>
        }
        class User {
            -UserName : String
            -Password : String
            -EmployeeNumber : String
        }
        class MedicalTeam {
            -name : String
            -dateCreated : String
            -description : String
            -status : String
        }
        class MedicalStaff {
            -name : String
            -address : String
            -qualifications : Sring
            -dateHired : Date
        }
    }
    FormContainer ..> FormLogin : instantiate
    FormLogin ..> FormAdministrator : instantiate
    Model ..|> IModel
    FormLogin --> IModel
    FormAdministrator --> IModel
    User ..|> IHseUser
    MedicalTeam ..|> IMedicalTeam
    MedicalStaff ..|> IMedicalStaff
    Model --> IHseUser
    Model --> IMedicalTeam
    Model --> IMedicalStaff
    MedicalTeam "0..1" -- "0..*" MedicalStaff : has assigned
```

Notes on the diagram:

- Three packages: **Client Layer**, and a **Business Layer** containing the **Business Rules** and **Business Entities** packages.
- The interfaces (`IModel`, `IHseUser`, `IMedicalTeam`, `IMedicalStaff`) are drawn as lollipops; the forms and `Model` use them through plain lines.
- `MedicalStaff`'s `qualifications` attribute is typed `Sring` on the paper; `User`'s interface is labelled `IHseUser` while `Model` uses `IUser`.

### Question 3.a [15 Marks]

Draw an updated class diagram making appropriate changes to support implementation of the following three use cases: Assign Medical Staff to a Medical Team, Display Medical Staff Details, Search for un-assigned Medical Staff. Explain the changes you made to the class diagram including an explanation of how you resolved the association between the `MedicalTeam` and `MedicalStaff` classes. Show the type of any attributes and the signature of any methods you add.

### Question 3.b [9 Marks]

Assuming that the Search for un-assigned Medical Staff use case displays details on any Medical Staff who are not currently assigned to a `MedicalTeam` when the search button is clicked, develop and explain commented C# code (or pseudocode) for the Search for un-assigned Medical Staff on the Search for un-assigned Medical Staff form.

### Question 3.c [9 Marks]

Do your answers for Question 3 parts a) and b) support high frequency use of the Search for un-assigned Medical Staff use case. Explain your answer.

## Question 4 [33 Marks]

### Question 4.a [8 Marks]

In relation to system design explain the following: layering, partitioning.

### Question 4.b [16 Marks]

Explain both open and closed architectures and describe an example of the use of each architecture. Your examples should include descriptions and suitable UML diagrams. Comment on coupling in relation to open and closed architectures.

### Question 4.c [9 Marks]

Explain how component based development provides both architectural flexibility and implements a testable design.

## Appendix A

**Use Case Name:** View Customer Order History Detail

**Participating Actor:** Order Administrator

**Entry Conditions:**

1. The Order Administrator wants to view customer order history details.
2. The View Customer Order History Detail function of the system has been invoked.

**Flow of Events:**

1. The system responds by displaying the View Customer Order History Detail form which displays a list of all of the Customer names in the system and requests the Order Administrator to double click a customer and to click Finish when finished.
2. For each Customer the Order Administrator double clicks:
   1. (2.1) The system responds by displaying a list (sorted by order date) of summary order details of all the orders (Order date, order amount) placed by the customer and requests the Order Administrator to double click an order to view the full order details and to click Finish when finished.
   2. (2.2) For each order the Order Administrator double clicks:
      1. (2.2.1) The system responds by displaying the full order details – order date, order amount. Status, delivery date, delivery charge, courier name, discount applied, VAT amount,
3. The Order Administrator clicks finish.

**Exit Conditions:**

1. The Customer Order History Detail have been viewed.

## Exam Notices

**Appendices:** Appendix A – Use Case Documentation

**PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
