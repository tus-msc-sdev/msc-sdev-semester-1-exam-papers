# SFTW09055-29468 Object Oriented Programming I: Winter Examinations 2025/2026

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Apr 22, 2026 - 11:01        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202025-2026%20Sem%201/Winter/SFTW09055-29468%20-%20Object%20Oriented%20Programming%20I-1chTAm_.pdf>
[p-link]: <../pdf/2025-2026-object-oriented-programming-i-sftw09055-paper.pdf>
[s-link]: <2025-2026-object-oriented-programming-i-sftw09055-solution.md>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2025-2026-object-oriented-programming-i-sftw09055-paper.md>

---

**Time Allowed:** 2 Hours

**Instructions:** All questions carry equal marks. Question 1 (MCQ) is Compulsory. Answer any 2 other questions.

Regarding the MCQ questions, the top/first option is (a), the second option is (b), the third option is (c) and as forth…

## Question 1 [25 Marks]

Answer each question and fill out the answer sheet below.

The paper's answer sheet (page 2) has a row for each of the 20 MCQs with boxes A to F to tick, a Student ID box, and the code OOPI2025 (9585). Options are lettered (a), (b), (c) and so on from the top, as the instructions say.

### Question 1.1

Which of the following statements are correct regarding a functional interface?

*Please select 1 option*

- (a) It has exactly one method and it must be `abstract`.
- (b) It has exactly one method and it may or may not be `abstract`.
- (c) It must have exactly one `abstract` method and may have other `default` or `static` methods.
- (d) It must have exactly one `static` method and may have other `default` or `abstract` methods.

### Question 1.2

Given:

```java
interface Runner {
  public void run();
}
```

Which of the following is/are valid lambda expression(s) that capture(s) the above interface?

*Please select 2 options*

- (a) `-> System.out.println("running...");`
- (b) `void -> System.out.println("running...")`
- (c) `() -> System.out.println("running...")`
- (d) `() -> { System.out.println("running..."); return; }`
- (e) `(void) -> System.out.println("running...")`
- (f) `-> System.out.println("running...")`

### Question 1.3

Which of the following are correct about `java.util.function.Predicate`?

*Please select 1 option*

- (a) It is an `interface` that has only one `abstract` method (among other non-`abstract` methods) with the signature - `public void test(T t);`
- (b) It is an `interface` that has only one `abstract` method (among other non-`abstract` methods) with the signature - `public boolean test(T t);`
- (c) It is an `abstract class` that has only one `abstract` method (among other non-`abstract` methods) with the signature - `public abstract void test(T t);`
- (d) It is an `abstract class` that has only one `abstract` method (among other non-`abstract` methods) with the signature - `public abstract boolean test(T t);`

### Question 1.4

What will the following code print when compiled and run?

```java
class Base{
   void methodA(){
      System.out.println("base - MethodA");
   }
}

class Sub extends Base{
   public void methodA(){
      System.out.println("sub - MethodA");
   }
   public void methodB(){
      System.out.println("sub - MethodB");
   }
   public static void main(String args[]){
      Base b=new Sub(); //1
      b.methodA(); //2
      b.methodB(); //3
   }
}
```

*Please select 1 option*

- (a) `sub - MethodA` and `sub - MethodB`
- (b) `base - MethodA` and `sub - MethodB`
- (c) Compile time error at `//1`
- (d) Compile time error at `//2`
- (e) Compile time error at `//3`

### Question 1.5

Consider the contents of following two files:

```java
//In file A.java
package a;
public class A{
   A(){ }
   public void  print(){ System.out.println("A"); }
}

//In file B.java
package b;
import a.*;
public class B extends A{
   B(){ }
   public void  print(){ System.out.println("B"); }
   public static void main(String[] args){
      new B();
   }
}
```

What will be printed when you try to compile and run class `B`?

*Please select 1 option*

- (a) It will print `A`.
- (b) It will print `B`.
- (c) It will not compile.
- (d) It will compile but will not run.
- (e) None of the above.

### Question 1.6

What will the following program print when run?

```java
public class ChangeTest {

    private int myValue = 0;

    public void showOne(int myValue){
        myValue = myValue;
    }

    public void showTwo(int myValue){
        this.myValue = myValue;
    }
    public static void main(String[] args) {
        ChangeTest ct = new ChangeTest();
        ct.showTwo(200);
        System.out.println(ct.myValue);
        ct.showOne(100);
        System.out.println(ct.myValue);
    }
}
```

*Please select 1 option*

- (a) `0` followed by `100`.
- (b) `100` followed by `100`.
- (c) `0` followed by `200`.
- (d) `100` followed by `200`.
- (e) `200` followed by `200`.
- (f) `200` followed by `100`

### Question 1.7

Assume the following declarations:

```java
class A{ }
class B extends A{ }
class C extends B{ }

class X{
   B getB(){ return new B(); }
}

class Y extends X{
  //method declaration here
}
```

Which of the following methods can be inserted in class `Y`?

*Please select 2 options*

- (a) `public C getB(){ return new B(); }`
- (b) `protected B getB(){ return new C(); }`
- (c) `C getB(){ return new C(); }`
- (d) `A getB(){ return new A(); }`

### Question 1.8

What will the following class print ?

```java
class InitTest{
   public static void main(String[] args){
      int a = 10;
      int b = 20;
      a += (a = 4);
      b = b + (b = 5);
      System.out.println(a+ ",  "+b);
   }
}
```

*Please select 1 option*

- (a) It will print `8, 25`
- (b) It will print `4, 5`
- (c) It will print `14, 5`
- (d) It will print `4, 25`
- (e) It will print `14, 25`

### Question 1.9

The following method will compile and run without any problems.

```java
public void switchTest(byte x){
   switch(x){
      case 'b':   // 1
      default :   // 2
      case -2:    // 3
      case 80:    // 4
   }
}
```

*Please select 1 option*

- (a) True
- (b) False

### Question 1.10

Given the following code, which of the constructors shown in the options can be added to class `B` without causing a compilation to fail?

```java
class A{
   int i;
   public A(int x) { this.i = x; }
}
class B extends A{
   int j;
   public B(int x, int y) { super(x);  this.j = y; }
}
```

*Please select 2 options*

- (a) `B( ) { }`
- (b) `B(int y ) { j = y; }`
- (c) `B(int y ) { super(y*2 ); j = y; }`
- (d) `B(int y ) { i = y; j = y*2; }`
- (e) `B(int z ) { this(z, z); }`

### Question 1.11

Which of the following are true about the "`default`" constructor?

*Please select 1 option*

- (a) It is provided by the compiler only if the class and any of its super classes does not define any constructor.
- (b) It takes no arguments.
- (c) A default constructor is used to return a default value.
- (d) To define a default constructor, you must use the `default` keyword.
- (e) It is always `public`.

### Question 1.12

Consider the following program:

```java
class Game {
  public void play() throws Exception   {
    System.out.println("Playing...");
  }
}

class Soccer extends Game {
   public void play(String ball)    {
      System.out.println("Playing Soccer with "+ball);
   }
}

public class TestClass {
   public static void main(String[] args) throws Exception  {
        Game g = new Soccer();
        // 1
        Soccer s = (Soccer) g;
        // 2
   }
}
```

Which of the given options can be inserted at `//1` and `//2`?

*Please select 2 options*

- (a) It will not compile as it is.
- (b) It will throw an `Exception` at runtime if it is run as it is.
- (c) `g.play();` at //1 and `s.play("cosco");` at //2
- (d) `g.play();` at //1 and `s.play();` at //2
- (e) `g.play("cosco");` at //1 and `s.play("cosco");` at //2

### Question 1.13

Given the following code, which method declarations can be inserted at line `1` without any problems?

```java
public class OverloadTest{
    public int sum(int i1, int i2) { return i1 + i2; }
    // 1
}
```

*Please select 3 options*

- (a) `public int sum(int a, int b) { return a + b; }`
- (b) `public int sum(long i1, long i2) { return (int) i1; }`
- (c) `public int sum(int i1, long i2) { return (int) i2; }`
- (d) `public long sum(long i1, int i2) { return i1 + i2; }`
- (e) `public long sum(int i1, int i2) { return i1 + i2; }`

### Question 1.14

Consider the following classes in one file named `A.java`...

```java
abstract class A{
   protected int m1(){ return 0; }
}
class B extends A{
   int m1(){ return 1; }
}
```

Which of the following statements are correct...

*Please select 1 option*

- (a) The code will not compile as you cannot have more than 1 class in 1 file.
- (b) The code will not compile because class `B` does not override the method `m1()` correctly.
- (c) The code will not compile as `A` is an `abstract` class.
- (d) The code will not compile as `A` does not have any `abstract` method.
- (e) The code will compile fine.

### Question 1.15

Consider the following classes...

```java
class Car{
   public int gearRatio = 8;
   public String accelerate() {  return "Accelerate : Car";  }
}
class SportsCar extends Car{
   public int gearRatio = 9;
   public String accelerate() {  return  "Accelerate : SportsCar";  }
   public static void main(String[] args){
      Car c = new SportsCar();
      System.out.println( c.gearRatio+"  "+c.accelerate() );
   }
}
```

What will be printed when `SportsCar` is run?

*Please select 1 option*

- (a) `8  Accelerate : Car`
- (b) `9  Accelerate : Car`
- (c) `8  Accelerate : SportsCar`
- (d) `9  Accelerate : SportsCar`
- (e) None of the above.

### Question 1.16

Which of these statements are true?

*Please select 2 options*

- (a) A `static` method can call other non-`static` methods in the same class by using the `this` keyword.
- (b) A class may contain both `static` and non-`static` variables and both `static` and non-`static` methods.
- (c) Each object of a class has its own copy of each non-`static` member variable.
- (d) Instance methods may access local variables of `static` methods.
- (e) All methods in a class are implicitly passed a `this` parameter when called.

### Question 1.17

In the following code, after which statement (earliest), the object originally held in `s`, may be garbage collected ?

```java
1. public class TestClass{
2.   public static void main (String args[]){
3.      Student s = new Student("Vaishali", "930012");
4.      s.grade();
5.      System.out.println(s.getName());
6.      s = null;
7.      s = new Student("Vaishali", "930012");
8.      s.grade();
9.      System.out.println(s.getName());
10     s = null;
     }
   }

public class Student{
   private String name, rollNumber;

   public Student(String name, String rollNumber) {
      this.name = name;
      this.rollNumber = rollNumber;
   }

   //valid setter and getter for name and rollNumber follow

   public void grade() {
   }

}
```

The line numbers (and the missing "." after 10) are part of the question as printed.

*Please select 1 option*

- (a) It will not be Garbage Collected till the end of the program.
- (b) Line 5
- (c) Line 6
- (d) Line 7
- (e) Line 10

### Question 1.18

The following are the complete contents of `TestClass.java` file. Which packages are automatically imported?

```java
class TestClass{
   public static void main(String[] args){
     System.out.println("hello");
   }
}
```

*Please select 2 options*

- (a) `java.util`
- (b) `System`
- (c) `java.lang`
- (d) `java.io`
- (e) `String`
- (f) The package with no name.

### Question 1.19

In which of these variable declarations, will the variable remain uninitialized unless explicitly initialized?

*Please select 1 option*

- (a) Declaration of an instance variable of type `int`.
- (b) Declaration of a `static` class variable of type `float`.
- (c) Declaration of a local variable of type `float`.
- (d) Declaration of a `static` class variable of class `Object`
- (e) Declaration of an instance variable of class `Object`.

### Question 1.20

Considering the following program, which of the options are true?

```java
public class FinallyTest{
   public static void main(String args[]){
      try{
          if (args.length == 0) return;
          else throw new Exception("Some Exception");
      }
      catch(Exception e){
          System.out.println("Exception in Main");
      }
      finally{
          System.out.println("The end");
      }
   }
}
```

*Please select 2 options*

- (a) If run with no arguments, the program will only print `The end`.
- (b) If run with one argument, the program will only print `The end`.
- (c) If run with one argument, the program will print `Exception in Main` and `The end`.
- (d) If run with one argument, the program will only print `Exception in Main`.
- (e) If run with no arguments, the program will not print anything.
- (f) If run with no arguments, the program will generate a stack trace on the console.

## Question 2 [25 Marks]

Code the UML diagram below.

**Extra instructions:**

- Note that the classes `Cutlery` and `Delph` are in italics in the UML (they are `abstract` classes).
- In `main()` do the following:
  - Using an `ArrayList` typed for `TableItem`, add a `Cup`: brand is `"Dunlevy"`.
  - Using the same `ArrayList`, add a `Fork`: brand is `"Nova"`.
  - Process the `ArrayList` in `processItems()`.
- In `processItems()` do the following:
  - Iterate over the array list.
  - Output the details of each entry.
  - Can you drink from this item ? In other words, "is it `Drinkable`"? If so, output that `"We can drink from this item!"`.

**Sample Output:**

```text
Brand is Dunlevy. We can drink from this item!
Brand is Nova.
```

**Marking Scheme:**

| Part                               | Marks |
|:-----------------------------------|------:|
| **`TableItem` interface**          | **1** |
| **`Drinkable` interface**          | **1** |
| **`Cutlery` class**                | **3** |
| **`Knife` class**                  | **2** |
| **`Fork` class**                   | **2** |
| **`Delph` class**                  | **3** |
| **`Saucer` class**                 | **2** |
| **`Cup` class**                    | **2** |
| **`DiningRoom` class**             | **9** |
| *`main()` method*                  |   *4* |
| *`processItems(ArrayList)` method* |   *5* |

**UML diagram** (package `dining_room`):

```mermaid
classDiagram
    class DiningRoom {
        +main(args : String[]) void$
        +processItems(tableItems : ArrayList~TableItem~) void$
    }
    class TableItem {
        <<interface>>
        +getBrand() String
    }
    class Drinkable {
        <<interface>>
    }
    class Cutlery {
        <<abstract>>
        -theBrand : String
        +getBrand() String
        +toString() String
        +Cutlery(aBrand : String)
    }
    class Delph {
        <<abstract>>
        -theBrand : String
        +Delph(aBrand : String)
        +getBrand() String
        +toString() String
    }
    class Knife {
        ~Knife(aBrand : String)
    }
    class Fork {
        ~Fork(aBrand : String)
    }
    class Saucer {
        ~Saucer(aBrand : String)
    }
    class Cup {
        ~Cup(aBrand : String)
    }
    DiningRoom *-- "2" TableItem
    Cutlery ..|> TableItem : realize
    Delph ..|> TableItem : realize
    Cutlery <|-- Knife
    Cutlery <|-- Fork
    Delph <|-- Saucer
    Delph <|-- Cup
    Cup ..|> Drinkable : realize
```

Notes on the diagram:

- `DiningRoom`, `TableItem`, `Cutlery` and `Delph` are `public` (`+`); `Drinkable`, `Knife`, `Fork`, `Saucer` and `Cup` are package-private (`~`).
- Both methods of `DiningRoom` are `static` (underlined in the UML).
- The note on `DiningRoom` reads: "See instructions for what to do in these two methods."
- The note on `Cutlery` reads: "`Cutlery` is `abstract`. `toString()` returns `"Brand is " + theBrand;`"
- The note on `Delph` reads: "`Delph` is `abstract`. `toString()` returns `"Brand is " + theBrand;`"

## Question 3 [25 Marks]

### Question 3.a [5 Marks]

Compare and contrast mutable and immutable types.

### Question 3.b [20 Marks]

With respect to mutability/immutability, compare and contrast `String` and `StringBuilder`. Use both diagrams and code to support your answer.

## Question 4 [25 Marks]

### Question 4.a [10 Marks]

Design, in code, a functional interface and a lambda expression that implements it. In your answer, explain what a functional interface is.

### Question 4.b [15 Marks]

Compare and contrast, using code examples, method references and lambda expressions. In your answer, compare and contrast bound with unbound method references.

## Exam Notices

**SEPARATE BY PROGRAMME AS NOTED ABOVE**

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

**Requirements for this paper:**

1. Question 1 Answers to be written on Exam Paper and handed to Invigilator
