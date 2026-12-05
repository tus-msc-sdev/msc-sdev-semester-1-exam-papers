# SODV07049 Object Modelling and Design: Spring Online Examinations 2021

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                   | [![png]][png-link] |
|------------------|---------------------------------------------------------------|--------------------|
|                  | [![md] Solution][s-link]                                      |                    |
| **Modification** | Feb 8, 2021 - 17:13                                           |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07049 - Object Modelling (2).pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2020-2021-object-modelling-and-design-sodv07049-paper.pdf>
[s-link]: <2020-2021-object-modelling-and-design-sodv07049-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2020-2021-object-modelling-and-design-sodv07049-paper.md>

---

**Time Allowed:** 2.5 Hours

**Instructions:** Answer any 3 questions. All questions carry equal marks, marks will be scaled to 100.

You may draw the UML diagrams using Visual Paradigm and snip a picture of them in the Word file or you may draw the diagrams in Word by copy/paste from the example UML shapes from Appendix A or use Word menu>Insert>Shapes. Use Font size 11 in your Microsoft Word document and save your answers in a MS Word document. Save your work a number of times during your exam and upload the word document at the end of your exam.

## Question 1 [33 Marks]

### Question 1.a [17 Marks]

Describe any four requirements elicitation activities. Can all of these activities be fully completed during the requirements elicitation phase? Justify your answer.

### Question 1.b [16 Marks]

Clearly distinguish between non-functional and pseudo requirements. Assess the usefulness of Figure 1 below in analyzing non-functional requirements and use it to describe three non-functional requirements which would typically apply to a project such as your third year team software engineering project.

**Figure 1 - Non-functional requirements (Slideshare.net, 2009, Ken Howard)**

```mermaid
flowchart LR
    subgraph SD["System Dimension"]
        subgraph AT["Attribute"]
            subgraph ME["Metric"]
                SV["&quot;Should&quot; Value"]
                MV["&quot;Must&quot; Value"]
            end
        end
    end
    SD -.- c1["Context (What)<br/>e.g. Process Sale"]
    AT -.- c2["Shall Be...<br/>e.g. Efficient"]
    ME -.- c3["How we'll know"]
```

## Question 2 [33 Marks]

### Question 2.a [9 Marks]

Identify the three individual models that the Analysis model comprises. Is it useful that the analysis model comprises a number of models? Justify your answer.

### Question 2.b [8 Marks]

Identify and explain three headings under which an analysis model can be effectively reviewed.

### Question 2.c [16 Marks]

Examine the case documentation in Appendix A and do the following for the View Modules Assigned to Lecturer use case:

Develop and explain an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations and appropriate relationships.

## Question 3 [33 Marks]

### Question 3.a [8 Marks]

Explain your knowledge of the system design step of breaking a system into subsystems.

### Question 3.b [10 Marks]

Interfaces are important for design to contract. Explain what interfaces are and how they provide architectural flexibility including a testable design.

### Question 3.c [15 Marks]

Examine Figure 1 below which is a partial class diagram for a system which utilizes the Model View pattern (which is a variation on the MVC pattern) and do the following: Draw a (partial) class diagram showing only the appropriate changes to support implementation of the following three use cases: Add Order, Display Order Details, Search For Order Lines (by part number). Explain the changes you made to the class diagram including an explanation of how you resolved the association between the `Order` and `OrderLine` classes. Show the type of any attributes and the signature of any methods you add.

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
    namespace BusinessLayer {
        class IModel {
            <<interface>>
        }
        class IUser {
            <<interface>>
        }
        class IOrder {
            <<interface>>
        }
        class IOrderLine {
            <<interface>>
        }
        class Model {
            -dataLayer : IDataLayer
            -userList : List~IUser~
            +getDataLayer() IDataLayer
            +getUserList() List~IUser~
            +setUserList(theUserList : List~IUser~)
            +addUser(aUser : IUser) Boolean
            +login(aName : String, aPassword : String) Boolean
        }
        class User {
            -name : String
            -password : String
        }
        class Order {
            -agentCode : String
            -OrderNum : String
            -complete : Boolean
        }
        class OrderLine {
            -lineNumber : String
            -partNumber : String
            -quantityRequired : Integer
        }
    }
    FormContainer ..> FormLogin : instantiate
    FormLogin ..> FormAdministrator : instantiate
    Model ..|> IModel
    FormLogin --> IModel
    FormAdministrator --> IModel
    User ..|> IUser
    Order ..|> IOrder
    OrderLine ..|> IOrderLine
    Model --> IUser
    Model --> IOrder
    Model --> IOrderLine
    Order -- "1..n" OrderLine : details
```

Notes on the diagram:

- Two packages: **Client Layer** and **Business Layer**. The interfaces are drawn as lollipops.

## Question 4 [33 Marks]

### Question 4.a [17 Marks]

Explain the Model View Controller (MVC) design pattern and in your answer present and explain a UML class diagram for it and explain any three advantages of application of design patterns.

### Question 4.b [16 Marks]

Explain the background which led to the development of software engineering (as a discipline). Explain why software engineering is a problem solving activity.

## Appendix A

**Use Case Name:** View Modules Assigned to Lecturer

**Participating Actor:** Head of Department

**Entry Conditions:**

1. A Head of Department wants to view details on the modules assigned to a lecturer.
2. The View Modules Assigned to Lecturer function of the system has been invoked.

**Flow of Events:**

1. The system responds by displaying the View Modules Assigned to Lecturer form which requests the Lecturer ID number and click find and to click finish when finished.
2. The actor enters the Lecturer ID number and clicks find.
   1. (a) For each Lecturer ID number entered the system responds by displaying the Lecturer's details – lecturer name, lecturer office number and in a scrollable way displays details on all modules assigned to the lecturer – module name, module credits, module description and requests the actor to click ok.
   2. (b) The actor clicks ok.
3. The actor clicks finish.

**Exit Conditions:**

1. The details of the modules assigned to a lecturer have been displayed.

## Appendix B – Example UML Shapes

A sheet of shapes to copy into the answer document: classes (`AClass`, `BClass`, `CClass`, `DClass`, each with `attribute1` and `method1()`) joined by an association (`tracks`, `1..N`), generalisation, realisation of `IInterface1` and dependency; an object instance (`C1: CClass` with `attribute1=xyz`); an actor and use case (`Add a User`); and actor generalisation.

## Exam Notices

**Appendices:** Appendix A – Use Case Documentation; Appendix B – Example UML Shapes
