# SODV07049 Object Modelling and Design: Spring Examinations 2019: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                               | [![png]][png-link] |
|------------------|-----------------------------------------------------------|--------------------|
|                  | [![md] Questions only][q-link]                            |                    |
| **Modification** | Jan 8, 2019 - 13:45                                       |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07049 - Object Modelling.pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2018-2019-object-modelling-and-design-sodv07049-paper.pdf>
[q-link]: <2018-2019-object-modelling-and-design-sodv07049-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2018-2019-object-modelling-and-design-sodv07049-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 3 Hours

**Instructions:** Answer any 4 questions. All questions carry equal marks.

## Question 1 [25 Marks]

### Question 1.a [16 Marks]

In the requirements elicitation phase use cases and scenarios provide a means of bridging the gap between developers and customers (clients). Why is good communication so important during requirements elicitation and explain how developers should work with use cases and scenarios during this phase.

### Answer 1.a

**Why good communication is so important.** Requirements elicitation is a collaboration between two groups with different knowledge:

- the **client and users** know the *application domain* (their work, rules and vocabulary) but not what software can do or how it is built;
- the **developers** know the *solution domain* but not the client's business.

Most requirements errors come from this gap: misunderstood terms, unstated assumptions ("everyone knows orders over €1,000 need approval"), missing exceptional cases, and features the client never asked for. Errors introduced here are the most expensive to fix later because everything is built on them. Requirements are also volatile and stakeholders may disagree, so communication must continue throughout the project, not happen once.

**How developers should work with scenarios and use cases:**

1. **Identify actors** with the client: all user roles and external systems. This sets the system boundary.
2. **Write scenarios with the client.** A scenario is a concrete, narrative description of one use of the system by named actor instances ("Lecturer Mary enters module code SODV07049 and clicks Find…"). Clients can easily validate concrete stories; use as-is scenarios (current work) and visionary scenarios (the future system).
3. **Generalise scenarios into use cases.** Each use case is an abstraction covering all the scenarios for one piece of functionality, written in the client's language with a standard template: name, participating actors, entry conditions, flow of events, exit conditions, special (quality) requirements.
4. **Refine the use cases** with the client: add detail, alternative and exceptional flows, and check every scenario is covered.
5. **Identify relationships** among use cases (`<<include>>`, `<<extend>>`, generalisation) to remove duplication.
6. **Identify non-functional requirements** linked to the use cases.
7. **Review and validate** the use cases with the client repeatedly, using mockups and prototypes, and keep a glossary of terms.

Scenarios and use cases are effective because they are in the client's language and concrete enough to check, yet precise enough for developers to build the analysis model from.

### Question 1.b [9 Marks]

A software development project may be classified as being:

- Greenfield engineering.
- Reengineering.
- Interface engineering

Explain each of the above.

### Answer 1.b

| Type                       | Explanation                                                                                                                                                                                                                                            | Example                                                                                          |
|----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| **Greenfield engineering** | Development starts from scratch: there is no existing system. Requirements come from the users' and client's needs, and the developers have the most freedom (and the most uncertainty). Usually triggered by a new business opportunity or user need. | A new mobile app for booking college sports facilities.                                          |
| **Reengineering**          | The redesign and reimplementation of an existing system, usually driven by new technology or new business processes. Requirements are extracted from the existing system (its behaviour, code and documentation) and then extended.                    | Rewriting a 1990s COBOL student records system as a web application on a modern database.        |
| **Interface engineering**  | The redesign of the user interface (or external interfaces) of an existing system, while the legacy system underneath is left largely unchanged, typically because it is too costly or risky to replace.                                               | Putting a new web front end on an old mainframe system so users no longer need terminal screens. |

## Question 2 [25 Marks]

### Question 2.a [10 Marks]

Examine the case documentation in Appendix A and do the following for the View all students registered for a module use case:

Develop an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations, appropriate relationships and a screen mockup.

### Answer 2.a

The use case navigates **Module (found by code) → students registered on it**.

```mermaid
classDiagram
    direction LR
    class ViewModuleStudentsForm {
        <<boundary>>
        -txtModuleCode : TextBox
        -btnFind : Button
        -lblModuleDetails : Label
        -lstStudents : ListBox
        -btnOk : Button
        -btnFinish : Button
        +displayModule(module)
        +displayStudents(students)
    }
    class ViewModuleStudentsControl {
        <<control>>
        +findModule(moduleCode : String) Module
        +getRegisteredStudents(moduleCode : String) StudentList
    }
    class ModuleList {
        <<multi-object>>
        -modules : List~Module~
        +findModule(moduleCode : String) Module
    }
    class Module {
        <<entity>>
        -moduleCode : String
        -moduleName : String
        -credits : Integer
        -contactHours : Integer
        +getDetails() String
        +getRegisteredStudents() StudentList
    }
    class StudentList {
        <<multi-object>>
        -students : List~Student~
        +getAll() List~Student~
    }
    class Student {
        <<entity>>
        -studentNumber : String
        -name : String
        -emailAddress : String
        +getDetails() String
    }
    ViewModuleStudentsForm --> ViewModuleStudentsControl
    ViewModuleStudentsControl --> ModuleList
    ModuleList "1" o-- "0..*" Module : contains
    Module "1" --> "1" StudentList : registered
    StudentList "1" o-- "0..*" Student : contains
    Module "0..*" -- "0..*" Student : registered on
```

**Screen mockup:**

```text
+----------------------------------------------------------------+
| View all students registered for a module                      |
+----------------------------------------------------------------+
| Module code: [ SODV07049 ]   [ Find ]                          |
|                                                                |
| Module name: Object Modelling and Design                       |
| Credits: 5            Contact hours: 48                        |
|                                                                |
| Registered students                                            |
| +------------------------------------------------------------+ |
| | Student number   Name             Email address          ^ | |
| | A00123456        Ciara Burke      a00123456@student.ie     | |
| | A00123789        Darragh Keane    a00123789@student.ie     | |
| | A00124001        Emma Flood       a00124001@student.ie   v | |
| +------------------------------------------------------------+ |
|                                       [ OK ]     [ Finish ]    |
+----------------------------------------------------------------+
```

### Question 2.b [15 Marks]

What is the purpose of multi-objects and how do they relate to entity objects? Develop and explain a UML sequence diagram modeling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

### Answer 2.b

**Purpose of multi-objects and how they relate to entity objects.** A multi-object represents a **collection** of objects of one class (shown as stacked rectangles in UML 1.x). It models operations that apply to the whole set rather than to one member: finding a member by key, iterating, sorting, counting. Each multi-object contains entity objects: `ModuleList` contains `Module` entities and `StudentList` contains `Student` entities. A message to the multi-object (`findModule(code)`) returns one entity object, which then receives messages itself. Multi-objects keep searching logic out of the control object and make it clear in the sequence diagram when a set of objects is involved.

```mermaid
sequenceDiagram
    actor L as :Lecturer
    participant F as «boundary»<br/>:ViewModuleStudentsForm
    participant C as «control»<br/>:ViewModuleStudentsControl
    participant ML as «multi-object»<br/>:ModuleList
    participant M as «entity»<br/>aModule:Module
    participant SL as «multi-object»<br/>:StudentList
    participant S as «entity»<br/>aStudent:Student

    L->>F: invoke function
    activate F
    F-->>L: request module code (Find / Finish)
    loop for each module code entered
        L->>F: enter moduleCode, click Find
        F->>C: findModule(moduleCode)
        activate C
        C->>ML: findModule(moduleCode)
        ML-->>C: aModule
        C->>M: getDetails()
        M-->>C: name, credits, contact hours
        C->>M: getRegisteredStudents()
        M-->>C: studentList
        loop for each student in list
            C->>SL: next()
            SL-->>C: aStudent
            C->>S: getDetails()
            S-->>C: name, number, email
        end
        C-->>F: module details and student details
        deactivate C
        F-->>L: display module and scrollable student list, request OK
        L->>F: click OK
    end
    L->>F: click Finish
    deactivate F
```

Explanation:

- **Naming convention:** `objectName:ClassName`; anonymous objects are `:ClassName`; stereotypes show the object category.
- The **actor** works only with the **boundary** form.
- The **control** object coordinates the use case.
- The **multi-objects** find the module and iterate over the registered students; the **entity** objects return their own details.
- The outer loop matches step 2 ("for each module code entered"); the inner loop gathers each student's details.

## Question 3 [25 Marks]

### Question 3.a [12 Marks]

Analyse Figure 1 below which shows a high level system architecture diagram for a medical center, discuss each of the following in relation to the diagram: layering, partitioning, coupling, coherence. Do you think the system architecture shown in Figure 1 is an appropriate organization of the system into sub-systems (from a high level system design perspective)? Justify your answer.

**Figure 1: System Architecture Diagram**

```mermaid
flowchart TB
    subgraph MCS["&lt;&lt;Business System&gt;&gt; Medical Center System"]
        GUI["&lt;&lt;Client&gt;&gt;<br/>Windows GUI Client"]
        BE["&lt;&lt;subsystem&gt;&gt;<br/>Business Entities"]
        BR["&lt;&lt;subsystem&gt;&gt;<br/>Business Rules"]
        CC["&lt;&lt;subsystem&gt;&gt;<br/>Cross Cutting"]
        DAL["&lt;&lt;subsystem&gt;&gt;<br/>Data Access Layer"]
    end
    GUI -.-> BE
    GUI -.-> BR
    GUI -.-> CC
    BR -.-> BE
    BR -.-> CC
    BR -.-> DAL
    CC -.-> DAL
```

### Answer 3.a

**Layering:** the architecture has a presentation layer (Windows GUI Client), an application logic layer (Business Rules) and a data layer (Data Access Layer), with Business Entities and Cross Cutting used across layers. That is a sensible three-layer structure. It is **open** rather than strictly closed: the client calls Business Entities and Cross Cutting directly as well as Business Rules, and Cross Cutting calls the Data Access Layer.

**Partitioning:** the middle tier is split into peer subsystems with distinct responsibilities: Business Rules (logic and workflow), Business Entities (domain data: patients, doctors, appointments) and Cross Cutting (security, logging, exception handling, shared by everyone). This separates what changes for different reasons.

**Coupling:** each dependency arrow is coupling. Coupling is moderate: dependencies flow downwards and there are no cycles, which is good. But the client depends on three subsystems, and Cross Cutting depends on the Data Access Layer (for example to write audit logs), which ties a shared utility subsystem to persistence. The dependencies are on concrete subsystems, not interfaces, so a change inside one can ripple into its users.

**Coherence:** each subsystem groups closely related classes (entities together, rules together, data access together), so coherence is high. Cross Cutting is coherent only if it is limited to genuinely shared concerns; it must not become a dumping ground.

**Is it an appropriate organisation?** Broadly **yes**: clear layers, sensible partitions, high coherence and no circular dependencies, which matches standard multi-layer guidance for business systems. Improvements I would make:

- Hide each subsystem behind **interfaces** (Answer 3.b) to reduce coupling.
- Have the client go through Business Rules for all operations (closer to a closed architecture) instead of using Cross Cutting directly.
- Have Cross Cutting not depend on the Data Access Layer (for example, logging through an `ILogWriter` interface that the DAL implements), so it stays reusable.

### Question 3.b [13 Marks]

Interfaces are important in relation to designing to contract. Explain interfaces in this context. Develop and explain a revised version of Figure 1 showing the various subsystems realizing and depending on appropriate interfaces. Explain how the interfaces shown in your revised system architecture facilitate design flexibility.

### Answer 3.b

**Interfaces and design to contract.** An interface is a named set of operations (signatures only) that a subsystem promises to provide. It is a **contract** between provider and client: the provider guarantees the operations (and their pre- and post-conditions); the client relies only on the interface, never on the classes behind it. A subsystem's interface is often provided by a **façade** class.

```mermaid
flowchart TB
    subgraph MCS["«Business System» Medical Center System"]
        GUI["«Client»<br/>Windows GUI Client"]
        BR["«subsystem»<br/>Business Rules"]
        BE["«subsystem»<br/>Business Entities"]
        CC["«subsystem»<br/>Cross Cutting"]
        DAL["«subsystem»<br/>Data Access Layer"]
        IModel(("IModel"))
        IEnt(("IPatient / IDoctor /<br/>IAppointment"))
        ICC(("ILogger / ISecurity"))
        IDL(("IDataLayer"))
        ILW(("ILogWriter"))
    end
    BR --- IModel
    BE --- IEnt
    CC --- ICC
    DAL --- IDL
    DAL --- ILW
    GUI -.->|uses| IModel
    GUI -.->|uses| IEnt
    BR -.->|uses| IEnt
    BR -.->|uses| ICC
    BR -.->|uses| IDL
    CC -.->|uses| ILW
```

Each circle is an interface realised (provided) by the subsystem joined to it with a solid line; dashed arrows are dependencies on (uses of) the interface. Compared with Figure 1:

- Every dependency is now on an interface, not a concrete subsystem.
- The client depends only on `IModel` (and entity interfaces for display), not directly on Cross Cutting.
- Cross Cutting depends on `ILogWriter`, not the whole Data Access Layer.

**How the interfaces give design flexibility:**

- **Replaceability:** the Data Access Layer can be swapped (SQL Server → Oracle, or a web service) by providing another realisation of `IDataLayer`; Business Rules is unchanged.
- **Parallel development:** once interfaces are agreed, teams build subsystems independently.
- **Testability:** each subsystem can be unit tested with stubs or mocks realising the interfaces it needs.
- **Extensibility:** new clients (a web or mobile client) can use the same `IModel`; new entity types can be added by realising the interfaces.
- **Lower coupling:** a change inside a subsystem that keeps its interface doesn't affect any other subsystem.

## Question 4 [25 Marks]

### Question 4.a [8 Marks]

Clearly distinguish between the following: Association, Aggregration, Composition.

### Answer 4.a

All three are relationships between classes; they differ in how strongly the objects are tied together.

| Relationship    | Meaning                                                                                                                           | Lifetime                  | UML notation                                                                                | Example                                                                              |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------|---------------------------|---------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| **Association** | A general structural link: objects of one class know about and can send messages to objects of the other.                         | Independent.              | Plain line, optionally with name, role names, multiplicity and navigability arrow.          | `Lecturer` teaches `Module`.                                                         |
| **Aggregation** | A "whole–part" or "has-a" association where the part can exist without the whole and can be shared by several wholes.             | Parts outlive the whole.  | Line with a **hollow diamond** at the whole's end.                                          | A `Department` has `Lecturer`s; a lecturer still exists if the department is closed. |
| **Composition** | A strong form of aggregation: the part belongs to exactly one whole, and the whole is responsible for creating and destroying it. | Parts die with the whole. | Line with a **filled diamond** at the whole's end; part multiplicity at the whole end is 1. | An `Order` is composed of `OrderLine`s; deleting the order deletes its lines.        |

```mermaid
classDiagram
    Lecturer "1..*" -- "0..*" Module : teaches
    Department "1" o-- "0..*" Lecturer : has
    Order "1" *-- "1..*" OrderLine : contains
```

### Question 4.b [8 Marks]

Explain how to resolve one to many bi-directional associations during design. Illustrate your answer with examples. Your answer should include UML class diagrams before and after resolving the associations and a written explanation.

### Answer 4.b

A one-to-many **bi-directional** association must be turned into references in both classes during object design: the "one" side gets a **collection** of references, and the "many" side gets a **single** reference back.

**Before (analysis model):**

```mermaid
classDiagram
    class Department {
        name : String
    }
    class Lecturer {
        name : String
        employeeNumber : String
    }
    Department "1" -- "0..*" Lecturer : employs
```

**After (object design):**

```mermaid
classDiagram
    class Department {
        -name : String
        -lecturers : List~Lecturer~
        +getLecturers() List~Lecturer~
        +addLecturer(l : Lecturer)
        +removeLecturer(l : Lecturer)
    }
    class Lecturer {
        -name : String
        -employeeNumber : String
        -department : Department
        +getDepartment() Department
        +setDepartment(d : Department)
    }
    Department "1" --> "0..*" Lecturer : lecturers
    Lecturer "0..*" --> "1" Department : department
```

**Explanation:**

- `Department` gets `lecturers : List<Lecturer>` to navigate from the one to the many.
- `Lecturer` gets `department : Department` to navigate from the many to the one.
- The association is replaced by these attributes plus access methods.
- Because there are now **two** references describing **one** link, they must be kept consistent. The methods do this: `addLecturer(l)` adds `l` to the list *and* calls `l.setDepartment(this)` (removing `l` from its old department first); `removeLecturer` does the reverse. Clients never set one end without the other.

```csharp
public void addLecturer(Lecturer l)
{
    if (lecturers.Contains(l)) return;
    l.getDepartment()?.removeLecturer(l);  // leave the old department
    lecturers.Add(l);
    l.setDepartment(this);                  // keep the back reference consistent
}
```

If only one direction is ever traversed, the association is resolved **uni-directionally** instead: a reference on the source side only.

### Question 4.c [9 Marks]

Describe the advantages and disadvantages of the approach you explained in answering question 4b). Refer in your answer to link traversal frequency and minimisation of storage costs.

### Answer 4.c

**Advantages of the bi-directional approach:**

- **Fast traversal both ways:** a department's lecturers and a lecturer's department are each found directly, without searching. Good when **link traversal frequency** is high in both directions.
- **Simpler client code** for frequent navigations, and it mirrors the analysis model closely.

**Disadvantages:**

- **Storage cost:** each link is stored twice (once in the collection, once as the back reference), plus the collection overhead. With many objects this adds up, which conflicts with **minimising storage costs**.
- **Consistency cost:** every change must update both ends; forgetting one causes subtle bugs. The extra methods add code and testing.
- **Tighter coupling:** the two classes now depend on each other (a dependency cycle), so neither can be reused or tested alone as easily.
- **Persistence complexity:** mapping two references to one foreign key needs care.

**Relating it to traversal frequency and storage:**

- If one direction is traversed rarely, resolve the association **uni-directionally** (reference only on the frequently-traversed side) and find the reverse by searching when needed. This minimises storage and consistency work at the cost of slower rare traversals.
- Use bi-directional only when both directions are traversed **frequently enough** that the speed gain outweighs the storage and maintenance cost.
- For very frequent, expensive queries you can go further and store **derived** collections, deliberately spending more storage to save time.

## Question 5 [25 Marks]

### Question 5.a [6 Marks]

Iterative and incremental is one of the three basic axioms of the Unified Process (UP). Explain iterative and incremental in this context.

### Answer 5.a

**Iterative:** the project is divided into a series of mini-projects (**iterations**), each a complete pass through the workflows (requirements, analysis, design, implementation, test) that ends with an executable release. Each iteration is planned, carried out and evaluated, and its lessons and feedback shape the next. Risky and architecturally important parts are tackled in the early iterations.

**Incremental:** each iteration adds an **increment**: a new piece of working functionality on top of what the previous iterations built, so the system grows step by step until it is complete.

Together, "iterative and incremental" means the system is developed in repeated cycles, each delivering a bit more of a working system. This lets the team respond to changing requirements, get early feedback from users, find and remove risks early, and show real progress, instead of a single big-bang delivery at the end as in the waterfall model. (The other two UP axioms are *use case and risk driven* and *architecture-centric*.)

### Question 5.b [12 Marks]

Describe with the aid of a diagram the Unified Process (UP) structure. In the diagram clearly show the four phases, five core workflows and iterations of the UP. Does the amount of work done in each of the five core workflows remain constant as the project shifts through the phases of the Unified Process (UP)? Justify your answer.

### Answer 5.b

```mermaid
gantt
    title Unified Process: phases, iterations and workflow effort (indicative)
    dateFormat X
    axisFormat %s
    section Phases
    Inception          :p1, 0, 2
    Elaboration        :p2, 2, 6
    Construction       :p3, 6, 14
    Transition         :p4, 14, 16
    section Iterations
    I1                 :i1, 0, 2
    E1                 :e1, 2, 4
    E2                 :e2, 4, 6
    C1                 :c1, 6, 8
    C2                 :c2, 8, 10
    C3                 :c3, 10, 12
    C4                 :c4, 12, 14
    T1                 :t1, 14, 16
    section Requirements
    heavy              :crit, r1, 0, 6
    light              :r2, 6, 14
    section Analysis
    heavy              :crit, a1, 2, 8
    light              :a2, 8, 14
    section Design
    heavy              :crit, d1, 4, 12
    light              :d2, 12, 16
    section Implementation
    light              :im1, 2, 6
    heavy              :crit, im2, 6, 14
    light              :im3, 14, 16
    section Test
    light              :t0, 2, 8
    heavy              :crit, te1, 8, 16
```

The diagram shows the UP structure:

- **Four phases** in time order: Inception, Elaboration, Construction, Transition. Each ends in a milestone: lifecycle objectives, lifecycle architecture, initial operational capability, product release.
- **Iterations** within each phase (here 1 + 2 + 4 + 1); each iteration passes through all five workflows.
- **Five core workflows**: Requirements, Analysis, Design, Implementation, Test. The bars show where each one's effort is heaviest (red) and lighter. In the classic UP "humps" diagram each workflow is a band whose height varies across the phases.

**Does the amount of work in each workflow stay constant?** No. The effort shifts as the project moves through the phases:

| Workflow       | Where the effort peaks                                                                                           |
|----------------|------------------------------------------------------------------------------------------------------------------|
| Requirements   | Inception and Elaboration, when the use cases are found and detailed; it tails off in Construction.              |
| Analysis       | Elaboration, while the analysis model is built for the key use cases.                                            |
| Design         | Late Elaboration (the architecture) and early Construction.                                                      |
| Implementation | Construction, the bulk of the coding (some in Elaboration for the architectural baseline).                       |
| Test           | Rises through Construction and peaks at the end of Construction and in Transition (beta and acceptance testing). |

The workflows overlap and all happen in every iteration, but in different proportions. That is the point of the iterative structure: early iterations concentrate on understanding the problem and the architecture (removing risk), and later ones on building and testing the product.

### Question 5.c [7 Marks]

Explain the goals and focus of the Elaboration phase of the Unified Process (UP).

### Answer 5.c

**Goals of the Elaboration phase:**

- Analyse the problem domain thoroughly and capture the large majority (around 80%) of the requirements, detailing the architecturally significant use cases.
- Establish a sound **architecture** and build an executable **architectural baseline**: a skeleton system that implements the critical use cases end to end through all layers.
- Identify and remove (or mitigate) the highest **risks**: technical, requirements and staffing.
- Produce a realistic **plan** and estimates for the Construction phase.

**Focus:** mainly the requirements, analysis and design workflows (with some implementation and test for the baseline). The key deliverables are the use case model (mostly complete), the analysis model, the architecture description (the 4+1 views), the executable baseline, an updated risk list, the project plan for construction, and a preliminary user manual. Elaboration ends at the **Lifecycle Architecture milestone**: are the vision, requirements and architecture stable, have the main risks been addressed, and is the construction plan credible? If not, the project is rethought or cancelled before the expensive construction phase starts.

## Appendix A

**Use Case Documentation**

**Use Case Name:** View all students registered for a module.

**Participating Actor:** Lecturer

**Entry Conditions:**

1. A Lecturer wants to view student details for students registered for a module.
2. The View all students registered for a module function of the system has been invoked.

**Flow of Events:**

1. The system responds by displaying the View all students registered for a module form which requests the module code and click find and to click finish when finished.
2. The actor enters the module code and clicks find.
   1. (2.1) For each module code entered the system responds by displaying the module's details – module name, module credits, module contact hours and in a scrollable way displays details on all students registered on the module – student name, student number, student email address and requests the actor to click ok.
   2. (2.2) The actor clicks ok.
3. The actor clicks finish.

**Exit Conditions:**

1. The details of the students registered for a module have been displayed.

## Exam Notices

**Additional Attachments:** Exam Materials to accompany this paper: A. Appendix A

**PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
