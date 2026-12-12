# SODV07049 Object Modelling and Design: Spring Examinations 2019

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]                               | [![png]][png-link] |
|------------------|-----------------------------------------------------------|--------------------|
|                  | [![md] Solution][s-link]                                  |                    |
| **Modification** | Jan 8, 2019 - 13:45                                       |                    |
| **Source**       | OMDWinterExamPapers.zip: SODV07049 - Object Modelling.pdf |                    |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[p-link]: <../pdf/2018-2019-object-modelling-and-design-sodv07049-paper.pdf>
[s-link]: <2018-2019-object-modelling-and-design-sodv07049-solution.md>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2018-2019-object-modelling-and-design-sodv07049-paper.md>

---

**Time Allowed:** 3 Hours

**Instructions:** Answer any 4 questions. All questions carry equal marks.

## Question 1 [25 Marks]

### Question 1.a [16 Marks]

In the requirements elicitation phase use cases and scenarios provide a means of bridging the gap between developers and customers (clients). Why is good communication so important during requirements elicitation and explain how developers should work with use cases and scenarios during this phase.

### Question 1.b [9 Marks]

A software development project may be classified as being:

- Greenfield engineering.
- Reengineering.
- Interface engineering

Explain each of the above.

## Question 2 [25 Marks]

### Question 2.a [10 Marks]

Examine the case documentation in Appendix A and do the following for the View all students registered for a module use case:

Develop an analysis class diagram showing entity and multi-object classes and include suitable attributes, operations, appropriate relationships and a screen mockup.

### Question 2.b [15 Marks]

What is the purpose of multi-objects and how do they relate to entity objects? Develop and explain a UML sequence diagram modeling the interactions needed to realise the use case documented in Appendix A and which illustrates the use of entity objects, boundary objects, control objects and multi-objects. Clearly label all parts of the diagram and use a suitable naming convention.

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

### Question 3.b [13 Marks]

Interfaces are important in relation to designing to contract. Explain interfaces in this context. Develop and explain a revised version of Figure 1 showing the various subsystems realizing and depending on appropriate interfaces. Explain how the interfaces shown in your revised system architecture facilitate design flexibility.

## Question 4 [25 Marks]

### Question 4.a [8 Marks]

Clearly distinguish between the following: Association, Aggregration, Composition.

### Question 4.b [8 Marks]

Explain how to resolve one to many bi-directional associations during design. Illustrate your answer with examples. Your answer should include UML class diagrams before and after resolving the associations and a written explanation.

### Question 4.c [9 Marks]

Describe the advantages and disadvantages of the approach you explained in answering question 4b). Refer in your answer to link traversal frequency and minimisation of storage costs.

## Question 5 [25 Marks]

### Question 5.a [6 Marks]

Iterative and incremental is one of the three basic axioms of the Unified Process (UP). Explain iterative and incremental in this context.

### Question 5.b [12 Marks]

Describe with the aid of a diagram the Unified Process (UP) structure. In the diagram clearly show the four phases, five core workflows and iterations of the UP. Does the amount of work done in each of the five core workflows remain constant as the project shifts through the phases of the Unified Process (UP)? Justify your answer.

### Question 5.c [7 Marks]

Explain the goals and focus of the Elaboration phase of the Unified Process (UP).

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
