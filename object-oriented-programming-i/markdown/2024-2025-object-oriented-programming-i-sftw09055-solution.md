# SFTW09055-29468 Object Oriented Programming I: Winter Examinations 2024/2025: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Jul 3, 2025 - 10:36            |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202024-2025%20Sem%201/Winter/SFTW09055-29468%20-%20Object%20Oriented%20Programming%20I.pdf>
[p-link]: <../pdf/2024-2025-object-oriented-programming-i-sftw09055-paper.pdf>
[q-link]: <2024-2025-object-oriented-programming-i-sftw09055-paper.md>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2024-2025-object-oriented-programming-i-sftw09055-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [25 Marks]

Code the UML diagram below.

**Extra instructions:**

- Note that the classes `Ape` and `Cat` are in italics in the UML (they are `abstract` classes).
- In `main()` do the following:
  - Using an `ArrayList` typed for `WildAnimal`, add a `Lion` whose name is `"Simba"`.
  - Using the same `ArrayList`, add a `Gorilla` whose name is `"Koko"`.
  - Process the `ArrayList` in `processAnimals()`.
- In `processAnimals()` do the following:
  - Iterate over the array list.
  - Output the details of each wild animal.
  - Is the wild animal considered an endangered species? If so, output this fact.

**Sample Output:**

```text
Name is     Simba

Name is     Koko - is a protected species
```

**Marking Scheme:**

| Part                                 | Marks |
|:-------------------------------------|------:|
| **`WildAnimal` interface**           | **1** |
| **`ProtectedSpecies` interface**     | **1** |
| **`Ape` class**                      | **3** |
| **`Gorilla` class**                  | **2** |
| **`Chimpanzee` class**               | **2** |
| **`Cat` class**                      | **3** |
| **`Lion` class**                     | **2** |
| **`Tiger` class**                    | **2** |
| **`Zoo` class**                      | **9** |
| *`main()` method*                    |   *4* |
| *`processAnimals(ArrayList)` method* |   *5* |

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

- `Zoo`, `WildAnimal`, `Ape` and `Cat` are `public` (`+`); `ProtectedSpecies`, `Gorilla`, `Chimpanzee`, `Lion` and `Tiger` are package-private (`~`).
- Both methods of `Zoo` are `static` (underlined in the UML).
- The note on `Zoo` reads: "See instructions for what to do in these two methods."
- The note on `Ape` reads: "`Ape` is `abstract`. This one version of `toString()` returns the class name polymorphically i.e. it works for all subclasses as well."
- The note on `Cat` reads: "`Cat` is `abstract`. This one version of `toString()` returns the class name polymorphically i.e. it works for all subclasses as well."

## Answer 1

Each class goes in its own `.java` file in the package `zoo_animals`; they're shown together here.

```java
// WildAnimal.java
package zoo_animals;

public interface WildAnimal {
    String getName();
}
```

```java
// ProtectedSpecies.java
package zoo_animals;

// A marker interface: no methods, it only tags a species as protected.
interface ProtectedSpecies {
}
```

```java
// Ape.java
package zoo_animals;

public abstract class Ape implements WildAnimal {
    private String theName;

    public Ape(String aName) {
        this.theName = aName;
    }

    @Override
    public String getName() {
        return theName;
    }

    @Override
    public String toString() {
        // one version for every subclass: prints Gorilla or Chimpanzee polymorphically
        return getClass().getSimpleName();
    }
}
```

```java
// Cat.java
package zoo_animals;

public abstract class Cat implements WildAnimal {
    private String theName;

    public Cat(String aName) {
        this.theName = aName;
    }

    @Override
    public String getName() {
        return theName;
    }

    @Override
    public String toString() {
        // one version for every subclass: prints Lion or Tiger polymorphically
        return getClass().getSimpleName();
    }
}
```

```java
// Gorilla.java
package zoo_animals;

class Gorilla extends Ape implements ProtectedSpecies {
    Gorilla(String aName) {
        super(aName);
    }
}
```

```java
// Chimpanzee.java
package zoo_animals;

class Chimpanzee extends Ape {
    Chimpanzee(String aName) {
        super(aName);
    }
}
```

```java
// Lion.java
package zoo_animals;

class Lion extends Cat {
    Lion(String aName) {
        super(aName);
    }
}
```

```java
// Tiger.java
package zoo_animals;

class Tiger extends Cat implements ProtectedSpecies {
    Tiger(String aName) {
        super(aName);
    }
}
```

```java
// Zoo.java
package zoo_animals;

import java.util.ArrayList;

public class Zoo {
    public static void main(String[] args) {
        ArrayList<WildAnimal> wildAnimals = new ArrayList<>();
        wildAnimals.add(new Lion("Simba"));
        wildAnimals.add(new Gorilla("Koko"));
        processAnimals(wildAnimals);
    }

    public static void processAnimals(ArrayList<WildAnimal> wildAnimals) {
        for (WildAnimal animal : wildAnimals) {
            System.out.print("Name is \t" + animal.getName());
            if (animal instanceof ProtectedSpecies) {
                System.out.print(" - is a protected species");
            }
            System.out.println();
            System.out.println();
        }
    }
}
```

Points the marks are looking for:

- `Ape` and `Cat` are `abstract`, implement `WildAnimal`, and hold the name; the four concrete classes only need a package-private constructor that calls `super(aName)`.
- The UML note says `toString()` "returns the class name polymorphically", so one `getClass().getSimpleName()` in each `abstract` class works for all its subclasses. The sample output shows only the name, so `processAnimals()` prints `getName()`.
- `ProtectedSpecies` is a marker interface on `Gorilla` and `Tiger`, so `instanceof ProtectedSpecies` decides whether to print `- is a `protected` species`.

## Question 2 [25 Marks]

Code the UML diagram below. Note: there is nothing to code for the `main()` method.

**Extra instructions:**

1. **Inner classes**
   - (a) Code the `Laptop` class as per the UML diagram.
   - (b) Assume you are writing the following inside the `innerClasses()` method of the `Test` class:
     - Create a `Laptop` object using its default constructor.
     - Invoke the `Laptop` objects `setMemoryCapacity()` method passing in `"4MB"`. The reference returned hides all knowledge of the inner class used by `Laptop` (i.e. `MemoryImpl`) from the client (i.e. `CodeAssessment2`).
     - Output the memory capacity using the `getMemoryCapacity()` method.
2. **Enumerations**
   - (a) Code an `HouseType` enumeration as per the UML diagram.
     - This enumeration should contain constants that represent the following types of houses (in order): `BUNGALOW`, `TWO_STOREY`, `VILLA`, `MANSION` and `CASTLE`.
     - Override the `toString()` to do the following:
       1. if the house is a `BUNGALOW` or `TWO_STOREY`, output `"The type of house owned by many people."`
       2. if the house is a `VILLA` or `MANSION`, output `"The type of house owned by premiership footballers. "`
       3. if the house is a `CASTLE`, output `"The type of house owned by rock stars."`
   - (b) Assume you are writing the following inside the `enums()` method of the `Test` class:
     - declare a `MANSION` house type and pass it to `System.out.println()`;

**Sample Output:**

```text
Output for inner classes:

4MB


Output for enumerations:

The type of house owned by premiership footballers.
```

**Marking Scheme:**

| Part                        | Marks |
|:----------------------------|------:|
| **`MemoryI` interface**     | **1** |
| **`MemoryImpl` class**      | **8** |
| **`Laptop` class**          | **4** |
| **`innerclasses()` method** | **3** |
| **`HouseType` enum**        | **7** |
| **`enums()` method**        | **2** |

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

- `MemoryImpl` is `private` (`-`) and nested inside `Laptop` (the UML's ⊕ nesting symbol); the other classes are `public` (`+`).
- The note on `MemoryImpl` reads: "There are no set or get methods in this class. Note that the constructor and class are both `private`."
- The note on `HouseType` reads: "Enumerated types: `BUNGALOW`, `TWO_STOREY`, `VILLA`, `MANSION`, `CASTLE`;"
- Both methods of `Test` are `static` (underlined in the UML).

## Answer 2

```java
// MemoryI.java
package misc;

public interface MemoryI {
    String getMemoryCapacity();
}
```

```java
// Laptop.java
package misc;

public class Laptop {
    public Integer newAttr;

    // Private inner class with a private constructor: no set or get methods of its own.
    // getMemoryCapacity() is only here because the MemoryI interface requires it.
    private class MemoryImpl implements MemoryI {
        private String memoryCapacity;

        private MemoryImpl(String memoryCapacity) {
            this.memoryCapacity = memoryCapacity;
        }

        @Override
        public String getMemoryCapacity() {
            return memoryCapacity;
        }
    }

    public MemoryI setMemoryCapacity(String memoryCapacity) {
        return new MemoryImpl(memoryCapacity);   // handed back as the interface only
    }
}
```

```java
// HouseType.java
package misc;

public enum HouseType {
    BUNGALOW, TWO_STOREY, VILLA, MANSION, CASTLE;

    @Override
    public String toString() {
        switch (this) {
            case BUNGALOW:
            case TWO_STOREY:
                return "The type of house owned by many people.";
            case VILLA:
            case MANSION:
                return "The type of house owned by premiership footballers. ";
            default:
                return "The type of house owned by rock stars.";
        }
    }
}
```

```java
// Test.java
package misc;

public class Test {
    public static void main(String[] args) {
        // nothing to code
    }

    public static void innerClasses() {
        System.out.println("Output for inner classes:");
        Laptop laptop = new Laptop();                          // default constructor
        MemoryI memory = laptop.setMemoryCapacity("4MB");      // MemoryImpl stays hidden
        System.out.println(memory.getMemoryCapacity());
    }

    public static void enums() {
        System.out.println("Output for enumerations:");
        HouseType house = HouseType.MANSION;
        System.out.println(house);                             // calls toString()
    }
}
```

Running `innerClasses()` then `enums()` prints:

```text
Output for inner classes:
4MB
Output for enumerations:
The type of house owned by premiership footballers. 
```

Points the marks are looking for:

- `MemoryImpl` is a `private` inner class with a `private` constructor; `setMemoryCapacity()` returns it typed as `MemoryI`, so the client can't name or create a `MemoryImpl` itself.
- `Laptop` has no constructor of its own, so the compiler supplies the default one used in `innerClasses()`.
- `HouseType` lists the five constants in order and overrides `toString()` once, switching on `this`; `System.out.println(house)` calls it.

## Question 3 [25 Marks]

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

### Question 3.a [5 Marks]

What is the output from the program?

### Answer 3.a

```text
2
30, 40
```

- `num` in `main()` is a local copy of the `int` that `getNum()` returned (primitives are passed by value), so setting it to -100 doesn't touch the object. Asking again gives 2.
- `getAges()` returns a copy of the array, so changing `copyAges` to -9 and -19 changes only the copy. `copyAges2` is a fresh copy of the untouched original: 30, 40.

### Question 3.b [10 Marks]

Is the class `Seniors` properly encapsulated (also known as "advanced encapsulation")? Why or why not? Explain your answer.

### Answer 3.b

Yes, `Seniors` is properly encapsulated.

- **Its fields are `private`.** Nothing outside the class can read or write `ages` or `num` directly.
- **There are no setters.** The only way to set the state is the constructor.
- **`getNum()` is safe by nature.** It returns an `int`, a primitive, so the caller gets a copy of the value. Whatever the caller does to that copy (`num = -100`) can't reach the field, which is why line 25 prints 2.
- **`getAges()` makes a defensive copy.** An array is an object, so returning `ages` itself would hand the caller a reference to the object's own internal array. The caller could then change the object's state without going through the class (`seniors.getAges()[0] = -9` would really change the senior's age). That breaks encapsulation even though the field is `private`. `Arrays.copyOf(ages, 2)` returns a new array instead, so the caller can do what it likes with it; lines 28-29 change only the copy, which is why lines 31/32 print 30, 40.

This is what "advanced encapsulation" means: a `private` field isn't enough on its own when the field refers to a mutable object; the class must never let a reference to that object escape. The same rule applies on the way in: if the constructor took an array from outside, it should copy it too, or the caller would keep a reference to the internal array.

### Question 3.c [10 Marks]

Use a diagram in support of your answer from (b). This diagram should show the situation in the stack and the heap as we execute lines 31/32.

### Answer 3.c

At lines 31/32, `main()`'s stack frame holds the local variables. `seniors` refers to the `Seniors` object on the heap, which owns the original array. `copyAges` and `copyAges2` refer to two separate copies, so the change through `copyAges` never reached the original or `copyAges2`.

```mermaid
flowchart LR
    subgraph Stack["Stack: main() frame at lines 31/32"]
        args["args"]
        seniors["seniors"]
        num["num = 2"]
        copyAges["copyAges"]
        copyAges2["copyAges2"]
    end
    subgraph Heap
        obj["Seniors object<br/>num = 2<br/>ages"]
        orig["int[] (original)<br/>[0] = 30, [1] = 40"]
        copy1["int[] (copy from 1st getAges())<br/>[0] = -9, [1] = -19"]
        copy2["int[] (copy from 2nd getAges())<br/>[0] = 30, [1] = 40"]
        argsArr["String[] (args)"]
    end
    args --> argsArr
    seniors --> obj
    obj -->|ages| orig
    copyAges --> copy1
    copyAges2 --> copy2
```

- `num` is a primitive, so its value (2) lives in the stack frame itself, not on the heap.
- Three different `int[]` objects exist: the `private` original and two copies. Only `seniors` can reach the original, and only through the class's own code.
- Without the defensive copy, `copyAges` and `copyAges2` would both point at the original array, and lines 31/32 would print -9, -19.

## Question 4 [25 Marks]

### Question 4.a [10 Marks]

Design, in code, a functional interface and a lambda expression that implements it. In your answer, explain what a functional interface is.

### Answer 4.a

A **functional interface** is an interface with exactly one `abstract` method (a single `abstract` method, or SAM, type). It may also have `default` and `static` methods, and methods inherited from `Object` such as `equals()` don't count. The `@FunctionalInterface` annotation is optional, but it makes the compiler reject the interface if a second `abstract` method is added. Because there's only one `abstract` method, a functional interface can be the target type of a lambda expression: the lambda's body becomes the implementation of that one method.

```java
@FunctionalInterface
interface Greeter {
    String greet(String name);              // the single abstract method

    static Greeter polite() {               // static methods are allowed
        return name -> "Good morning, " + name;
    }
}

public class FunctionalDemo {
    public static void main(String[] args) {
        Greeter casual = name -> "Hi " + name;          // lambda implements greet()
        Greeter shout = name -> {                       // block body needs return
            return "HELLO " + name.toUpperCase() + "!";
        };

        System.out.println(casual.greet("Ann"));            // Hi Ann
        System.out.println(shout.greet("Ann"));             // HELLO ANN!
        System.out.println(Greeter.polite().greet("Ann"));  // Good morning, Ann
    }
}
```

### Question 4.b [15 Marks]

Compare and contrast, using code examples, method references and lambda expressions. In your answer, compare and contrast bound with unbound method references.

### Answer 4.b

A **method reference** (`ClassName::method` or `object::method`) is a shorthand for a lambda whose body does nothing but call one existing method. Both produce an implementation of a functional interface; the method reference just names the method instead of writing out the call.

```java
import java.util.List;
import java.util.function.*;

public class MethodRefDemo {
    public static void main(String[] args) {
        // static method
        Function<String, Integer> parseL = s -> Integer.parseInt(s);
        Function<String, Integer> parseR = Integer::parseInt;

        // bound instance method: the receiver (System.out) is fixed now
        Consumer<String> printL = s -> System.out.println(s);
        Consumer<String> printR = System.out::println;

        // unbound instance method: the receiver is the first argument, supplied later
        Function<String, String> upperL = s -> s.toUpperCase();
        Function<String, String> upperR = String::toUpperCase;

        // constructor
        Supplier<List<String>> newListL = () -> new java.util.ArrayList<>();
        Supplier<List<String>> newListR = java.util.ArrayList::new;

        System.out.println(parseR.apply("42") + 1);      // 43
        printR.accept(upperR.apply("hello"));            // HELLO
    }
}
```

**Lambdas compared with method references:**

|             | Lambda expression                                          | Method reference                                                                    |
|-------------|------------------------------------------------------------|-------------------------------------------------------------------------------------|
| Form        | `(params) -> body`                                         | `Target::method`                                                                    |
| Can contain | any logic: several statements, conditions, extra arguments | exactly one call to an existing method, with the parameters passed straight through |
| Readability | clear for short custom logic                               | clearer when a well-named method already does the job                               |
| Example     | `s -> s.length() > 3` (no method does this alone)          | `String::isEmpty`                                                                   |

Every method reference can be written as a lambda, but not every lambda can be written as a method reference: `s -> s.substring(1)` has an extra argument (1), so it has no method reference form.

**Bound compared with unbound method references:**

- A **bound** reference names a particular object, so its receiver is fixed when the reference is created. `String prefix = "Mr"; Predicate<String> p = prefix::equals;` always calls `equals()` on that one string: `p.test("Mr")` is `true`. The functional interface's parameters are all passed to the method.
- An **unbound** reference names a class, and the object to call the method on is supplied when the interface method runs, as its first parameter. `BiPredicate<String, String> q = String::equals;` means `(a, b) -> a.equals(b)`, so `q.test("Mr", "Mr")` is `true`. That's why the unbound version needs one more parameter than the method itself takes.

```java
String text = "Hello";
Supplier<Integer> boundLength = text::length;                // () -> text.length()
Function<String, Integer> unboundLength = String::length;    // s -> s.length()

System.out.println(boundLength.get());                // 5, always about "Hello"
System.out.println(unboundLength.apply("Goodbye"));   // 7, any string passed in
```

With a bound reference, the target object is captured when the reference is created (if `text` were reassigned afterwards, the reference would still use the old object). With an unbound one, it can work on a different object every call, which is what makes `list.stream().map(String::toUpperCase)` work.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
