# SODV07056 Object Modelling and Design: Winter Examinations 2024: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                              | [![png]][png-link] |
|------------------|--------------------------------------------------------------------------|--------------------|
|                  | [![md] Questions only][q-link]                                           |                    |
| **Modification** | Oct 29, 2024 - 20:53                                                     |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07056 - Object Modelling and Design (1).pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2024-2025-object-modelling-and-design-sodv07056-paper.pdf>
[q-link]: <2024-2025-object-modelling-and-design-sodv07056-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2024-2025-object-modelling-and-design-sodv07056-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer any 3 questions. All questions carry equal marks, marks will be scaled to 100.

## Question 1 [33 Marks]

### Question 1.a [20 Marks]

Describe any four requirements elicitation activities. Can these activities be fully completed during the requirements elicitation phase? Justify your answer.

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

### Question 1.b [13 Marks]

Explain how you applied the activities you described in answering Q.1 a) in work you undertook for this module or for the group project module, describe the problems you encountered and explain how you overcame problems you encountered when trying to apply the requirements elicitation activities.

### Answer 1.b

In our group project (a system for booking lab equipment) we applied the activities like this:

| Activity                    | How we applied it                                                                    | Problem met                                                                                                     | How we overcame it                                                                              |
|-----------------------------|--------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| Identifying actors          | Listed students, lab technicians and lecturers.                                      | We missed the timetabling system that blocks labs during classes.                                               | Asked "which other systems give us information?", which added an external system actor.         |
| Identifying scenarios       | Wrote scenarios with the lab technician ("Seán books the oscilloscope for Tuesday"). | Some team members wrote scenarios about screens and buttons, not what the user wanted.                          | Agreed a rule: scenarios describe the user's goal; screens come later as mockups.               |
| Identifying use cases       | Turned scenarios into use cases with the standard template.                          | Different members wrote use cases at very different levels of detail, and the same step was described two ways. | Used one template, one glossary, and peer review of every use case.                             |
| Refining use cases          | Added exceptions (item already booked, item out for repair).                         | We found more exceptions late, during design.                                                                   | Kept use cases as living documents under version control, reviewed at the start of each sprint. |
| Non-functional requirements | Agreed response time and that it must run in a browser on college PCs.               | The client found it hard to say what "fast enough" meant.                                                       | Turned it into a measurable requirement ("search results in under 2 seconds for 50 users").     |

The biggest problem overall was **access to the client**: questions waited a week for answers. We overcame it by batching questions, using screen mockups in each meeting so decisions were made quickly, and recording each decision in the meeting minutes.

## Question 2 [33 Marks]

### Question 2.a [14 Marks]

Examine the case documentation in Appendix A and do the following for the View Customer Order History Detail:

Develop an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations, appropriate relationships and a screen mockup.

### Answer 2.a

The use case navigates **Customer → orders (sorted by date) → one order's full details**.

```mermaid
classDiagram
    direction LR
    class ViewOrderHistoryForm {
        <<boundary>>
        -lstCustomers : ListBox
        -lstOrders : ListBox
        -txtOrderDetails : TextBox
        -btnFinish : Button
        +displayCustomers(customers)
        +displayOrders(orders)
        +displayOrderDetails(order)
    }
    class ViewOrderHistoryControl {
        <<control>>
        +getAllCustomers() CustomerList
        +getOrdersForCustomer(customerId : String) OrderList
        +getOrderDetails(orderNumber : String) Order
    }
    class CustomerList {
        <<multi-object>>
        -customers : List~Customer~
        +getAll() List~Customer~
        +findCustomer(customerId : String) Customer
    }
    class Customer {
        <<entity>>
        -customerId : String
        -name : String
        +getName() String
        +getOrders() OrderList
    }
    class OrderList {
        <<multi-object>>
        -orders : List~Order~
        +getSortedByDate() List~Order~
        +findOrder(orderNumber : String) Order
    }
    class Order {
        <<entity>>
        -orderNumber : String
        -orderDate : Date
        -orderAmount : Decimal
        -status : String
        -deliveryDate : Date
        -deliveryCharge : Decimal
        -courierName : String
        -discountApplied : Decimal
        -vatAmount : Decimal
        +getSummary() String
        +getFullDetails() String
    }
    ViewOrderHistoryForm --> ViewOrderHistoryControl
    ViewOrderHistoryControl --> CustomerList
    CustomerList "1" o-- "0..*" Customer : contains
    Customer "1" --> "1" OrderList : places
    OrderList "1" o-- "0..*" Order : contains
```

**Screen mockup:**

```text
+--------------------------------------------------------------------+
| View Customer Order History Detail                                 |
+--------------------------------------------------------------------+
| Customers (double click) | Orders (double click)                   |
| +----------------------+ | +-------------------------------------+ |
| | Acme Ltd           ^ | | | 03/01/2024      EUR 1,250.00      ^ | |
| | Brady Engineering    | | | 17/02/2024      EUR   320.50        | |
| | Celtic Foods       v | | | 09/04/2024      EUR 4,010.00      v | |
| +----------------------+ | +-------------------------------------+ |
|                                                                    |
| Order details                                                      |
| Order date: 17/02/2024   Amount: EUR 320.50   Status: Delivered    |
| Delivery date: 20/02/2024   Delivery charge: EUR 12.00             |
| Courier: DPD   Discount applied: EUR 15.00   VAT: EUR 59.93        |
|                                                       [ Finish ]   |
+--------------------------------------------------------------------+
```

### Question 2.b [19 Marks]

Explain clearly why you would spend time developing sequence diagrams during a software development project? Develop and explain a UML sequence diagram modelling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

### Answer 2.b

**Why spend time on sequence diagrams?**

- They show **how** the objects collaborate to realise each use case, which use cases and class diagrams alone don't show.
- They **find operations and missing classes**: every message must be an operation of the receiving class.
- They **validate the use case**: if a step can't be drawn, the use case is incomplete or ambiguous, and that is cheap to fix now.
- They **allocate responsibilities** between boundary, control and entity objects, which leads to a better design.
- They are a shared, precise picture for the team and the basis for coding and testing.

```mermaid
sequenceDiagram
    actor OA as :OrderAdministrator
    participant F as «boundary»<br/>:ViewOrderHistoryForm
    participant C as «control»<br/>:ViewOrderHistoryControl
    participant CL as «multi-object»<br/>:CustomerList
    participant Cu as «entity»<br/>aCustomer:Customer
    participant OL as «multi-object»<br/>:OrderList
    participant O as «entity»<br/>anOrder:Order

    OA->>F: invoke function
    activate F
    F->>C: getAllCustomers()
    activate C
    C->>CL: getAll()
    CL-->>C: customers
    C-->>F: customers
    deactivate C
    F-->>OA: display customer names

    loop for each customer double clicked
        OA->>F: double click customer
        F->>C: getOrdersForCustomer(customerId)
        activate C
        C->>CL: findCustomer(customerId)
        CL-->>C: aCustomer
        C->>Cu: getOrders()
        Cu-->>C: orderList
        C->>OL: getSortedByDate()
        OL-->>C: order summaries (date, amount)
        C-->>F: order summaries
        deactivate C
        F-->>OA: display orders sorted by date

        loop for each order double clicked
            OA->>F: double click order
            F->>C: getOrderDetails(orderNumber)
            activate C
            C->>OL: findOrder(orderNumber)
            OL-->>C: anOrder
            C->>O: getFullDetails()
            O-->>C: full details
            C-->>F: full details
            deactivate C
            F-->>OA: display full order details
        end
    end
    OA->>F: click Finish
    deactivate F
```

- Naming convention `objectName:ClassName`; stereotypes mark boundary, control, entity and multi-objects.
- The actor talks only to the boundary; the control object coordinates; the multi-objects find and sort; the entities supply their own data.
- The two loops correspond to steps 2 and 2.2 of the flow of events.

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

### Answer 3.a

The association `MedicalTeam "0..1" -- "0..*" MedicalStaff` is resolved as follows: "Search for un-assigned Medical Staff" asks each staff member for its team, and "Assign Medical Staff to a Medical Team" sets that link. So each `MedicalStaff` holds a reference to its `MedicalTeam` (null when un-assigned). The team also keeps a list of its staff, so team rosters can be shown without searching every staff member.

```mermaid
classDiagram
    class IModel {
        <<interface>>
        +assignStaffToTeam(employeeNumber : String, teamName : String) Boolean
        +getMedicalStaff(employeeNumber : String) IMedicalStaff
        +searchUnassignedStaff() List~IMedicalStaff~
    }
    class Model {
        -userList : List~IUser~
        -medicalTeamList : List~IMedicalTeam~
        -medicalStaffList : List~IMedicalStaff~
        -dataLayer : IDataLayer
        +getDataLayer() IDataLayer
        +addUser(theUser : IUser)
        +login(aUserName : String, aPass : String) Boolean
        +getMedicalTeamList() List~IMedicalTeam~
        +getMedicalStaffList() List~IMedicalStaff~
        +assignStaffToTeam(employeeNumber : String, teamName : String) Boolean
        +getMedicalStaff(employeeNumber : String) IMedicalStaff
        +searchUnassignedStaff() List~IMedicalStaff~
    }
    class MedicalTeam {
        -name : String
        -dateCreated : Date
        -description : String
        -status : String
        -staff : List~IMedicalStaff~
        +getName() String
        +getStaff() List~IMedicalStaff~
        +addStaff(member : IMedicalStaff)
        +removeStaff(member : IMedicalStaff)
    }
    class MedicalStaff {
        -employeeNumber : String
        -name : String
        -address : String
        -qualifications : String
        -dateHired : Date
        -dateAssigned : Date
        -team : IMedicalTeam
        +getEmployeeNumber() String
        +getTeam() IMedicalTeam
        +setTeam(team : IMedicalTeam, dateAssigned : Date)
        +isAssigned() Boolean
        +getDetails() String
    }
    Model ..|> IModel
    MedicalTeam ..|> IMedicalTeam
    MedicalStaff ..|> IMedicalStaff
    Model "1" --> "0..*" IMedicalTeam : medicalTeamList
    Model "1" --> "0..*" IMedicalStaff : medicalStaffList
    MedicalTeam "0..1" --> "0..*" IMedicalStaff : staff
    MedicalStaff "0..*" --> "0..1" IMedicalTeam : team
```

| Change                                                                         | Reason                                                                                 |
|--------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| `medicalTeamList`, `medicalStaffList` in `Model`                               | The forms get all business objects from the model through `IModel`.                    |
| `team : IMedicalTeam` in `MedicalStaff` (nullable)                             | Resolves the 0..1 end; `null` means un-assigned, which makes the search a simple test. |
| `staff : List<IMedicalStaff>` in `MedicalTeam`                                 | Resolves the 0..* end so a team can list its members.                                  |
| `employeeNumber`, `dateAssigned`                                               | Key to find a staff member; date recorded when assigned.                               |
| `dateCreated` changed from `String` to `Date`, `qualifications` typed `String` | Corrects types on the original diagram.                                                |
| `assignStaffToTeam`, `getMedicalStaff`, `searchUnassignedStaff`                | One operation per use case.                                                            |

`assignStaffToTeam` updates both ends (removes the member from any old team's list, adds to the new team, calls `setTeam`) so the two references stay consistent.

### Question 3.b [9 Marks]

Assuming that the Search for un-assigned Medical Staff use case displays details on any Medical Staff who are not currently assigned to a `MedicalTeam` when the search button is clicked, develop and explain commented C# code (or pseudocode) for the Search for un-assigned Medical Staff on the Search for un-assigned Medical Staff form.

### Answer 3.b

```csharp
// Model.cs (Business Rules): called from the Search button's click handler
// on the Search for un-assigned Medical Staff form via IModel.
public List<IMedicalStaff> searchUnassignedStaff()
{
    List<IMedicalStaff> unassigned = new List<IMedicalStaff>();

    // Every staff member is held in the model's list
    foreach (IMedicalStaff member in medicalStaffList)
    {
        // A null team reference means not currently assigned to a MedicalTeam
        if (!member.isAssigned())
        {
            unassigned.Add(member);
        }
    }
    return unassigned;
}

// MedicalStaff.cs (Business Entities)
public bool isAssigned()
{
    return team != null;
}

// FormSearchUnassignedStaff.cs (Client Layer)
private void btnSearch_Click(object sender, EventArgs e)
{
    lstStaff.Items.Clear();
    foreach (IMedicalStaff member in theModel.searchUnassignedStaff())
    {
        lstStaff.Items.Add(member.getDetails());   // name, address, qualifications, date hired
    }
    if (lstStaff.Items.Count == 0)
        MessageBox.Show("All medical staff are assigned to a team.");
}
```

### Question 3.c [9 Marks]

Do your answers for Question 3 parts a) and b) support high frequency use of the Search for un-assigned Medical Staff use case. Explain your answer.

### Answer 3.c

Yes. The search follows a link that each `MedicalStaff` object holds directly (`team`), so it is one pass over `medicalStaffList` in memory, O(n), with no database query and no searching through teams. That supports frequent use.

The trade-off is the general rule for resolving associations: you put the reference on the side you **traverse from most often**. If the search were very high frequency on a very large staff list, it could be made faster still by keeping a separate `unassignedStaffList` in the model, updated whenever a member is assigned or removed. That costs extra storage and update logic to save search time, which is worth it only when the search is run much more often than assignments change. If the association had been resolved only on the `MedicalTeam` side, the search would need every team's list checked for every staff member (O(n × m)), which would not suit high-frequency use.

## Question 4 [33 Marks]

### Question 4.a [8 Marks]

In relation to system design explain the following: layering, partitioning.

### Answer 4.a

**Layering** organises the subsystems into a hierarchy. Each layer provides services to the layer above and uses only the services of the layers below; it knows nothing about the layers above it. A typical three-layer system is presentation (user interface) → application logic → storage. Layering is a *vertical* decomposition.

**Partitioning** divides the system into peer subsystems at the same level, each responsible for a different group of services, with few dependencies between them. For example, the business layer could be partitioned into Ordering, Billing and Inventory subsystems. Partitioning is a *horizontal* decomposition.

Most systems use both: layers, each split into partitions. The aim of both is high **coherence** within each subsystem and low **coupling** between them.

### Question 4.b [16 Marks]

Explain both open and closed architectures and describe an example of the use of each architecture. Your examples should include descriptions and suitable UML diagrams. Comment on coupling in relation to open and closed architectures.

### Answer 4.b

**Closed architecture:** each layer can call only the layer *immediately* below it.

**Open architecture:** a layer can call *any* layer below it.

**Example of a closed architecture:** the OSI network reference model, or a strict three-tier business system where the UI may call only the business logic, and only the business logic may call the data access layer.

```mermaid
flowchart TB
    UI["«layer» Presentation<br/>Windows Forms client"] --> BL["«layer» Business Logic<br/>Model, entities"]
    BL --> DAL["«layer» Data Access<br/>DataLayer"]
    DAL --> DB[("«layer» Storage<br/>SQL Server")]
```

**Example of an open architecture:** a user-interface toolkit such as Java Swing, where application code can call Swing components, the AWT beneath them, or the operating-system windowing calls directly. Or a business app whose UI reads lookup tables straight from the data access layer for speed.

```mermaid
flowchart TB
    App["«layer» Application"] --> Swing["«layer» Swing"]
    App --> AWT["«layer» AWT"]
    App --> OS["«layer» OS / X11 / Win32"]
    Swing --> AWT
    AWT --> OS
```

**Coupling.** A closed architecture has **low coupling**: each layer depends only on the one below, so a layer can be changed or replaced (for example a new database) affecting only its immediate neighbour. This makes the system more maintainable, portable and testable, at the cost of some performance, because every call passes through each intermediate layer. An open architecture has **higher coupling**: upper layers depend on several lower layers, so a change to a low layer can ripple up to many callers. In return it gives better run-time performance and flexibility, which is why it suits toolkits where speed matters.

### Question 4.c [9 Marks]

Explain how component based development provides both architectural flexibility and implements a testable design.

### Answer 4.c

Component-based development builds the system from **components**: independently deployable units (DLLs, packages, services) that provide their functionality only through **interfaces** and declare the interfaces they require.

**Architectural flexibility:**

- Components are joined only by interfaces, so any component can be replaced by another that realises the same interface (for example `SqlDataLayer` replaced by `CloudDataLayer` behind `IDataLayer`) without changing the components that use it.
- Components can be developed in parallel, reused across systems (a CrossCutting security component), and deployed to different machines (client, application server, database server) as needs change.
- New features are added as new components plugged in through existing interfaces, so the architecture is extensible.

**Testable design:**

- Because each component depends only on interfaces, a test can supply **stubs or mocks** for the interfaces it requires. The `Model` can be unit tested with a `DataLayerStub` that returns canned data, with no database.
- Each component can therefore be tested in isolation, quickly and repeatably, before integration.
- Interfaces are contracts, so tests can be written against the contract and reused for every implementation.

```csharp
IDataLayer stub = new DataLayerStub();     // canned in-memory data
IModel model = new Model(stub);            // constructor injection
Assert.AreEqual(2, model.searchUnassignedStaff().Count);
```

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
