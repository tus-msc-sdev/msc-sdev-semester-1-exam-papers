# SODV07056 Object Modelling and Design: Winter Examinations 2023

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                                          | [![png]][png-link] |
|------------------|----------------------------------------------------------------------|--------------------|
|                  | [![md] Solution][s-link]                                             |                    |
| **Modification** | Nov 4, 2023 - 19:29                                                  |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07056 - Object Modelling and Design.pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2023-2024-object-modelling-and-design-sodv07056-paper.pdf>
[s-link]: <2023-2024-object-modelling-and-design-sodv07056-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2023-2024-object-modelling-and-design-sodv07056-paper.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer any 3 questions. All questions carry equal marks, marks will be scaled to 100.

## Question 1 [33 Marks]

Errors introduced during requirements are expensive to correct, especially if they are discovered at later stages of the software project.

Answer a) and b) below and you may refer to work you undertook for this module or for the group project module in your answers.

### Question 1.a [16 Marks]

Explain how you would minimise injection of requirements errors.

### Question 1.b [17 Marks]

Describe the approach you would take to detecting (already injected) requirements errors.

## Question 2 [33 Marks]

### Question 2.a [14 Marks]

Examine the case documentation in Appendix A and do the following for the View Medical Staff assigned to a Surgical Team use case: Develop an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations, appropriate relationships and a screen mockup.

### Question 2.b [19 Marks]

Explain what sequence diagrams communicate. Develop and explain a UML sequence diagram modelling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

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

### Question 3.b [9 Marks]

Assuming that the Search for un-vaccinated people use case displays details on any people who have never been administered a Flu Vaccination when the search button is clicked, develop and explain commented C# code (or pseudocode) for the Search for un-vaccinated people on the Search for un-vaccinated people form.

### Question 3.c [9 Marks]

Do your answers for Question 3 parts a) and b) support high frequency use of the Search for un-vaccinated people use case. Explain your answer.

## Question 4 [33 Marks]

### Question 4.a [6 Marks]

The application of design patterns is becoming more prevalent in modern software development. State what design patterns are and what they are composed of.

### Question 4.b [12 Marks]

Explain four advantages of application of design patterns.

### Question 4.c [15 Marks]

Describe a design pattern of your choice stating clearly it's purpose and description. Describe what you consider would be a situation in which the design pattern could be usefully applied and develop and explain UML diagram(s) showing application of the design pattern.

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
