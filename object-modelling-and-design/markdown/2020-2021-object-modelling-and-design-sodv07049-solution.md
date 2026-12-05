# SODV07049 Object Modelling and Design: Spring Online Examinations 2021: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                   | [![png]][png-link] |
|------------------|---------------------------------------------------------------|--------------------|
|                  | [![md] Questions only][q-link]                                |                    |
| **Modification** | Feb 8, 2021 - 17:13                                           |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07049 - Object Modelling (2).pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2020-2021-object-modelling-and-design-sodv07049-paper.pdf>
[q-link]: <2020-2021-object-modelling-and-design-sodv07049-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2020-2021-object-modelling-and-design-sodv07049-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2.5 Hours

**Instructions:** Answer any 3 questions. All questions carry equal marks, marks will be scaled to 100.

You may draw the UML diagrams using Visual Paradigm and snip a picture of them in the Word file or you may draw the diagrams in Word by copy/paste from the example UML shapes from Appendix A or use Word menu>Insert>Shapes. Use Font size 11 in your Microsoft Word document and save your answers in a MS Word document. Save your work a number of times during your exam and upload the word document at the end of your exam.

## Question 1 [33 Marks]

### Question 1.a [17 Marks]

Describe any four requirements elicitation activities. Can all of these activities be fully completed during the requirements elicitation phase? Justify your answer.

### Answer 1.a

Requirements elicitation produces the **system specification**, written in the client's language (use cases and scenarios). Four of its activities:

| Activity                  | What it involves                                                                                                                                                                                                                                                                 |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Identifying actors**    | Find every kind of user and every external system that interacts with the system. Asking "who supports, maintains, gets information from or feeds information to the system?" defines the system boundary.                                                                       |
| **Identifying scenarios** | Write concrete, informal descriptions of a single use of the system by named actor instances ("Mary, the order administrator, double clicks customer Acme Ltd…"). Scenarios are easy for clients to understand and correct: as-is, visionary, evaluation and training scenarios. |
| **Identifying use cases** | Generalise related scenarios into use cases: the abstraction of all the possible scenarios for one piece of functionality, documented with a template (name, participating actors, entry conditions, flow of events, exit conditions, special requirements).                     |
| **Refining use cases**    | Add detail and the alternative and exceptional flows (no orders found, invalid input, cancel), so the specification becomes complete and correct.                                                                                                                                |

Two more activities follow: **identifying relationships between use cases** (`<<include>>`, `<<extend>>`, generalisation) and **identifying non-functional requirements** (usability, reliability, performance, supportability, plus constraints).

**Can they be fully completed during the elicitation phase?** No, not in practice:

- Clients often don't know exactly what they want until they see something working, and the domain itself changes during the project.
- Analysis exposes gaps: drawing sequence diagrams for a use case often shows missing steps or exceptions, which sends you back to refine the use case.
- Some non-functional requirements (performance, security) can only be pinned down once design choices are known.
- Iterative processes such as the Unified Process expect it: most elicitation happens in inception and elaboration, but requirements work continues at a lower level in every iteration.

So the activities should be done thoroughly enough for the specification to **mature and stabilise**, with changes then handled through controlled change management rather than expecting a frozen specification at the end of the phase.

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

### Answer 1.b

**Non-functional requirements** describe user-visible qualities of the system that aren't directly about its functions: how well it does what it does. The FURPS+ categories are Usability, Reliability, Performance and Supportability.

**Pseudo requirements** (constraints, the "+" in FURPS+) are restrictions imposed by the client or the environment on *how* the system is built, which the user doesn't see directly: implementation language or platform ("must be written in C# on .NET"), interface constraints (must use the existing SQL Server database), operations, packaging and legal requirements (GDPR, licensing).

The difference: a non-functional requirement is a quality the user experiences and can test; a pseudo requirement limits the solution space for the developers.

**Usefulness of Figure 1.** The figure (Ken Howard's model) breaks a vague non-functional requirement into measurable parts:

- **System dimension:** the context it applies to (*what*: e.g. Process Sale).
- **Attribute:** the quality it "shall be" (e.g. efficient).
- **Metric:** how we'll know, with a **"Must" value** (the minimum acceptable) and a **"Should" value** (the target).

This is very useful because the classic problem with non-functional requirements is that they are vague ("the system must be fast and easy to use") and so can't be verified. The model forces each one to be tied to a context and given a metric with pass/fail thresholds, which makes it **verifiable** and **unambiguous**, and the must/should split helps negotiation and prioritisation with the client. Its limit is that some qualities (look and feel, maintainability) are hard to put a single number on.

**Three non-functional requirements for a project like our group project (lab equipment booking system):**

| System dimension (context)     | Attribute               | Metric                                                      | Must value  | Should value |
|--------------------------------|-------------------------|-------------------------------------------------------------|-------------|--------------|
| Search for available equipment | Efficient (performance) | Response time with 50 concurrent users                      | ≤ 3 seconds | ≤ 1 second   |
| Make a booking                 | Usable (usability)      | Time for a first-time student to complete a booking unaided | ≤ 5 minutes | ≤ 2 minutes  |
| Whole system during term       | Available (reliability) | Uptime 08:00–22:00 on weekdays                              | 98%         | 99.5%        |

## Question 2 [33 Marks]

### Question 2.a [9 Marks]

Identify the three individual models that the Analysis model comprises. Is it useful that the analysis model comprises a number of models? Justify your answer.

### Answer 2.a

The analysis model has three individual models:

| Model                     | Contents                                                                                                               | UML diagrams                                                  |
|---------------------------|------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| **Functional model**      | What the system does from the user's point of view.                                                                    | Use case diagrams and use case descriptions (scenarios).      |
| **Analysis object model** | The concepts the system handles, their attributes, operations and relationships: entity, boundary and control objects. | Class (and object) diagrams.                                  |
| **Dynamic model**         | How the system behaves over time: interactions and state changes.                                                      | Sequence diagrams, state machine diagrams, activity diagrams. |

**Is it useful that it comprises several models?** Yes:

- Each model looks at the system from a different viewpoint (function, structure, behaviour), so each stays simpler than one model that tried to show everything.
- The models **check each other**: drawing a sequence diagram for a use case finds operations the class diagram lacks, and an entity no use case uses suggests something is wrong in the requirements. This cross-checking finds errors early.
- Different stakeholders use different models: clients can review the use cases, while developers rely on the class and sequence diagrams.

The cost is that the models must be kept **consistent** with each other as they change, which takes discipline or tool support.

### Question 2.b [8 Marks]

Identify and explain three headings under which an analysis model can be effectively reviewed.

### Answer 2.b

An analysis model can be reviewed under these headings (Bruegge and Dutoit); any three, with the questions a reviewer asks:

| Heading         | Review questions                                                                                                                                                                                                              |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Correct**     | Is the glossary understandable to the user? Do the abstract classes match user-level concepts? Are all descriptions in line with the user's definitions? Do entity and boundary objects have meaningful noun-phrase names?    |
| **Complete**    | For every object: is it needed by a use case, and is it created, modified and destroyed somewhere? For every attribute: when is it set, what is its type? For every association: when is it traversed, why this multiplicity? |
| **Consistent**  | Are there multiple classes or use cases with the same name? Do entities with similar names mean similar things? Are there objects with similar attributes and associations not in the same generalisation hierarchy?          |
| **Realistic**   | Are there novel features, or performance and reliability requirements, that need a prototype to show they're feasible? Can they be met with the chosen hardware and software?                                                 |
| **Unambiguous** | Can each element be read only one way by both client and developer?                                                                                                                                                           |
| **Verifiable**  | Can each requirement in the model be tested once the system is built?                                                                                                                                                         |

### Question 2.c [16 Marks]

Examine the case documentation in Appendix A and do the following for the View Modules Assigned to Lecturer use case:

Develop and explain an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations and appropriate relationships.

### Answer 2.c

The use case navigates **Lecturer (found by ID) → modules assigned to that lecturer**.

```mermaid
classDiagram
    direction LR
    class ViewLecturerModulesForm {
        <<boundary>>
        -txtLecturerId : TextBox
        -btnFind : Button
        -lblLecturerDetails : Label
        -lstModules : ListBox
        -btnOk : Button
        -btnFinish : Button
        +displayLecturer(lecturer)
        +displayModules(modules)
    }
    class ViewLecturerModulesControl {
        <<control>>
        +findLecturer(lecturerId : String) Lecturer
        +getModulesForLecturer(lecturerId : String) ModuleList
    }
    class LecturerList {
        <<multi-object>>
        -lecturers : List~Lecturer~
        +findLecturer(lecturerId : String) Lecturer
    }
    class Lecturer {
        <<entity>>
        -lecturerId : String
        -name : String
        -officeNumber : String
        +getDetails() String
        +getAssignedModules() ModuleList
    }
    class ModuleList {
        <<multi-object>>
        -modules : List~Module~
        +getAll() List~Module~
    }
    class Module {
        <<entity>>
        -moduleCode : String
        -moduleName : String
        -credits : Integer
        -description : String
        +getDetails() String
    }
    ViewLecturerModulesForm --> ViewLecturerModulesControl
    ViewLecturerModulesControl --> LecturerList
    LecturerList "1" o-- "0..*" Lecturer : contains
    Lecturer "1" --> "1" ModuleList : assigned
    ModuleList "1" o-- "0..*" Module : contains
    Lecturer "0..*" -- "0..*" Module : teaches
```

Explanation:

- **Entity classes** come from the nouns in the flow of events: `Lecturer` (name, office number, ID) and `Module` (name, credits, description).
- **Multi-objects**: `LecturerList` holds all lecturers and can find one by ID (step 2); `ModuleList` holds the modules assigned to a lecturer and supports displaying them in a scrollable list (step 2a).
- **Relationship**: a lecturer is assigned many modules and a module may be taught by several lecturers (many-to-many, *teaches*). For this use case it is traversed from lecturer to modules, so the lecturer owns a `ModuleList`.
- **Boundary** `ViewLecturerModulesForm` has the ID text box, Find, OK and Finish buttons named in the use case; the **control** `ViewLecturerModulesControl` coordinates finding the lecturer and getting their modules.
- Operations (`findLecturer`, `getAssignedModules`, `getDetails`) are what the boundary and control objects need to carry out each step.

## Question 3 [33 Marks]

### Question 3.a [8 Marks]

Explain your knowledge of the system design step of breaking a system into subsystems.

### Answer 3.a

System design breaks the system into **subsystems**: groups of related classes that provide a set of services to the rest of the system through a well-defined interface. The aim is to make a large system manageable (teams can own subsystems and work in parallel) and to make it easy to change.

The main ideas:

- **Coherence** (cohesion): put classes that are strongly related and change together in the same subsystem. Aim for **high coherence**.
- **Coupling**: keep dependencies between subsystems few and simple, through interfaces. Aim for **low coupling**.
- **Layering**: arrange subsystems in a hierarchy (presentation → application logic → storage), each using only services below it. A **closed** architecture calls only the layer directly below; an **open** one calls any lower layer.
- **Partitioning**: split a layer into peer subsystems with different responsibilities (Ordering, Billing, Inventory).
- **Architectural styles** guide the decomposition: client/server, three-tier, model-view-controller, repository, peer-to-peer, pipe and filter.
- Each subsystem is identified from the analysis model (grouping related objects, often one subsystem per group of related use cases) and refined to meet the design goals (performance, maintainability, security), then mapped to hardware (deployment) and to persistent storage.

In our projects this produced Client (forms), Business Rules (Model), Business Entities, Cross Cutting and Data Access Layer subsystems, each in its own project/DLL.

### Question 3.b [10 Marks]

Interfaces are important for design to contract. Explain what interfaces are and how they provide architectural flexibility including a testable design.

### Answer 3.b

An **interface** is a named set of operations (signatures only, no implementation) that a class or subsystem promises to provide. It is a **contract**: the provider guarantees the operations, and clients rely only on them, never on the class behind. In UML it is shown as `<<interface>>` or a lollipop; a class *realises* it, and clients *depend* on it.

**Architectural flexibility:**

- Clients depend on the interface, not the implementation, so the implementation can change or be replaced (a new database, a web service instead of a local DLL) without changing clients: low coupling.
- Several implementations can co-exist and be chosen at run time (for example `SqlDataLayer` and `OracleDataLayer` behind `IDataLayer`).
- Teams can develop subsystems in parallel once the interfaces are agreed.
- New features can be plugged in by adding new realisations.

**Testable design:**

- Any dependency defined as an interface can be replaced in a unit test by a **stub or mock**, so a class is tested in isolation without its real collaborators (no database, network or user interface).
- Dependencies are passed in through constructors or setters (dependency injection), so tests can configure the fake to return exactly the data each test needs.

```csharp
public interface IDataLayer { List<IOrder> getAllOrders(); bool addOrder(IOrder o); }

public class Model : IModel
{
    private readonly IDataLayer dataLayer;
    public Model(IDataLayer dataLayer) { this.dataLayer = dataLayer; }  // injected
}

// In a unit test: no database needed
IModel model = new Model(new DataLayerStub());
```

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

### Answer 3.c

Only the changes are shown. The association `Order -- "1..n" OrderLine` (details) is resolved so each `Order` holds a list of its `OrderLine`s (Display Order Details traverses order → lines), and each `OrderLine` holds a reference to its `Order` (Search For Order Lines by part number finds lines and must show which order each belongs to).

```mermaid
classDiagram
    class IModel {
        <<interface>>
        +addOrder(theOrder : IOrder) Boolean
        +getOrder(orderNum : String) IOrder
        +searchOrderLinesByPart(partNumber : String) List~IOrderLine~
    }
    class Model {
        -orderList : List~IOrder~
        -orderLineList : List~IOrderLine~
        +getOrderList() List~IOrder~
        +addOrder(theOrder : IOrder) Boolean
        +getOrder(orderNum : String) IOrder
        +searchOrderLinesByPart(partNumber : String) List~IOrderLine~
    }
    class Order {
        -agentCode : String
        -orderNum : String
        -complete : Boolean
        -orderLines : List~IOrderLine~
        +getOrderNum() String
        +getOrderLines() List~IOrderLine~
        +addOrderLine(line : IOrderLine)
        +getDetails() String
    }
    class OrderLine {
        -lineNumber : String
        -partNumber : String
        -quantityRequired : Integer
        -order : IOrder
        +getPartNumber() String
        +getOrder() IOrder
        +setOrder(o : IOrder)
    }
    Model ..|> IModel
    Order ..|> IOrder
    OrderLine ..|> IOrderLine
    Model "1" --> "0..*" IOrder : orderList
    Model "1" --> "0..*" IOrderLine : orderLineList
    Order "1" *-- "1..*" IOrderLine : orderLines
    OrderLine "1..*" --> "1" IOrder : order
```

| Change                                                               | Reason                                                                                                                                                                      |
|----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `orderList` in `Model`                                               | Holds all orders for Add Order and Display Order Details.                                                                                                                   |
| `orderLineList` in `Model`                                           | All order lines in one list, so Search For Order Lines by part number is a single pass rather than visiting every order. This trades a little storage for faster searching. |
| `orderLines : List<IOrderLine>` in `Order`                           | Resolves the 1..n end; an order shows its lines. Drawn as composition because lines don't exist without their order.                                                        |
| `order : IOrder` in `OrderLine`                                      | Resolves the 1 end; a found line can report its order number.                                                                                                               |
| `addOrder`, `getOrder`, `searchOrderLinesByPart` on `IModel`/`Model` | One operation per use case; forms use only `IModel`.                                                                                                                        |
| `OrderNum` renamed `orderNum`                                        | Consistent naming.                                                                                                                                                          |

`addOrder` adds the order to `orderList`, sets `line.setOrder(order)` for each line, adds the lines to `orderLineList`, and saves through the data layer.

## Question 4 [33 Marks]

### Question 4.a [17 Marks]

Explain the Model View Controller (MVC) design pattern and in your answer present and explain a UML class diagram for it and explain any three advantages of application of design patterns.

### Answer 4.a

**Model View Controller (MVC)** separates an interactive application into three kinds of object:

| Part           | Responsibility                                                                                     |
|----------------|----------------------------------------------------------------------------------------------------|
| **Model**      | The application data and business logic (entity objects). Knows nothing about how it is displayed. |
| **View**       | Displays the model's data to the user. Several views can show the same model.                      |
| **Controller** | Handles user input, interprets it and tells the model to change or the view to update.             |

When the model changes, it **notifies** its views (via the Observer pattern), which then fetch the new state and redraw. So the model depends on no view or controller.

```mermaid
classDiagram
    class Model {
        -data
        -observers : List~IView~
        +getState()
        +setState()
        +attach(v : IView)
        +notifyViews()
    }
    class IView {
        <<interface>>
        +update()
    }
    class View {
        +update()
        +render()
    }
    class Controller {
        +handleInput(event)
    }
    View ..|> IView
    Model "1" o-- "0..*" IView : notifies
    View --> Model : reads state
    Controller --> Model : changes state
    Controller --> View : selects
    View --> Controller : forwards user events
```

Explanation: the user acts on the view; the view passes the event to its controller; the controller calls the model; the model updates its state and notifies all registered views; each view reads the model and redraws. The Model View pattern in Figure 1 is a simplified form where the forms play both view and controller roles and talk to the model through `IModel`.

**Three advantages of applying design patterns:**

1. **Proven solutions:** patterns have been tested in many systems, so reusing them lowers design risk.
2. **Common vocabulary:** naming a pattern ("MVC", "Singleton") communicates a whole design quickly among developers.
3. **Flexibility and maintainability:** patterns such as MVC decouple parts of the system (the UI can change without touching business logic, and new views can be added), making the code easier to change, extend and test.

### Question 4.b [16 Marks]

Explain the background which led to the development of software engineering (as a discipline). Explain why software engineering is a problem solving activity.

### Answer 4.b

**Background.** In the 1950s and early 1960s programs were small and written by individuals. As hardware became far more powerful in the 1960s, organisations tried to build very large systems (operating systems such as IBM OS/360, airline reservation and defence systems), and the informal approach failed. Projects were late, over budget, unreliable and hard to maintain, and often didn't do what users needed. This became known as the **software crisis**. At the 1968 NATO conference in Garmisch the term **software engineering** was used deliberately to argue that software should be built with the discipline of established engineering fields: defined processes, modelling, estimation, quality assurance, and management. Brooks' *The Mythical Man-Month* (1975), based on OS/360, popularised many of the lessons. Later failures (Therac-25, Ariane 5, the London Ambulance Service system) kept reinforcing the need.

**Why software engineering is a problem-solving activity.** There is no algorithm that turns a client's vague need into a working system. Engineers face an ill-defined problem, many possible solutions, and constraints of time, budget, technology and changing requirements, so they must search for an *acceptable* solution, not a perfect one. They do this with a problem-solving cycle:

1. **Formulate the problem:** requirements elicitation with the client.
2. **Analyse the problem:** build analysis models of the application domain.
3. **Search for solutions:** system design, considering alternative architectures.
4. **Decide on the appropriate solution:** object design and design decisions, recording the rationale.
5. **Specify the solution:** implementation.

Evaluation (reviews, testing) runs throughout, and steps are revisited as understanding grows and requirements change. Because the problem itself changes during the project, engineers also need knowledge acquisition (learning the domain) and rationale management (remembering why decisions were made), which is why software engineering is described as modelling, problem solving, knowledge acquisition and rationale-driven.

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
