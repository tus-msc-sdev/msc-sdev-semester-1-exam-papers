# TUS Induction

| File             | [![pdf] Slides from Induction Session][o-link] | [![moodle]][m-link] |
|------------------|------------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]                |                     |
| **Author**       | Enda Fallon                                    |                     |
| **Created**      | Sep 14, 2026 - 12:09:23                        |                     |
| **Modification** | Sep 14, 2026 - 12:09:23                        |                     |
|                  |                                                |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=963498>
[o-link]: <../original/003-slides-from-induction-session-m-r963498.pdf>
[i-link]: <../md-png/003-slides-from-induction-session-m-r963498.md>

---

**Department of Computer and Software and Engineering Springboard Induction**  

**12th September 2026**  

![Aerial view of the TUS campus](images/slides-from-induction-session-m-r963498/campus.jpeg)

---

## TUS

|    👥    |      🌎       |     🎓      |    📝     |    🏫    |
|:--------:|:-------------:|:-----------:|:---------:|:--------:|
|  14000   |      62+      |     65      |     4     |    6     |
| Students | Nationalities | CAO Courses | Faculties | Campuses |

---

## Regional University Network

**European University – RUN EU**  

![A TUS student](images/slides-from-induction-session-m-r963498/student-woman.jpeg)
![Map of the RUN EU members](images/slides-from-induction-session-m-r963498/map.jpeg)

Members of RUN EU:

| Country         | Member                                  |
|-----------------|-----------------------------------------|
| Finland         | HAMK University                         |
| The Netherlands | NHL Stenden                             |
| Ireland         | TUS Midlands Midwest                    |
| Hungary         | Széchenyi István University             |
| Austria         | FH Vorarlberg                           |
| Portugal        | Polytechnic of Cavado and Ave           |
| Portugal        | Polytechnic of Leiria                   |

---

## Engineering

![The TUS Engineering building](images/slides-from-induction-session-m-r963498/tus-engineering.png)

---

## TUS COMPUTER AND SOFTWARE ENGINEERING

**Students:**

- Approximately 700 students studying courses from Level 6 (Higher Certificate)  to Level 10 (PhD)
- 200 students studying at Level 9 or higher
- 6 Masters Programmes MSc in Software Engineering

- MSc in Software Engineering (FT/PT)
- MSc in Applied Software Engineering (Bespoke Programme with Ericsson)
- MSc in Software Design in Artificial Intelligence
- MSc in Software Design in Cybersecurity
- MSc in Software Design in Cloud Native Computing
- MSc in Software Design in  Virtual and Augmented Reality

**Staffing:**

- 40 Academic Staff
- 50 Phd Students
- 20 Research Contract Staff

**Software Research Institute**  

- Over 70 peer reviewed academic articles published in the last 3 years
- Formal Collaborative Engagement with over 80 ICT Companies
- Annual Funding off €4M

---

## MASTERS LEVEL MODULES  

![Masters level module buzz words](images/slides-from-induction-session-m-r963498/buzz-words.png)

---

## COURSE STRUCTURE

- All Level 9 ICT programmes are based on a 30 credit block model

- Masters **(90 Credits)** consists of
  - 30 Core Credits
  - 30 Applied Credits
  - 30 Placement Credits

- Postgraduate Diploma **(60 Credits)** consists of
  - 30 Core Credits
  - 30 Applied Credits

- Postgraduate Certificate **(30 Credits)** consists of
  - 30 Applied Credits

---

## ENGINEERING TAUGHT POSTGRADUATE STRATEGY

The taught masters programmes implemented by the Faculty of Engineering & Informatics follow a similar structure, developed to ensure flexible, agile provision and progression opportunities for learners.

The slide builds up the 90 credits from the bottom: Common Core first, then the Applied Modules, then a choice of Research Dissertation or Work Placement on top.

```mermaid
flowchart BT
    CORE["<b><u>Common Core</u> (30 Credits)</b><br/>Research Methods & Professional Practice<br/>Engineering Team Project<br/>Object Oriented Design I & II"]
    APP["<b><u>Applied Modules</u> (30 Credits)</b><br/>Semester 1 / Semester 2<br/>10 credit Module<br/>5 Credit Module"]
    OR{{"either / or"}}
    DISS(["<b>Research Dissertation</b><br/>(30 Credits)"])
    WORK(["<b>Work Placement</b><br/>(30 Credits)"])
    MSC[["<b>90 Credit</b><br/>Taught MSc in Software Design"]]

    CORE ==> APP ==> OR
    OR --> DISS
    OR --> WORK
    DISS ==> MSC
    WORK ==> MSC

    classDef top fill:#0f766e,stroke:#134e4a,color:#ffffff,font-weight:bold
    classDef diss fill:#5fa39b,stroke:#0f766e,color:#ffffff
    classDef place fill:#1ea7e1,stroke:#0369a1,color:#ffffff
    classDef applied fill:#343a40,stroke:#111827,color:#ffffff
    classDef core fill:#2680c8,stroke:#1e3a8a,color:#ffffff
    classDef or fill:#fde68a,stroke:#d97706,color:#78350f,font-weight:bold
    class MSC top
    class DISS diss
    class WORK place
    class APP applied
    class CORE core
    class OR or
    linkStyle default stroke:#64748b,stroke-width:2px
```

---

## TAUGHT MASTERS OFFERINGS

Each 90 credit Taught MSc in Software Design shares the same Common Core and the same final 30 credits; only the 30 applied credits change.

```mermaid
flowchart BT
    subgraph CY["90 Credit Taught MSc in Software Design with Cybersecurity"]
        direction BT
        CYC["<b><u>Common Core</u> (30 Credits)</b><br/>Research Methods & Professional Practice<br/>Engineering Team Project<br/>Object Oriented Design I & II"]
        CYA["<b><u>Cybersecurity</u> (30 Credits)</b><br/>Network Security<br/>Security in the Enterprise<br/>Computer & Cloud Security<br/>Applied Cryptography"]
        CYD(["Research Dissertation<br/>(30 Credits)"])
        CYW(["Work Placement<br/>(30 Credits)"])
        CYC --> CYA --> CYD & CYW
    end

    subgraph CN["90 Credit Taught MSc in Software Design with Cloud Native Computing"]
        direction BT
        CNC["<b><u>Common Core</u> (30 Credits)</b><br/>Research Methods & Professional Practice<br/>Engineering Team Project<br/>Object Oriented Design I & II"]
        CNA["<b><u>Cloud Native Computing</u> (30 Credits)</b><br/>Applied Scripting Languages<br/>Container Design and Deployment<br/>Continuous Build and Delivery<br/>Micro services Architecture"]
        CND(["Research Dissertation<br/>(30 Credits)"])
        CNW(["Work Placement<br/>(30 Credits)"])
        CNC --> CNA --> CND & CNW
    end
    subgraph AI["90 Credit Taught MSc in Software Design with Artificial Intelligence"]
        direction BT
        AIC["<b><u>Common Core</u> (30 Credits)</b><br/>Research Methods & Professional Practice<br/>Engineering Team Project<br/>Object Oriented Design I & II"]
        AIA["<b><u>Artificial Intelligence</u> (30 Credits)</b><br/>Applied Scripting Languages<br/>Data Mining & Machine Learning<br/>Data Visualisation<br/>Advanced Machine Learning & Neural Networks"]
        AID(["Research Dissertation<br/>(30 Credits)"])
        AIW(["Work Placement<br/>(30 Credits)"])
        AIC --> AIA --> AID & AIW
    end
    classDef core fill:#ed7d31,stroke:#9a3412,color:#ffffff
    classDef ai fill:#44546a,stroke:#1e293b,color:#ffffff
    classDef cloud fill:#7030a0,stroke:#3b0764,color:#ffffff
    classDef cyber fill:#3a3a3a,stroke:#000000,color:#ffffff
    classDef diss fill:#70ad47,stroke:#3f6212,color:#ffffff
    classDef place fill:#5b9bd5,stroke:#1e40af,color:#ffffff
    class AIC,CNC,CYC core
    class AIA ai
    class CNA cloud
    class CYA cyber
    class AID,CND,CYD diss
    class AIW,CNW,CYW place
    style AI fill:#f8fafc,stroke:#44546a,stroke-width:2px
    style CN fill:#faf5ff,stroke:#7030a0,stroke-width:2px
    style CY fill:#f5f5f4,stroke:#3a3a3a,stroke-width:2px
    linkStyle default stroke:#64748b,stroke-width:2px
```

### Applied Credits by Programme

| Programme               | Applied modules (30 Credits)                                                                                       |
|-------------------------|--------------------------------------------------------------------------------------------------------------------|
| Artificial Intelligence | Applied Scripting Languages, Data Mining & Machine Learning, Data Visualisation, Advanced Machine Learning & Neural Networks |
| Cloud Native Computing  | Applied Scripting Languages, Container Design and Deployment, Continuous Build and Delivery, Micro Services Architecture |
| Cybersecurity           | Network Security, Security in the Enterprise, Computer and Cloud Security, Applied Cryptography                  |

---

## MSC IN SOFTWARE DESIGN - CORE SUBJECTS (30 CREDITS)

MSc Core Subjects (30 Credits)  

- Research Methods & Professional Practice
- Engineering Team Project
- Object Oriented Design I (towards associate Java accreditation)
- Object Oriented Design II (towards professional Java accreditation)

---

## MSC IN SOFTWARE DESIGN APPLIED SUBJECTS (30 CREDITS)

**MSc in Software Design with Cloud Native Computing (30 Credits)**  

- Applied Scripting Languages
- Container Design and Deployment
- Continuous Build and Delivery
- Micro-Services Architecture

---

## 30 CREDITS – APPLIED LEARNING

**Students select from either of the following for the final 30 Credits**  

- Dissertation  
  Or  
- Work placement  

---

## IMPORTANT! – POSSIBLE EXEMPTIONS

- The course Object Oriented Programming 1 (OOP1) is based on the Oracle Java certification at associate level.
- The course Object Oriented Programming 2 (OOP2) is based on the Oracle Java certification at professional level.
- If you have completed either of these Oracle certifications you maybe entitled to exemptions on modules OOP1 or OOP2. Please e-mail <Niall.Colgan@tus.ie> with evidence of the Oracle certifications you have completed.

---

## QUESTIONS / THANK YOU

❓ ❓ ❓ ❓  
❓ ❓ ❓ ☂️ ❓ ❓  
