# SODV07056 Object Modelling and Design: Winter Examinations 2025

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                                  | [![png]][png-link] |
|------------------|------------------------------------------------------------------------------|--------------------|
|                  | [![md] Solution][s-link]                                                     |                    |
| **Modification** | Oct 21, 2025 - 11:15                                                         |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07056 - Object Modelling and Design-9JWxKqs.pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2025-2026-object-modelling-and-design-sodv07056-paper.pdf>
[s-link]: <2025-2026-object-modelling-and-design-sodv07056-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-object-modelling-and-design-sodv07056-paper.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer any 3 questions. All questions carry equal marks, marks will be scaled to 100.

## Question 1 [33 Marks]

According to Brooks "The hardest part of building a software system is deciding precisely what to build".

Answer a) and b) below and you may refer to work you undertook for this module or for the group project module in your answers.

### Question 1.a [16 Marks]

Explain how you would minimise injection of requirements errors.

### Question 1.b [17 Marks]

Describe the approach you would take to detecting (already injected) requirements errors.

## Question 2 [33 Marks]

### Question 2.a [14 Marks]

Examine the case documentation in Appendix A and do the following for the View software development staff details assigned to a team:

Develop an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations, appropriate relationships and a screen mockup.

### Question 2.b [19 Marks]

Explain how sequence diagrams relate to classes. Develop and explain a UML sequence diagram modelling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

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

### Question 3.b [9 Marks]

Assuming that the Search for uncertified medical staff use case displays details on any medical staff with no current medical certifications when the search button is clicked, develop and explain commented C# code (or pseudocode) for the relevant search method in the Business Rules.

### Question 3.c [9 Marks]

Suppose a portfolio of other systems are also deployed in the same organisation as the system for Figure 1, write some cross cutting logic in commented C# code (or pseudocode) which is relevant to `login` and `addUser` methods and add a crosscutting package to the Business layer to accommodate this logic.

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

### Question 4.b [25 Marks]

#### Question 4.b.1 [12 Marks]

Explain how implementation of the dependencies shown in Figure 2 as interfaces yields a loosely coupled extensible architecture and explain why this flexibility is desirable.

#### Question 4.b.2 [5 Marks]

Draw a revised version of Figure 2 showing interfaces and deployment to cloud servers for the `BusinessEntities`, `BusinessRules` and `DataAccessLayer` and a backend cloud SQL Server database instance.

#### Question 4.b.3 [8 Marks]

In terms of unit testing, is your revised Figure 2 a testable design, if so explain how unit testing can be achieved.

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
