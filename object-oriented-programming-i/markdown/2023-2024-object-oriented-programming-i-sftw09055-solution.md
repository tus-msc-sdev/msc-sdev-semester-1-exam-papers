# SFTW09055-29468 Object Oriented Programming I: Winter Examinations 2023/2024: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Jul 10, 2024 - 12:17           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202023-2024%20Sem%201/Winter/SFTW09055-29468%20-%20Object%20Oriented%20Programming%20I.pdf>
[p-link]: <../pdf/2023-2024-object-oriented-programming-i-sftw09055-paper.pdf>
[q-link]: <2023-2024-object-oriented-programming-i-sftw09055-paper.md>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2023-2024-object-oriented-programming-i-sftw09055-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer any 3 questions. All questions carry equal marks.

## Question 1 [25 Marks]

Code the UML diagram below.

**Extra instructions:**

- Note that the classes `Print` and `Online` are in italics in the UML (they are `abstract` classes).
- In `main()` do the following:
  - Using an `ArrayList` typed for `NewsMedia`, add a `Tabloid`: name is `"The Irish Daily Star"` and its editor is `"Des Gibson"`.
  - Using the same `ArrayList`, add a `SubscriptionService`: name is `"The Huffington Post"` and its editor is `"Tara Lee"`.
  - Process the `ArrayList` in `processNewsMedia()`.
- In `processNewsMedia()` do the following:
  - Iterate over the array list.
  - Output the details of each entry.
  - Is the entry considered "quality journalism"? If so, output this fact.

**Sample Output:**

```text
Name is The Irish Daily Star whose editor is Des Gibson
Name is The Huffington Post whose editor is Tara Lee - Quality Journalism
```

**Marking Scheme:**

| Part                                   | Marks |
|:---------------------------------------|------:|
| **`NewsMedia` interface**              | **1** |
| **`QualityJournalism` interface**      | **1** |
| **`Online` class**                     | **3** |
| **`Blog` class**                       | **3** |
| **`SubscriptionService` class**        | **3** |
| **`Print` class**                      | **3** |
| **`Broadsheet` class**                 | **3** |
| **`Tabloid` class**                    | **3** |
| **`NewsPortal` class**                 | **5** |
| *`main()` method*                      |   *2* |
| *`processNewsMedia(ArrayList)` method* |   *3* |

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

Class visibility, as the diagram shows it: `NewsPortal`, `NewsMedia`, `Print` and `Online` are `public` (`+`); `QualityJournalism`, `Broadsheet`, `Tabloid`, `Blog` and `SubscriptionService` are package-private (`~`). Both methods of `NewsPortal` are `static` (underlined in the UML).

## Answer 1

Each class goes in its own `.java` file in the package `postgrad.oop1`; they're shown together here. Only the `public` classes need a file of their own name, but one class per file is the norm.

```java
// NewsMedia.java
package postgrad.oop1;

public interface NewsMedia {
    String getName();
    String getEditor();
}
```

```java
// QualityJournalism.java
package postgrad.oop1;

// A marker interface: no methods, it only tags a class as quality journalism.
interface QualityJournalism {
}
```

```java
// Print.java
package postgrad.oop1;

public abstract class Print implements NewsMedia {
    private String theName;

    public Print(String name) {
        this.theName = name;
    }

    @Override
    public String getName() {
        return theName;
    }

    @Override
    public String toString() {
        return "Name is " + theName;
    }
}
```

```java
// Online.java
package postgrad.oop1;

public abstract class Online implements NewsMedia {
    private String theName;

    public Online(String name) {
        this.theName = name;
    }

    @Override
    public String getName() {
        return theName;
    }

    @Override
    public String toString() {
        return "Name is " + theName;
    }
}
```

```java
// Broadsheet.java
package postgrad.oop1;

class Broadsheet extends Print implements QualityJournalism {
    private String theEditor;

    Broadsheet(String name, String editor) {
        super(name);
        this.theEditor = editor;
    }

    @Override
    public String getEditor() {
        return theEditor;
    }

    @Override
    public String toString() {
        return super.toString() + " whose editor is " + theEditor;
    }
}
```

```java
// Tabloid.java
package postgrad.oop1;

class Tabloid extends Print {
    private String theEditor;

    Tabloid(String name, String editor) {
        super(name);
        this.theEditor = editor;
    }

    @Override
    public String getEditor() {
        return theEditor;
    }

    @Override
    public String toString() {
        return super.toString() + " whose editor is " + theEditor;
    }
}
```

```java
// Blog.java
package postgrad.oop1;

class Blog extends Online {
    private String theEditor;

    Blog(String name, String editor) {
        super(name);
        this.theEditor = editor;
    }

    @Override
    public String getEditor() {
        return theEditor;
    }

    @Override
    public String toString() {
        return super.toString() + " whose editor is " + theEditor;
    }
}
```

```java
// SubscriptionService.java
package postgrad.oop1;

class SubscriptionService extends Online implements QualityJournalism {
    private String theEditor;

    SubscriptionService(String name, String editor) {
        super(name);
        this.theEditor = editor;
    }

    @Override
    public String getEditor() {
        return theEditor;
    }

    @Override
    public String toString() {
        return super.toString() + " whose editor is " + theEditor;
    }
}
```

```java
// NewsPortal.java
package postgrad.oop1;

import java.util.ArrayList;

public class NewsPortal {
    public static void main(String[] args) {
        ArrayList<NewsMedia> newsMedia = new ArrayList<>();
        newsMedia.add(new Tabloid("The Irish Daily Star", "Des Gibson"));
        newsMedia.add(new SubscriptionService("The Huffington Post", "Tara Lee"));
        processNewsMedia(newsMedia);
    }

    public static void processNewsMedia(ArrayList<NewsMedia> nc) {
        for (NewsMedia media : nc) {
            System.out.print(media);                 // toString(), chosen polymorphically
            if (media instanceof QualityJournalism) {
                System.out.print(" - Quality Journalism");
            }
            System.out.println();
        }
    }
}
```

Points the marks are looking for:

- `Print` and `Online` are `abstract` and declare `implements NewsMedia`, but don't implement `getEditor()`; each concrete subclass does.
- The constructors of the four concrete classes are package-private (`~`), and they pass the name up with `super(name)`.
- `QualityJournalism` is a marker interface, so `instanceof QualityJournalism` is how `processNewsMedia()` spots quality journalism.
- The list is typed for the interface (`ArrayList<NewsMedia>`), so it holds both kinds of media.

## Question 2 [25 Marks]

Code the UML diagram below.

**Extra instructions:**

- `Planet` enum. We are coding only the following planets:
  - `VENUS` is 108 million kms from the Sun
  - `EARTH` is 149 million kms from the Sun
  - `MARS` is 227 million kms from the Sun
  - see Sample Output for what to output from `toString()`
- `MatchStickImpl` class:
  - Both the class and constructor are `private`.
  - There are no `set`, `get` or `toString()` methods in the class.
  - The ingredients for a match stick head are: `"Potassium, Sulphur and Powder"`.
- No code required for `main()` in this question.
- In `innerClasses()` do the following:
  - Create a `BoxOfMatches` (reference and) object.
  - Invoke the `buyBox()` method to get a `MatchStick` reference (as per UML).
    - The manufacturer is `"Maguire&Paterson"`.
    - The number of matches is `40`.
  - Using the `MatchStick` reference, output the match head ingredients to the screen. See Sample Output.
- In `enums()` do the following:
  - Iterate over the `Planet`'s. For each planet:
    - Invoke `habitable()` to determine if the planet is habitable.
      - If the planet is habitable, output the planets details. Otherwise, output nothing.
- In `habitable()` do the following:
  - The planet must be > 140 million kms and < 200 million kms from the Sun to be considered habitable. Return `true` or `false` accordingly.
  - See Sample Output.

**Sample Output:**

```text
Potassium, Sulphur and Powder - from MatchStickImpl::matchHeadIngredients()

EARTH is 1.49E8 kms from the Sun  - output from Planet::toString()
```

The paper prints `Potassium, Sulphur and Powder` and `EARTH is 1.49E8 kms from the Sun` in bold: they are the program's output, and the "- from ..." parts say where each line comes from.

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

- `MatchStickImpl` is `private` (`-`) and nested inside `BoxOfMatches` (the UML's ⊕ nesting symbol); the other classes are `public` (`+`).
- The note on `Planet` reads: "Enumerated types: `VENUS`, `EARTH`, `MARS`."
- Every method of `Question2` is `static` (underlined in the UML).

**Marking Scheme:**

| Part                                 | Marks |
|:-------------------------------------|------:|
| **`MatchStick` interface**           | **1** |
| **`BoxOfMatches` class**             | **8** |
| *`MatchStickImpl` class*             |   *6* |
| *`buyBox()` method*                  |   *2* |
| **`Planet` enum**                    | **8** |
| *Declaration of constants*           |   *3* |
| *Constructor + methods*              |   *5* |
| **`Question2` class**                | **8** |
| *`enums()` method*                   |   *2* |
| *`habitable(Planet)` method*         |   *3* |
| *`innerClasses()` method*            |   *3* |
| *note: no marks for `main()` method* |       |

## Answer 2

```java
// MatchStick.java
package postgrad.oop1;

public interface MatchStick {
    String matchHeadIngredients();
}
```

```java
// BoxOfMatches.java
package postgrad.oop1;

public class BoxOfMatches {

    // Private inner class: the client only ever sees the MatchStick interface.
    private class MatchStickImpl implements MatchStick {
        private String manufacturer;
        private int numberOfMatchSticks;

        private MatchStickImpl(String m, int n) {
            this.manufacturer = m;
            this.numberOfMatchSticks = n;
        }

        @Override
        public String matchHeadIngredients() {
            return "Potassium, Sulphur and Powder";
        }
    }

    public MatchStick buyBox(String m, int n) {
        return new MatchStickImpl(m, n);   // the outer class may call the private constructor
    }
}
```

```java
// Planet.java
package postgrad.oop1;

public enum Planet {
    VENUS(108_000_000), EARTH(149_000_000), MARS(227_000_000);

    private double distanceFromSun;

    private Planet(double distanceFromSun) {
        this.distanceFromSun = distanceFromSun;
    }

    public double getDistanceFromSun() {
        return distanceFromSun;
    }

    @Override
    public String toString() {
        // a double of 149,000,000 prints as 1.49E8
        return name() + " is " + distanceFromSun + " kms from the Sun";
    }
}
```

```java
// Question2.java
package postgrad.oop1;

public class Question2 {
    public static void main(String[] args) {
        // no code required
    }

    public static void innerClasses() {
        BoxOfMatches box = new BoxOfMatches();
        MatchStick matchStick = box.buyBox("Maguire&Paterson", 40);
        System.out.println(matchStick.matchHeadIngredients());
    }

    public static void enums() {
        for (Planet planet : Planet.values()) {
            if (habitable(planet)) {
                System.out.println(planet);
            }
        }
    }

    public static boolean habitable(Planet planet) {
        double distance = planet.getDistanceFromSun();
        return distance > 140_000_000 && distance < 200_000_000;
    }
}
```

Running `innerClasses()` then `enums()` prints:

```text
Potassium, Sulphur and Powder
EARTH is 1.49E8 kms from the Sun
```

Points the marks are looking for:

- `MatchStickImpl` is a `private` inner class with a `private` constructor and no set, get or `toString()` methods; `buyBox()` hands it back as a `MatchStick`, so the client never knows the class exists.
- The `enum` constants pass their distance to a `private` constructor, and the `enum` overrides `toString()`.
- Only Earth (149 million km) falls between 140 and 200 million km, so only Earth is printed.

## Question 3 [25 Marks]

### Question 3.a [5 Marks]

Compare and contrast mutable and immutable types.

### Answer 3.a

A **mutable** type is one whose state can change after the object is created. An **immutable** type is one whose state is fixed once the constructor finishes: any "change" makes a new object instead.

|                                       | Mutable                                                                   | Immutable                                                        |
|---------------------------------------|---------------------------------------------------------------------------|------------------------------------------------------------------|
| State after construction              | can change (setters, `append()`, `add()`)                                 | never changes                                                    |
| "Changing" it                         | alters the same object                                                    | returns a new object                                             |
| Examples                              | `StringBuilder`, `ArrayList`, `java.util.Date`, most classes with setters | `String`, `Integer` and the other wrappers, `LocalDate`, records |
| Sharing between references or threads | risky: one holder can change it under the others                          | safe: no one can change it, so no locking is needed              |
| As a `HashMap` key or in a `HashSet`  | risky: its hash code can change after it's stored                         | safe: its hash code never changes                                |
| Cost                                  | cheap to change in place                                                  | each change creates a new object (more garbage)                  |

To make a class immutable: make the class `final` (or its constructor `private`), make every field `private final`, provide no setters, and make defensive copies of any mutable objects passed in or handed out.

### Question 3.b [20 Marks]

With respect to mutability/immutability, compare and contrast `String` and `StringBuilder`. Use both diagrams and code to support your answer.

### Answer 3.b

A `String` is **immutable**: methods such as `concat()`, `toUpperCase()` and `replace()` never change the string; they return a new `String`. A `StringBuilder` is **mutable**: `append()`, `insert()`, `reverse()` and `setCharAt()` change the same object and return a reference to it.

```java
String s = "Hello";
s.concat(" World");              // result thrown away: s is unchanged
System.out.println(s);           // Hello

String t = s;                    // t and s refer to the same object
s = s + " World";                // a NEW String; s now refers to it
System.out.println(s);           // Hello World
System.out.println(t);           // Hello      (the original was never changed)
System.out.println(s == t);      // false      (two different objects)

StringBuilder sb = new StringBuilder("Hello");
StringBuilder sb2 = sb;          // sb and sb2 refer to the same object
sb.append(" World");             // the SAME object is changed
System.out.println(sb);          // Hello World
System.out.println(sb2);         // Hello World (sb2 sees the change)
System.out.println(sb == sb2);   // true       (still one object)
```

**`String`:** `s = s + " World"` leaves `Hello` untouched in the heap (in the string pool, since it's a literal) and points `s` at a brand new object.

```mermaid
flowchart LR
    subgraph Stack
        s[s]
        t[t]
    end
    subgraph Heap
        h["String: 'Hello' (string pool)"]
        hw["String: 'Hello World' (new object)"]
    end
    t --> h
    s --> hw
    s -.->|"before s = s + ' World'"| h
```

**`StringBuilder`:** `append()` changes the one object, so every reference to it sees the new value.

```mermaid
flowchart LR
    subgraph Stack
        sb[sb]
        sb2[sb2]
    end
    subgraph Heap
        b["StringBuilder: 'Hello' then 'Hello World' (same object, changed in place)"]
    end
    sb --> b
    sb2 --> b
```

Why it matters:

- **Performance:** building a string in a loop with `+` creates a new `String` every time round (O(n²) copying overall); `StringBuilder` grows one buffer. Use `StringBuilder` for repeated changes.

  ```java
  String slow = "";
  for (int i = 0; i < 1000; i++) slow += i;      // 1000 new String objects

  StringBuilder fast = new StringBuilder();
  for (int i = 0; i < 1000; i++) fast.append(i); // one object, changed 1000 times
  String result = fast.toString();
  ```

- **Safety:** a `String` can be shared freely, cached in the string pool, used as a `HashMap` key and passed between threads without copying. A `StringBuilder` can't: anyone holding a reference can change it, and it isn't thread-safe (`StringBuffer` is the synchronised version).
- **Equality:** `String` overrides `equals()` to compare characters; `StringBuilder` doesn't, so compare `sb.toString()` values instead.

## Question 4 [25 Marks]

### Question 4.a [10 Marks]

Design, in code, a functional interface and a class that implements it. In your answer, explain what a functional interface is.

### Answer 4.a

A **functional interface** is an interface with exactly one `abstract` method (a single `abstract` method, or SAM, type). It may also have `default` and `static` methods, and methods inherited from `Object` such as `equals()` don't count. The `@FunctionalInterface` annotation is optional, but it makes the compiler reject the interface if a second `abstract` method is added. Because there's only one `abstract` method, a functional interface can be the target type of a lambda expression or a method reference. Examples from the JDK: `Runnable`, `Comparator<T>`, `Predicate<T>`, `Function<T, R>`.

```java
@FunctionalInterface
interface Calculator {
    int calculate(int a, int b);          // the single abstract method

    default Calculator twice() {          // default methods are allowed
        return (a, b) -> calculate(calculate(a, b), b);
    }
}

class Adder implements Calculator {
    @Override
    public int calculate(int a, int b) {
        return a + b;
    }
}

public class FunctionalDemo {
    public static void main(String[] args) {
        Calculator calc = new Adder();
        System.out.println(calc.calculate(2, 3));   // 5
    }
}
```

### Question 4.b [15 Marks]

Using the same functional interface from (a), design an equivalent solution in code using a lambda expression implementation. In your answer, define what a lambda expression is; and the relationship between lambda expressions and functional interfaces. When explaining your code, compare and contrast the lambda implementation with the implementation from (a).

### Answer 4.b

A **lambda expression** is an anonymous function: a block of code with parameters that can be passed around as a value. Its form is `(parameters) -> expression` or `(parameters) -> { statements; }`. A lambda has no type of its own: its type comes from the context it's used in (its *target type*), which must be a functional interface. The lambda's body becomes the implementation of that interface's single `abstract` method, which is why lambdas and functional interfaces always go together.

The same `Calculator` from (a), implemented with lambdas:

```java
public class LambdaDemo {
    public static void main(String[] args) {
        Calculator add = (a, b) -> a + b;              // replaces the whole Adder class
        Calculator multiply = (a, b) -> a * b;
        Calculator max = (a, b) -> {                   // a block body needs return
            return a > b ? a : b;
        };

        System.out.println(add.calculate(2, 3));       // 5
        System.out.println(multiply.calculate(2, 3));  // 6
        System.out.println(max.calculate(2, 3));       // 3
    }
}
```

Comparing the two implementations:

|                 | Class that implements the interface (a)               | Lambda expression (b)                                             |
|-----------------|-------------------------------------------------------|-------------------------------------------------------------------|
| Code needed     | a named class, method signature, `@Override`, `new`   | one expression: `(a, b) -> a + b`                                 |
| Parameter types | written out                                           | inferred from the interface                                       |
| Name and reuse  | a named class, reusable anywhere                      | anonymous; reused by keeping the reference                        |
| State           | can have fields and constructors                      | no fields; can only read *effectively final* local variables      |
| Extra methods   | can add more methods and implement several interfaces | implements exactly the one `abstract` method                      |
| `this`          | the `Adder` object                                    | the enclosing object (a lambda isn't an object of its own class)  |
| Compiled as     | its own `.class` file                                 | no separate class file (created at run time with `invokedynamic`) |

Both give a `Calculator` that's used in exactly the same way (`calc.calculate(2, 3)`). The class is the better choice when the behaviour needs state, a name, or more than one method; the lambda is the better choice for short, one-off behaviour passed to another method, such as `list.sort((x, y) -> x - y)`.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
