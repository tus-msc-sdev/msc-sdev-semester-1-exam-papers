# SFTW09055-29468 Object Oriented Programming I: Winter Examinations 2024/2025

## Exam Paper Details

**Technological University of the Shannon: Midlands Midwest**

**Winter Examinations 2024/2025**

**Module:** SFTW09055-29468 - Object Oriented Programming I

**Programme(s):**

| Code         | Programme                                                              |
|--------------|------------------------------------------------------------------------|
| AL_KSDIM_9JN | Master of Science in Software Design with Digitalisation               |
| AL_KCNCM_9   | Master of Science in Software Design with Cloud Native Computing       |
| AL_KSDIP_9   | Postgraduate Diploma in Science in Software Design with Digitalisation |
| AL_KCNCF_9   | Master of Science in Software Design with Cloud Native Computing       |
| AL_KCYBM_9   | Master of Science in Software Design with Cyber Security               |
| AL_KAIMF_9   | Master of Science in Software Design with Artificial Intelligence      |
| AL_KSAIM_9   | Master of Science in Software Design with Artificial Intelligence      |
| AL_KSDIF_9   | Master of Science in Software Design with Digitalisation               |
| AL_KSDIM_9   | Master of Science in Software Design with Digitalisation               |
| AL_KCYBF_9   | Master of Science in Software Design with Cyber Security               |

**Year of Study:** 1

**Examiner(s):**

| Name                      | Role     |
|---------------------------|----------|
| Dr. Sean Kennedy          | Internal |
| Mr. John Barrett          | Internal |
| Dr. Thiago Rodrigues      | Internal |
| Dr. Adrielle Nazar Moraes | Internal |
| Dr. Nadia Kanwal          | External |

**Time Allowed:** 2 Hours

**Instructions:** **Answer 3 questions. All questions carry equal marks.**

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

*There are no additional requirements for this paper.*

Source: [2024-2025-object-oriented-programming-i-sftw09055-paper.pdf](../pdf/2024-2025-object-oriented-programming-i-sftw09055-paper.pdf)

---

## Question 1

**[Total Marks: 25]**

Code the UML diagram below.

**Extra instructions:**

- Note that the classes *Ape* and *Cat* are in italics in the UML (they are *abstract* classes).
- In *main()* do the following:
  - Using an *ArrayList* typed for *WildAnimal*, add a *Lion* whose name is "Simba".
  - Using the same *ArrayList*, add a *Gorilla* whose name is "Koko".
  - Process the *ArrayList* in *processAnimals()*.
- In *processAnimals()* do the following:
  - Iterate over the array list.
  - Output the details of each wild animal.
  - Is the wild animal considered an endangered species? If so, output this fact.

**Sample Output:**

```text
Name is     Simba

Name is     Koko - is a protected species
```

**Marking Scheme:**

| Part                                           | Marks           |
|------------------------------------------------|-----------------|
| *WildAnimal* and *ProtectedSpecies* interfaces | 2 (1 mark each) |
| *Ape* class                                    | 3               |
| *Gorilla* class                                | 2               |
| *Chimpanzee* class                             | 2               |
| *Cat* class                                    | 3               |
| *Lion* class                                   | 2               |
| *Tiger* class                                  | 2               |
| *Zoo* class                                    | 9               |
| - *main()* method                              | (4)             |
| - *processAnimals(ArrayList)*                  | (5)             |

**UML diagram** (package `zoo_animals`):

```mermaid
classDiagram
    class Zoo {
        +main(args : String[]) void$
        +processAnimals(wildAnimals : ArrayList~WildAnimal~) void$
    }
    class WildAnimal {
        <<interface>>
        +getName() String
    }
    class ProtectedSpecies {
        <<interface>>
    }
    class Ape {
        <<abstract>>
        -theName : String
        +getName() String
        +toString() String
        +Ape(aName : String)
    }
    class Cat {
        <<abstract>>
        -theName : String
        +getName() String
        +toString() String
        +Cat(aName : String)
    }
    class Gorilla {
        ~Gorilla(aName : String)
    }
    class Chimpanzee {
        ~Chimpanzee(aName : String)
    }
    class Lion {
        ~Lion(aName : String)
    }
    class Tiger {
        ~Tiger(aName : String)
    }
    Zoo *-- "2" WildAnimal
    Ape ..|> WildAnimal : realize
    Cat ..|> WildAnimal : realize
    Ape <|-- Gorilla
    Ape <|-- Chimpanzee
    Cat <|-- Lion
    Cat <|-- Tiger
    Gorilla ..|> ProtectedSpecies : realize
    Tiger ..|> ProtectedSpecies : realize
```

Notes on the diagram:

- *Zoo*, *WildAnimal*, *Ape* and *Cat* are public (`+`); *ProtectedSpecies*, *Gorilla*, *Chimpanzee*, *Lion* and *Tiger* are package-private (`~`).
- Both methods of *Zoo* are static (underlined in the UML).
- The note on *Zoo* reads: "See instructions for what to do in these two methods."
- The note on *Ape* reads: "Ape is abstract. This one version of toString() returns the class name polymorphically i.e. it works for all subclasses as well."
- The note on *Cat* reads: "Cat is abstract. This one version of toString() returns the class name polymorphically i.e. it works for all subclasses as well."

## Question 2

**[Total Marks: 25]**

Code the UML diagram below. Note: there is nothing to code for the *main()* method.

**Extra instructions:**

1. **Inner classes**
   - (a) Code the *Laptop* class as per the UML diagram.
   - (b) Assume you are writing the following inside the *innerClasses()* method of the *Test* class:
     - Create a *Laptop* object using its default constructor.
     - Invoke the *Laptop* objects *setMemoryCapacity()* method passing in "*4MB*". The reference returned hides all knowledge of the inner class used by *Laptop* (i.e. *MemoryImpl*) from the client (i.e. *CodeAssessment2*).
     - Output the memory capacity using the *getMemoryCapacity()* method.
2. **Enumerations**
   - (a) Code an *HouseType* enumeration as per the UML diagram.
     - This enumeration should contain constants that represent the following types of houses (in order): BUNGALOW, TWO_STOREY, VILLA, MANSION and CASTLE.
     - Override the *toString()* to do the following:
       1. if the house is a BUNGALOW or TWO_STOREY, output "*The type of house owned by many people.*"
       2. if the house is a VILLA or MANSION, output "*The type of house owned by premiership footballers.* "
       3. if the house is a CASTLE, output "*The type of house owned by rock stars.*"
   - (b) Assume you are writing the following inside the *enums()* method of the *Test* class:
     - declare a MANSION house type and pass it to *System.out.println()*;

**Sample Output:**

```text
Output for inner classes:

4MB


Output for enumerations:

The type of house owned by premiership footballers.
```

**Marking Scheme:**

| Part                    | Marks |
|-------------------------|-------|
| *MemoryI* interface     | 1     |
| *MemoryImpl* class      | 8     |
| *Laptop* class          | 4     |
| *innerclasses()* method | 3     |
| *HouseType* enum        | 7     |
| *enums()* method        | 2     |

**UML diagram** (package `misc`):

```mermaid
classDiagram
    class MemoryI {
        <<interface>>
        +getMemoryCapacity() String
    }
    class MemoryImpl {
        -memoryCapacity : String
        -MemoryImpl(memoryCapacity : String)
    }
    class Laptop {
        +newAttr : Integer
        +setMemoryCapacity(memoryCapacity : String) MemoryI
    }
    class HouseType {
        <<enumeration>>
        BUNGALOW
        TWO_STOREY
        VILLA
        MANSION
        CASTLE
        +toString() String
    }
    class Test {
        +innerClasses() void$
        +enums() void$
    }
    MemoryImpl ..|> MemoryI : realize
    Laptop "1" *-- "1" MemoryImpl : inner class
    Test --> "1" HouseType
    Test --> "1" Laptop
```

Notes on the diagram:

- *MemoryImpl* is private (`-`) and nested inside *Laptop* (the UML's ⊕ nesting symbol); the other classes are public (`+`).
- The note on *MemoryImpl* reads: "There are no set or get methods in this class. Note that the constructor and class are both private."
- The note on *HouseType* reads: "Enumerated types: BUNGALOW,TWO_STOREY, VILLA,MANSION,CASTLE;"
- Both methods of *Test* are static (underlined in the UML).

## Question 3

**[Total Marks: 25]**

You are given the following program. The paper numbers its lines from 5 (`class Seniors {`) to 34, so lines 31/32 are the last `System.out.println(...)` statement.

```java
class Seniors {
    private int[] ages = new int[2];
    private int num;

    Seniors(){
        num = 2; ages[0] = 30; ages[1] = 40;
    }
    public int getNum() { return num; }
    public int[] getAges() {
        int newArr[] =  Arrays.copyOf(ages,2);
        return newArr;
    }
}
public class AdvancedEncapsulation {
    public static void main(String[] args) {
        Seniors seniors = new Seniors();

        int num = seniors.getNum();
        num = -100;
        num = seniors.getNum();
        System.out.println(num); // 2 or -100 ?

        int[] copyAges = seniors.getAges();
        copyAges[0] = -9;
        copyAges[1] = -19;
        int[] copyAges2 = seniors.getAges();
        System.out.println(copyAges2[0] +
                ", " + copyAges2[1]); // 30, 40 or -9, -19?
    }
}
```

### Question 3.a

**[5 Marks]**

What is the output from the program?

### Question 3.b

**[10 Marks]**

Is the class *Seniors* properly encapsulated (also known as "advanced encapsulation")? Why or why not? Explain your answer.

### Question 3.c

**[10 Marks]**

Use a diagram in support of your answer from (b). This diagram should show the situation in the stack and the heap as we execute lines 31/32.

## Question 4

**[Total Marks: 25]**

### Question 4.a

**[10 Marks]**

Design, in code, a functional interface and a lambda expression that implements it. In your answer, explain what a functional interface is.

### Question 4.b

**[15 Marks]**

Compare and contrast, using code examples, method references and lambda expressions. In your answer, compare and contrast bound with unbound method references.
