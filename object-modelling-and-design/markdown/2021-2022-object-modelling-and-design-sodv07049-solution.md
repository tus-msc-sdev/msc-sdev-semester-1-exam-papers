# SODV07049 Object Modelling and Design: Spring Examinations 2022: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                   | [![png]][png-link] |
|------------------|---------------------------------------------------------------|--------------------|
|                  | [![md] Questions only][q-link]                                |                    |
| **Modification** | Feb 9, 2022 - 09:38                                           |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07049 - Object Modelling (3).pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2021-2022-object-modelling-and-design-sodv07049-paper.pdf>
[q-link]: <2021-2022-object-modelling-and-design-sodv07049-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2021-2022-object-modelling-and-design-sodv07049-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 3 Hours

**Instructions:** Answer any 4 questions. All questions carry equal marks, marks will be scaled to 100.

## Question 1 [25 Marks]

"The hardest part of building a software system is deciding precisely what to build. No other part of the conceptual work is as difficult as establishing the detailed technical requirements, including all of the interfaces to people, to machines, and to other software systems. No other part of the work so cripples the resulting system if done wrong. No other part is more difficult to rectify later" Brooks 1995. Mythical man-month.

### Question 1.a [12 Marks]

Do you think Brook's observation above is still as relevant today? Explain your answer.

### Answer 1.a

Yes. Brooks wrote this in 1975 (repeated in 1995), and it is still just as relevant, arguably more so:

- **Requirements are still the main cause of failure.** Industry studies (the Standish CHAOS reports, among others) keep listing incomplete requirements, changing requirements and lack of user involvement as top reasons projects fail or overrun.
- **The cost of late correction is still high.** An error in the requirements that survives into design, code and deployment means rework in all of them. Cloud deployment makes releasing a fix quicker, but it doesn't make building the wrong thing any cheaper.
- **Systems have more interfaces than ever.** Brooks mentions "interfaces to people, to machines, and to other software systems". Modern systems talk to web APIs, mobile apps, cloud services, payment providers and IoT devices, and must meet GDPR and accessibility law, so there are far more requirements to get right.
- **Agile changed how, not whether.** Agile methods accept that requirements can't be fully fixed up front, so they elicit them continuously through user stories, short iterations and constant customer feedback. That is a response to Brooks' point, not a contradiction of it: the hard part is still deciding what to build, it is just done in smaller pieces.
- **Users still find it hard to say what they want.** Prototyping, scenarios and use cases exist because the communication gap between client (application domain) and developer (solution domain) hasn't gone away.

What has changed is that we have better tools for it: UML use cases and scenarios, rapid prototyping, iterative processes, and automated acceptance tests that turn requirements into checks. But the observation itself is still accurate.

### Question 1.b [13 Marks]

Explain how you are equipped to handle the challenges that Brook's poses above justifying your answer with examples of work you undertook for this module or for the group project module.

### Answer 1.b

This module and the group project gave me a set of techniques that address each part of Brooks' challenge:

| Brooks' challenge                         | How I am equipped                                                                                                                                                                                  | Example                                                                                                                                                                           |
|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Deciding precisely what to build          | Requirements elicitation: identifying actors, scenarios and use cases with the client.                                                                                                             | In the group project we wrote concrete scenarios with our client before any design and turned them into documented use cases (entry conditions, flow of events, exit conditions). |
| Detailed technical requirements           | Refining use cases with exceptional flows, and identifying non-functional requirements (FURPS+).                                                                                                   | We added "item already booked" and "user not registered" flows, and turned "fast" into "results within 2 seconds".                                                                |
| Interfaces to people                      | Screen mockups and prototypes reviewed with users; boundary objects in analysis.                                                                                                                   | Our mockups for each use case were changed twice after client feedback, before coding.                                                                                            |
| Interfaces to machines and other software | Identifying external systems as actors; system design with subsystems and interfaces.                                                                                                              | The college login system appeared as an actor; our design hid it behind an `IAuthentication` interface.                                                                           |
| Errors cripple the system if done wrong   | Analysis modelling (class and sequence diagrams) to check the use cases are complete and consistent; reviews against correctness, completeness, consistency, ambiguity, realism and verifiability. | Drawing the sequence diagram for "Return equipment" showed the use case never recorded damage, so we fixed the use case.                                                          |
| Difficult to rectify later                | Iterative development, traceability and change control, and designing to interfaces so changes stay local.                                                                                         | Requirement IDs were traced to classes and tests, so when the client changed the booking rules we knew exactly what to update.                                                    |

## Question 2 [25 Marks]

### Question 2.a [10 Marks]

Examine the case documentation in Appendix A and do the following for the View Lecturer Details assigned to a Department use case: Develop an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations, appropriate relationships and a screen mockup.

### Answer 2.a

The use case navigates **Department → assigned Lecturers → one lecturer's details**.

```mermaid
classDiagram
    direction LR
    class ViewDepartmentLecturersForm {
        <<boundary>>
        -lstDepartments : ListBox
        -lstLecturers : ListBox
        -txtLecturerDetails : TextBox
        -btnFinish : Button
        +displayDepartments(departments)
        +displayLecturers(lecturers)
        +displayLecturerDetails(lecturer)
    }
    class ViewDepartmentLecturersControl {
        <<control>>
        +getAllDepartments() DepartmentList
        +getLecturersForDepartment(deptName : String) LecturerList
        +getLecturerDetails(employeeNumber : String) Lecturer
    }
    class DepartmentList {
        <<multi-object>>
        -departments : List~Department~
        +getAll() List~Department~
        +findDepartment(deptName : String) Department
    }
    class Department {
        <<entity>>
        -departmentName : String
        +getDepartmentName() String
        +getLecturers() LecturerList
    }
    class LecturerList {
        <<multi-object>>
        -lecturers : List~Lecturer~
        +getAll() List~Lecturer~
        +findLecturer(employeeNumber : String) Lecturer
    }
    class Lecturer {
        <<entity>>
        -name : String
        -employeeNumber : String
        -officeNumber : String
        -dateHired : Date
        -dateAssignedToDepartment : Date
        -qualifications : String
        +getSummary() String
        +getDetails() String
    }
    ViewDepartmentLecturersForm --> ViewDepartmentLecturersControl
    ViewDepartmentLecturersControl --> DepartmentList
    DepartmentList "1" o-- "0..*" Department : contains
    Department "1" --> "1" LecturerList : assigned
    LecturerList "1" o-- "0..*" Lecturer : contains
```

**Screen mockup:**

```text
+------------------------------------------------------------------+
| View Lecturer Details assigned to a Department                   |
+------------------------------------------------------------------+
| Departments            | Lecturers (double click)                |
| (double click)         |                                         |
| +--------------------+ | +-------------------------------------+ |
| | Computing        ^ | | | Mary Giblin        L0101          ^ | |
| | Engineering        | | | John Murphy        L0154            | |
| | Business         v | | | Clare Quinn        L0172          v | |
| +--------------------+ | +-------------------------------------+ |
|                                                                  |
| Lecturer details                                                 |
| Name: John Murphy             Employee number: L0154             |
| Office number: E2-14          Date hired: 01/09/2012             |
| Date assigned to department: 01/09/2019                          |
| Qualifications: MSc Computing, PhD Software Engineering          |
|                                                    [ Finish ]    |
+------------------------------------------------------------------+
```

### Question 2.b [15 Marks]

Explain what sequence diagrams show. Develop and explain a UML sequence diagram modelling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

### Answer 2.b

**What sequence diagrams show.** A sequence diagram shows the objects that take part in a use case and the messages between them, in time order down the page. Lifelines show each object's existence, activation bars show when it is busy, and arrows show calls and returns. It shows how behaviour is shared out among boundary, control and entity objects, and each message identifies an operation of the receiver's class.

```mermaid
sequenceDiagram
    actor P as :TUSPresident
    participant F as «boundary»<br/>:ViewDepartmentLecturersForm
    participant C as «control»<br/>:ViewDepartmentLecturersControl
    participant DL as «multi-object»<br/>:DepartmentList
    participant D as «entity»<br/>aDept:Department
    participant LL as «multi-object»<br/>:LecturerList
    participant L as «entity»<br/>aLecturer:Lecturer

    P->>F: invoke function
    activate F
    F->>C: getAllDepartments()
    activate C
    C->>DL: getAll()
    DL-->>C: departments
    C-->>F: department names
    deactivate C
    F-->>P: display department names (scrollable)

    loop for each department double clicked
        P->>F: double click department
        F->>C: getLecturersForDepartment(deptName)
        activate C
        C->>DL: findDepartment(deptName)
        DL-->>C: aDept
        C->>D: getLecturers()
        D-->>C: lecturerList
        C->>LL: getAll()
        LL-->>C: names, employee numbers
        C-->>F: lecturers
        deactivate C
        F-->>P: display lecturers (scrollable)
        P->>F: double click lecturer
        F->>C: getLecturerDetails(employeeNumber)
        activate C
        C->>LL: findLecturer(employeeNumber)
        LL-->>C: aLecturer
        C->>L: getDetails()
        L-->>C: details
        C-->>F: details
        deactivate C
        F-->>P: display lecturer's details
    end
    P->>F: click Finish
    deactivate F
```

- Naming convention `objectName:ClassName`, with stereotypes for each object category.
- Steps 2.1 to 2.3 sit inside the loop for each department; unlike later papers, the flow lets the president pick one lecturer per department.
- The control object coordinates, the multi-objects find, and the entities report their own data; the actor only touches the boundary.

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

### Answer 3.a

The association `Person "1" -- "0..*" CovidVaccination` (is administered) is resolved by asking which way each use case traverses it. "Search for un-vaccinated people" goes from person to vaccinations; "Display Person's Details" lists a person's vaccinations. So each `Person` holds a list of its `CovidVaccination` objects. Each `CovidVaccination` also holds a reference back to its `Person` (who was vaccinated), so a vaccination record can be reported on its own.

```mermaid
classDiagram
    class IModel {
        <<interface>>
        +administerCovidVaccine(ppsn : String, vaccine : ICovidVaccination) Boolean
        +getPerson(ppsn : String) IPerson
        +searchUnvaccinatedPeople() List~IPerson~
    }
    class Model {
        -userList : List~IHseUser~
        -personList : List~IPerson~
        -covidVaccinationList : List~ICovidVaccination~
        -dataLayer : IDataLayer
        +getDataLayer() IDataLayer
        +addUser(theUser : IHseUser)
        +login(aUserName : String, aPass : String) Boolean
        +getPersonList() List~IPerson~
        +administerCovidVaccine(ppsn : String, vaccine : ICovidVaccination) Boolean
        +getPerson(ppsn : String) IPerson
        +searchUnvaccinatedPeople() List~IPerson~
    }
    class Person {
        -name : String
        -address : String
        -socialSecurityNumber : String
        -dateOfBirth : Date
        -phoneNumber : String
        -vaccinations : List~ICovidVaccination~
        +getSocialSecurityNumber() String
        +getVaccinations() List~ICovidVaccination~
        +addVaccination(v : ICovidVaccination)
        +hasBeenVaccinated() Boolean
        +getDetails() String
    }
    class CovidVaccination {
        -vaccinationId : String
        -name : String
        -manufacturer : String
        -dateAdministered : Date
        -dosageInML : Integer
        -person : IPerson
        +getPerson() IPerson
        +setPerson(p : IPerson)
    }
    Model ..|> IModel
    Person ..|> IPerson
    CovidVaccination ..|> ICovidVaccination
    Model "1" --> "0..*" IPerson : personList
    Model "1" --> "0..*" ICovidVaccination : covidVaccinationList
    Person "1" --> "0..*" ICovidVaccination : vaccinations
    CovidVaccination "0..*" --> "1" IPerson : person
```

| Change                                                            | Reason                                                                                                 |
|-------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| `personList` and `covidVaccinationList` in `Model`                | Lists the forms need, held in one place behind `IModel`.                                               |
| `vaccinations : List<ICovidVaccination>` in `Person`              | Resolves the 0..* end, used to display a person's vaccinations and to search for un-vaccinated people. |
| `person : IPerson` in `CovidVaccination`                          | Resolves the 1 end, so a vaccination knows who received it.                                            |
| `vaccinationId` key                                               | Each vaccination record is uniquely identified for the database.                                       |
| `hasBeenVaccinated()`                                             | The rule lives with the data it uses.                                                                  |
| `administerCovidVaccine`, `getPerson`, `searchUnvaccinatedPeople` | One operation per use case on `IModel`/`Model`.                                                        |

`administerCovidVaccine` sets both ends (`vaccine.setPerson(p)`, `p.addVaccination(vaccine)`), adds to `covidVaccinationList` and saves through `dataLayer`.

### Question 3.b [7 Marks]

Assuming that the Search for un-vaccinated people use case displays details on any people who have never been administered a Covid Vaccination when the search button is clicked, develop and explain commented C# code (or pseudocode) for the Search for un-vaccinated people on the Search for un-vaccinated people form.

### Answer 3.b

```csharp
// Model.cs (Business Rules)
// Returns everyone who has never been administered a Covid vaccination.
public List<IPerson> searchUnvaccinatedPeople()
{
    List<IPerson> unvaccinated = new List<IPerson>();
    foreach (IPerson person in personList)      // every person the model holds
    {
        if (!person.hasBeenVaccinated())        // empty vaccinations list
            unvaccinated.Add(person);
    }
    return unvaccinated;
}

// Person.cs (Business Entities)
public bool hasBeenVaccinated()
{
    return vaccinations.Count > 0;
}

// FormSearchUnvaccinated.cs (Client Layer): the Search button
private void btnSearch_Click(object sender, EventArgs e)
{
    lstPeople.Items.Clear();
    List<IPerson> result = theModel.searchUnvaccinatedPeople();  // via IModel only
    foreach (IPerson p in result)
        lstPeople.Items.Add(p.getDetails());   // name, address, PPSN, date of birth, phone
    lblCount.Text = result.Count + " people have never been vaccinated";
}
```

### Question 3.c [8 Marks]

Do your answers for Question 3 parts a) and b) support high frequency use of the Search for un-vaccinated people use case. Explain your answer. Explain how link traversal frequency impacts the way associations are resolved.

### Answer 3.c

Yes, reasonably. Each `Person` object holds its own list of vaccinations, so the search is one pass through `personList` in memory, checking `vaccinations.Count`. There is no database round trip and no matching of vaccination records against people, so the search is O(n) and fast enough for frequent use.

Link traversal frequency is what decides this. The reference was placed on the `Person` side because that is the direction the frequent search traverses. Had the association been resolved only on the `CovidVaccination` side (each vaccination pointing to its person), the search would have to scan every vaccination for every person (O(n × m)), which would be too slow at HSE scale. If the search were run extremely often over millions of people, a further optimisation is to keep an `unvaccinatedPeople` list (or a count) in the model, updated each time a vaccine is administered: faster searches at the cost of extra storage and keeping the list consistent.

## Question 4 [25 Marks]

### Question 4.a [5 Marks]

The application of design patterns is becoming more prevalent in modern software development. State what design patterns are and what they are composed of.

### Answer 4.a

A **design pattern** is a named, proven, reusable solution to a problem that recurs in software design within a particular context. Patterns capture the experience of expert designers (the Gang of Four catalogue of 23 creational, structural and behavioural patterns) so it can be reused rather than rediscovered.

A pattern is composed of four essential elements:

| Element          | Meaning                                                                                                                                                             |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Name**         | A short name that becomes part of the design vocabulary ("use an Observer here").                                                                                   |
| **Problem**      | When to apply it: the problem and its context, including conditions that must hold.                                                                                 |
| **Solution**     | The classes and objects, their relationships, responsibilities and collaborations, as an abstract template (usually a UML class diagram) rather than concrete code. |
| **Consequences** | The results and trade-offs of applying it: its effect on flexibility, extensibility, portability and performance.                                                   |

### Question 4.b [8 Marks]

Explain four advantages of application of design patterns.

### Answer 4.b

1. **Reuse of proven solutions.** Patterns have been used and refined in many systems, so applying one lowers design risk and avoids reinventing (and getting wrong) a solution.
2. **Shared vocabulary.** Saying "this is a Singleton" or "we'll use the Observer here" communicates a whole design in a word, making design discussions, reviews and documentation faster and clearer.
3. **Flexible, maintainable designs.** Most patterns are built on programming to interfaces, composition over inheritance and encapsulating what varies, so the design is loosely coupled and easier to change and extend.
4. **Better quality and testability.** Loose coupling means components can be replaced by stubs in unit tests, and the well-understood structure makes the code easier for new developers to read and maintain.

Others: patterns speed up development of experienced teams, and they help less experienced developers learn good object-oriented design.

### Question 4.c [12 Marks]

Describe a design pattern of your choice stating clearly it's purpose and description. Describe what you consider would be a situation in which the design pattern could be usefully applied and develop and explain UML diagram(s) showing application of the design pattern.

### Answer 4.c

**Pattern: Observer** (behavioural).

**Purpose:** define a one-to-many dependency between objects so that when one object (the subject) changes state, all its dependants (observers) are notified and updated automatically, without the subject knowing their concrete classes.

**Description:** the subject keeps a list of observers that realise an `IObserver` interface. Observers register with `attach()` and remove themselves with `detach()`. When the subject's state changes it calls `notify()`, which calls `update()` on every observer; each observer then reads the state it needs.

**Situation where it is useful:** the HSE vaccination system above. When a Covid vaccine is administered, several screens must refresh: the person details form, the "un-vaccinated people" search results, and a dashboard showing daily vaccination totals. Without Observer the `Model` would need to know about every form; with Observer the forms register themselves and the model just notifies.

```mermaid
classDiagram
    class ISubject {
        <<interface>>
        +attach(o : IObserver)
        +detach(o : IObserver)
        +notifyObservers()
    }
    class IObserver {
        <<interface>>
        +update(subject : ISubject)
    }
    class Model {
        -observers : List~IObserver~
        -personList : List~IPerson~
        +attach(o : IObserver)
        +detach(o : IObserver)
        +notifyObservers()
        +administerCovidVaccine(ppsn : String, v : ICovidVaccination) Boolean
    }
    class FormPersonDetails {
        +update(subject : ISubject)
    }
    class FormUnvaccinatedSearch {
        +update(subject : ISubject)
    }
    class FormVaccinationDashboard {
        +update(subject : ISubject)
    }
    Model ..|> ISubject
    FormPersonDetails ..|> IObserver
    FormUnvaccinatedSearch ..|> IObserver
    FormVaccinationDashboard ..|> IObserver
    Model "1" o-- "0..*" IObserver : observers
```

```mermaid
sequenceDiagram
    actor N as :Nurse
    participant F as :FormAdministerVaccine
    participant M as :Model
    participant D as :FormVaccinationDashboard
    participant U as :FormUnvaccinatedSearch
    N->>F: enter vaccine details, click Save
    F->>M: administerCovidVaccine(ppsn, v)
    M->>M: notifyObservers()
    M->>D: update(this)
    D->>M: getTodaysTotal()
    M->>U: update(this)
    U->>M: searchUnvaccinatedPeople()
```

**Consequences:** the subject and observers are loosely coupled (the model only knows `IObserver`), new observers can be added without changing the model, and broadcast updates come for free. The costs are unexpected cascades of updates if observers change the subject, and observers being notified of changes they don't care about.

## Question 5 [25 Marks]

### Question 5.a [11 Marks]

Give a definition of Software Engineering in your own words and explain what problems you think led to the development of the software engineering discipline.

### Answer 5.a

**Definition (in my own words):** software engineering is the disciplined, systematic application of engineering principles, methods and tools to the specification, design, construction, testing, deployment and maintenance of software, so that good-quality software is delivered on time and within budget, in an environment where the requirements and technology keep changing.

Bruegge and Dutoit describe it as a **modelling**, **problem-solving**, **knowledge-acquisition** and **rationale-driven** activity.

**Problems that led to the discipline: the "software crisis"** (named at the 1968 NATO conference in Garmisch, where the term "software engineering" was coined):

| Problem                            | What it looked like                                                                                                                                            |
|------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Growing size and complexity        | Hardware became powerful enough for very large systems (OS/360, air traffic control) that no individual could understand, and ad-hoc programming didn't scale. |
| Late and over-budget projects      | Projects routinely overran by large amounts or were cancelled.                                                                                                 |
| Poor quality and unreliability     | Software was full of defects; some failures were dangerous (the Therac-25 radiation overdoses) or very expensive (the Ariane 5 launch failure).                |
| Software that didn't meet the need | Systems were delivered that didn't do what users wanted, because requirements were poorly understood.                                                          |
| Hard to maintain                   | Code with no design or documentation was very costly to change, and maintenance came to dominate the budget.                                                   |
| Poor estimation and management     | There was no reliable way to plan, estimate or track progress ("adding manpower to a late software project makes it later", Brooks).                           |

These led to treating software development as engineering: defined processes (waterfall, then iterative ones such as the Unified Process and agile), modelling notations (UML), design principles (abstraction, modularity, low coupling, high coherence), and testing, quality assurance and project management.

### Question 5.b [14 Marks]

Explain both modelling and problem-solving activities in relation to Software Engineering. Explain how these activities applied to a software project such as the work you undertook for the group project module.

### Answer 5.b

**Modelling.** A model is an abstraction of a system that keeps only the details relevant to a purpose, so a complex system can be understood. Software engineers build several models:

- of the **application domain** (the client's world: departments, lecturers, vaccinations), and
- of the **solution domain** (the system: forms, model classes, data layer, database).

In UML this means the functional model (use cases), the object model (class diagrams) and the dynamic model (sequence and state diagrams), then system design models (subsystems, deployment) and object design models.

**Problem solving.** Software engineering is a problem-solving activity because there is no algorithm that produces a system from a vague need; engineers search for an acceptable solution under constraints of time, budget and changing requirements. The steps are:

1. Formulate the problem (requirements elicitation).
2. Analyse the problem (analysis).
3. Search for solutions (system design).
4. Decide on the appropriate solution (object design, recording the rationale).
5. Specify the solution (implementation).

Evaluation runs throughout (reviews and testing), and earlier steps are revisited as things are learned.

**How these applied in the group project:**

| Activity              | What we did                                                                                                                                                                          |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Formulate the problem | Met the client and wrote scenarios and use cases for booking lab equipment: an application-domain model in the client's terms.                                                       |
| Analyse               | Built analysis class diagrams (entity, boundary, control objects) and sequence diagrams, which showed missing steps in the use cases.                                                |
| Search for solutions  | Compared a desktop client with a web application and chose a three-layer architecture (UI, business rules with the Model View pattern, data layer over SQL Server).                  |
| Decide                | Recorded why: web gave access from any lab PC; interfaces between layers made it testable. When the client changed the booking rules, the rationale told us what was safe to change. |
| Specify and implement | Coded in C# from the object design, with unit tests against stub data layers.                                                                                                        |
| Evaluate              | Client demos each sprint and peer reviews of models and code fed changes back into the models.                                                                                       |

The models were how we understood the problem and communicated with the client and each other; the problem-solving cycle was how we moved from the client's vague need to a working, tested system.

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
