# SODV07049 Object Modelling and Design: Spring Examinations 2020

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                   | [![png]][png-link] |
|------------------|---------------------------------------------------------------|--------------------|
|                  | [![md] Solution][s-link]                                      |                    |
| **Modification** | Dec 12, 2019 - 15:01                                          |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07049 - Object Modelling (1).pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2019-2020-object-modelling-and-design-sodv07049-paper.pdf>
[s-link]: <2019-2020-object-modelling-and-design-sodv07049-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2019-2020-object-modelling-and-design-sodv07049-paper.md>

---

**Time Allowed:** 3 Hours

**Instructions:** Answer 4 questions. All questions carry equal marks.

## Question 1 [25 Marks]

### Question 1.a [15 Marks]

Do you think that the system specification should mature and stabilize as the requirements elicitation phase proceeds? Explain your answer. What would you conclude about a project where the system specification does not mature and stabilize as the requirements elicitation phase proceeds and what advice would you give the project manager of such a project?

### Question 1.b [10 Marks]

What UML models did you develop as part of your team software engineering project? What was the relationship between the models you developed? Give three specific examples from your project of how things in one model related to things in another model.

## Question 2 [25 Marks]

### Question 2.a [10 Marks]

In the analysis phase it is useful to categorize objects as entity, boundary and control.

#### Question 2.a.1

Explain what boundary objects are and how you would identify them.

#### Question 2.a.2

Explain what entity objects are and how you would identify them.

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
    namespace BusinessLayer {
        class IModel {
            <<interface>>
        }
        class IUser {
            <<interface>>
        }
        class IPatient {
            <<interface>>
        }
        class IWard {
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
        class Patient {
            name : String
            address : String
            dateAdmitted : Date
            dateDischarged : Date
        }
        class Ward {
            name : String
            number : String
            numBeds : Integer
        }
    }
    FormContainer ..> FormLogin : instantiate
    FormLogin ..> FormAdministrator : instantiate
    Model ..|> IModel
    FormLogin --> IModel
    FormAdministrator --> IModel
    User ..|> IUser
    Patient ..|> IPatient
    Ward ..|> IWard
    Model --> IUser
    Model --> IPatient
    Model --> IWard
    Patient "0..n" -- "0..1" Ward : stays in
```

Notes on the diagram:

- Two packages: **Client Layer** and **Business Layer**. The interfaces are drawn as lollipops.
- `Patient`'s and `Ward`'s attributes have no visibility marks on the paper.

### Question 3.a [10 Marks]

Draw an updated class diagram making appropriate changes to support implementation of the following three use cases: Admit Patient to Ward, Display Patient Details, Search for Closed Wards. Explain the changes you made to the class diagram including an explanation of how you resolved the association between the `Patient` and `Ward` classes. Show the type of any attributes and the signature of any methods you add.

### Question 3.b [7 Marks]

Assuming that the Search for Closed Wards use case displays details on any wards which do not have any admitted patients when the search button is clicked, develop and explain commented C# code (or pseudocode) for the search button on the Search for Closed Wards form.

### Question 3.c [8 Marks]

Do your answers for Question 3 parts a) and b) support high frequency use of the Search for Closed Wards use case. Explain your answer. Explain how link traversal frequency impacts the way associations are resolved.

## Question 4 [25 Marks]

### Question 4.a [8 Marks]

Explain the singleton design pattern and in your answer present and explain the UML class diagram for the singleton pattern.

### Question 4.b

The code extract in Appendix B is the source for a `Program` class showing instantiation of the `DataLayer`, `Model` and `FormContainer` objects. The UML class diagram Figure 2 below shows `DataLayer` and `Model` classes are both singleton classes.

**Figure 2**

```mermaid
classDiagram
    class DataLayer {
        <<Singleton>>
        -con : SqlConnection
        -ds : DataSet
        -cb : SqlCommandBuilder
        +DataLayer()
    }
    class Model {
        <<Singleton>>
        -theDataLayer : IDataLayer
        +Model(theDataLayer : IDataLayer)
    }
```

Notes on the diagram: both classes show a multiplicity of 1 and the constraint `{Singleton}`.

### Question 4.c [12 Marks]

Develop and explain commented C# code (or pseudocode) to demonstrate application of the singleton pattern to both the `DataLayer` and `Model` classes i.e. an extract of the code in `Model.cs` and `DataLayer.cs` that relates to object construction and re-implement the `Program` class as appropriate.

### Question 4.d [5 Marks]

Explain why thread safety is a concern when implementing code utilising the singleton pattern. Propose appropriate changes to the implementation you developed in answering question 4 part b) which will result in thread safe code.

## Question 5 [25 Marks]

### Question 5.a [13 Marks]

With Unified Process (UP) the four plus one architecture is not created in one go, but it evolves over time. Discuss this statement and in your discussion describe clearly what each of the five views encompass. Do the views interact? Explain your answer.

### Question 5.b [12 Marks]

When UML was published the authors stated that it captures the strategic (important) aspects of a system in a 4 plus 1 views also known as the five interlocking views. Do you think that each of the five views are still as important and relevant for modern software systems. Justify your answer.

## Appendix A

**Use Case Name:** Allocate prepared product

**Participating Actor:** Production Staff

**Entry Conditions:**

1. A member of production staff want to allocate some product they prepared to a specific order.
2. Invoke the allocate prepared product function of the system.

**Flow of Events:**

1. The system responds by displaying the Allocate prepared product form which requests the product code and click find or click finish.
2. The production staff enter the product code and click find.
3. For each order item matching the entered product code
   1. (3.1) The system responds by displaying details (ProductLineCode, Order Code, ProductCode, QuantityOrdered, OrderStatus and Quantity Prepared) on all order items which match the product code entered and requests the production staff to select an order item. The system also requests the user to enter the quantity prepared and click ok.
   2. (3.2) The production staff select the order item and enter the quantity they prepared and click ok.
   3. (3.3) The system responds by updating the quantity prepared in the order items list and the OrderStatus as appropriate.
4. The production staff click finish

**Exit Conditions:**

**Special Requirements:**

1. The system won't allow quantity prepared to be greater than quantity ordered.
2. If the quantity prepared equal the quantity ordered for all items on an order then the OrderStatus is marked Complete.

## Appendix B

```csharp
namespace ProductTracking
{ //…
    static class Program
    {
        /// The main entry point for the application.
        static void Main()
        { //…
            IDataLayer theDatalayer = new DataLayer();
            IModel theModel = new Model(theDataLayer);
            Application.Run(new formContainer(theModel));
        }
    }
}
```

## Exam Notices

**PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
