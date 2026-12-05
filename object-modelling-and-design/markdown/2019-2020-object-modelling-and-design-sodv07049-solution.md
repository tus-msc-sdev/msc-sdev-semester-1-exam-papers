# SODV07049 Object Modelling and Design: Spring Examinations 2020: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                   | [![png]][png-link] |
|------------------|---------------------------------------------------------------|--------------------|
|                  | [![md] Questions only][q-link]                                |                    |
| **Modification** | Dec 12, 2019 - 15:01                                          |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07049 - Object Modelling (1).pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2019-2020-object-modelling-and-design-sodv07049-paper.pdf>
[q-link]: <2019-2020-object-modelling-and-design-sodv07049-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2019-2020-object-modelling-and-design-sodv07049-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 3 Hours

**Instructions:** Answer 4 questions. All questions carry equal marks.

## Question 1 [25 Marks]

### Question 1.a [15 Marks]

Do you think that the system specification should mature and stabilize as the requirements elicitation phase proceeds? Explain your answer. What would you conclude about a project where the system specification does not mature and stabilize as the requirements elicitation phase proceeds and what advice would you give the project manager of such a project?

### Answer 1.a

Yes. The system specification **should mature and stabilise** as requirements elicitation goes on. Early on there is a lot of change: actors are found, scenarios are written, and the client and developers learn each other's language. Each round of elicitation (writing scenarios, generalising them to use cases, refining them, identifying relationships and non-functional requirements) should settle more of the specification, so the rate of change falls and the remaining changes are small refinements rather than new or contradictory requirements. A stable specification is what analysis and design are built on; in the Unified Process this is the aim of the inception and elaboration phases.

It never becomes completely frozen (clients learn as they see the system, and the business changes), but the trend should be clearly towards stability.

**A project where the specification does not stabilise** shows warning signs:

- The client or users don't really know what they want, or different stakeholders disagree.
- Communication between developers and client is poor: the wrong people are consulted, or scenarios and use cases aren't reviewed with them.
- The scope isn't controlled (scope creep), or the problem domain is very new or volatile.
- Developers may be writing requirements in solution terms the client can't check.

I would conclude the project is at serious risk of schedule and budget overrun and of delivering the wrong system, because anything built on an unstable specification will need rework.

**Advice to the project manager:**

1. Identify all stakeholders and get one authoritative client representative who can make decisions.
2. Fix the scope: agree a vision and a system boundary, and put further requests through change control (impact assessed, prioritised, approved).
3. Improve communication: workshops (JAD), concrete scenarios and screen prototypes the client can react to, and a shared glossary.
4. Review the specification formally against correctness, completeness, consistency, unambiguity and realism, and track open issues.
5. Prioritise requirements (must/should/could) and develop iteratively: build and demonstrate the stable high-priority part first, so the client's feedback settles the rest.
6. Track requirements volatility as a metric, and re-plan if it isn't falling.

### Question 1.b [10 Marks]

What UML models did you develop as part of your team software engineering project? What was the relationship between the models you developed? Give three specific examples from your project of how things in one model related to things in another model.

### Answer 1.b

In our group project (a lab equipment booking system) we developed:

| Model                 | UML diagrams                                                                                           |
|-----------------------|--------------------------------------------------------------------------------------------------------|
| Functional model      | Use case diagram and use case descriptions for each use case.                                          |
| Analysis object model | Analysis class diagram with entity, boundary and control objects.                                      |
| Dynamic model         | Sequence diagrams for each main use case; a state diagram for a booking.                               |
| System design model   | Package/component diagram of the layers and a deployment diagram.                                      |
| Object design model   | Detailed design class diagram (Model View pattern, interfaces, attribute types and method signatures). |

**Relationship between the models:** they are different views of the same system and each one is derived from and checked against the others. Use cases drive everything: the objects in the class diagram come from the nouns in the use cases, the sequence diagrams realise the use cases using those objects, and the messages in the sequence diagrams become operations in the class diagrams. Later models refine earlier ones, adding the solution-domain detail.

**Three examples from our project:**

1. The use case "Book equipment" mentions *equipment*, *booking* and *student*; these became the entity classes `Equipment`, `Booking` and `Student` in the analysis class diagram.
2. In the sequence diagram for "Book equipment", the control object sends `isAvailable(date)` to an `Equipment` object; that message became the operation `isAvailable(date : Date) : Boolean` in the `Equipment` class.
3. The `Booking` state diagram (Requested → Confirmed → Collected → Returned / Cancelled) gave the `status` attribute in `Booking` and the exceptional flows "Cancel booking" and "Equipment returned late", which we added back into the use case model.

## Question 2 [25 Marks]

### Question 2.a [10 Marks]

In the analysis phase it is useful to categorize objects as entity, boundary and control.

#### Question 2.a.1

Explain what boundary objects are and how you would identify them.

#### Answer 2.a.1

**Boundary objects** represent the interface between the actors and the system: the forms, windows, menus, buttons, reports and interfaces to external systems or devices. They collect input from the actor and present output, translating between the actor's world and the system. They contain no business logic and hold no persistent data.

**How to identify them:**

- Look at each use case: every interaction where an actor gives information or receives it needs a boundary object. The flow of events names them ("displays the Allocate prepared product form", "clicks find").
- Each actor-to-use-case link usually needs at least one form or screen; each external system actor needs an interface object.
- Name them after the user-interface concept (e.g. `AllocateProductForm`, `FindButton`, `OrderItemList`) and describe them at a high level, without layout detail; screen mockups help.

#### Question 2.a.2

Explain what entity objects are and how you would identify them.

#### Answer 2.a.2

**Entity objects** represent the persistent information the system keeps track of: the real-world concepts of the application domain (customer, order, product, order item). They hold data and the behaviour that belongs to that data, and outlive any single use case.

**How to identify them:**

- **Noun-phrase analysis** of the use cases: the nouns are candidate entities, and the noun phrases describing them are candidate attributes (e.g. "order item… Quantity Ordered, Order Status").
- Terms the client or domain experts use that developers need to clarify, which go into the glossary.
- Real-world things or activities the system must track (orders, payments), and recurring data sources or sinks.
- Remove candidates that are attributes of another entity, user-interface details or duplicates (synonyms).

### Question 2.b [15 Marks]

Explain what sequence diagrams show. Develop and explain a UML sequence diagram modelling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

### Answer 2.b

**What sequence diagrams show:** the objects involved in one use case and the messages they send each other in time order (top to bottom), showing how the use case's behaviour is distributed among boundary, control and entity objects and which operations each class must provide.

The use case is **Allocate prepared product**: production staff enter a product code, select a matching order item, and enter the quantity prepared.

```mermaid
sequenceDiagram
    actor PS as :ProductionStaff
    participant F as «boundary»<br/>:AllocateProductForm
    participant C as «control»<br/>:AllocateProductControl
    participant OIL as «multi-object»<br/>:OrderItemList
    participant OI as «entity»<br/>anItem:OrderItem
    participant O as «entity»<br/>anOrder:Order

    PS->>F: invoke Allocate prepared product
    activate F
    F-->>PS: request product code (Find / Finish)
    PS->>F: enter productCode, click Find
    F->>C: findOrderItems(productCode)
    activate C
    C->>OIL: findByProductCode(productCode)
    OIL-->>C: matching order items
    C-->>F: matching order items
    deactivate C
    F-->>PS: display ProductLineCode, OrderCode, ProductCode,<br/>QuantityOrdered, OrderStatus, QuantityPrepared

    loop for each order item to allocate
        PS->>F: select order item, enter quantity, click OK
        F->>C: allocate(productLineCode, quantity)
        activate C
        C->>OIL: findItem(productLineCode)
        OIL-->>C: anItem
        C->>OI: addPrepared(quantity)
        activate OI
        alt quantityPrepared + quantity > quantityOrdered
            OI-->>C: rejected
            C-->>F: error: more than ordered
            F-->>PS: show error
        else allowed
            OI->>OI: quantityPrepared += quantity
            OI->>O: checkComplete()
            activate O
            O->>O: all items fully prepared?<br/>set OrderStatus = Complete
            deactivate O
            OI-->>C: updated item
            C-->>F: updated item
            F-->>PS: show updated quantity and status
        end
        deactivate OI
        deactivate C
    end
    PS->>F: click Finish
    deactivate F
```

Explanation:

- **Naming convention:** `objectName:ClassName`, with «boundary», «control», «entity» and «multi-object» stereotypes.
- **Boundary** `AllocateProductForm` is the only object the actor touches.
- **Control** `AllocateProductControl` coordinates the use case; it is created when the use case starts and ends with it.
- **Multi-object** `OrderItemList` holds all order items and does the searching by product code and by product line code.
- **Entity** `OrderItem` enforces special requirement 1 (can't prepare more than ordered) and **entity** `Order` enforces special requirement 2 (status becomes Complete when every item is fully prepared). Business rules belong to the entities that own the data.
- The **loop** is step 3 of the flow of events; the **alt** fragment shows the special requirement.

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

### Answer 3.a

The association `Patient "0..n" -- "0..1" Ward` (stays in) is resolved as follows. "Admit Patient to Ward" sets the link from patient to ward, and "Display Patient Details" shows the patient's ward, so each `Patient` holds a reference to its `Ward` (`null` when not admitted). "Search for Closed Wards" asks each ward whether it has any patients, so each `Ward` holds a list of the patients currently in it. The association is therefore bi-directional, and admission keeps both ends in step.

```mermaid
classDiagram
    class IModel {
        <<interface>>
        +admitPatientToWard(patientId : String, wardNumber : String) Boolean
        +getPatient(patientId : String) IPatient
        +searchClosedWards() List~IWard~
    }
    class Model {
        -userList : List~IUser~
        -patientList : List~IPatient~
        -wardList : List~IWard~
        -dataLayer : IDataLayer
        +getDataLayer() IDataLayer
        +addUser(aUser : IUser) Boolean
        +login(aName : String, aPassword : String) Boolean
        +getPatientList() List~IPatient~
        +getWardList() List~IWard~
        +admitPatientToWard(patientId : String, wardNumber : String) Boolean
        +getPatient(patientId : String) IPatient
        +searchClosedWards() List~IWard~
    }
    class Patient {
        -patientId : String
        -name : String
        -address : String
        -dateAdmitted : Date
        -dateDischarged : Date
        -ward : IWard
        +getPatientId() String
        +getWard() IWard
        +admit(ward : IWard, date : Date)
        +getDetails() String
    }
    class Ward {
        -name : String
        -number : String
        -numBeds : Integer
        -patients : List~IPatient~
        +getNumber() String
        +getPatients() List~IPatient~
        +addPatient(p : IPatient) Boolean
        +removePatient(p : IPatient)
        +isClosed() Boolean
        +getDetails() String
    }
    Model ..|> IModel
    Patient ..|> IPatient
    Ward ..|> IWard
    Model "1" --> "0..*" IPatient : patientList
    Model "1" --> "0..*" IWard : wardList
    Patient "0..*" --> "0..1" IWard : ward
    Ward "0..1" --> "0..*" IPatient : patients
```

| Change                                                        | Reason                                                                                                 |
|---------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| `patientList`, `wardList` in `Model`                          | The lists the three use cases need, available to the forms through `IModel`.                           |
| `ward : IWard` in `Patient`                                   | Resolves the 0..1 end: admitting sets it, and display shows it.                                        |
| `patients : List<IPatient>` in `Ward`                         | Resolves the 0..n end: a ward knows who's in it, so "closed" (no admitted patients) is a simple check. |
| `patientId` key                                               | Identifies a patient to admit or display.                                                              |
| Visibility added to `Patient` and `Ward` attributes (private) | Encapsulation; access is through methods.                                                              |
| `isClosed()`, `addPatient()` (checks `numBeds`)               | Business rules kept with the entity's own data.                                                        |
| `admitPatientToWard`, `getPatient`, `searchClosedWards`       | One operation per use case on `IModel` and `Model`.                                                    |

### Question 3.b [7 Marks]

Assuming that the Search for Closed Wards use case displays details on any wards which do not have any admitted patients when the search button is clicked, develop and explain commented C# code (or pseudocode) for the search button on the Search for Closed Wards form.

### Answer 3.b

```csharp
// FormSearchClosedWards.cs (Client Layer)
// Search button: shows every ward that has no admitted patients.
private void btnSearch_Click(object sender, EventArgs e)
{
    lstWards.Items.Clear();                                  // clear any previous results

    // Ask the model (through IModel only) for the closed wards
    List<IWard> closedWards = theModel.searchClosedWards();

    foreach (IWard ward in closedWards)
    {
        lstWards.Items.Add(ward.getDetails());              // name, number, number of beds
    }
    if (closedWards.Count == 0)
        MessageBox.Show("There are no closed wards.");
}

// Model.cs (Business Rules)
public List<IWard> searchClosedWards()
{
    List<IWard> closed = new List<IWard>();
    foreach (IWard ward in wardList)                         // every ward the model holds
    {
        if (ward.isClosed())                                 // no admitted patients
            closed.Add(ward);
    }
    return closed;
}

// Ward.cs (Business Entities)
public bool isClosed()
{
    return patients.Count == 0;
}
```

### Question 3.c [8 Marks]

Do your answers for Question 3 parts a) and b) support high frequency use of the Search for Closed Wards use case. Explain your answer. Explain how link traversal frequency impacts the way associations are resolved.

### Answer 3.c

Yes. Because each `Ward` keeps its own list of admitted patients, the search is one pass over `wardList`, checking `patients.Count` on each, all in memory. The cost is proportional to the number of wards (small, tens or hundreds), and it doesn't depend on the number of patients, so it suits frequent use.

**How link traversal frequency affects resolving associations.** During object design each association is turned into references (attributes holding an object or a collection). The rule is to place the reference on the side the association is **traversed from**, and to choose based on how often each direction is used:

- If a direction is traversed **frequently**, give the source class a direct reference (or collection) so the traversal is a direct lookup.
- If a direction is traversed **rarely**, it may be acceptable to have no reference and search for it when needed (for example, scan all patients for those whose `ward` equals this ward). This saves storage and the effort of keeping two references consistent.
- If **both** directions are frequent, make the association **bi-directional**, accepting the extra storage and the need to update both ends together.
- For very frequent, expensive queries, you can go further and keep a **derived collection** (e.g. a `closedWards` list maintained on admission and discharge) to avoid searching at all.

Here, admission and display traverse patient → ward and the closed-ward search traverses ward → patients, so both ends were given references.

## Question 4 [25 Marks]

### Question 4.a [8 Marks]

Explain the singleton design pattern and in your answer present and explain the UML class diagram for the singleton pattern.

### Answer 4.a

The **Singleton** pattern (creational) ensures a class has **only one instance** and provides a **global point of access** to it. It is used where exactly one object must coordinate something across the system: a database connection manager, a configuration object, a logger, the application's model.

How it works:

- The constructor is made **private**, so no other class can call `new`.
- The class holds a **private static** field referencing its single instance.
- A **public static** method (`getInstance()` / `Instance` property) creates the instance on first use (lazy initialisation) and returns the same instance every time.

```mermaid
classDiagram
    class Singleton {
        -instance : Singleton$
        -singletonData
        -Singleton()
        +getInstance() Singleton$
        +singletonOperation()
        +getSingletonData()
    }
    Singleton --> Singleton : instance
```

Explanation of the diagram: underlined (static, `$`) members belong to the class, not to an object. `instance` is the class's reference to its only object, and `getInstance()` is the only way clients obtain it. The self-association shows the class holding its own instance. The private constructor (`-Singleton()`) is what prevents more instances. The benefits are controlled access to the sole instance and lazy creation; the drawbacks are that it is effectively a global variable (hidden dependencies, harder unit testing) and needs care with multiple threads (Answer 4.d).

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

### Answer 4.c

```csharp
// DataLayer.cs: Singleton
public class DataLayer : IDataLayer
{
    // The one and only instance, shared by the whole application
    private static DataLayer instance;

    private SqlConnection con;
    private DataSet ds;
    private SqlCommandBuilder cb;

    // Private constructor: no other class can create a DataLayer
    private DataLayer()
    {
        con = new SqlConnection(ConfigurationManager
                  .ConnectionStrings["ProductTracking"].ConnectionString);
        ds = new DataSet();
        // ... open connection, fill data set ...
    }

    // Global access point: creates the DataLayer on first call, then reuses it
    public static DataLayer getInstance()
    {
        if (instance == null)
            instance = new DataLayer();
        return instance;
    }
}

// Model.cs: Singleton
public class Model : IModel
{
    private static Model instance;
    private IDataLayer theDataLayer;

    // Private constructor still takes the data layer (constructor injection)
    private Model(IDataLayer theDataLayer)
    {
        this.theDataLayer = theDataLayer;
        // ... load lists from the data layer ...
    }

    // The first caller supplies the data layer; later callers get the same Model
    public static Model getInstance(IDataLayer theDataLayer)
    {
        if (instance == null)
            instance = new Model(theDataLayer);
        return instance;
    }
}

// Program.cs: re-implemented
namespace ProductTracking
{
    static class Program
    {
        /// The main entry point for the application.
        [STAThread]
        static void Main()
        {
            Application.EnableVisualStyles();
            // Obtain the single instances instead of calling new
            IDataLayer theDataLayer = DataLayer.getInstance();
            IModel theModel = Model.getInstance(theDataLayer);
            Application.Run(new FormContainer(theModel));
        }
    }
}
```

Explanation: `new DataLayer()` and `new Model(...)` no longer compile outside their classes because the constructors are private. `Program` asks each class for its instance. Anywhere else that needs them (other forms, for example) gets the same objects, so there is one database connection and one set of business lists for the whole application. `Model` still receives its `IDataLayer` through its constructor, which keeps it loosely coupled to the data layer. (The original listing's `theDatalayer`/`theDataLayer` mismatch is also fixed.)

### Question 4.d [5 Marks]

Explain why thread safety is a concern when implementing code utilising the singleton pattern. Propose appropriate changes to the implementation you developed in answering question 4 part b) which will result in thread safe code.

### Answer 4.d

**Why thread safety is a concern:** lazy initialisation (`if (instance == null) instance = new …`) is a check-then-act sequence. If two threads call `getInstance()` at the same moment, both can see `instance == null` before either has assigned it, so both create an object. The application then has two `DataLayer`s (two connections, two data sets that disagree) or two `Model`s, breaking the guarantee that there is only one, and causing hard-to-reproduce bugs.

**Thread-safe changes** (any one of these):

```csharp
// Option 1: lock with double-checked locking
public class DataLayer : IDataLayer
{
    private static volatile DataLayer instance;
    private static readonly object padlock = new object();

    private DataLayer() { /* ... */ }

    public static DataLayer getInstance()
    {
        if (instance == null)                  // fast path once created, no lock
        {
            lock (padlock)                     // only one thread at a time in here
            {
                if (instance == null)          // check again inside the lock
                    instance = new DataLayer();
            }
        }
        return instance;
    }
}

// Option 2: let the CLR guarantee it: static initialisation is thread safe
public sealed class DataLayer : IDataLayer
{
    private static readonly DataLayer instance = new DataLayer();
    private DataLayer() { /* ... */ }
    public static DataLayer getInstance() => instance;
}

// Option 3: Lazy<T> (thread safe and lazy) – used for Model
public sealed class Model : IModel
{
    private static Lazy<Model> instance;
    private readonly IDataLayer theDataLayer;
    private Model(IDataLayer dl) { theDataLayer = dl; }

    public static void initialise(IDataLayer dl) =>
        instance = new Lazy<Model>(() => new Model(dl),
                                   LazyThreadSafetyMode.ExecutionAndPublication);
    public static Model getInstance() => instance.Value;
}
```

The `Program` class would call `Model.initialise(DataLayer.getInstance())` once, then `Model.getInstance()` everywhere else.

## Question 5 [25 Marks]

### Question 5.a [13 Marks]

With Unified Process (UP) the four plus one architecture is not created in one go, but it evolves over time. Discuss this statement and in your discussion describe clearly what each of the five views encompass. Do the views interact? Explain your answer.

### Answer 5.a

The **4+1 view model** (Kruchten), which the UML authors adopted, describes a system's architecture from five interlocking viewpoints:

| View                                            | What it encompasses                                                                                                               | Main UML diagrams                                                 |
|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| **Use case view** (the "+1", scenarios)         | The system's behaviour as seen by its users: actors and use cases. It drives and validates the other four.                        | Use case diagrams, plus sequence/activity diagrams for scenarios. |
| **Design (logical) view**                       | The vocabulary of the problem and solution: classes, interfaces and their collaborations, supporting the functional requirements. | Class, object, sequence, state diagrams.                          |
| **Process view**                                | Threads and processes, concurrency and synchronisation; addresses performance, scalability and throughput.                        | Active classes, sequence and activity diagrams.                   |
| **Implementation (component/development) view** | The components and files used to assemble and release the system: configuration management, build organisation.                   | Component and package diagrams.                                   |
| **Deployment (physical) view**                  | The nodes (hardware) the system runs on and how components are distributed; addresses distribution, delivery and installation.    | Deployment diagrams.                                              |

**Not created in one go, but evolving over time.** In the Unified Process the architecture grows iteration by iteration:

- **Inception:** a first cut of the use case view (key use cases) and a candidate architecture, often only sketched.
- **Elaboration:** the main architectural work. The critical use cases (perhaps 10–20%) are detailed, and they drive the design view, a first process view, the main components and a deployment model. An executable **architectural baseline** is built and tested to remove the biggest risks.
- **Construction:** the remaining use cases are added; the design and implementation views fill out with more classes and components; the architecture is refined, not redesigned.
- **Transition:** the deployment view is finalised for real installation; feedback leads to small changes.

**Do the views interact?** Yes. They are views of *one* system, so they are interlocking:

- The use case view drives the others and is used to validate them: each use case is realised by collaborations in the design view.
- Classes in the design view are packaged into components in the implementation view.
- Components and processes are mapped onto nodes in the deployment view.
- Active classes in the design view become processes and threads in the process view.

A change in one (for example deploying to two servers instead of one) often forces changes in others (new interfaces between components, or new concurrency concerns).

### Question 5.b [12 Marks]

When UML was published the authors stated that it captures the strategic (important) aspects of a system in a 4 plus 1 views also known as the five interlocking views. Do you think that each of the five views are still as important and relevant for modern software systems. Justify your answer.

### Answer 5.b

Yes, all five are still relevant, though modern systems change how much weight each gets and how they are drawn:

| View                 | Still relevant?   | Justification                                                                                                                                                                                                 |
|----------------------|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Use case (scenarios) | Very much         | Agile user stories and acceptance criteria are scenarios under another name. Understanding what users need is still the start of everything.                                                                  |
| Design (logical)     | Yes               | Domain models, bounded contexts (domain-driven design) and class design are still needed to manage complexity and keep code maintainable.                                                                     |
| Process              | More than ever    | Modern systems are concurrent and distributed: async calls, message queues, multithreading, reactive and event-driven designs. Performance and scalability depend on getting this right.                      |
| Implementation       | Yes, changed form | Microservices, packages, containers and CI/CD pipelines are the implementation view: how code is organised, built and released.                                                                               |
| Deployment           | More than ever    | Cloud deployment (multiple regions, containers on Kubernetes, serverless functions, CDNs) makes the physical view central to cost, availability and security. "Infrastructure as code" is a deployment model. |

What has changed is the *form*: teams use lighter notations (the C4 model, whiteboard sketches, architecture decision records) and evolve the views continuously rather than producing big UML documents up front. But the concerns the five views capture (behaviour, structure, concurrency, build organisation and physical distribution) are just as important for a cloud-native, mobile or microservice system as they were in 1997. If anything, the process and deployment views have grown in importance.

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
