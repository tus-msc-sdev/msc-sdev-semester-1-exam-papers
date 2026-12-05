# SFTW09055-29468 Object Oriented Programming I: Winter Examinations 2023/2024

## Exam Paper Details

**Technological University of the Shannon: Midlands Midwest**

**Winter Examinations 2023/2024**

**Module:** SFTW09055-29468 - Object Oriented Programming I

**Programme(s):**

| Code       | Programme                                                                       |
|------------|---------------------------------------------------------------------------------|
| AL_KPGSD_9 | Special Purpose Award - Postgraduate Certificate in Software Design             |
| AL_KSAIM_9 | Master of Science in Software Design with Artificial Intelligence               |
| AL_KCNCP_9 | Postgraduate Diploma in Science in Software Design with Cloud Native Computing  |
| AL_KSVRM_9 | Master of Science in Software Design with Augmented and Virtual Reality         |
| AL_KCYBM_9 | Master of Science in Software Design with Cyber Security                        |
| AL_KCNCF_9 | Master of Science in Software Design with Cloud Native Computing                |
| AL_KSVRP_9 | Postgraduate Diploma in Software Design with Augmented and Virtual Reality      |
| AL_KCYBR_9 | Postgraduate Diploma in Science in Software Design with Cyber Security          |
| AL_KSAIP_9 | Postgraduate Diploma in Science in Software Design with Artificial Intelligence |
| AL_KCYBF_9 | Master of Science in Software Design with Cyber Security                        |
| AL_KAIMF_9 | Master of Science in Software Design with Artificial Intelligence               |
| AL_KCNCM_9 | Master of Science in Software Design with Cloud Native Computing                |

**Year of Study:** 1

**Examiner(s):**

| Name                | Role     |
|---------------------|----------|
| Dr. Sean Kennedy    | Internal |
| Dr. Thiago Rodrigues | Internal |
| Dr. Nadia Kanwal    | External |

**Time Allowed:** 2 Hours

**Instructions:** **Answer any 3 questions. All questions carry equal marks.**

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

*There are no additional requirements for this paper.*

Source: [2023-2024-object-oriented-programming-i-sftw09055-paper.pdf](../pdf/2023-2024-object-oriented-programming-i-sftw09055-paper.pdf)

---

## Question 1

**[Total Marks: 25]**

Code the UML diagram below.

**Extra instructions:**

- Note that the classes *Print* and *Online* are in italics in the UML (they are *abstract* classes).
- In *main()* do the following:
  - Using an *ArrayList* typed for *NewsMedia*, add a *Tabloid*: name is "The Irish Daily Star" and its editor is "Des Gibson".
  - Using the same *ArrayList*, add a *SubscriptionService*: name is "The Huffington Post" and its editor is "Tara Lee".
  - Process the *ArrayList* in *processNewsMedia()*.
- In *processNewsMedia()* do the following:
  - Iterate over the array list.
  - Output the details of each entry.
  - Is the entry considered "quality journalism"? If so, output this fact.

**Sample Output:**

```text
Name is The Irish Daily Star whose editor is Des Gibson
Name is The Huffington Post whose editor is Tara Lee - Quality Journalism
```

**Marking Scheme:**

| Part                                        | Marks                  |
|---------------------------------------------|------------------------|
| *NewsMedia* and *QualityJorrnalism* (sic) interfaces | 2 (1 mark each) |
| *Online* class                              | 3                      |
| *Blog* class                                | 3                      |
| *SubscriptionService* class                 | 3                      |
| *Print* class                               | 3                      |
| *Broadsheet* class                          | 3                      |
| *Tabloid* class                             | 3                      |
| *NewsPortal* class                          | 5                      |
| - *main()* method                           | (2)                    |
| - *processNewsMedia(ArrayList)*             | (3)                    |

**UML diagram** (package `postgrad.oop1`):

```mermaid
classDiagram
    class NewsPortal {
        +main(args : String[]) void$
        +processNewsMedia(nc : ArrayList~NewsMedia~) void$
    }
    class NewsMedia {
        <<interface>>
        +getName() String
        +getEditor() String
    }
    class QualityJournalism {
        <<interface>>
    }
    class Print {
        <<abstract>>
        -theName : String
        +Print(name : String)
        +getName() String
        +toString() String
    }
    class Online {
        <<abstract>>
        -theName : String
        +Online(name : String)
        +getName() String
        +toString() String
    }
    class Broadsheet {
        -theEditor : String
        ~Broadsheet(name : String, editor : String)
        +getEditor() String
        +toString() String
    }
    class Tabloid {
        -theEditor : String
        ~Tabloid(name : String, editor : String)
        +getEditor() String
        +toString() String
    }
    class Blog {
        -theEditor : String
        ~Blog(name : String, editor : String)
        +getEditor() String
        +toString() String
    }
    class SubscriptionService {
        -theEditor : String
        ~SubscriptionService(name : String, editor : String)
        +getEditor() String
        +toString() String
    }
    NewsPortal "1" *-- "1..*" NewsMedia
    Print ..|> NewsMedia : realize
    Online ..|> NewsMedia : realize
    Print <|-- Broadsheet
    Print <|-- Tabloid
    Online <|-- Blog
    Online <|-- SubscriptionService
    Broadsheet ..|> QualityJournalism : realize
    SubscriptionService ..|> QualityJournalism : realize
```

Class visibility, as the diagram shows it: *NewsPortal*, *NewsMedia*, *Print* and *Online* are public (`+`); *QualityJournalism*, *Broadsheet*, *Tabloid*, *Blog* and *SubscriptionService* are package-private (`~`).

## Question 2

**[Total Marks: 25]**

Code the UML diagram below.

**Extra instructions:**

- *Planet* enum. We are coding only the following planets:
  - Venus is 108 million kms from the Sun
  - Earth is 149 million kms from the Sun
  - Mars is 227 million kms from the Sun
  - see Sample Output for what to output from *toString()*
- *MatchStickImpl* class:
  - Both the class and constructor are private.
  - There are no *set*, *get* or *toString()* methods in the class.
  - The ingredients for a match stick head are: Potassium, Sulphur and Powder.
- No code required for *main()* in this question.
- In *innerClasses()* do the following:
  - Create a *BoxOfMatches* (reference and) object.
  - Invoke the *buyBox()* method to get a *MatchStick* reference (as per UML).
    - The manufacturer is "Maguire&Paterson".
    - The number of matches is 40.
  - Using the *MatchStick* reference, output the match head ingredients to the screen. See Sample Output.
- In *enums()* do the following:
  - Iterate over the *Planet*'s. For each planet:
    - Invoke *habitable()* to determine if the planet is habitable.
      - If the planet is habitable, output the planets details. Otherwise, output nothing.
- In *habitable()* do the following:
  - The planet must be > 140 million kms and < 200 million kms from the Sun to be considered habitable. Return *true* or *false* accordingly.
  - See Sample Output.

**Sample Output:**

```text
Potassium, Sulphur and Powder - from MatchStickImpl::matchHeadIngredients()

EARTH is 1.49E8 kms from the Sun  - output from Planet::toString()
```

The paper prints "Potassium, Sulphur and Powder" and "EARTH is 1.49E8 kms from the Sun" in bold: they are the program's output, and the "- from ..." parts say where each line comes from.

**UML diagram** (package `postgrad.oop1`):

```mermaid
classDiagram
    class MatchStick {
        <<interface>>
        +matchHeadIngredients() String
    }
    class MatchStickImpl {
        -manufacturer : String
        -numberOfMatchSticks : int
        -MatchStickImpl(m : String, n : int)
    }
    class BoxOfMatches {
        +buyBox(m : String, n : int) MatchStick
    }
    class Planet {
        <<enumeration>>
        VENUS
        EARTH
        MARS
        -distanceFromSun : double
        -Planet(distanceFromSun : double)
        +getDistanceFromSun() double
        +toString() String
    }
    class Question2 {
        +main(args : String[])$
        +innerClasses() void$
        +enums() void$
        +habitable(planet : Planet) boolean$
    }
    MatchStickImpl ..|> MatchStick : realize
    BoxOfMatches "1" *-- "1" MatchStickImpl : inner class
    Question2 --> "1" Planet
    Question2 --> "1" BoxOfMatches
```

Notes on the diagram:

- *MatchStickImpl* is private (`-`) and nested inside *BoxOfMatches* (the UML's ⊕ nesting symbol); the other classes are public (`+`).
- The note on *Planet* reads: "Enumerated types: VENUS, EARTH, MARS."
- Every method of *Question2* is static (underlined in the UML).

**Marking Scheme:**

| Part                                | Marks |
|-------------------------------------|-------|
| *MatchStick* interface              | 1     |
| *BoxOfMatches* class                | 8     |
| - *MatchStickImpl* class            | (6)   |
| - *buyBox()* method                 | (2)   |
| *Planet* enum                       | 8     |
| - Declaration of constants          | (3)   |
| - Constructor + methods             | (5)   |
| *Question2* class                   | 8     |
| - *enums()* method                  | (2)   |
| - *habitable(Planet)* method        | (3)   |
| - *innerClasses()* method           | (3)   |
| - note: no marks for *main()* method |      |

## Question 3

**[Total Marks: 25]**

### Question 3.a

**[5 Marks]**

Compare and contrast mutable and immutable types.

### Question 3.b

**[20 Marks]**

With respect to mutability/immutability, compare and contrast *String* and *StringBuilder*. Use both diagrams and code to support your answer.

## Question 4

**[Total Marks: 25]**

### Question 4.a

**[10 Marks]**

Design, in code, a functional interface and a class that implements it. In your answer, explain what a functional interface is.

### Question 4.b

**[15 Marks]**

Using the same functional interface from (a), design an equivalent solution in code using a lambda expression implementation. In your answer, define what a lambda expression is; and the relationship between lambda expressions and functional interfaces. When explaining your code, compare and contrast the lambda implementation with the implementation from (a).
