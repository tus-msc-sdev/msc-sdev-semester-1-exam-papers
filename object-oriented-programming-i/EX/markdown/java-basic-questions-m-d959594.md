# Java Basic Questions

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Java Basic Questions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|---------------------------------------|--------------------|---------------------|
| **Created**      | Oct 19, 2022 - 09:24:24               |                    |                     |
| **Modification** | Oct 19, 2022 - 09:24:24               |                    |                     |
|                  |                                       |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959594>
[o-link]: ../pdf/java-basic-questions-m-d959594.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/java-basic-questions-m-d959594.md>

---

**Enthuware OCA Java 8 practice: Java Basics** - 33 questions

> [!NOTE]
> Answers and explanations: [Java Basic Solutions](java-basic-solutions-m-d959594.md).

## Question 1

`enthuware.ocajp.i.v8.2.1341` - select 1 option

What will be result of attempting to compile this class?

```java
import java.util.*;
package test;
public class TestClass{
    public OtherClass oc = new OtherClass();
}
class OtherClass{
    int value;
}
```

- [ ] (A)  The class will fail to compile, since the class OtherClass is used before it is defined.
- [ ] (B)  There is no problem with the code.
- [ ] (C)  The class will fail to compile, since the class OtherClass must be defined in a file called OtherClass.java
- [ ] (D)  The class will fail to compile .
- [ ] (E)  None of the above.

## Question 2

`enthuware.ocajp.i.v8.2.933` - select 3 options

Which of the given options can be successfully inserted at line 1....

```java
//line 1
   public class A{
   }
```

- [ ] (A)  `import java.lang.* ;`
- [ ] (B)  `package p.util ;`
- [ ] (C)  `public class MyClass{ }`
- [ ] (D)  `abstract class MyClass{ }`

## Question 3

`enthuware.ocajp.i.v8.2.894` - select 2 options

The following are the complete contents of TestClass.java file. Which packages are automatically imported?

```java
class TestClass{
   public static void main(String[] args){
     System.out.println("hello");
   }
}
```

- [ ] (A)  java.util
- [ ] (B)  System
- [ ] (C)  java.lang
- [ ] (D)  java.io
- [ ] (E)  String
- [ ] (F)  The package with no name.

## Question 4

`enthuware.ocajp.i.v8.2.997` - select 1 option

Consider the following class written by a novice programmer.

```java
class Elliptical{
    public int radiusA, radiusB;
    public int sum = 100;
    public void setRadius(int r){
        if(r>99) throw new IllegalArgumentException();
        radiusA = r;
        radiusB = sum - radiusA;
    }
}
```

After some time, the requirements changed and the programmer now wants to make sure that radiusB is always (200 - radiusA) instead of (100 - radiusA) without breaking existing code that other people have written. Which of the following will accomplish his goal?

- [ ] (A)  `Make sum = 200;`
- [ ] (B)  `Make sum = 200` and make it private.
- [ ] (C)  `Make sum = 200` and make all fields (radiusA, radiusB, and sum) private.
- [ ] (D)  Write another method `setRadius2(int r)` and `set radiusB` accordingly in this method.
- [ ] (E)  His goal cannot be accomplished.
- [ ] (F)  This class will not compile.

## Question 5

`enthuware.ocajp.i.v8.2.1423` - select 1 option

What will the following code print when compiled and run?

```java
public class Paper {
    public String title;
    public int id;
    public Paper(String title, int id){
        this.title = title;
        this.id = id;
    }
    public static void main(String[] args) {
        Paper[] papers = {
            new Paper("T1", 1),
            new Paper("T2", 2),
            new Paper("T3", 3)
        };
        System.out.println(papers);
        System.out.println(papers[1]);
        System.out.println(papers[1].id);
    }
}
```

- [ ] (A)

  ```java
  papers
  Paper
  2
  ```
- [ ] (B)

  ```java
  papers
  T2,2
  2
  ```
- [ ] (C)

  ```java
  [LPaper;@<hashcode>
  Paper
  2
  ```
- [ ] (D)

  ```java
  [LPaper;@<hashcode>
  Paper@<hashcode>
  2
  ```

## Question 6

`enthuware.ocajp.i.v8.2.1214` - select 1 option

Consider the following program:

```java
public class TestClass{
  public static void main(String[] args){
    String tom = args[0];
    String dick = args[1];
    String harry = args[2];
    System.out.println(harry);
  }
}
```

What will be printed if the program is run using the command line:

```java
java TestClass 111 222 333
```

- [ ] (A)  111
- [ ] (B)  222
- [ ] (C)  333
- [ ] (D)  It will throw an `ArrayIndexOutOfBoundsException`
- [ ] (E)  None of the above.

## Question 7

`enthuware.ocajp.i.v8.2.915` - select 2 options

Given the following contents of two java source files:

```java
package util.log4j;
public class Logger  {
  public void log(String msg){
      System.out.println(msg);
  }
}
```

and

```java
package util;
public class TestClass {
    public static void main(String[] args) throws Exception {
        Logger logger = new Logger();
        logger.log("hello");
    }
}
```

What changes, when made independently, will enable the code to compile and run?

- [ ] (A)  Replace `Logger logger = new Logger()`; with:

  `log4j.Logger logger = new log4j.Logger();`
- [ ] (B)  Replace package `util.log4j` ; with

  `package util ;`
- [ ] (C)  Replace `Logger logger = new Logger()`; with:

  `util.log4j.Logger logger = new util.log4j.Logger();`
- [ ] (D)  Remove package `util.log4j` ; from Logger.
- [ ] (E)  Add `import log4j;` to TestClass.

## Question 8

`enthuware.ocajp.i.v8.2.1419` - select 1 option

Encapsulation ensures that ...

- [ ] (A)  classes are able to inherit functionality from other classes.
- [ ] (B)  classes expose only certain fields and methods to other classes for access.
- [ ] (C)  classes designate certain methods to be abstract and let them be implemented by subclasses.
- [ ] (D)  a method that takes a class X object as a parameter can be passed an object of a subclass of X.

## Question 9

`enthuware.ocajp.i.v8.2.845` - select 1 option

The options below contain the complete contents of a file.

Which of these options can be run with the following command line once compiled?

```java
java main
```

- [ ] (A)

  ```java
  //in file main.java
  class main {
     public void main(String[] args) {
         System.out.println("hello");
     }
  }
  ```
- [ ] (B)

  ```java
  //in file main.java
     public static void main(String[] args) {
         System.out.println("hello");
     }
  ```
- [ ] (C)

  ```java
  //in file main.java
  public class anotherone{
  }
  class main {
     public static void main(String[] args) {
         System.out.println("hello");
     }
  }
  ```
- [ ] (D)

  ```java
  //in file main.java
  class anothermain{
     public static void main(String[] args) {
         System.out.println("hello2");
     }
  }
  class main {
     public final static void main(String[] args) {
         System.out.println("hello");
     }
  }
  ```

## Question 10

`enthuware.ocajp.i.v8.2.1449` - select 2 options

Which of the following are features of Java?

Some candidates have reported a similar question being asked with a slightly different (and ambiguous) wording: Which of the following are objected oriented features of Java?

- [ ] (A)  Every class must have a main method so that it can be tested individually from command line.
- [ ] (B)  Every class belongs to a package.
- [ ] (C)  A package must have more than one class.
- [ ] (D)  A class may inherit from another class.

## Question 11

`enthuware.ocajp.i.v8.2.1066` - select 2 options

Consider the following directory structure shown in Image 1 that displays available folders and classes and the code given below.

```java
class StockQuote{
  Stock stock;
  public StockQuote(Stock s)  {
  }
  public double computePrice(){
    return Helper.getPricer(stock).price();
  }
}
```

Assuming that the code uses valid method calls, what statements must be added to the above class?

- [ ] (A)  `import com.enthu.* ;`
- [ ] (B)  `import com.*.* ;`
- [ ] (C)  `import *.*.* ;`
- [ ] (D)  `import com.* ;`
- [ ] (E)  `import com.enthu.rad.* ;`
- [ ] (F)  `import all ;`

## Question 12

`enthuware.ocajp.i.v8.2.1452` - select 2 options

Following options show the complete code listings of a file. Which of these will compile?

- [ ] (A)

  ```java
  //In file A.java
  import java.io.*;
  package x;
  public class A{
  }
  ```
- [ ] (B)

  ```java
  //In file B.java
  import java.io.*;
  class A{
    public static void main() throws IOException{ }
  }
  ```
- [ ] (C)

  ```java
  //In file A.java
  public class A{
     int a;
     public void m1(){
       private int b = 0;
       a = b;
     }
  }
  ```
- [ ] (D)

  ```java
  //In file A.java
  public class A{
    public static void main(String[] args){
      System.out.println(new A().main);
    }
    int main;
  }
  ```
- [ ] (E)  Only one of the above options is correct.

## Question 13

`enthuware.ocajp.i.v8.2.1069` - select 2 options

Which method declarations will enable a class to be run as a standalone program?

- [ ] (A)  `static void main(String args[ ])`
- [ ] (B)  `public void static main(String args[ ])`
- [ ] (C)  `public static main(String[ ] argv)`
- [ ] (D)  `final public static void main(String [ ] array)`
- [ ] (E)  `public static void main(String args[ ])`

## Question 14

`enthuware.ocajp.i.v8.2.901` - select 3 options

Given:

```java
public class Triangle{
    public int base;
    public int height;
    public double area;
    public Triangle(int base, int height){
        this.base = base; this.height = height;
        updateArea();
    }
    void updateArea(){
        area = base*height/2;
    }
    public void setBase(int b){ base  = b; updateArea(); }
    public void setHeight(int h){ height  = h; updateArea(); }
}
```

The above class needs to protect an invariant on the "area" field. Which three members must have the public access modifiers removed to ensure that the invariant is maintained?

- [ ] (A)  the base field
- [ ] (B)  the height field
- [ ] (C)  the area field
- [ ] (D)  the Triangle constructor
- [ ] (E)  the setBase method
- [ ] (F)  the setHeight method

## Question 15

`enthuware.ocajp.i.v8.2.1437` - select 1 option

Given the following code -

```java
public class MyFirstClass{
  public static void main(String[] args){
     System.out.println(args[1]);
  }
}
```

Which of the following commands will compile and then print "hello"?

- [ ] (A)  javac MyFirstClass

  java MyFirstClass hello hello
- [ ] (B)  javac MyFirstClass.java

  java MyFirstClass hello hello
- [ ] (C)  javac MyFirstClass

  java MyFirstClass hello
- [ ] (D)  javac MyFirstClass.java

  java MyFirstClass hello

## Question 16

`enthuware.ocajp.i.v8.2.1249` - select 1 option

Consider the following class:

```java
public class ArgsPrinter{
   public static void main(String args){
      for(int i=0; i<3; i++){
         System.out.print(args+" ");
      }
   }
}
```

What will be printed when the above class is run using the following command line:

```java
java ArgsPrinter 1 2 3 4
```

- [ ] (A)  `1 2 3`
- [ ] (B)  `ArgsPrinter 1 2`
- [ ] (C)  `java ArgsPrinter 1 2`
- [ ] (D)  `1 1 1`
- [ ] (E)  None of the above.

## Question 17

`enthuware.ocajp.i.v8.2.1456` - select 2 options

Which of the following are benefits of polymorphism?

- [ ] (A)  It makes the code more reusable.
- [ ] (B)  It makes the code more efficient.
- [ ] (C)  It protects the code by preventing extension.
- [ ] (D)  It makes the code more dynamic.

## Question 18

`enthuware.ocajp.i.v8.2.1110` - select 2 options

Which of these statements are true?

- [ ] (A)  A static method can call other non-static methods in the same class by using the 'this' keyword.
- [ ] (B)  A class may contain both static and non-static variables and both static and non-static methods.
- [ ] (C)  Each object of a class has its own copy of each non-static member variable.
- [ ] (D)  Instance methods may access local variables of static methods.
- [ ] (E)  All methods in a class are implicitly passed a 'this' parameter when called.

## Question 19

`enthuware.ocajp.i.v8.2.844` - select 2 options

Consider the following code:

```java
 import java.util.ArrayList;
 public class Student{
    ArrayList<Integer> scores;
    private double average;
    public ArrayList<Integer> getScores(){ return scores; }
    public double getAverage(){ return average; }
    private void computeAverage(){
        //valid code to compute average
        average =//update average value
    }
    public Student(){
        computeAverage();
    }
    //other code irrelavant to this question not shown
}
```

What can be done to improve the encapsulation of this class?

- [ ] (A)  Make the class private.
- [ ] (B)  Make the `scores` instance field private.
- [ ] (C)  Make `getScores()` protected.
- [ ] (D)  Make `computeAverage()` public.
- [ ] (E)  Change getScores to return a copy of the scores list:

  ```java
   public ArrayList<Integer> getScores(){
     return new ArrayList(scores);
  }
  ```

## Question 20

`enthuware.ocajp.i.v8.2.1410` - select 2 options

What can be added to the following Person class so that it is properly encapsulated and the code prints 29?

```java
class Person{
    //Insert code here
}
public class Employee extends Person{
        public static void main(String[] args) {
            Employee e = new Employee();
            e.setAge(29);
            System.out.println(e.getAge());
        }
}
```

- [ ] (A)

  ```java
  private int age;
  public int getAge() {
      return age;
  }
  public void setAge(int age) {
      this.age = age;
  }
  ```
- [ ] (B)

  ```java
  protected int age;
  public int getAge() {
      return age;
  }
  public void setAge(int age) {
      this.age = age;
  }
  ```
- [ ] (C)

  ```java
  int age;
  public int getAge() {
      return age;
  }
  public void setAge(int age) {
      this.age = age;
  }
  ```
- [ ] (D)

  ```java
  private int age;
  private int getAge() {
      return age;
  }
  private void setAge(int age) {
      this.age = age;
  }
  ```
- [ ] (E)

  ```java
  private int age;
  public int getAge() {
      return age;
  }
  protected void setAge(int age) {
      this.age = age;
  }
  ```

## Question 21

`enthuware.ocajp.i.v8.2.1170` - select 1 option

Consider the classes shown below:

```java
class A{
   public A() { }
   public A(int i) {   System.out.println(i );    }
}
class B{
   static A s1 = new A(1);
   A a = new A(2);
   public static void main(String[] args){
      B b = new B();
      A a = new A(3);
   }
   static A s2 = new A(4);
}
```

Which is the correct sequence of the digits that will be printed when B is run?

- [ ] (A)  1 ,2 ,3 4.
- [ ] (B)  1 ,4, 2 ,3
- [ ] (C)  3, 1, 2, 4
- [ ] (D)  2, 1, 4, 3
- [ ] (E)  2, 3, 1, 4

## Question 22

`enthuware.ocajp.i.v8.2.1079` - select 1 option

Consider the following two classes defined in two .java files.

```java
//in file /root/com/foo/X.java
package com.foo;
public class X{
  public static int LOGICID = 10;
  public void apply(int i){
    System.out.println("applied");
  }
}
//in file /root/com/bar/Y.java
package com.bar;
//1  <== INSERT STATEMENT(s) HERE
public class Y{
    public static void main(String[] args){
       System.out.println(X.LOGICID);
    }
}
```

What should be inserted at //1 so that Y.java can compile without any error?

- [ ] (A)  `import static X ;`
- [ ] (B)  `import static com.foo.* ;`
- [ ] (C)  `import static com.foo.X.*;`
- [ ] (D)  `import com.foo.* ;`
- [ ] (E)  `import com.foo.X.LOGICID ;`

## Question 23

`enthuware.ocajp.i.v8.2.1142` - select 2 options

Which of the given options should be inserted at line 1 so that the following code can compile without any errors?

```java
package objective1;
// 1
public class StaticImports{
    public StaticImports(){
    out.println(MAX_VALUE);
    }
}
```

- [ ] (A)  `import static java.lang.Integer.*;`
- [ ] (B)  `static import java.lang.System.out;`
- [ ] (C)  `static import Integer.MAX_VALUE;`
- [ ] (D)  `import static java.lang.System.*;`
- [ ] (E)  `static import java.lang.System.*;`

## Question 24

`enthuware.ocajp.i.v8.2.1230` - select 1 option

What will the following code print when run?

```java
public class TestClass{
  public static long main(String[] args){
     System.out.println("Hello");
     return 10L;
  }
}
```

- [ ] (A)  Hello
- [ ] (B)  It will not print anything.
- [ ] (C)  It will not compile
- [ ] (D)  It will throw an Error at runtime.
- [ ] (E)  None of the above.

## Question 25

`enthuware.ocajp.i.v8.2.828` - select 1 option

Consider the following code appearing in a file named TestClass.java:

```java
class Test{ }  // 1
public class TestClass {
   public int main(String[] args)  { // 2
       double x=10, double y;  // 3
       System.out.println[]; // 4
        for(int k =0; k<x; k++){ } //5
       return 0;
   }
}
```

Which of the lines are invalid?

- [ ] (A)  // 1 and // 4
- [ ] (B)  // 3 and // 4
- [ ] (C)  // 2 and // 4
- [ ] (D)  // 2 and // 3

## Question 26

`enthuware.ocajp.i.v8.2.2018` - select 1 option

What will the following code snippet print when compiled and run?

```java
byte starting = 3;
short firstValue = 5;
int secondValue = 7;
int functionValue = (int) (starting/2 + firstValue/2 + (int) firstValue/3 ) + secondValue/2;
System.out.println(functionValue);
```

- [ ] (A)  7
- [ ] (B)  8
- [ ] (C)  10
- [ ] (D)  11
- [ ] (E)  12
- [ ] (F)  It will not compile.

## Question 27

`enthuware.ocajp.i.v8.2.2012` - select 1 option

Which of the following statement(s) is/are correct?

- [ ] (A)  Java supports multiple type inheritance as well as multiple state inheritance.
- [ ] (B)  Java supports multiple type inheritance but not multiple state inheritance.
- [ ] (C)  Java does not support multiple type inheritance but supports multiple state inheritance.
- [ ] (D)  Java does not support multiple type or state inheritance.

## Question 28

`enthuware.ocajp.i.v8.2.1063` - select 4 options

Consider the directory structure shown in Image 1 that displays available folders and classes and the code given below:

```java
class StockQuote{
  Stock stock;
  public StockQuote(Stock s)  {
  }
  public void store() throws IOException{
     Util.store(stock);
  }
  public double computePrice(){
    return Helper.getPricer(stock).price();
  }
}
```

Assuming that the code uses valid method calls, what statements MUST be added to the above class?

- [ ] (A)  `package com.enthu.rad.* ;`
- [ ] (B)  `import com.enthu.* ;`
- [ ] (C)  `package com.enthu.rad ;`
- [ ] (D)  `import com.* ;`
- [ ] (E)  `import java.io.* ;`
- [ ] (F)  It is not required to import `java.io.*` or import `java.io.IOException` because `java.io` package is imported

  automatically.

## Question 29

`enthuware.ocajp.i.v8.2.928` - select 2 options

Given the following set of member declarations, which of the following is true?

```java
int a;    //  (1)
static int a;    //  (2)
int f( )   { return a; }    //  (3)
static int f( ) { return a; }    //  (4)
```

- [ ] (A)  Declarations (1) and (3) cannot occur in the same class definition.
- [ ] (B)  Declarations (2) and (4) cannot occur in the same class definition.
- [ ] (C)  Declarations (1) and (4) cannot occur in the same class definition.
- [ ] (D)  Declarations (2) and (3) cannot occur in the same class definition.
- [ ] (E)  Declarations (1) and (2) cannot occur in the same class definition.

## Question 30

`enthuware.ocajp.i.v8.2.1438` - select 1 option

What will the following code print when compiled and run?

```java
public class ATest {
    String global = "111";
    public int parse(String arg){
        int value = 0;
        try{
            String global = arg;
            value = Integer.parseInt(global);
        }
        catch(Exception e){
            System.out.println(e.getClass());
        }
        System.out.print(global+" "+value+" ");
        return value;
    }
       public static void main(String[] args) {
          ATest ct = new ATest();
           System.out.print(ct.parse("333"));
       }
}
```

- [ ] (A)  111 333 333
- [ ] (B)  333 333 333
- [ ] (C)  java.lang.NumberFormatException
- [ ] (D)  java.lang.Exception
- [ ] (E)  Compilation fails.

## Question 31

`enthuware.ocajp.i.v8.2.976` - select 2 options

Consider the following two java files:

```java
//in file SM.java
package x.y;
public class SM{
    public static void foo(){ };
}
//in file TestClass.java
//insert import statement here //1
public class TestClass{
   public static void main(String[] args){
      foo();
   }
}
```

What should be inserted at //1 so that TestClass will compile and run?

- [ ] (A)  `import static x.y.* ;`
- [ ] (B)  `import static x.y.SM ;`
- [ ] (C)  `import static x.y.SM.foo ;`
- [ ] (D)  `import static x.y.SM.foo();`
- [ ] (E)  `import static x.y.SM.* ;`

## Question 32

`enthuware.ocajp.i.v8.2.1459` - select 1 option

You are asked to develop an application for a car rental company. As a part of that, you are given the following requirements -

1. Implement three classes -  `Car, SUV,` and `MiniVan` , where the Car class is the super class of SUV as well as MiniVan. 2. Implement method `int getDailyRate()`  that returns the daily price of the car.

3. Implement method `void printDetails()` that prints the details of the car.

Which of the following definition of Car class adds a valid layer of abstraction to the class hierachy?

- [ ] (A)  public abstract class Car{

  public abstract int getDailyRate();

  public void printDetails(){

  // code for printing details goes here

  }

  }
- [ ] (B)  public abstract class Car{

  public int getDailyRate();

  public void printDetails();

  }
- [ ] (C)  public abstract class Car{

  public abstract int getDailyRate();

  public abstract void printDetails();

  }
- [ ] (D)  public abstract class Car{

  public abstract int getDailyRate();

  public abstract void printDetails(){

  // code for printing details goes here

  }

  }

## Question 33

`enthuware.ocajp.i.v8.2.1107` - select 2 options

Which of the following are correct about "encapsulation"?

- [ ] (A)  Encapsulation is same as polymorphism.
- [ ] (B)  It helps make sure that clients have no accidental dependence on the choice of representation
- [ ] (C)  It helps avoiding name clashes as internal variables are not visible outside.
- [ ] (D)  Encapsulation makes sure that messages are sent to the right object at run time.
- [ ] (E)  Encapsulation helps you inherit the properties of another class.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
