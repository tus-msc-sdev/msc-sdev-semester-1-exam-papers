# SODV07056 Object Modelling and Design: Winter Examinations 2025: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                                  | [![png]][png-link] |
|------------------|------------------------------------------------------------------------------|--------------------|
|                  | [![md] Questions only][q-link]                                               |                    |
| **Modification** | Oct 21, 2025 - 11:15                                                         |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07056 - Object Modelling and Design-9JWxKqs.pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2025-2026-object-modelling-and-design-sodv07056-paper.pdf>
[q-link]: <2025-2026-object-modelling-and-design-sodv07056-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-object-modelling-and-design-sodv07056-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer any 3 questions. All questions carry equal marks, marks will be scaled to 100.

## Question 1 [33 Marks]

According to Brooks "The hardest part of building a software system is deciding precisely what to build".

Answer a) and b) below and you may refer to work you undertook for this module or for the group project module in your answers.

### Question 1.a [16 Marks]

Explain how you would minimise injection of requirements errors.

### Answer 1.a

Brooks' point is that the expensive mistakes are made before any code is written. A requirement error found in testing or after delivery costs many times more to fix than the same error found during elicitation, because the design, code, tests and documents built on it all have to change. Minimising injection means stopping the error getting into the specification in the first place.

**How I would minimise injection of requirements errors:**

| Practice                                   | How it stops errors getting in                                                                                                                                                             |
|--------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Identify all the actors first              | Every kind of user (and external system) is found, so no group's needs are missing. In our group project we listed lecturer, student and administrator before writing a single use case.   |
| Write concrete scenarios with the client   | A scenario uses real names and values ("Mary enters module code SODV07056 and clicks Find"). Clients can spot what's wrong in a story far more easily than in an abstract statement.       |
| Generalise scenarios into use cases        | Use cases are written in the client's language with a fixed template (actor, entry conditions, flow of events, exit conditions, special requirements), so nothing is left out by accident. |
| Refine use cases                           | Add the alternative and exceptional flows (invalid input, nothing found, cancel), which is where most missed requirements hide.                                                            |
| Identify relationships between use cases   | `<<include>>` and `<<extend>>` remove duplicated text, so one behaviour is described once and can't be described two different ways.                                                       |
| Identify non-functional requirements early | Usability, performance, reliability, security and so on (FURPS+) are agreed with the client rather than assumed by developers.                                                             |
| Keep a glossary                            | One meaning per term, agreed by client and developers, stops ambiguity ("order", "customer", "certification").                                                                             |
| Use prototypes and screen mockups          | The client sees the forms the use cases describe and corrects misunderstandings before analysis starts.                                                                                    |
| Iterate in short cycles                    | Requirements are elicited, modelled and shown back to the client several times (Unified Process inception and elaboration), so the specification matures and stabilises.                   |
| Trace each requirement to its source       | Every requirement has an owner who can be asked; invented "gold-plated" requirements are spotted.                                                                                          |

The common thread is **communication**: the client knows the application domain and the developers know the solution domain, and use cases and scenarios are the bridge between the two.

### Question 1.b [17 Marks]

Describe the approach you would take to detecting (already injected) requirements errors.

### Answer 1.b

Errors that are already in the specification have to be found by **reviewing and validating** it against what the client really needs. The approach I would take:

1. **Review against the quality criteria for a specification.** Check each requirement and the specification as a whole:

   | Criterion   | Question to ask                                                                           |
   |-------------|-------------------------------------------------------------------------------------------|
   | Correct     | Does it represent the client's view of the system?                                        |
   | Complete    | Are all possible scenarios through the system described, including exceptional behaviour? |
   | Consistent  | Does any requirement contradict another?                                                  |
   | Unambiguous | Can it be read only one way?                                                              |
   | Realistic   | Can the system be built within the constraints?                                           |
   | Verifiable  | Can a repeatable test show the system meets it?                                           |
   | Traceable   | Can each requirement be followed to its source and on into the design?                    |

2. **Walkthroughs and inspections with the client and users.** Walk through every use case step by step with the people who will use the system. In our group project the client walkthrough of the "Register student" use case found a missing step for students who were already on the system.

3. **Build the analysis model from the use cases.** Building the functional model (use cases), the object model (class diagrams) and the dynamic model (sequence and state diagrams) is itself a check: if a sequence diagram can't be drawn for a use case, or an entity object has no attributes that any use case needs, the use case is incomplete or inconsistent.

4. **Prototype and usability-test.** Screen mockups and throwaway prototypes let users try the flow of events; mismatches show up as confusion or missing fields.

5. **Write acceptance tests from the requirements.** Writing a test case for each requirement shows at once which requirements aren't verifiable or are ambiguous.

6. **Check traceability.** A traceability matrix (requirement → use case → class → test) shows requirements that nothing implements and design elements that no requirement asked for.

7. **Manage changes.** When an error is found, record it, assess its impact through the traceability links, and re-review the affected use cases so the fix doesn't inject new errors.

## Question 2 [33 Marks]

### Question 2.a [14 Marks]

Examine the case documentation in Appendix A and do the following for the View software development staff details assigned to a team:

Develop an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations, appropriate relationships and a screen mockup.

### Answer 2.a

The use case navigates **Team → assigned staff → one staff member's full details**. The entity objects are `Team` and `StaffMember`; the multi-objects are the list of all teams and the list of staff assigned to a team.

```mermaid
classDiagram
    direction LR
    class ViewTeamStaffForm {
        <<boundary>>
        -lstTeams : ListBox
        -lstStaff : ListBox
        -txtStaffDetails : TextBox
        -btnFinish : Button
        +displayTeams(teams)
        +displayStaff(staff)
        +displayStaffDetails(member)
    }
    class ViewTeamStaffControl {
        <<control>>
        +getAllTeams() TeamList
        +getStaffForTeam(teamName : String) StaffList
        +getStaffDetails(employeeNumber : String) StaffMember
    }
    class TeamList {
        <<multi-object>>
        -teams : List~Team~
        +getAllTeams() List~Team~
        +findTeam(teamName : String) Team
    }
    class Team {
        <<entity>>
        -teamName : String
        -dateCreated : Date
        +getTeamName() String
        +getAssignedStaff() StaffList
    }
    class StaffList {
        <<multi-object>>
        -staff : List~StaffMember~
        +getAll() List~StaffMember~
        +findStaff(employeeNumber : String) StaffMember
    }
    class StaffMember {
        <<entity>>
        -name : String
        -employeeNumber : String
        -phoneNumber : String
        -dateHired : Date
        -dateAssignedToTeam : Date
        -qualifications : String
        -lastAppraisalRating : String
        +getSummary() String
        +getFullDetails() String
    }
    ViewTeamStaffForm --> ViewTeamStaffControl
    ViewTeamStaffControl --> TeamList
    TeamList "1" o-- "0..*" Team : contains
    Team "1" --> "1" StaffList : assigned staff
    StaffList "1" o-- "0..*" StaffMember : contains
```

- **Entity objects** (`Team`, `StaffMember`) hold the persistent information named in the flow of events.
- **Multi-objects** (`TeamList`, `StaffList`) are collections of entity objects with the operations to find one member (`findTeam`, `findStaff`). A team "is assigned" many staff members, so `Team` owns a `StaffList`.
- **Boundary object** (`ViewTeamStaffForm`) is the form the actor uses; **control object** (`ViewTeamStaffControl`) runs the use case.

**Screen mockup:**

```text
+------------------------------------------------------------------+
| View software development staff assigned to a team               |
+------------------------------------------------------------------+
| Teams (double click)   | Staff in team (double click)            |
| +--------------------+ | +-------------------------------------+ |
| | Phoenix          ^ | | | Aoife Byrne       E1023           ^ | |
| | Atlas              | | | Liam Walsh        E1087             | |
| | Orion            v | | | Sinead Kelly      E1102           v | |
| +--------------------+ | +-------------------------------------+ |
|                                                                  |
| Staff member details                                             |
| Name: Liam Walsh            Employee number: E1087               |
| Phone: 087 1234567          Date hired: 03/02/2021               |
| Date assigned to team: 10/01/2025                                |
| Qualifications: BSc Software Development, Scrum Master           |
| Last performance appraisal rating: Exceeds expectations          |
|                                                    [ Finish ]    |
+------------------------------------------------------------------+
```

### Question 2.b [19 Marks]

Explain how sequence diagrams relate to classes. Develop and explain a UML sequence diagram modelling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

### Answer 2.b

**How sequence diagrams relate to classes.** A sequence diagram shows *objects* (instances of the classes in the class diagram) and the messages between them over time for one use case. Every message sent to an object must be an operation of that object's class, so drawing the sequence diagram finds the operations (and sometimes new classes) the class diagram needs. The classes give the static structure; the sequence diagrams give the dynamic behaviour that justifies it. Naming convention used: `objectName:ClassName`, with stereotypes «boundary», «control», «entity» and «multi-object».

```mermaid
sequenceDiagram
    actor SL as :ScrumLeader
    participant F as «boundary»<br/>:ViewTeamStaffForm
    participant C as «control»<br/>:ViewTeamStaffControl
    participant TL as «multi-object»<br/>:TeamList
    participant T as «entity»<br/>aTeam:Team
    participant SLst as «multi-object»<br/>:StaffList
    participant S as «entity»<br/>aMember:StaffMember

    SL->>F: invoke function
    activate F
    F->>C: getAllTeams()
    activate C
    C->>TL: getAllTeams()
    TL-->>C: teams
    C-->>F: teams
    deactivate C
    F-->>SL: display team names (scrollable)

    loop for each team double clicked
        SL->>F: double click team name
        F->>C: getStaffForTeam(teamName)
        activate C
        C->>TL: findTeam(teamName)
        TL-->>C: aTeam
        C->>T: getAssignedStaff()
        T-->>C: staffList
        C->>SLst: getAll()
        SLst-->>C: staff (names, employee numbers)
        C-->>F: staff
        deactivate C
        F-->>SL: display assigned staff (scrollable)

        loop for each staff member double clicked
            SL->>F: double click staff member
            F->>C: getStaffDetails(employeeNumber)
            activate C
            C->>SLst: findStaff(employeeNumber)
            SLst-->>C: aMember
            C->>S: getFullDetails()
            S-->>C: full details
            C-->>F: full details
            deactivate C
            F-->>SL: display full details
        end
    end
    SL->>F: click Finish
    deactivate F
```

Explanation:

- The **actor** only talks to the **boundary object**; the form never touches entities directly.
- The **control object** is created for the use case and coordinates it: it asks the multi-objects for the right entity and the entity for its data.
- The two **loops** match step 2 and step 2.2 of the flow of events.
- The **multi-objects** do the searching (`findTeam`, `findStaff`), which keeps that logic out of the control object.
- Every message here becomes an operation in the class diagram in Answer 2.a.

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
        class IUser {
            <<interface>>
        }
        class IMedicalCertification {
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
        class MedicalCertification {
            -name : String
            -dateIssued : Date
            -expiryDate : Date
            -status : String
            -certifyingBody : String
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
    User ..|> IUser
    MedicalCertification ..|> IMedicalCertification
    MedicalStaff ..|> IMedicalStaff
    Model --> IUser
    Model --> IMedicalCertification
    Model --> IMedicalStaff
    MedicalCertification "1..N" -- "1" MedicalStaff : certifies
```

Notes on the diagram:

- Three packages: **Client Layer**, and a **Business Layer** containing the **Business Rules** and **Business Entities** packages.
- The interfaces (`IModel`, `IUser`, `IMedicalCertification`, `IMedicalStaff`) are drawn as lollipops; the forms and `Model` use them through plain lines.
- `MedicalStaff`'s `qualifications` attribute is typed `Sring` on the paper.

### Question 3.a [15 Marks]

Draw an updated class diagram making appropriate changes including lists you add to the model class to support implementation of the following three use cases: Record medical certification for medical staff, Display all current medical certifications, Search for uncertified medical staff. Explain the changes you made to the class diagram including an explanation of how you resolved the association between the `MedicalCertification` and `MedicalStaff` classes. Show the type of any attributes and the signature of any methods you add.

### Answer 3.a

The association `MedicalCertification "1..N" -- "1" MedicalStaff` is resolved by deciding which direction is traversed. "Display all current medical certifications" goes from certification to staff (who holds it); "Search for uncertified medical staff" goes from staff to certifications. So the association is made **bi-directional**: each `MedicalCertification` holds a reference to its `MedicalStaff`, and each `MedicalStaff` holds a list of its certifications. The model gets the lists the use cases need.

```mermaid
classDiagram
    class IModel {
        <<interface>>
        +recordCertification(employeeNumber : String, cert : IMedicalCertification) Boolean
        +getCurrentCertifications() List~IMedicalCertification~
        +searchUncertifiedStaff() List~IMedicalStaff~
    }
    class Model {
        -userList : List~IUser~
        -medicalStaffList : List~IMedicalStaff~
        -medicalCertificationList : List~IMedicalCertification~
        -dataLayer : IDataLayer
        +getDataLayer() IDataLayer
        +addUser(theUser : IUser)
        +login(aUserName : String, aPass : String) Boolean
        +getMedicalStaffList() List~IMedicalStaff~
        +getMedicalCertificationList() List~IMedicalCertification~
        +recordCertification(employeeNumber : String, cert : IMedicalCertification) Boolean
        +getCurrentCertifications() List~IMedicalCertification~
        +searchUncertifiedStaff() List~IMedicalStaff~
    }
    class IMedicalStaff {
        <<interface>>
    }
    class MedicalStaff {
        -employeeNumber : String
        -name : String
        -address : String
        -qualifications : String
        -dateHired : Date
        -certifications : List~IMedicalCertification~
        +getEmployeeNumber() String
        +getCertifications() List~IMedicalCertification~
        +addCertification(cert : IMedicalCertification)
        +hasCurrentCertification() Boolean
    }
    class IMedicalCertification {
        <<interface>>
    }
    class MedicalCertification {
        -certificationId : String
        -name : String
        -dateIssued : Date
        -expiryDate : Date
        -status : String
        -certifyingBody : String
        -medicalStaff : IMedicalStaff
        +getMedicalStaff() IMedicalStaff
        +setMedicalStaff(staff : IMedicalStaff)
        +isCurrent() Boolean
    }
    Model ..|> IModel
    MedicalStaff ..|> IMedicalStaff
    MedicalCertification ..|> IMedicalCertification
    Model "1" --> "0..*" IMedicalStaff : medicalStaffList
    Model "1" --> "0..*" IMedicalCertification : medicalCertificationList
    MedicalStaff "1" --> "0..*" IMedicalCertification : certifications
    MedicalCertification "1..*" --> "1" IMedicalStaff : medicalStaff
```

Changes and why:

| Change                                                                              | Reason                                                                                                                           |
|-------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| `medicalStaffList` and `medicalCertificationList` in `Model`                        | The model is the single place the forms get business objects from; each use case needs one of these lists.                       |
| `certifications : List<IMedicalCertification>` in `MedicalStaff`                    | Resolves the "many" end of the association so a staff member can be asked for its certifications (search for uncertified staff). |
| `medicalStaff : IMedicalStaff` in `MedicalCertification`                            | Resolves the "one" end so each certification knows its holder (display all current certifications with staff names).             |
| `employeeNumber` key in `MedicalStaff`, `certificationId` in `MedicalCertification` | Needed to find the right object and to map to database keys.                                                                     |
| `isCurrent()`, `hasCurrentCertification()`                                          | Business logic about dates and status stays in the entity that owns the data.                                                    |
| Three operations on `IModel` and `Model`                                            | One per use case: record, display current, search uncertified. The forms depend only on `IModel`.                                |
| References typed as interfaces                                                      | Keeps the Business Entities loosely coupled (design to contract).                                                                |

`recordCertification` sets both ends of the link (`cert.setMedicalStaff(staff)` and `staff.addCertification(cert)`) so the two references never disagree.

### Question 3.b [9 Marks]

Assuming that the Search for uncertified medical staff use case displays details on any medical staff with no current medical certifications when the search button is clicked, develop and explain commented C# code (or pseudocode) for the relevant search method in the Business Rules.

### Answer 3.b

```csharp
// In Model.cs (Business Rules). Returns every medical staff member who holds
// no current certification, for the Search for uncertified medical staff form.
public List<IMedicalStaff> searchUncertifiedStaff()
{
    // Result list built up as we go
    List<IMedicalStaff> uncertified = new List<IMedicalStaff>();

    // Visit each staff member the model already holds
    foreach (IMedicalStaff staff in medicalStaffList)
    {
        // Ask the staff member, it owns the list of its certifications
        if (!staff.hasCurrentCertification())
        {
            uncertified.Add(staff);
        }
    }
    return uncertified;
}

// In MedicalStaff.cs (Business Entities)
public bool hasCurrentCertification()
{
    foreach (IMedicalCertification cert in certifications)
    {
        if (cert.isCurrent())   // at least one in-date, active certification
            return true;
    }
    return false;               // none, or all expired / revoked
}

// In MedicalCertification.cs (Business Entities)
public bool isCurrent()
{
    // Current = status is "Active" and today is before the expiry date
    return status == "Active" && DateTime.Today <= expiryDate;
}
```

The search button's click handler just calls `theModel.searchUncertifiedStaff()` through `IModel` and binds the result to the form's grid. The traversal is staff → certifications, which is why `MedicalStaff` holds the certification list from Answer 3.a.

### Question 3.c [9 Marks]

Suppose a portfolio of other systems are also deployed in the same organisation as the system for Figure 1, write some cross cutting logic in commented C# code (or pseudocode) which is relevant to `login` and `addUser` methods and add a crosscutting package to the Business layer to accommodate this logic.

### Answer 3.c

Cross-cutting concerns are needs that cut across many classes and systems: security, logging/auditing, exception handling, caching, configuration. If several systems in the organisation each write their own, they drift apart. Putting them in a **CrossCutting** package lets every system share one implementation.

```mermaid
flowchart TB
    subgraph Business Layer
        BR["Business Rules<br/>Model"]
        BE["Business Entities<br/>User, MedicalStaff, MedicalCertification"]
        CC["Cross Cutting<br/>IAuditLogger, IPasswordHasher, ISecurityPolicy"]
    end
    BR -.-> BE
    BR -.-> CC
```

```csharp
// CrossCutting package: shared by every system in the portfolio
namespace CrossCutting
{
    public interface IAuditLogger
    {
        void Log(string system, string user, string action, bool succeeded);
    }

    public interface IPasswordHasher
    {
        string Hash(string plainText);
        bool Verify(string plainText, string hash);
    }

    public interface ISecurityPolicy
    {
        bool IsStrongPassword(string password);   // org-wide password rules
        bool IsLockedOut(string userName);         // too many failed attempts
        void RecordFailedLogin(string userName);
    }
}

// BusinessRules: Model uses the cross-cutting services through interfaces
public class Model : IModel
{
    private readonly IAuditLogger logger;
    private readonly IPasswordHasher hasher;
    private readonly ISecurityPolicy policy;
    // ... lists and dataLayer as before ...

    public bool login(string aUserName, string aPass)
    {
        if (policy.IsLockedOut(aUserName))
        {
            logger.Log("MedicalStaffSystem", aUserName, "login (locked out)", false);
            return false;
        }
        IUser user = userList.Find(u => u.UserName == aUserName);
        bool ok = user != null && hasher.Verify(aPass, user.Password); // stored as a hash
        if (!ok) policy.RecordFailedLogin(aUserName);
        logger.Log("MedicalStaffSystem", aUserName, "login", ok);      // audit every attempt
        return ok;
    }

    public void addUser(IUser theUser)
    {
        if (!policy.IsStrongPassword(theUser.Password))
            throw new ArgumentException("Password does not meet the organisation's policy");
        theUser.Password = hasher.Hash(theUser.Password);              // never store plain text
        userList.Add(theUser);
        dataLayer.addNewUserToDB(theUser);
        logger.Log("MedicalStaffSystem", theUser.UserName, "addUser", true);
    }
}
```

Every system in the portfolio applies the same password rules, the same hashing and the same audit trail, and a change (say, a stronger hash) is made once in CrossCutting.

## Question 4 [33 Marks]

Figure 2 shows a deployment diagram two tier client server system.

**Figure 2**

```mermaid
flowchart TB
    subgraph PC["&lt;&lt;TUS computer lab PC&gt;&gt; PC"]
        Client["&lt;&lt;component&gt;&gt; &lt;&lt;executable&gt;&gt;<br/>Client"]
        BE["&lt;&lt;component&gt;&gt; &lt;&lt;DLL&gt;&gt;<br/>BusinessEntities"]
        BR["&lt;&lt;component&gt;&gt; &lt;&lt;DLL&gt;&gt;<br/>BusinessRules"]
        DAL["&lt;&lt;component&gt;&gt; &lt;&lt;DLL&gt;&gt;<br/>DataAccessLayer"]
    end
    subgraph Server["&lt;&lt;TUS high spec server&gt;&gt; Server"]
        SQL["&lt;&lt;component&gt;&gt; &lt;&lt;SQL Server&gt;&gt;<br/>SQLServerInstance"]
    end
    Client -.-> BE
    Client -.-> BR
    BR -.-> BE
    BR -.-> DAL
    DAL -.-> SQL
    PC ---|high speed network| Server
```

### Question 4.a [8 Marks]

Explain the following referring to figure 2 in your explanations: layering, coupling.

### Answer 4.a

**Layering** divides the system into a hierarchy of layers, each providing services to the layer above and using only the services of the layer below. In Figure 2 the layers are: Client (presentation) → BusinessRules (application logic) → DataAccessLayer (persistence) → SQLServerInstance (database). BusinessEntities is a vertical slice used by both the Client and BusinessRules. Figure 2 is close to a **closed** architecture: the Client never calls the DataAccessLayer or the database directly, so the database could be swapped by changing only the DataAccessLayer.

**Coupling** is the strength of the dependencies between subsystems. Low coupling means a change in one subsystem has little effect on others. In Figure 2 each dependency arrow is a coupling. Coupling is fairly low because dependencies only run downwards and through few paths (Client → BusinessRules/BusinessEntities, BusinessRules → DataAccessLayer → SQL Server). But as drawn the dependencies are on concrete DLLs, not interfaces, so the Client is coupled to the concrete classes in BusinessRules, and every client PC must be redeployed when any DLL changes. The physical two-tier deployment also couples all business logic to the client machine.

### Question 4.b [25 Marks]

#### Question 4.b.1 [12 Marks]

Explain how implementation of the dependencies shown in Figure 2 as interfaces yields a loosely coupled extensible architecture and explain why this flexibility is desirable.

#### Answer 4.b.1

If each dependency in Figure 2 is implemented as an **interface** (`IModel`, `IUser`, `IMedicalStaff`, `IDataLayer`), the client of a subsystem knows only the contract (the operations and their signatures), not the class that implements them.

- **Loosely coupled:** the Client depends on `IModel`, not on `Model`. BusinessRules depends on `IDataLayer`, not on a SQL Server class. A change inside an implementation that keeps the contract has no effect on its callers.
- **Extensible:** a new implementation can be plugged in without changing the callers: an `OracleDataLayer` or `CloudSqlDataLayer` realising `IDataLayer`, a `WebApiModel` that calls a remote service, or a new user type realising `IUser`. Objects are created in one place (the `Program` class or a factory) and passed in by constructor injection, so swapping is a one-line change.
- **Parallel development:** once the interfaces are agreed, teams can build the layers at the same time.
- **Testable:** a stub or mock can stand in for any interface (Answer 4.b.3).

This flexibility is desirable because requirements and technology change: the organisation may move the database to the cloud, add a web or mobile client, or replace a vendor. With interfaces those changes are contained in one subsystem instead of rippling through the whole system, which lowers maintenance cost and risk.

#### Question 4.b.2 [5 Marks]

Draw a revised version of Figure 2 showing interfaces and deployment to cloud servers for the `BusinessEntities`, `BusinessRules` and `DataAccessLayer` and a backend cloud SQL Server database instance.

#### Answer 4.b.2

```mermaid
flowchart TB
    subgraph PC["«TUS computer lab PC» PC"]
        Client["«component» «executable»<br/>Client"]
    end
    subgraph AppServer["«cloud server» Application Server (e.g. Azure App Service)"]
        BR["«component» «DLL»<br/>BusinessRules"]
        BE["«component» «DLL»<br/>BusinessEntities"]
        DAL["«component» «DLL»<br/>DataAccessLayer"]
        IModel(("IModel"))
        IEntities(("IUser / IMedicalStaff /<br/>IMedicalCertification"))
        IDataLayer(("IDataLayer"))
    end
    subgraph DbServer["«cloud server» Database Server"]
        SQL["«component» «Azure SQL Database»<br/>CloudSQLServerInstance"]
    end
    BR --- IModel
    BE --- IEntities
    DAL --- IDataLayer
    Client -.->|uses| IModel
    Client -.->|uses| IEntities
    BR -.->|uses| IEntities
    BR -.->|uses| IDataLayer
    DAL -.->|"TDS / SQL"| SQL
    PC ---|"HTTPS (internet)"| AppServer
    AppServer ---|"private cloud network"| DbServer
```

The circles are the provided interfaces (lollipops); dashed arrows are dependencies on them. The Client now reaches the business layer over HTTPS (for example through a web API exposing `IModel`), and the database is a managed cloud SQL Server instance.

#### Question 4.b.3 [8 Marks]

In terms of unit testing, is your revised Figure 2 a testable design, if so explain how unit testing can be achieved.

#### Answer 4.b.3

Yes, it is a testable design, because every dependency is on an interface, so each component can be unit tested **in isolation** by replacing what it depends on with a fake.

- **Testing BusinessRules (`Model`):** pass a stub `IDataLayer` into the `Model` constructor. The stub returns a fixed list of staff and certifications from memory, so the test needs no database and no network, runs in milliseconds and always gives the same result.
- **Testing the Client:** give the forms a stub `IModel` that returns canned results, so the user-interface logic is tested without the business layer.
- **Testing the DataAccessLayer:** tested separately against a test database (an integration test, not a unit test).

```csharp
public class DataLayerStub : IDataLayer
{
    public List<IMedicalStaff> Staff = new List<IMedicalStaff>();
    public List<IMedicalStaff> getAllMedicalStaff() => Staff;   // canned data
}

[TestMethod]
public void SearchUncertified_ReturnsOnlyStaffWithNoCurrentCertification()
{
    var stub = new DataLayerStub();
    var certified = new MedicalStaff("E1", "Ann");
    certified.addCertification(new MedicalCertification("C1", "ACLS",
        DateTime.Today.AddYears(-1), DateTime.Today.AddYears(1), "Active", "RCSI"));
    var uncertified = new MedicalStaff("E2", "Bob");
    stub.Staff.Add(certified);
    stub.Staff.Add(uncertified);

    IModel model = new Model(stub);                 // constructor injection

    var result = model.searchUncertifiedStaff();
    Assert.AreEqual(1, result.Count);
    Assert.AreEqual("E2", result[0].getEmployeeNumber());
}
```

Moving the components to cloud servers doesn't change this: the unit tests run on the developer's machine against the interfaces, and the real cloud deployment is checked separately by integration and system tests.

## Appendix A

**Use Case Name:** View software development staff details assigned to a team

**Participating Actor:** Scrum leader

**Entry Conditions:**

1. The Scrum leader wants to view details on software development staff who are assigned to a team.
2. The software development staff details assigned to a team function of the system has been invoked.

**Flow of Events:**

1. The system responds by displaying the software development staff details assigned to a team form which displays a list of all of the team names (in a scrollable manner) in the system and requests the scrum leader to double click a team name and to click finish when finished.
2. For each team name the scrum leader double clicks:
   1. (2.1) The system responds by displaying all the software development staff members (names and employee numbers in a scrollable manner) who are assigned to the team and requests the scrum leader to double click a software development staff member and to click finish when finished.
   2. (2.2) For each software development member the scrum leader double clicks:
      1. (2.2.1) The system responds by displaying the software development staff member's full details – name, employee number, phone number, date hired, date assigned to team, software development staff member's qualifications, last performance appraisal rating.
3. The scrum leader clicks finish.

**Exit Conditions:**

1. Software development staff details assigned to a team are displayed.

## Exam Notices

**Appendices:** Appendix A – Use Case Documentation

**PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
