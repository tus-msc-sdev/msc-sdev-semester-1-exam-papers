# SFTW09055-29468 Object Oriented Programming I: Winter Examinations 2025/2026: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Apr 22, 2026 - 11:01           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/MSc%20Software%20Design%20with%20Cloud%20Native%20Computing/MSc%20in%20Software%20Design%20with%20Cloud%20Native%20Computing%202025-2026%20Sem%201/Winter/SFTW09055-29468%20-%20Object%20Oriented%20Programming%20I-1chTAm_.pdf>
[p-link]: <../pdf/2025-2026-object-oriented-programming-i-sftw09055-paper.pdf>
[q-link]: <2025-2026-object-oriented-programming-i-sftw09055-paper.md>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2025-2026-object-oriented-programming-i-sftw09055-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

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

### Answer 1.1

**(c)** It must have exactly one `abstract` method and may have other `default` or `static` methods.

- (a) and (b) are wrong because a functional interface may have any number of `default` and `static` methods alongside the one `abstract` method.
- (d) is backwards: it's the `abstract` method that there must be exactly one of.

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

### Answer 1.2

**(c)** and **(d)**.

- `run()` takes no parameters, so the lambda needs an empty parameter list `()`. It returns `void`, so the body is a single statement expression (c) or a block that may use a bare `return;` (d).
- (a) and (f) have no parameter list at all; (b) and (e) treat `void` as a parameter, which isn't allowed. (a) also ends in `;`, which isn't part of a lambda.

### Question 1.3

Which of the following are correct about `java.util.function.Predicate`?

*Please select 1 option*

- (a) It is an `interface` that has only one `abstract` method (among other non-`abstract` methods) with the signature - `public void test(T t);`
- (b) It is an `interface` that has only one `abstract` method (among other non-`abstract` methods) with the signature - `public boolean test(T t);`
- (c) It is an `abstract class` that has only one `abstract` method (among other non-`abstract` methods) with the signature - `public abstract void test(T t);`
- (d) It is an `abstract class` that has only one `abstract` method (among other non-`abstract` methods) with the signature - `public abstract boolean test(T t);`

### Answer 1.3

**(b)** It is an interface that has only one `abstract` method (among other non-abstract methods) with the signature `public boolean test(T t);`

- `Predicate<T>` is a functional interface (not an `abstract` class), so (c) and (d) are out.
- A predicate answers a yes/no question about its argument, so `test()` returns `boolean`, not `void`. Its other methods (`and()`, `or()`, `negate()`, `isEqual()`, `not()`) are `default` or `static`.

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

### Answer 1.4

**(e)** Compile time error at `//3`.

- `b` is declared as `Base`, and the compiler only allows calls to methods that `Base` has. `Base` has no `methodB()`, so `b.methodB()` doesn't compile.
- `//1` is fine (a `Sub` is a `Base`), and `//2` is fine: `methodA()` exists in `Base`, and at run time it would call `Sub`'s override (widening `void methodA()` to `public` is allowed).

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

### Answer 1.5

**(c)** It will not compile.

- `A()` has no access modifier, so it's package-private: only code in package `a` can call it.
- `B`'s constructor `B(){ }` implicitly starts with `super();`, a call to `A()` from package `b`. That call isn't allowed, so `B` doesn't compile.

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

### Answer 1.6

**(e)** `200` followed by `200`.

- `showTwo(200)` sets the field: `this.myValue` is the field and `myValue` is the parameter. The first print shows 200.
- In `showOne(100)`, the parameter `myValue` hides the field, so `myValue = myValue;` assigns the parameter to itself and the field is untouched. The second print shows 200 again.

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

### Answer 1.7

**(b)** and **(c)**.

An override must have the same name and parameters, a return type that's the same or a subtype (covariant return), and access that's the same or wider. `X.getB()` returns `B` and has package (default) access.

- (a) is wrong: the return type `C` is fine, but `return new B();` doesn't compile because a `B` isn't a `C`.
- (b) is fine: `protected` is wider than package access, and a `C` is a `B`.
- (c) is fine: `C` is a subtype of `B` (covariant return) and the access is the same.
- (d) is wrong: `A` isn't a subtype of `B`, so the return type isn't compatible.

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

### Answer 1.8

**(e)** It will print `14, 25`.

- Java evaluates the left operand first. `a += (a = 4)` is `a = a + (a = 4)`: the old `a` (10) is read first, then `a = 4` gives 4, so `a` becomes 10 + 4 = 14.
- In the same way, `b = b + (b = 5)` is 20 + 5 = 25.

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

### Answer 1.9

**(a)** True.

- Every case label is a constant that fits in a `byte` (-128 to 127): `'b'` is 98, -2 and 80, and they're all different.
- `default` can go anywhere in a switch, and a switch may end with labels that have no statements after them.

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

### Answer 1.10

**(c)** and **(e)**.

`A` has only the constructor `A(int x)`, so the compiler gives it no no-argument constructor. Any `B` constructor that doesn't start with `super(...)` or `this(...)` gets an implicit `super();`, which doesn't compile.

- (a), (b) and (d) all rely on the implicit `super();`, so they fail.
- (c) calls `super(y*2)` explicitly, so it compiles.
- (e) calls `this(z, z)`, the existing `B(int x, int y)` constructor, which calls `super(x)`, so it compiles.

### Question 1.11

Which of the following are true about the "`default`" constructor?

*Please select 1 option*

- (a) It is provided by the compiler only if the class and any of its super classes does not define any constructor.
- (b) It takes no arguments.
- (c) A default constructor is used to return a default value.
- (d) To define a default constructor, you must use the `default` keyword.
- (e) It is always `public`.

### Answer 1.11

**(b)** It takes no arguments.

- (a) is wrong: the compiler adds a default constructor whenever the class itself declares no constructor, whatever its superclasses do.
- (c) is wrong: constructors don't return values.
- (d) is wrong: there's no `default` keyword for constructors.
- (e) is wrong: it gets the same access as its class (a package-private class gets a package-private default constructor).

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

### Answer 1.12

**(c)** and **(d)**.

- The program compiles and runs as it is: `g` really refers to a `Soccer`, so the cast `(Soccer) g` succeeds. That rules out (a) and (b).
- `g` is a `Game`, which only has `play()`, so `g.play();` compiles at //1 (`main` declares `throws Exception`, which covers it) and `g.play("cosco");` doesn't. That rules out (e).
- `s` is a `Soccer`, which has its own `play(String)` and inherits `play()` from `Game` (they're overloads, not an override). So both `s.play("cosco");` (c) and `s.play();` (d) compile at //2.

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

### Answer 1.13

**(b)**, **(c)** and **(d)**.

An overload must differ in its parameter types; the return type and the parameter names don't count.

- (a) has the same parameter types `(int, int)` as the existing method (only the names differ), so it's a duplicate.
- (e) also has `(int, int)` and differs only in its return type, so it's a duplicate too.
- (b) `(long, long)`, (c) `(int, long)` and (d) `(long, int)` are all new parameter lists, so they're valid overloads.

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

### Answer 1.14

**(b)** The code will not compile because class B does not override the method m1() correctly.

- `A.m1()` is `protected`, and `B.m1()` has no modifier (package access), which is narrower. An override can't reduce access, so `B` doesn't compile.
- (a) is wrong: one file may hold several classes as long as at most one is `public`. (c) and (d) are wrong: an `abstract` class doesn't need any `abstract` methods.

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

### Answer 1.15

**(c)** `8  Accelerate : SportsCar`

- Fields aren't polymorphic: `c` is declared as `Car`, so `c.gearRatio` reads `Car`'s field, 8. `SportsCar`'s `gearRatio` only hides it.
- Methods are: `accelerate()` is chosen by the object's real class at run time, so it's `SportsCar`'s version.

### Question 1.16

Which of these statements are true?

*Please select 2 options*

- (a) A `static` method can call other non-`static` methods in the same class by using the `this` keyword.
- (b) A class may contain both `static` and non-`static` variables and both `static` and non-`static` methods.
- (c) Each object of a class has its own copy of each non-`static` member variable.
- (d) Instance methods may access local variables of `static` methods.
- (e) All methods in a class are implicitly passed a `this` parameter when called.

### Answer 1.16

**(b)** and **(c)**.

- (a) is wrong: a `static` method belongs to the class, not to an object, so it has no `this`.
- (d) is wrong: local variables exist only inside their own method's stack frame.
- (e) is wrong: `static` methods aren't passed `this`, only instance methods are.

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

### Answer 1.17

**(c)** Line 6.

- After `s = null;` on line 6, nothing refers to the first `Student` object any more, so it becomes eligible for garbage collection.
- Line 7 creates a second, separate `Student` (with the same values); that one becomes eligible at line 10.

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

### Answer 1.18

**(c)** and **(f)**: `java.lang` and the package with no name.

- Every source file automatically imports `java.lang` (which is where `System` and `String` live) and can see the classes of its own package; with no `package` statement, that's the unnamed (default) package.
- (b) `System` and (e) `String` are classes, not packages. (a) `java.util` and (d) `java.io` must be imported explicitly.

### Question 1.19

In which of these variable declarations, will the variable remain uninitialized unless explicitly initialized?

*Please select 1 option*

- (a) Declaration of an instance variable of type `int`.
- (b) Declaration of a `static` class variable of type `float`.
- (c) Declaration of a local variable of type `float`.
- (d) Declaration of a `static` class variable of class `Object`
- (e) Declaration of an instance variable of class `Object`.

### Answer 1.19

**(c)** Declaration of a local variable of type `float`.

- Local variables get no default value: using one before it's assigned is a compile error.
- Instance and `static` variables are always given defaults: `0` for `int`, `0.0f` for `float`, and `null` for `Object`.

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

### Answer 1.20

**(a)** and **(c)**.

- With no arguments, `return` runs inside `try`, but `finally` still runs before the method returns: the program prints only `The end` (a).
- With one argument, the exception is thrown and caught, printing `Exception in Main`, then `finally` prints `The end` (c).
- No stack trace appears because the exception is always caught.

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

## Answer 2

Each class goes in its own `.java` file in the package `dining_room`; they're shown together here.

```java
// TableItem.java
package dining_room;

public interface TableItem {
    String getBrand();
}
```

```java
// Drinkable.java
package dining_room;

// A marker interface: no methods, it only tags an item you can drink from.
interface Drinkable {
}
```

```java
// Cutlery.java
package dining_room;

public abstract class Cutlery implements TableItem {
    private String theBrand;

    public Cutlery(String aBrand) {
        this.theBrand = aBrand;
    }

    @Override
    public String getBrand() {
        return theBrand;
    }

    @Override
    public String toString() {
        return "Brand is " + theBrand;
    }
}
```

```java
// Delph.java
package dining_room;

public abstract class Delph implements TableItem {
    private String theBrand;

    public Delph(String aBrand) {
        this.theBrand = aBrand;
    }

    @Override
    public String getBrand() {
        return theBrand;
    }

    @Override
    public String toString() {
        return "Brand is " + theBrand;
    }
}
```

```java
// Knife.java
package dining_room;

class Knife extends Cutlery {
    Knife(String aBrand) {
        super(aBrand);
    }
}
```

```java
// Fork.java
package dining_room;

class Fork extends Cutlery {
    Fork(String aBrand) {
        super(aBrand);
    }
}
```

```java
// Saucer.java
package dining_room;

class Saucer extends Delph {
    Saucer(String aBrand) {
        super(aBrand);
    }
}
```

```java
// Cup.java
package dining_room;

class Cup extends Delph implements Drinkable {
    Cup(String aBrand) {
        super(aBrand);
    }
}
```

```java
// DiningRoom.java
package dining_room;

import java.util.ArrayList;

public class DiningRoom {
    public static void main(String[] args) {
        ArrayList<TableItem> tableItems = new ArrayList<>();
        tableItems.add(new Cup("Dunlevy"));
        tableItems.add(new Fork("Nova"));
        processItems(tableItems);
    }

    public static void processItems(ArrayList<TableItem> tableItems) {
        for (TableItem item : tableItems) {
            System.out.print(item + ".");              // toString(): "Brand is ..."
            if (item instanceof Drinkable) {
                System.out.print(" We can drink from this item!");
            }
            System.out.println();
        }
    }
}
```

This prints:

```text
Brand is Dunlevy. We can drink from this item!
Brand is Nova.
```

Points the marks are looking for:

- `Cutlery` and `Delph` are `abstract`, implement `TableItem`, hold the brand, and have the one `toString()` the UML notes ask for: `"Brand is " + theBrand`.
- The four concrete classes only need a package-private constructor that calls `super(aBrand)`.
- `Drinkable` is a marker interface on `Cup` only, so `instanceof Drinkable` decides whether to print `We can drink from this item!`.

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

**SEPARATE BY PROGRAMME AS NOTED ABOVE**

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

**Requirements for this paper:**

1. Question 1 Answers to be written on Exam Paper and handed to Invigilator
