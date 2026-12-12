# SODV07056 Object Modelling and Design: Winter Examinations 2023: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                          | [![png]][png-link] |
|------------------|----------------------------------------------------------------------|--------------------|
|                  | [![md] Questions only][q-link]                                       |                    |
| **Modification** | Nov 4, 2023 - 19:29                                                  |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07056 - Object Modelling and Design.pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2023-2024-object-modelling-and-design-sodv07056-paper.pdf>
[q-link]: <2023-2024-object-modelling-and-design-sodv07056-paper.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2023-2024-object-modelling-and-design-sodv07056-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer any 3 questions. All questions carry equal marks, marks will be scaled to 100.

## Question 1 [33 Marks]

Errors introduced during requirements are expensive to correct, especially if they are discovered at later stages of the software project.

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

Examine the case documentation in Appendix A and do the following for the View Medical Staff assigned to a Surgical Team use case: Develop an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations, appropriate relationships and a screen mockup.

### Answer 2.a

The use case navigates **Surgical Team → assigned Medical Staff → one member's full details**.

```mermaid
classDiagram
    direction LR
    class ViewSurgicalTeamStaffForm {
        <<boundary>>
        -lstTeams : ListBox
        -lstStaff : ListBox
        -txtStaffDetails : TextBox
        -btnFinish : Button
        +displayTeams(teams)
        +displayStaff(staff)
        +displayStaffDetails(member)
    }
    class ViewSurgicalTeamStaffControl {
        <<control>>
        +getAllTeams() SurgicalTeamList
        +getStaffForTeam(teamName : String) MedicalStaffList
        +getStaffDetails(employeeNumber : String) MedicalStaff
    }
    class SurgicalTeamList {
        <<multi-object>>
        -teams : List~SurgicalTeam~
        +getAll() List~SurgicalTeam~
        +findTeam(teamName : String) SurgicalTeam
    }
    class SurgicalTeam {
        <<entity>>
        -teamName : String
        +getTeamName() String
        +getAssignedStaff() MedicalStaffList
    }
    class MedicalStaffList {
        <<multi-object>>
        -staff : List~MedicalStaff~
        +getAll() List~MedicalStaff~
        +findStaff(employeeNumber : String) MedicalStaff
    }
    class MedicalStaff {
        <<entity>>
        -name : String
        -employeeNumber : String
        -phoneNumber : String
        -dateHired : Date
        -dateAssignedToTeam : Date
        -qualifications : String
        +getSummary() String
        +getFullDetails() String
    }
    ViewSurgicalTeamStaffForm --> ViewSurgicalTeamStaffControl
    ViewSurgicalTeamStaffControl --> SurgicalTeamList
    SurgicalTeamList "1" o-- "0..*" SurgicalTeam : contains
    SurgicalTeam "1" --> "1" MedicalStaffList : assigned
    MedicalStaffList "1" o-- "0..*" MedicalStaff : contains
```

**Screen mockup:**

```text
+------------------------------------------------------------------+
| View Medical Staff assigned to a Surgical Team                   |
+------------------------------------------------------------------+
| Surgical teams         | Medical staff in team                   |
| (double click)         | (double click)                          |
| +--------------------+ | +-------------------------------------+ |
| | Cardiac A        ^ | | | Dr Niamh Ryan      M2011          ^ | |
| | Orthopaedic B      | | | Paul Doyle RGN     M2045            | |
| | Neuro C          v | | | Dr Kevin Lynch     M2090          v | |
| +--------------------+ | +-------------------------------------+ |
|                                                                  |
| Medical staff member details                                     |
| Name: Paul Doyle RGN          Employee number: M2045             |
| Phone: 086 7654321            Date hired: 14/06/2018             |
| Date assigned to medical team: 01/09/2023                        |
| Qualifications: BSc Nursing, Theatre Nursing Cert                |
|                                                    [ Finish ]    |
+------------------------------------------------------------------+
```

### Question 2.b [19 Marks]

Explain what sequence diagrams communicate. Develop and explain a UML sequence diagram modelling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

### Answer 2.b

**What sequence diagrams communicate.** A sequence diagram shows the objects taking part in one use case (or scenario) and the messages they exchange, in time order from top to bottom. It communicates *who does what and when*: which object starts each interaction, which operations are called, what is returned, and how responsibility is shared between boundary, control and entity objects. Each message becomes an operation on the receiving object's class.

```mermaid
sequenceDiagram
    actor CD as :ConsultantDoctor
    participant F as «boundary»<br/>:ViewSurgicalTeamStaffForm
    participant C as «control»<br/>:ViewSurgicalTeamStaffControl
    participant TL as «multi-object»<br/>:SurgicalTeamList
    participant T as «entity»<br/>aTeam:SurgicalTeam
    participant SL as «multi-object»<br/>:MedicalStaffList
    participant S as «entity»<br/>aMember:MedicalStaff

    CD->>F: invoke function
    activate F
    F->>C: getAllTeams()
    activate C
    C->>TL: getAll()
    TL-->>C: teams
    C-->>F: team names
    deactivate C
    F-->>CD: display surgical team names (scrollable)

    loop for each surgical team double clicked
        CD->>F: double click team
        F->>C: getStaffForTeam(teamName)
        activate C
        C->>TL: findTeam(teamName)
        TL-->>C: aTeam
        C->>T: getAssignedStaff()
        T-->>C: staffList
        C->>SL: getAll()
        SL-->>C: names, employee numbers
        C-->>F: staff
        deactivate C
        F-->>CD: display assigned medical staff

        loop for each staff member double clicked
            CD->>F: double click staff member
            F->>C: getStaffDetails(employeeNumber)
            activate C
            C->>SL: findStaff(employeeNumber)
            SL-->>C: aMember
            C->>S: getFullDetails()
            S-->>C: full details
            C-->>F: full details
            deactivate C
            F-->>CD: display full details
        end
    end
    CD->>F: click Finish
    deactivate F
```

- Names follow `objectName:ClassName`; stereotypes show the object categories.
- The actor deals only with the boundary; the control object coordinates; the multi-objects find the requested entity; the entity returns its own data.
- The outer loop is step 2 of the flow of events and the inner loop is step 2.2.

## Question 3 [33 Marks]

Examine Figure 1 below which is a partial class diagram for a system which utilizes the Model View pattern (which is a variation on the MVC pattern) and do the following:

**Figure 1**

<table width="100%">
<tr>
<th width="50%">Client Layer and Business Rules</th>
<th width="50%">Business Entities</th>
</tr>
<tr>
<td valign="top"><img src="../svg/2023-2024-question-3/figure-1-client-and-rules.svg" alt="Figure 1: Client Layer (FormContainer, FormLogin, FormAdministrator) and Business Rules (IModel, Model)"></td>
<td valign="top"><img src="../svg/2023-2024-question-3/figure-1-business-entities.svg" alt="Figure 1: Business Entities (IHseUser, IPerson, IFluVaccination, User, Person, FluVaccination) and the Model that uses them"></td>
</tr>
</table>

Figure 1 is split in two so each half is readable: `Model` is drawn in both, and it uses the three entity interfaces on the right. The Mermaid source of each picture is in [svg/2023-2024-question-3](../svg/2023-2024-question-3).

Notes on the diagram:

- Three packages: **Client Layer**, and a **Business Layer** containing the **Business Rules** and **Business Entities** packages.
- The interfaces (`IModel`, `IHseUser`, `IPerson`, `IFluVaccination`) are drawn as lollipops; the forms and `Model` use them through plain lines.

### Question 3.a [15 Marks]

Draw an updated class diagram making appropriate changes to support implementation of the following three use cases: Administer Flu Vaccine to Person, Display Person's Details, Search for un-vaccinated people. Explain the changes you made to the class diagram including an explanation of how you resolved the association between the `Person` and `FluVaccination` classes. Show the type of any attributes and the signature of any methods you add.

### Answer 3.a

> [!NOTE]
> This answer is written as dictated, step by step. Administer Flu Vaccine to Person has no method yet.

> [!TIP]
> **Reading the before and after tables.** The left cell is the class as it was, the right cell as it is afterwards. In the right cell, an <ins>underlined</ins> member is one this step adds, a **blue** box is a class that changed, and a **yellow** box is a new class. (In proper UML, underlining means static. It's only borrowed here to show what's new.) The Mermaid source of each picture is in [svg/2023-2024-question-3](../svg/2023-2024-question-3).

**Step 1: resolving the association between `Person` and `FluVaccination`.**

<table width="100%">
<tr>
<th width="50%">Before (Figure 1)</th>
<th width="50%">After step 1</th>
</tr>
<tr>
<td valign="top"><img src="../svg/2023-2024-question-3/a-association-before.svg" alt="Person and FluVaccination in Figure 1"></td>
<td valign="top"><img src="../svg/2023-2024-question-3/a-association-after.svg" alt="Person and FluVaccination after step 1, with keys and fluVaccinationList"></td>
</tr>
</table>

- The association is one-to-many: one `Person` has many `FluVaccination` objects, so the `FluVaccination` is the child.
- It's resolved through the interfaces first, then the classes. Every member the classes get is also in their interface (`IPerson`, `IFluVaccination`). The original PDF draws the interfaces as circles with no members, so this is assumed.
- Each class gets a primary key: `personID` in `Person` and `fluVaccinationID` in `FluVaccination`.
- The child, `FluVaccination`, also gets `personID`, the foreign key back to its `Person`.
- `Person` gets `fluVaccinationList : List<IFluVaccination>`, a list of the vaccinations that person has had.
- The label changes from "is administered" to "has": a `Person` has `FluVaccination`s. This resolves the relationship better than the plain line.

**Step 2: the use cases in `Model` and `IModel`, and a new form.**

<table width="100%">
<tr>
<th width="50%">Before (Figure 1)</th>
<th width="50%">After step 2</th>
</tr>
<tr>
<td valign="top"><img src="../svg/2023-2024-question-3/a-model-before.svg" alt="Model and IModel in Figure 1"></td>
<td valign="top"><img src="../svg/2023-2024-question-3/a-model-after.svg" alt="Model and IModel after step 2, with the new DisplayPersonDetailsForm and SearchUnvaccinatedForm"></td>
</tr>
</table>

- **Search for un-vaccinated people** goes in `Model`, in Business Rules, as `searchUnvaccinated()`, and in `IModel`.
- **Display Person's Details** is in the Client Layer. It is either the form that's already there or a new form; here it's a new form, `DisplayPersonDetailsForm`, opened from `FormAdministrator`.
- **Search for un-vaccinated people** also has its own form in the Client Layer, `SearchUnvaccinatedForm`, opened from `FormAdministrator`. Its Search button calls `searchUnvaccinated()` on the model.
- The new forms are named with `Form` on the end, not the start, and without a type prefix such as `frm`: that's Hungarian notation, which isn't used.
- The display form needs `getAllUsers()` on the model, to get everyone.
- It also needs `getVaccinesForUser(personID)` on the model, to get the vaccinations for each person.
- `loadVaccinesForEveryUser()` loads the vaccinations for every person into that person, so they're already there when the search runs.
- As with the entities, the methods in `Model` are also in `IModel`.

No attributes were added beyond the keys and the list in step 1.

### Question 3.b [9 Marks]

Assuming that the Search for un-vaccinated people use case displays details on any people who have never been administered a Flu Vaccination when the search button is clicked, develop and explain commented C# code (or pseudocode) for the Search for un-vaccinated people on the Search for un-vaccinated people form.

### Answer 3.b

> [!NOTE]
> This answer is written as dictated. It is written in generic terms: a search method, and a test method it calls for each item. In the exam, `/* ... */` stands for code that's there but not shown, and the loop variable is the shorthand `p`.

The search form and the `Model` class are shown in separate boxes. The form's Search button calls the model's search method through `IModel`. The search method takes each item in turn and asks the test method if it passes, and an item that passes is added to the list that's returned. Both methods are in `Model`, so they're in the same box. Nothing is added to `IPerson`.

**The Search for un-vaccinated people form (Client Layer):**

```csharp
public class SearchUnvaccinatedForm : Form
{
    private IModel theModel;
    /* ... */

    private void buttonSearch_Click(object sender, EventArgs e)
    {
        /* ... */
        var list = theModel.searchUnvaccinated();
        /* ... */
    }
}
```

**`Model` (Business Rules):**

```csharp
public class Model : IModel
{
    /* ... */

    // Search for un-vaccinated people: returns everyone who passes the test
    public List<IPerson> searchUnvaccinated()
    {
        var list = new List<IPerson>();

        foreach (var p in getAllUsers())      // every person
        {
            if (passesTest(p))                // is the item valid?
                list.Add(p);                  // if it's valid, add it to the list
        }
        return list;
    }

    // The generic test method: takes in the item, checks if the item is valid
    private bool passesTest(IPerson p)
    {
        // "has been vaccinated"
        return p.getVaccinations().Count >= 0;
    }

    /* ... */
}
```

- `SearchUnvaccinatedForm` is the form for the use case. Its name ends in `Form`, with no `frm` prefix, because Hungarian notation isn't used. It inherits `Form` and holds `theModel : IModel`, like the other forms, so it only knows the interface.
- `/* ... */` marks code that's there but not shown, before and after the call in the button's click method, and around the methods in `Model`.
- `searchUnvaccinated()` is the method on `Model` (and `IModel`) from 3.a.
- `passesTest(p)` is the generic test method: it takes in the item, checks if the item is valid, and returns `true` or `false`.
- The names are generic (`list`, `p`, `passesTest`), and `var` is used so the code is short to write in an exam.
- The test is kept in its own method, so the search method never changes. To search for something else, only what's inside `passesTest` changes.
- `Model` does the test itself, so no new method is put on the person.

### Question 3.c [9 Marks]

Do your answers for Question 3 parts a) and b) support high frequency use of the Search for un-vaccinated people use case. Explain your answer.

### Answer 3.c

> [!NOTE]
> This answer is written as dictated.

**No.** It doesn't support high frequency use.

- The search needs every person's vaccinations loaded into that person first. In 3.a that's `loadVaccinesForEveryUser()`, which calls `getVaccinesForUser(personID)` once for each person.
- That is **n calls to the database**, one per person, and in a real system n could be in the millions.
- Each call pulls out only 4 or 5 records. So on average it's about 5 times the millions of records, through millions of separate calls, every time.
- Once the lists are loaded, the search itself is one pass through memory. The loading is what makes the use case too slow to run often.

**How to improve it: 2 calls to the database.**

1. Get all the people in one call, ordered by person ID.
2. Get all the vaccinations in one call, ordered by person ID, which is the foreign key.
3. Go through every vaccination with a counter into the people list. Both lists are ordered by person ID, so each vaccination is added to the current person's list while its `personID` matches that person.
4. When a vaccination's `personID` no longer matches the person being filled, increment the counter to move on to the next person, and carry on.

```csharp
// people and vaccinations are both sorted by person ID
var i = 0;                                        // counter into the people list
foreach (var v in vaccinations)
{
    while (people[i].PersonID != v.PersonID)      // no longer matches this person
        i++;                                      // so move on to the next person
    people[i].FluVaccinationList.Add(v);
}
```

This is 2 database calls, however many people there are, and one pass through each list.

## Question 4 [33 Marks]

### Question 4.a [6 Marks]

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

### Question 4.b [12 Marks]

Explain four advantages of application of design patterns.

### Answer 4.b

1. **Reuse of proven solutions.** Patterns have been used and refined in many systems, so applying one lowers design risk and avoids reinventing (and getting wrong) a solution.
2. **Shared vocabulary.** Saying "this is a Singleton" or "we'll use the Observer here" communicates a whole design in a word, making design discussions, reviews and documentation faster and clearer.
3. **Flexible, maintainable designs.** Most patterns are built on programming to interfaces, composition over inheritance and encapsulating what varies, so the design is loosely coupled and easier to change and extend.
4. **Better quality and testability.** Loose coupling means components can be replaced by stubs in unit tests, and the well-understood structure makes the code easier for new developers to read and maintain.

Others: patterns speed up development of experienced teams, and they help less experienced developers learn good object-oriented design.

### Question 4.c [15 Marks]

Describe a design pattern of your choice stating clearly it's purpose and description. Describe what you consider would be a situation in which the design pattern could be usefully applied and develop and explain UML diagram(s) showing application of the design pattern.

### Answer 4.c

**Pattern: Observer** (behavioural).

**Purpose:** define a one-to-many dependency between objects so that when one object (the subject) changes state, all its dependants (observers) are notified and updated automatically, without the subject knowing their concrete classes.

**Description:** the subject keeps a list of observers that realise an `IObserver` interface. Observers register with `attach()` and remove themselves with `detach()`. When the subject's state changes it calls `notify()`, which calls `update()` on every observer; each observer then reads the state it needs.

**Situation where it is useful:** the HSE vaccination system above. When a flu vaccine is administered, several screens must refresh: the person details form, the "un-vaccinated people" search results, and a dashboard showing daily vaccination totals. Without Observer the `Model` would need to know about every form; with Observer the forms register themselves and the model just notifies.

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
        +administerFluVaccine(ppsn : String, v : IFluVaccination) Boolean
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
    F->>M: administerFluVaccine(ppsn, v)
    M->>M: notifyObservers()
    M->>D: update(this)
    D->>M: getTodaysTotal()
    M->>U: update(this)
    U->>M: searchUnvaccinatedPeople()
```

**Consequences:** the subject and observers are loosely coupled (the model only knows `IObserver`), new observers can be added without changing the model, and broadcast updates come for free. The costs are unexpected cascades of updates if observers change the subject, and observers being notified of changes they don't care about.

## Appendix A

**Use Case Name:** View Medical Staff assigned to a Surgical Team

**Participating Actor:** Consultant Doctor

**Entry Conditions:**

1. The Consultant Doctor wants to view details on any Medical Staff who are assigned to a Surgical Team.
2. The View Medical Staff assigned to a Surgical Team function of the system has been invoked.

**Flow of Events:**

1. The system responds by displaying the View Medical Staff assigned to a Surgical Team form which displays a list of all of the Surgical Team names (in a scrollable manner) in the system and requests the Consultant Doctor to double click a Surgical Team and to click Finish when finished.
2. For each Surgical Team the Consultant Doctor double clicks:
   1. (2.1) The system responds by displaying all the Medical Staff members (names and employee numbers in a scrollable manner) who are assigned to the Surgical Team and requests the Consultant Doctor to double click a Medical Staff member and to click Finish when finished.
   2. (2.2) For each medical Staff member the Consultant Doctor double clicks:
      1. (2.2.1) The system responds by displaying the Medical Staff member's full details – name, employee number, phone number, date hired, date assigned to medical team, medical staff member's qualifications.
3. The Consultant Doctor clicks finish.

**Exit Conditions:**

1. Medical Staff details assigned to a Surgical Team are displayed.

## Exam Notices

**Appendices:** Appendix A – Use Case Documentation

**PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
