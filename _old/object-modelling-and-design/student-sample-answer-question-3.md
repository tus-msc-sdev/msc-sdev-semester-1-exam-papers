# 🧩 Question 3: Student Sample Answer (Model View)

[🏠 Object Modelling and Design](README.md)

A sample answer to Question 3, the Model View class diagram question, written the way the lecturer's own template code works. It's based on a student sample project from a past group project, built on the lecturer's ProductTracker template. It's not the cleanest design, but it's the design he teaches and expects to see in answers.

**Contents:** [The student sample project](#-the-student-sample-project) · [The recipe](#-the-recipe) · [The recipe in code](#the-recipe-in-code) · [2025-2026 answer](#-2025-2026-answer) · [Other years](#-other-years) · [More reading](#-more-reading)

> [!TIP]
> Every year since 2021-22, Question 3 uses the same skeleton with two different entity classes. Learn the recipe below once, then swap in that year's classes.

## 🏋️ The student sample project

A Windows Forms (C#) system for a combat sports gym. It handles students, gym trainers and gym admins, teams and team members, team and personal classes, and merchandise. It started as the lecturer's ProductTracker template: the namespace is still `ProductTracking`, and `Order` and `ProductLine` are still in it.

| Project            | Layer             | What's in it                                                                                                                         |
|--------------------|-------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| `CombatSportsGym`  | Client (View)     | `Program`, `formContainer`, the login form, one menu form per user type, and one form per use case                                   |
| `BusinessLayer`    | Business Rules    | `IModel` and `Model`, the one object every form talks to                                                                             |
| `BusinessEntities` | Business Entities | One interface, class and static factory per entity: `IStudent`/`Student`/`StudentFactory`, `ITeams`/`Teams`/`TeamsFactory` and so on |
| `DataAccessLayer`  | Data Access       | `IDataLayer`, `DataLayer` (SQL Server through `DataSet`/`SqlDataAdapter`) and `StubDataLayer` for tests                              |
| `UnitTest`         | Tests             | NUnit tests of `Model` that use `StubDataLayer`, so no database is needed                                                            |

How it starts up:

```mermaid
flowchart LR
    P["Program.Main"] -->|"DataLayer.GetInstance()"| D["DataLayer (singleton)"]
    P -->|"Model.GetInstance(dataLayer)"| M["Model (singleton)<br/>loads every full list"]
    P -->|"new formContainer(model)"| C["formContainer"]
    C -->|"new FormUserLogin(model)"| L["FormUserLogin<br/>Model.login()"]
    C -->|"CurrentGymAdmin set"| A["formManager"]
    C -->|"CurrentStudent set"| S["FormStudentMenu"]
    C -->|"CurrentGymTrainer set"| T["FormGymTrainerMenu"]
```

- **Login:** `Model.login(name, password)` searches the admin, trainer and student lists and sets `CurrentGymAdmin`, `CurrentGymTrainer` or `CurrentStudent`. `formContainer` then opens that user's menu.
- **Every form** is passed the `formContainer` and the `IModel` in its constructor, keeps them, and passes them on to any form it opens.
- **Forms only read the model's lists** (`Model.StudentList`, `Model.TeamList`) and call its `addNew…` methods. They never touch the database.

### The lecturer's patterns it uses

These are what the lecturer looks for in a Question 3 answer:

| Pattern                    | In the project                                                                                                                                          |
|----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| Singleton `Model`          | Private constructor, `static GetInstance(IDataLayer)`, a `padlock` object for thread safety                                                             |
| Singleton `DataLayer`      | Same again, `DataLayer.GetInstance()`; holds the one `SqlConnection`                                                                                    |
| Full lists in the model    | One list per entity holding every object of it, one per row in its table: `studentList`, `teamList`, `teamMemberList`, exposed through `IModel`         |
| Own lists in the parent    | `Teams` holds `TeamMembersList`, the references to its own team members (like `Order.ProductLineList` in ProductTracker)                                |
| `populate…()` method       | `populateTeams()` fills each team's own list with `DataLayer.getTeamMembersForTeam(team.TeamID)` and adds every member to the full list too             |
| Child holds the parent key | `TeamMember.TeamID`, so the link can be walked back from the child                                                                                      |
| Intermediate class         | `TeamMember` turns the many-to-many between `Student` and `Teams` into two one-to-many associations                                                     |
| Static factory with a seam | `TeamsFactory.GetTeam(...)` creates the object; `SetTeam(...)` lets a test prime it                                                                     |
| `addNew…` recipe           | Make an id, call the factory, add to the full list, add to the parent's own list, call `DataLayer.addNew…ToDB`, return `true` (`false` on an exception) |
| Stub data layer            | `StubDataLayer : DataLayer` overrides the database methods; the test calls `Model.GetInstance(new StubDataLayer())`                                     |

The heart of it, from `Model` (comments shortened):

```csharp
public Boolean addNewTeamMember(int studentID, int TeamID)
{
    try
    {
        int totTeamMembers = 0;
        foreach (TeamMember numOfteamMember in TeamMemberList)
        {
            totTeamMembers++;                                    // next id = count of the full list
        }
        ITeamMember TeamMember = TeamMemberFactory.GetTeamMember(totTeamMembers, studentID, TeamID); // factory makes the entity
        TeamMemberList.Add(TeamMember);                          // 1. the model's full list
        DataLayer.addNewTeamMembersToDB(TeamMember);             // 2. the database
        foreach (ITeams team in teamList)
        {
            if (TeamMember.TeamID == team.TeamID)
            {
                team.TeamMembersList.Add(TeamMember);            // 3. the parent's own list
            }
        }
        return true;
    }
    catch (System.Exception excep)
    {
        return false;
    }
}
```

## 🧭 The recipe

Do this for whichever pair of entity classes the year's Figure 1 gives (here called the **parent**, the "one" end, and the **child**, the "many" end):

1. **Keys:** give both entity classes an integer id. Give the child the parent's id as well (like `TeamMember.TeamID`).
2. **Resolve the association:** put a list of child references in the parent (its own list), typed by the child's interface (like `Teams.TeamMembersList`). Say which way the use cases walk the link and that you followed the lecture notes on resolving associations: a collection of references for the "many" end, a reference (or key) for the "one" end.
3. **Full lists in `Model`:** one list per entity class, exposed through `IModel` properties. Each holds every object of that entity: one for every row in its database table, all the items, like a repository.
4. **`Model` methods:** one per use case, with full signatures. Add a private `populate…()` method, called by the `Model` constructor, that fills the parents' own lists. In your own `addNew…`, save to the database before changing the lists, so a failed save leaves the model as it was.
5. **Factories** for the new entities, and new `IDataLayer` methods (`getAll…`, `get…For…(parentID)`, `addNew…ToDB`).
6. **One form per use case**, each holding `theModel : IModel`, like `FormLogin` in Figure 1.
7. **Explain** each change in a sentence, and mention design to contract: forms depend only on `IModel`, `Model` only on the entity interfaces and `IDataLayer`.

### The recipe in code

The same methods with the year's classes taken out: **Parent** is the "one" end and **Child** the "many" end. In 2025-2026, `Parent` is `MedicalStaff` and `Child` is `MedicalCertification`.

The `using` lines at the top are C# aliases: they tell the compiler that, in this file, `IParent` means `IMedicalStaff`, and so on. Change those lines each year and every type in the code below follows, so the code can be learnt off as it is. It's not how anyone would write real code, but it's correct C#.

```csharp
// At the top of Model.cs: which real classes Parent and Child are this year
using IParent = BusinessEntities.IMedicalStaff;
using IChild = BusinessEntities.IMedicalCertification;
using ChildFactory = BusinessEntities.MedicalCertificationFactory;

public class Model : IModel
{
    private IDataLayer dataLayer;
    private List<IParent> parentList;  // every parent: one per row in the Parent table
    private List<IChild> childList;    // every child: one per row in the Child table
    /* ... */

    // Record a new child for a parent
    public bool addNewChild(int parentID /* , the child's other fields */)
    {
        var parent = this.findParent(parentID);
        if (parent == null)
            return false;

        var newID = this.childList.Count + 1;  // or this.createNewID()
        var child = ChildFactory.GetChild(newID, parentID /* , the child's other fields */);

        this.dataLayer.addNewChildToDB(child);  // the database first
        this.childList.Add(child);              // the full list
        parent.ChildList.Add(child);            // the parent's own list
        return true;
    }

    // Finds a parent in the full list by its key
    public IParent findParent(int parentID)
    {
        foreach (var p in this.parentList)
            if (p.ParentID == parentID)
                return p;
        return null;
    }

    // Fills each parent's own list, and the full list of children, from the database
    private void populateParents()
    {
        foreach (var p in this.parentList)
            foreach (var child in this.dataLayer.getChildrenForParent(p.ParentID))
            {
                p.ChildList.Add(child);      // its own list
                this.childList.Add(child);   // the full list
            }
    }

    // Search: every parent with no matching child
    public List<IParent> searchParentsWithNoMatchingChild()
    {
        var results = new List<IParent>();
        foreach (var p in this.parentList)
            if (!this.hasMatchingChild(p))
                results.Add(p);
        return results;
    }

    // True as soon as one of this parent's own children matches
    private bool hasMatchingChild(IParent parent)
    {
        foreach (var child in parent.ChildList)
            if (this.isMatch(child))
                return true;
        return false;
    }

    // The year's rule: in 2025-2026, "Active and not expired"
    private bool isMatch(IChild child)
    {
        return child.Status == "Active" && child.ExpiryDate >= DateTime.Today;
    }

    /* ... */
}
```

An alias only renames types. The names of members still have to match the real classes, so these get swapped by hand:

| In the generic code                         | 2025-2026                                                        |
|---------------------------------------------|------------------------------------------------------------------|
| `parentList`, `childList`                   | `medicalStaffList`, `medicalCertificationList`                   |
| `ParentID` (on the parent and on the child) | `StaffID`                                                        |
| `ChildList`                                 | `CertificationList`                                              |
| `ChildFactory.GetChild(...)`                | `GetMedicalCertification(...)` (the alias covers the class name) |
| `getChildrenForParent`, `addNewChildToDB`   | `getCertificationsForStaff`, `addNewMedicalCertificationToDB`    |
| `/* , the child's other fields */`          | `name, dateIssued, expiryDate, status, certifyingBody`           |
| The rule in `isMatch`                       | Status `Active` and not expired                                  |

The method names (`addNewChild`, `findParent` and the rest) can stay as they are, as long as the class diagram uses the same names.

## 🩺 2025-2026 answer

The 2025-2026 Figure 1 has `MedicalCertification "1..N" -- "1" MedicalStaff : certifies`. The parent is `MedicalStaff` and the child is `MedicalCertification`.

### 2025-2026 Answer 3.a

The question names three use cases. Each one is taken in turn below as A1, A2 and A3, in small steps: only the classes that change, side by side as they were and as they are afterwards. The full updated diagram and the explanation come after that.

| Part | Use case                                       | What it adds                                                                                               |
|------|------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| A1   | Record medical certification for medical staff | Keys, the model's full lists, each staff member's own list (the association), `addNewMedicalCertification` |
| A2   | Display all current medical certifications     | `getCurrentCertifications()` and the rule for "current"                                                    |
| A3   | Search for uncertified medical staff           | `searchUncertifiedStaff()` and a helper that checks one staff member                                       |

#### 2025-2026 Answer 3.a: what's wrong with Figure 1 to begin with

- **The association is an analysis association.** `MedicalCertification "1..N" -- "1" MedicalStaff` is a plain line with no arrowhead. It says the two are related, not how the code holds the link. C# has no associations, only fields, so it has to be resolved into references.
- **It's one-to-many.** The lecture notes say a one-to-many can't be resolved with a single reference or a pair of references; the "many" end needs a collection of references.
- **It says nothing about direction.** A1 has to attach a new certification to the right staff member, A2 walks from a certification back to its staff member, and A3 walks from a staff member to their certifications.
- **There are no keys.** Neither class has an id, so there's no way to find a given staff member, or to map them to the database tables.
- **The model holds nothing.** `Model` only has lines to `IMedicalStaff` and `IMedicalCertification`; it has no lists, so nothing keeps the objects in memory for the forms.

#### 2025-2026 Answer 3.a.1 (A1): Record medical certification for medical staff

> [!TIP]
> **Reading the before and after tables.** The left cell is the class as it was, the right cell as it is afterwards. In the right cell, an <ins>underlined</ins> member is one this step adds, a **blue** box is a class that changed, and a **yellow** box is a new class. (In proper UML, underlining means static. It's only borrowed here to show what's new; the full diagram further down is proper UML.) The Mermaid source of each picture is beside it in [svg/student-sample-answer-question-3](svg/student-sample-answer-question-3).

**Step 1: lists and methods in `Model` and `IModel`.**

<table width="100%">
<tr>
<th width="50%">Before (Figure 1)</th>
<th width="50%">After A1</th>
</tr>
<tr>
<td valign="top"><img src="svg/student-sample-answer-question-3/a1-model-before.svg" alt="Model and IModel in Figure 1"></td>
<td valign="top"><img src="svg/student-sample-answer-question-3/a1-model-after.svg" alt="Model and IModel after A1, new members underlined"></td>
</tr>
</table>

- `medicalStaffList` and `medicalCertificationList` are the model's full lists. Each holds every object of its entity: one for every row in its database table, all the items, like a repository. If the database has 40 medical staff and 500 certifications, `medicalStaffList` holds 40 objects and `medicalCertificationList` holds all 500.
- `IModel` exposes them as `MedicalStaffList` and `MedicalCertificationList`, so the forms can reach them.
- `addNewMedicalCertification(...)` records it (its full signature, `addNewMedicalCertification(staffID : Integer, name : String, dateIssued : Date, expiryDate : Date, status : String, certifyingBody : String) : Boolean`, is in the full diagram further down), and `findMedicalStaff(staffID)` finds who it belongs to.
- `populateMedicalStaff()` is in `Model`, not in a form, and it's private. The `Model` constructor calls it once, at start-up: for each staff member it gets their certifications from the database and puts them in that staff member's `certificationList` (step 2) and in the model's full list. Its code is with `addNewMedicalCertification` below.

**Step 2: resolving the association.**

<table width="100%">
<tr>
<th width="50%">Before (Figure 1)</th>
<th width="50%">After A1</th>
</tr>
<tr>
<td valign="top"><img src="svg/student-sample-answer-question-3/a1-association-before.svg" alt="MedicalStaff and MedicalCertification in Figure 1"></td>
<td valign="top"><img src="svg/student-sample-answer-question-3/a1-association-after.svg" alt="MedicalStaff and MedicalCertification after A1, with keys and certificationList"></td>
</tr>
</table>

- **The field `certificationList` is added to the class `MedicalStaff`.** So every staff object now has its own list of the certifications it's associated with. Dr Sam's object holds Dr Sam's three certifications, while the model's `medicalCertificationList` holds all 500. That list is the collection of references that resolves the "many" end, and it's why the plain line becomes an arrow from `MedicalStaff` to `MedicalCertification`.
- **The keys are added so the objects can identify each other.** `staffID` in `MedicalStaff` and `certificationID` in `MedicalCertification` are each object's own key, and `staffID` in `MedicalCertification` says which staff member it belongs to. The keys come from the database: they're the tables' primary keys, and the certification table's foreign key to the staff table.
- Each entity interface gets a public property for these (`IMedicalStaff.StaffID`, `IMedicalStaff.CertificationList`, `IMedicalCertification.StaffID`), so the model only uses the interfaces.

**Step 3: the new classes.**

<table width="100%">
<tr>
<th width="15%">Before (Figure 1)</th>
<th width="85%">After A1</th>
</tr>
<tr>
<td valign="top"><em>Not there.</em></td>
<td valign="top"><img src="svg/student-sample-answer-question-3/a1-new-classes.svg" alt="The new MedicalCertificateForm, which inherits Form, and MedicalCertificationFactory"></td>
</tr>
</table>

- **`MedicalCertificateForm`** is the medical certificate form, where the administrator enters a new certification. It's a Windows Forms form: the class inherits from `Form`, like every form in the system. It keeps the model it's given in `theModel : IModel`.
- **`FormAdministrator`** isn't new: it's Figure 1's own class, the administrator's menu form, which `FormLogin` opens after a successful login. It's a form (a class), not an actor; this is a class diagram, and Question 3 doesn't need a use case diagram. A button on it creates the `MedicalCertificateForm` and passes it the model, which is what the `instantiate` arrow means.
- **`MedicalCertificationFactory`** makes new certification objects, as `TeamsFactory` does in the project. `GetMedicalCertification(certificationID, staffID, name, dateIssued, expiryDate, status, certifyingBody)` takes a value for every field of `MedicalCertification`, the class that implements `IMedicalCertification`. It passes them to the `MedicalCertification` constructor and hands the new object back as an `IMedicalCertification`, so `Model` never names the concrete class.

`addNewMedicalCertification(...)` goes in `Model`, along with `populateMedicalStaff()`, which fills the lists at start-up:

```csharp
public class Model : IModel
{
    private IDataLayer dataLayer;
    private List<IMedicalStaff> medicalStaffList;
    private List<IMedicalCertification> medicalCertificationList;
    /* ... */

    // A1: Record medical certification for medical staff
    public bool addNewMedicalCertification(int staffID, string name, DateTime dateIssued,
                                           DateTime expiryDate, string status, string certifyingBody)
    {
        var staff = this.findMedicalStaff(staffID);
        if (staff == null)
            return false;

        // next id from the full list (in the exam, this.createNewID() will do)
        var newID = this.medicalCertificationList.Count + 1;
        var cert = MedicalCertificationFactory.GetMedicalCertification(
            newID, staffID, name, dateIssued, expiryDate, status, certifyingBody);

        // the database first, so the lists only change once the save has worked
        this.dataLayer.addNewMedicalCertificationToDB(cert);
        this.medicalCertificationList.Add(cert);  // the model's full list
        staff.CertificationList.Add(cert);        // the staff member's own list
        return true;
    }

    // Fills each staff member's own list, and the full list, from the database
    private void populateMedicalStaff()
    {
        foreach (var s in this.medicalStaffList)
            foreach (var cert in this.dataLayer.getCertificationsForStaff(s.StaffID))
            {
                s.CertificationList.Add(cert);            // their own list
                this.medicalCertificationList.Add(cert);  // the model's full list
            }
    }

    // Finds a staff member in the full list by their key (A1 and A2 both use it)
    public IMedicalStaff findMedicalStaff(int staffID)
    {
        foreach (var s in this.medicalStaffList)
            if (s.StaffID == staffID)
                return s;
        return null;
    }

    /* ... */
}
```

- The model's lists are a copy of what's in the database, kept in step by hand. So the database is written first, and the lists only change once that has worked. If the save throws, the error goes up to the form and the lists haven't changed.
- There's no `try`/`catch`: the question doesn't ask for one, so errors are left to flow up to the form.
- The new certification goes into both lists: the full list for A2, and the staff member's own list for A3.
- None of this code is required: 3.a only asks for the class diagram and the explanation. It's here to show how the methods work. That's also why the constructor isn't written out.

#### 2025-2026 Answer 3.a.2 (A2): Display all current medical certifications

Figure 1's own members (`userList`, `dataLayer`, `login` and so on) are left out here and in A3; they don't change.

<table width="100%">
<tr>
<th width="50%">Before (after A1)</th>
<th width="50%">After A2</th>
</tr>
<tr>
<td valign="top"><img src="svg/student-sample-answer-question-3/a2-model-before.svg" alt="Model and IMedicalCertification after A1"></td>
<td valign="top"><img src="svg/student-sample-answer-question-3/a2-model-after.svg" alt="Model and IMedicalCertification after A2, new members underlined"></td>
</tr>
</table>

- **`getCurrentCertifications()`** goes through the full list of certifications and returns the current ones. This use case is why the model needs that full list at all.
- **`isCurrent(cert)`**, private to `Model`: a certification is current when its status is `Active` and its expiry date hasn't passed. Keeping the rule in one place means A3 uses the same rule.
- `IMedicalCertification` gets the properties the form shows and the rule checks: `Name`, `ExpiryDate`, `Status`.
- **`CurrentCertificatesForm`** (`-theModel : IModel`, inherits `Form`) is the new form that lists them. To show whose certification each one is, it walks back to the staff member with `theModel.findMedicalStaff(cert.StaffID)`.

#### 2025-2026 Answer 3.a.3 (A3): Search for uncertified medical staff

Only the members A3 works with are shown.

<table width="100%">
<tr>
<th width="50%">Before (after A2)</th>
<th width="50%">After A3</th>
</tr>
<tr>
<td valign="top"><img src="svg/student-sample-answer-question-3/a3-model-before.svg" alt="Model and IMedicalStaff after A2"></td>
<td valign="top"><img src="svg/student-sample-answer-question-3/a3-model-after.svg" alt="Model and IMedicalStaff after A3, new members underlined"></td>
</tr>
</table>

- **`searchUncertifiedStaff()`** goes through the full list of staff and returns everyone with no current certification (the code is in Answer 3.b).
- **`hasCurrentCertification(staff)`**, private to `Model`, checks one staff member's own list using A2's `isCurrent` rule.
- `IMedicalStaff` gets the properties the results show: `Name`, `Qualifications`.
- **`UncertifiedStaffForm`** (`-theModel : IModel`, inherits `Form`) is the new form with the search button.

#### 2025-2026 Answer 3.a: the full updated diagram

A1, A2 and A3 together, with the rest of Figure 1. Blue boxes are classes that changed and yellow boxes are new; the members are proper UML here, with nothing underlined except the static ones. Only the three new forms are drawn inheriting `Form`, to keep it readable; Figure 1's forms inherit it too.

```mermaid
classDiagram
    class Form {
        <<WinForms>>
    }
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
        class MedicalCertificateForm {
            -theModel : IModel
        }
        class CurrentCertificatesForm {
            -theModel : IModel
        }
        class UncertifiedStaffForm {
            -theModel : IModel
        }
    }
    namespace BusinessRules {
        class IModel {
            <<interface>>
            +MedicalStaffList : List~IMedicalStaff~
            +MedicalCertificationList : List~IMedicalCertification~
            +addNewMedicalCertification(staffID : Integer, name : String, dateIssued : Date, expiryDate : Date, status : String, certifyingBody : String) Boolean
            +findMedicalStaff(staffID : Integer) IMedicalStaff
            +getCurrentCertifications() List~IMedicalCertification~
            +searchUncertifiedStaff() List~IMedicalStaff~
        }
        class Model {
            -modelSingletonInstance : IModel$
            -padlock : Object$
            -userList : List~IUser~
            -medicalStaffList : List~IMedicalStaff~
            -medicalCertificationList : List~IMedicalCertification~
            -dataLayer : IDataLayer
            +GetInstance(dataLayer : IDataLayer) IModel$
            -Model(dataLayer : IDataLayer)
            +getDataLayer() IDataLayer
            +addUser(theUser : IUser)
            +login(aUserName : String, aPass : String) Boolean
            -populateMedicalStaff()
            +addNewMedicalCertification(staffID : Integer, name : String, dateIssued : Date, expiryDate : Date, status : String, certifyingBody : String) Boolean
            +findMedicalStaff(staffID : Integer) IMedicalStaff
            +getCurrentCertifications() List~IMedicalCertification~
            +searchUncertifiedStaff() List~IMedicalStaff~
            -hasCurrentCertification(staff : IMedicalStaff) Boolean
            -isCurrent(cert : IMedicalCertification) Boolean
        }
    }
    namespace BusinessEntities {
        class IUser {
            <<interface>>
        }
        class User {
            -UserName : String
            -Password : String
            -EmployeeNumber : String
        }
        class IMedicalStaff {
            <<interface>>
            +StaffID : Integer
            +Name : String
            +Qualifications : String
            +CertificationList : List~IMedicalCertification~
        }
        class MedicalStaff {
            -staffID : Integer
            -name : String
            -address : String
            -qualifications : String
            -dateHired : Date
            -certificationList : List~IMedicalCertification~
        }
        class IMedicalCertification {
            <<interface>>
            +CertificationID : Integer
            +StaffID : Integer
            +Name : String
            +ExpiryDate : Date
            +Status : String
        }
        class MedicalCertification {
            -certificationID : Integer
            -staffID : Integer
            -name : String
            -dateIssued : Date
            -expiryDate : Date
            -status : String
            -certifyingBody : String
        }
        class MedicalCertificationFactory {
            <<static>>
            +GetMedicalCertification(certificationID : Integer, staffID : Integer, name : String, dateIssued : Date, expiryDate : Date, status : String, certifyingBody : String) IMedicalCertification$
            +SetMedicalCertification(aCert : IMedicalCertification)$
        }
    }
    Form <|-- MedicalCertificateForm
    Form <|-- CurrentCertificatesForm
    Form <|-- UncertifiedStaffForm
    FormContainer ..> FormLogin : instantiate
    FormLogin ..> FormAdministrator : instantiate
    FormAdministrator ..> MedicalCertificateForm : instantiate
    FormAdministrator ..> CurrentCertificatesForm : instantiate
    FormAdministrator ..> UncertifiedStaffForm : instantiate
    FormLogin --> IModel
    FormAdministrator --> IModel
    MedicalCertificateForm --> IModel
    CurrentCertificatesForm --> IModel
    UncertifiedStaffForm --> IModel
    Model ..|> IModel
    User ..|> IUser
    MedicalStaff ..|> IMedicalStaff
    MedicalCertification ..|> IMedicalCertification
    Model "1" --> "0..*" IUser : userList
    Model "1" --> "0..*" IMedicalStaff : medicalStaffList
    Model "1" --> "0..*" IMedicalCertification : medicalCertificationList
    MedicalStaff "1" --> "1..*" IMedicalCertification : certificationList
    Model ..> MedicalCertificationFactory : uses
    style IModel fill:#cfe2ff,stroke:#0b5ed7,stroke-width:3px,color:#000
    style Model fill:#cfe2ff,stroke:#0b5ed7,stroke-width:3px,color:#000
    style IMedicalStaff fill:#cfe2ff,stroke:#0b5ed7,stroke-width:3px,color:#000
    style MedicalStaff fill:#cfe2ff,stroke:#0b5ed7,stroke-width:3px,color:#000
    style IMedicalCertification fill:#cfe2ff,stroke:#0b5ed7,stroke-width:3px,color:#000
    style MedicalCertification fill:#cfe2ff,stroke:#0b5ed7,stroke-width:3px,color:#000
    style MedicalCertificateForm fill:#fff3b0,stroke:#b58900,stroke-width:3px,color:#000
    style CurrentCertificatesForm fill:#fff3b0,stroke:#b58900,stroke-width:3px,color:#000
    style UncertifiedStaffForm fill:#fff3b0,stroke:#b58900,stroke-width:3px,color:#000
    style MedicalCertificationFactory fill:#fff3b0,stroke:#b58900,stroke-width:3px,color:#000
```

The `IDataLayer` interface gets three new methods: `getAllMedicalStaff() : List<IMedicalStaff>`, `getCertificationsForStaff(staffID : Integer) : List<IMedicalCertification>` and `addNewMedicalCertificationToDB(cert : IMedicalCertification)`.

#### 2025-2026 Answer 3.a: the changes explained

**How the association is resolved.** Following the lecture notes on resolving associations, a one-to-many association is resolved with a collection of references for the "many" end. So `MedicalStaff` gets its own list, `certificationList`, holding a reference to each of its certifications. A3 walks the link from staff to certifications, and that list makes it a direct, fast walk. For the other direction, `MedicalCertification` holds its staff member's key, `staffID`, which A1 uses to find who to attach a new certification to and A2 uses to show whose certification it is (through `findMedicalStaff`). That's Option 1 in the notes: references in one direction and a search for the rarer backward walk. If A2 were used very often, Option 2 would add a `medicalStaff : IMedicalStaff` reference to `MedicalCertification` as well, at the cost of keeping both ends up to date.

| Change                                                                                     | Why                                                                                                              |
|--------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| `medicalStaffList` and `medicalCertificationList` in `Model`, as `IModel` properties       | The model holds a full list per entity (every row of its table); the forms get every object from the model       |
| `certificationList : List<IMedicalCertification>` in `MedicalStaff`                        | Each staff member's own list, which resolves the "many" end of the association                                   |
| `staffID` in `MedicalStaff`, and `certificationID` and `staffID` in `MedicalCertification` | Keys to find objects and to map to the database tables; `staffID` links a certification back to its staff member |
| `populateMedicalStaff()`                                                                   | Private; the `Model` constructor calls it to fill each staff member's own list from `getCertificationsForStaff`  |
| `addNewMedicalCertification(...)` and `findMedicalStaff(staffID)`                          | A1: the factory, the database, then the full list and the staff member's own list                                |
| `getCurrentCertifications()` and `isCurrent(cert)`                                         | A2, with the "current" rule kept in one place                                                                    |
| `searchUncertifiedStaff()` and `hasCurrentCertification(staff)`                            | A3                                                                                                               |
| A public property for each attribute the model and forms use                               | Declared in the entity's interface, as in the project's entities, so the model only uses the interfaces          |
| `MedicalCertificationFactory`                                                              | Separates creating the object from the business logic, and gives unit tests a seam (`SetMedicalCertification`)   |
| Three new forms (they inherit `Form`), each with `theModel : IModel`                       | One form per use case; each is passed the model and depends only on the `IModel` interface (design to contract)  |
| `Model` stays a singleton (`GetInstance`, private constructor)                             | There's only ever one model, so every form sees the same lists                                                   |

### 2025-2026 Answer 3.b

The search goes in `Model` (the Business Rules). A small helper checks one staff member, so the search itself reads as one sentence: "add everyone who hasn't got a current certification".

```csharp
public class Model : IModel
{
    private IDataLayer dataLayer;
    private List<IMedicalStaff> medicalStaffList;
    /* ... */

    // A3: Search for uncertified medical staff.
    // Returns every staff member with no current medical certification.
    public List<IMedicalStaff> searchUncertifiedStaff()
    {
        var uncertifiedList = new List<IMedicalStaff>();
        foreach (var s in this.medicalStaffList)
            if (!this.hasCurrentCertification(s))
                uncertifiedList.Add(s);
        return uncertifiedList;
    }

    // True as soon as one of this staff member's own certifications is current
    private bool hasCurrentCertification(IMedicalStaff staff)
    {
        foreach (var cert in staff.CertificationList)
            if (this.isCurrent(cert))
                return true;
        return false;
    }

    // From A2: a certification is current when it's active and hasn't expired
    private bool isCurrent(IMedicalCertification cert)
    {
        return cert.Status == "Active" && cert.ExpiryDate >= DateTime.Today;
    }

    /* ... */
}
```

The form's search button only asks the model and shows the result:

```csharp
public partial class UncertifiedStaffForm : Form
{
    private IModel theModel;
    /* ... */

    private void buttonSearch_Click(object sender, EventArgs e)
    {
        this.listBoxStaff.Items.Clear();
        var results = this.theModel.searchUncertifiedStaff();  // ask the model, through IModel

        foreach (var s in results)
            this.listBoxStaff.Items.Add($"{s.StaffID} {s.Name} {s.Qualifications}");
        if (results.Count == 0)
            MessageBox.Show("All medical staff hold a current certification.");
    }

    /* ... */
}
```

- The search visits each staff member once. The helper only looks at that person's own certifications, because their own list from A1 holds them, and it stops at the first current one.
- A certification counts as current when its status is `Active` and its expiry date hasn't passed. A2 uses the same `isCurrent` rule.
- The form holds no business logic, so another client (a web page, say) could call the same method.

Pseudocode earns the marks too:

```text
searchUncertifiedStaff():
    results = empty list
    for each staff in medicalStaffList:
        if not hasCurrentCertification(staff):
            add staff to results
    return results

hasCurrentCertification(staff):
    for each cert in staff.CertificationList:
        if cert.Status is "Active" and cert.ExpiryDate is today or later:
            return true
    return false
```

### 2025-2026 Answer 3.c

Cross-cutting concerns are things every part of every system needs: logging, security (authentication and password rules), validation and exception handling. The design patterns notes say they should be centralised in one place, so a change (logging somewhere else, a stricter password rule) is made once. With a portfolio of systems, a **CrossCutting** package in the Business layer lets all of them share that code.

```mermaid
flowchart TB
    subgraph Client["Client Layer"]
        F["FormContainer, FormLogin, FormAdministrator"]
    end
    subgraph Business["Business Layer"]
        BR["Business Rules<br/>IModel, Model"]
        BE["Business Entities<br/>IUser, IMedicalStaff, IMedicalCertification"]
        CC["CrossCutting<br/>ILogger, FileLogger,<br/>IPasswordPolicy, StandardPasswordPolicy"]
    end
    F -.-> BR
    BR -.-> BE
    BR -.-> CC
```

The CrossCutting package:

```csharp
// CrossCutting package: shared by every system in the organisation
namespace CrossCutting
{
    public interface ILogger                         // systems depend on the interface, not a concrete logger
    {
        void Handle(string message);
    }

    public class FileLogger : ILogger
    {
        public void Handle(string message)
        {
            // one log file and one format for every system
            System.IO.File.AppendAllText(@"C:\Logs\Portfolio.log",
                $"{DateTime.Now} {message}{Environment.NewLine}");
        }
    }

    public interface IPasswordPolicy                 // an interface, so a system can be given a different policy
    {
        bool IsValid(string password);
    }

    public class StandardPasswordPolicy : IPasswordPolicy
    {
        // the organisation's usual rule: at least 8 characters, an upper case letter and a digit
        public bool IsValid(string password)
        {
            return password.Length >= 8
                && password.Any(char.IsUpper)
                && password.Any(char.IsDigit);
        }
    }
}
```

`Model` is given both, in its constructor:

```csharp
public class Model : IModel
{
    private ILogger logger;
    private IPasswordPolicy passwordPolicy;
    /* ... singleton fields, lists and dataLayer as before ... */

    // constructor injection, as in the SOLID notes
    private Model(IDataLayer dataLayer, ILogger logger, IPasswordPolicy passwordPolicy)
    {
        this.dataLayer = dataLayer;
        this.logger = logger;                            // FileLogger now; swap it without touching Model
        this.passwordPolicy = passwordPolicy;            // StandardPasswordPolicy now; same again
        this.userList = dataLayer.getAllUsers();
        /* ... load the other lists ... */
    }

    public bool login(string aUserName, string aPass)
    {
        var matchUser = this.userList.FirstOrDefault(u => u.UserName == aUserName && u.Password == aPass);
        if (matchUser == null)
        {
            this.logger.Handle($"Failed login for {aUserName}");      // audit every failed attempt
            return false;
        }
        this.logger.Handle($"Login by {aUserName}");
        return true;
    }

    public void addUser(IUser theUser)
    {
        try
        {
            if (!this.passwordPolicy.IsValid(theUser.Password))       // the organisation's rule, not this system's own
            {
                this.logger.Handle($"addUser refused, weak password: {theUser.UserName}");
                return;
            }
            this.dataLayer.addNewUserToDB(theUser);                   // the database first
            this.userList.Add(theUser);                               // then the full list
            this.logger.Handle($"User added: {theUser.UserName}");
        }
        catch (Exception ex)
        {
            this.logger.Handle($"addUser failed: {ex.Message}");      // central exception logging
        }
    }

    /* ... */
}
```

- `Model.GetInstance(dataLayer, logger, passwordPolicy)` passes them in, the same way the project passes in `StubDataLayer` for tests. A unit test can pass a fake logger and a policy that accepts anything.
- Because the password policy is an interface, a system that needs a stricter rule (one holding medical records, say) is given a different `IPasswordPolicy` without any change to `Model`.
- Every system in the portfolio logs the same way and checks passwords the same way.
- The notes also suggest the Decorator pattern for cross-cutting concerns: a `LoggingModel` could wrap the real `Model` and log each call before passing it on.

## 📅 Other years

The 2023-2024 and 2024-2025 papers use the same Figure 1 with different entities, and ask a different 3.b and 3.c. The recipe is the same.

| Year      | Parent ("one" end) | Child ("many" end) | Own list in the parent                    | Key in the child                       | Search                                                    |
|-----------|--------------------|--------------------|-------------------------------------------|----------------------------------------|-----------------------------------------------------------|
| 2023-2024 | `Person`           | `FluVaccination`   | `VaccinationList : List<IFluVaccination>` | `personID : Integer`                   | Un-vaccinated people: `person.VaccinationList.Count == 0` |
| 2024-2025 | `MedicalTeam`      | `MedicalStaff`     | `MedicalStaffList : List<IMedicalStaff>`  | `teamID : Integer` (0 when unassigned) | Un-assigned staff: `staff.TeamID == 0`                    |

### 2023-2024 and 2024-2025 Answer 3.b

In those years the search code goes **on the form**, so it loops over the model's list in the button handler, like the project's own student search in `AddTeam`:

```csharp
// 2024-2025. For 2023-2024 loop over this.theModel.PersonList
// and test p.VaccinationList.Count == 0 instead.
public partial class UnassignedStaffForm : Form
{
    private IModel theModel;
    /* ... */

    private void buttonSearch_Click(object sender, EventArgs e)
    {
        this.listBoxStaff.Items.Clear();
        foreach (var s in this.theModel.MedicalStaffList)  // the model's full list, through IModel
            if (s.TeamID == 0)                              // not on any medical team
                this.listBoxStaff.Items.Add($"{s.StaffID} {s.Name} {s.Qualifications}");
        if (this.listBoxStaff.Items.Count == 0)
            MessageBox.Show("Every medical staff member is assigned to a team.");
    }

    /* ... */
}
```

### 2023-2024 and 2024-2025 Answer 3.c

"Do your answers support high frequency use of the search?" Yes:

- **The data is already in memory.** The singleton model loads the full lists and fills the own lists once, when it's built, so a search never goes to the database.
- **One pass, no searching.** The search visits each staff member (or person) once. The answer is right there on the object: its key (`TeamID == 0`) or its own list (`VaccinationList.Count == 0`). Nothing has to be looked up in another list.
- **That's what resolving the association is for.** The lecture notes say fast access matters most where traversal frequency is high, and a reference or collection of references gives a direct, consistent walk across the link. The cost is storage, and keeping both ends correct when an assignment or vaccination is added: `addNew…` updates the full list, the own list and the database together.
- **If it got slower:** keep a ready-made list of unassigned staff in the model, updated whenever someone is assigned, so the search just returns it.

## 📚 More reading

| Doc                                                                                        | What's in it                            |
|--------------------------------------------------------------------------------------------|-----------------------------------------|
| [Object Modelling and Design](README.md)                                                   | Every paper and solution for the module |
| [2025-2026 paper](markdown/2025-2026-object-modelling-and-design-sodv07056-paper.md)       | The Figure 1 this sample answers        |
| [2025-2026 solution](markdown/2025-2026-object-modelling-and-design-sodv07056-solution.md) | The study answer, a cleaner design      |
| [2024-2025 paper](markdown/2024-2025-object-modelling-and-design-sodv07056-paper.md)       | `MedicalTeam` and `MedicalStaff`        |
| [2023-2024 paper](markdown/2023-2024-object-modelling-and-design-sodv07056-paper.md)       | `Person` and `FluVaccination`           |
