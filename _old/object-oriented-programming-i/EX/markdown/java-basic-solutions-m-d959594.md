# Java Basic Solutions

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Java Basic Solutions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|---------------------------------------|--------------------|---------------------|
| **Created**      | Oct 19, 2022 - 09:25:30               |                    |                     |
| **Modification** | Oct 19, 2022 - 09:25:30               |                    |                     |
|                  |                                       |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959594>
[o-link]: ../pdf/java-basic-solutions-m-d959594.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/java-basic-solutions-m-d959594.md>

---

**Enthuware OCA Java 8 practice: Java Basics** - 33 questions

> [!NOTE]
> The same questions without the answers: [Java Basic Questions](java-basic-questions-m-d959594.md).

> [!TIP]
> The correct options are ticked. Notes on individual options follow the answer, then Enthuware's explanation.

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
- [x] (D)  The class will fail to compile .
- [ ] (E)  None of the above.

**Answer: D**

- **C:** This is not needed because OtherClass is not public. The class & file name must match only if the class is public.
- **D:** The package declaration can never occur after an import statement.

**Explanation**

The order is:

package statement.

import statements

class/ interface definitions.

Important point to note here is YOU MUST READ THE QUESTIONS VERY CAREFULLY.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/gZVBScKDnks>

## Question 2

`enthuware.ocajp.i.v8.2.933` - select 3 options

Which of the given options can be successfully inserted at line 1....

```java
//line 1
   public class A{
   }
```

- [x] (A)  `import java.lang.* ;`
- [x] (B)  `package p.util ;`
- [ ] (C)  `public class MyClass{ }`
- [x] (D)  `abstract class MyClass{ }`

**Answer: A, B, D**

- **A:** Although this package is automatically imported, it is not an error to import it explicitly.
- **B:** It is a perfectly valid package statement.
- **C:** There can be only 1 "public" class within package scope in a file. You can have additional inner classes that are public though.
- **D:** You can have more than one classes in a file but at most one of them can be public.

**Explanation**

To make a class abstract, you only need to mark it abstract as shown in Option 4. You don't necessarily need to put an abstract method in a class.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/ilpgxgaOHFw>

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
- [x] (C)  java.lang
- [ ] (D)  java.io
- [ ] (E)  String
- [x] (F)  The package with no name.

**Answer: C, F**

- **B:** System is not a package. It is a class in java.lang package.
- **E:** String is a class in java.lang package.
- **F:** If there is no package statement in the source file, the class is assumed to be created in an unnamed package that has no name. In this case, all the types created in this package will be available to this class without any import statement.
- **F:** However, note that this unnamed package cannot be imported in classes that belong to any other package at all, not even with any import statement. So for example, if you have a class named `SomeClass` in package `test`, you cannot access `TestClass` defined in the problem statement (as it belongs to the unnamed package) at all because there is no way to import it.
- **F:** As per JLS Section 7.5: A type in an unnamed package has no canonical name, so the requirement for a canonical name in every kind of import declaration implies that (a) types in an unnamed package cannot be imported, and (b) static members of types in an unnamed package cannot be imported.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/djGcyqxyCA4>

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
- [x] (E)  His goal cannot be accomplished.
- [ ] (F)  This class will not compile.

**Answer: E**

- **C:** This should have been done when the class was first written.
- **F:** There is no problem with the code. Remember, IllegalArgumentException extends from RuntimeException and is a super class of NumberFormatException

**Explanation**

setRadius method makes sure that radiusB is set to sum - radiusA. So changing sum to 200 should do it. However, note that radiusA, radiusB, and sum are public which means that any other class can access these fields directly without going through the setRadius method. So there is no way to make sure that the value of radiusB is correctly set at all times. If you make them private now, other classes that are accessing the fields directly will break.

The class should have been coded with proper encapsulation of the fields in the first place. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/EF6rckZHcSA>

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
- [x] (D)

  ```java
  [LPaper;@<hashcode>
  Paper@<hashcode>
  2
  ```

**Answer: D**

**Explanation**

You may find a few simple questions in the exam that expect you to know what is printed when you pass an array to System.out.print/println. All you need to know is that when the class (or the superclass) of an object does not override the toString method, Object class's toString is used, which prints the name of the class + @ sign + hash code of the object. Now, in case of an array, the name of the class is a little complicated. The details (given here: <http://docs.oracle.com/javase/8/docs/api/java/lang/Class.html#getName--> ) are:

The internal form of the name consists of the name of the element type preceded by one or more '[' characters representing the depth of the array nesting. The encoding of element type names is as follows:

```java
Element Type   Encoding
boolean   Z
byte      B
char      C
class or interface   Lclassname;  <-- Observe the character L here
double   D
float       F
int          I
long       J
short     S
```

For example, the name of one dimensional byte array is [B. Therefore, if you pass it to print/println method, `[B@<hashcode>` will be printed.

The name of two dimensional byte array is [[B. Therefore, if you pass it to print/println method, `[[B@<hashcode>` will be printed.

Thus, in this question, the first println statement will print `[LPaper;@<hashcode>` and the second println will print `Paper@<hashcode>` , both followed by a new line, of course.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/PF2lQO9REic>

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
- [x] (C)  333
- [ ] (D)  It will throw an `ArrayIndexOutOfBoundsException`
- [ ] (E)  None of the above.

**Answer: C**

**Explanation**

java and classname are not part of the args array. So tom gets "111", dick gets "222" and harry gets "333". You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/f2BgLQxMilc>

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
- [x] (B)  Replace package `util.log4j` ; with

  `package util ;`
- [x] (C)  Replace `Logger logger = new Logger()`; with:

  `util.log4j.Logger logger = new util.log4j.Logger();`
- [ ] (D)  Remove package `util.log4j` ; from Logger.
- [ ] (E)  Add `import log4j;` to TestClass.

**Answer: B, C**

- **A:** If you are not importing a class or the package of the class, you need to use the class's fully qualified name while using it. Here, you need to use `util.log4j.Logger` instead of just `log4j.Logger` : `util.log4j.Logger logger = new util.log4j.Logger();`
- **B:** This will put both the classes in the same package and TestClass can then directly use Logger class without importing anything.
- **C:** Using a fully qualified class name always works irrespective of whether you import the package or not.  In this case, all classes of package util are available in TestClass without any import statement but Logger is in util.log4j. Therefore, the use of fully qualified class name for Logger, which is util.log4j.Logger, makes it work.
- **D:** Remember that you can never access a class that is defined in the default package (i.e. the package with no name) from a class in any other package. So if you remove the package statement from Logger, you can't access it from util package, which is where TestClass is.
- **E:** This will not help because Logger is in `util.log4j` package and not in `log4j` package.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/9Hr_o7y3nyI>

## Question 8

`enthuware.ocajp.i.v8.2.1419` - select 1 option

Encapsulation ensures that ...

- [ ] (A)  classes are able to inherit functionality from other classes.
- [x] (B)  classes expose only certain fields and methods to other classes for access.
- [ ] (C)  classes designate certain methods to be abstract and let them be implemented by subclasses.
- [ ] (D)  a method that takes a class X object as a parameter can be passed an object of a subclass of X.

**Answer: B**

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/DA_7Y24-EAY>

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
- [x] (D)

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

**Answer: D**

- **A:** The main method should be static.
- **B:** You cannot have a method on its own. It must be a part of a class.
- **C:** A public class must exist in a file by the same name. So this code is invalid because anotherone is a public class but the name of the file is main. It would have been valid if the name of the file were anotherone.java.
- **C:** A non public class may exist in any file. This implies that there can be only one public class in a file.
- **D:** Observe that there is no public class in file main.java. This is ok. It is not necessary for a java file to have a public class. The requirement is that if a class (or enum) is public then that class (or enum) must be defined in a file by the same name and that there can be only one public class (or enum) in a file.
- **D:** class main's main method will be executed. final is a valid modifier for the standard main method.
- **D:** Note that final means a method cannot be overridden. Although static methods can never be overridden (they can be hidden), making a static method final prevents the subclass from implementing the same static method.

**Explanation**

Observe that the given code does not follow the standard Java naming convention. The class names should start with a Observe that the given code does not follow the standard Java naming convention. The class names should start with a capital letter.

There are questions in the exam that contain similar non-conventional and confusing names and that is why we have kept a few questions like that in this question bank.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/ufjTCm9FxHo>

## Question 10

`enthuware.ocajp.i.v8.2.1449` - select 2 options

Which of the following are features of Java?

Some candidates have reported a similar question being asked with a slightly different (and ambiguous) wording: Which of the following are objected oriented features of Java?

- [ ] (A)  Every class must have a main method so that it can be tested individually from command line.
- [x] (B)  Every class belongs to a package.
- [ ] (C)  A package must have more than one class.
- [x] (D)  A class may inherit from another class.

**Answer: B, D**

- **A:** Testing of a class and execution of a class from command line are two entirely different things. Execution of a class from command line requires the class to have the standard main method but execution of the main method does not mean that the class is tested.
- **B:** This is true because as per Section 7.4.2 of JLS, "A compilation unit that has no package declaration is part of an unnamed package." Thus, if you omit the package statement, the class will belong to the unnamed package.
- **B:** Remember that classes in the unnamed package are accessible only to other classes in the unnamed package. It is not possible to import this unnamed package in classes that belong to a named package.
- **C:** A package may have just one class as well.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/WU89pyYfCFE>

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
- [x] (D)  `import com.* ;`
- [x] (E)  `import com.enthu.rad.* ;`
- [ ] (F)  `import all ;`

**Answer: D, E**

- **A:** This is not required because the code is not using any class from this package.
- **B:** Bad Syntax. You can only import one package (i.e. all classes in that package) using a \* or one class in an import statement.
- **C:** Bad syntax.
- **D:** This is required because the code is using Helper.class, which exists in com package.
- **E:** This is required because the code is using Stock.class, which exists in com.enthu.rad package.

**Explanation**

Since the given class does not have any package declaration, it belongs to the default package and therefore it must import `com.Helper` and `com.enthu.rad.Stock` classes.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/kahCc_D0Jmk>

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
- [x] (B)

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
- [x] (D)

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

**Answer: B, D**

- **A:** The package statement, if exists, must be the first statement in a java code file. If you move it up before the import, this code will compile.
- **B:** There is nothing wrong with this code. 1. You can have a non-public class in a file with a different name. 2. You can have a main method that doesn't take String[] as an argument. It will not make the class executable from the command line though.
- **C:** Access modifiers (public/private/protected) are valid only inside the scope of a class, not of a method.
- **D:** There is nothing wrong with this code. You can have a method and a field with the same name in a class.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/pv-nXxb5cnc>

## Question 13

`enthuware.ocajp.i.v8.2.1069` - select 2 options

Which method declarations will enable a class to be run as a standalone program?

- [ ] (A)  `static void main(String args[ ])`
- [ ] (B)  `public void static main(String args[ ])`
- [ ] (C)  `public static main(String[ ] argv)`
- [x] (D)  `final public static void main(String [ ] array)`
- [x] (E)  `public static void main(String args[ ])`

**Answer: D, E**

- **A:** Surprisingly, it did work on some older version of Java! It is not valid though and doesn't work with Java 1.7 onwards.
- **B:** Remember, return type (i.e. void) and method name (i.e. main) are NEVER separated. They are always together.
- **C:** There always has to be return type for a method. Only constructors don't have a return type.
- **D:** final only means that subclasses cannot hide (in case of static methods) or override (in case of instance methods) that method.

**Explanation**

If you run the following program by changing the accessibility from `public` to `private` and `protected` , it may work on some versions of Java.

However, for the purpose of Java Certification exam, it should be assumed that for the JVM to execute a class using the standard main method, the accessibility of the main method must be `public` .

```java
package test;
public class TestClass{
    private static void main(String args[]){
         System.out.println("hello");
    }
}
```

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/LApgafiLpMc>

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

- [x] (A)  the base field
- [x] (B)  the height field
- [x] (C)  the area field
- [ ] (D)  the Triangle constructor
- [ ] (E)  the setBase method
- [ ] (F)  the setHeight method

**Answer: A, B, C**

**Explanation**

An invariant means a certain condition that constrains the state stored in the object. For example, in this case the value of the area field of the Triangle must always be consistent with its base and height fields. Thus, it should never have a value that is different from `base*height/2` .

If you allow other classes to directly change the value of base, height, or area, using direct field access, the area field may not contain the correct area thereby breaking the invariant.

To prevent this inconsistency from happening, you need to prohibit changing the instance fields directly and instead permit the changes only through the setter method because these methods call the updateArea method and keep the area and base and height consistent.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/6j98ij1pE8s>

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
- [x] (B)  javac MyFirstClass.java

  java MyFirstClass hello hello
- [ ] (C)  javac MyFirstClass

  java MyFirstClass hello
- [ ] (D)  javac MyFirstClass.java

  java MyFirstClass hello

**Answer: B**

- **B:** Since the code is printing args[1] i.e. the second parameter, you need to specify "hello" as the second argument. The first argument is ignored by this code. If you do not specify two parameters, this code will throw ArrayIndexOutOfBoundsException because it will be trying to access the second element of an array of size 1.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/cGgENo5gjLQ>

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
- [x] (E)  None of the above.

**Answer: E**

**Explanation**

To run a class from the command line, you need a `main(String[] )` method that takes an array of Strings array not just a String. Therefore, an exception will be thrown at runtime saying no `main(String[] )` method found. Note that `String[]` and `String...` are equivalent and so  parameter type of `String...` is also valid for main method. When you use `String...` the compiler allows you to pass any number of `String` arguments to that method but internally, compiler converts `String...` to `String[]` . It also wraps the arguments into a `String[]` and invokes the `String[]` method. The JVM has no idea about `String...` . It sees only `String[]` .

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/YxO_zuNBYvw>

## Question 17

`enthuware.ocajp.i.v8.2.1456` - select 2 options

Which of the following are benefits of polymorphism?

- [x] (A)  It makes the code more reusable.
- [ ] (B)  It makes the code more efficient.
- [ ] (C)  It protects the code by preventing extension.
- [x] (D)  It makes the code more dynamic.

**Answer: A, D**

- **B:** This option is a bit ambiguous because it is not clear which efficiency is it talking about - execution, memory, or maintenance. Our guess is that it is referring to execution efficiency. It is not true because polymorphism causes a very slight degradation due to dynamic binding at run time.
- **C:** Just the reverse is true. Extension is how polymorphism is achieved.
- **D:** Polymophism allows the actual decision of which method is to be invoked to be taken at runtime based on the actual class of object. This is dynamic binding and makes the code more dynamic.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/tS3hr_Bc1jE>

## Question 18

`enthuware.ocajp.i.v8.2.1110` - select 2 options

Which of these statements are true?

- [ ] (A)  A static method can call other non-static methods in the same class by using the 'this' keyword.
- [x] (B)  A class may contain both static and non-static variables and both static and non-static methods.
- [x] (C)  Each object of a class has its own copy of each non-static member variable.
- [ ] (D)  Instance methods may access local variables of static methods.
- [ ] (E)  All methods in a class are implicitly passed a 'this' parameter when called.

**Answer: B, C**

- **A:** 'this' reference is not available within a static method.
- **D:** local variables can only be accessed in the method they are defined. So you cannot access them anywhere outside that method.
- **E:** All non-static/instance methods in a class are implicitly passed a 'this' parameter when called.

**Explanation**

'this' is assigned a reference to the current object automatically by the JVM. Thus, within an instance method foo, calling this.foo(); is same as calling foo();

Since there is no current object available for a static method, 'this' reference is not available in static methods and therefore it can only be used within instance methods. For the same reason, static methods cannot access non static fields or methods of that class directly i.e. without a reference to an instance of that class.

Note : you can't reassign 'this' like this:

```java
this = new Object();
```

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/zKxSrQ5vaMs>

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
- [x] (B)  Make the `scores` instance field private.
- [ ] (C)  Make `getScores()` protected.
- [ ] (D)  Make `computeAverage()` public.
- [x] (E)  Change getScores to return a copy of the scores list:

  ```java
   public ArrayList<Integer> getScores(){
     return new ArrayList(scores);
  }
  ```

**Answer: B, E**

- **B:** An important aspect of encapsulation is that other classes should not be able to modify the state fields of a class directly. Therefore, the data members should be private (or protected if you want to allow subclasses to inherit the field) and if the class wants to allow access to these fields, it should provide appropriate setters and getters with public access.
- **E:** If you return the same scores list, the caller would be able to add or remove elements from it, thereby rendering the average incorrect. This can be prevented by returning a copy of the list.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/rGWfJ1srXtw>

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

- [x] (A)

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
- [x] (E)

  ```java
  private int age;
  public int getAge() {
      return age;
  }
  protected void setAge(int age) {
      this.age = age;
  }
  ```

**Answer: A, E**

- **B:** protected is not a valid way to encapsulate a field because any class in a package can access the field.
- **C:** No access modifer to age means it has default access i.e. all the members of the package can access it. This breaks encapsulation.
- **D:** If you make getAge and setAge private, you cannot call them from Employee class.

**Explanation**

This is a ambiguous question because it doesn't give all the information. It really depends on the business logic of the class and the whole application whether the accessor methods (and specially the setter) should be public or protected or even private. The field should be private.

Expect such questions in the exam.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/qveHUHJNZrU>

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
- [x] (B)  1 ,4, 2 ,3
- [ ] (C)  3, 1, 2, 4
- [ ] (D)  2, 1, 4, 3
- [ ] (E)  2, 3, 1, 4

**Answer: B**

**Explanation**

1. All static constants, variables, and blocks. Among themselves the order is the order in which they appear in the code. This step is actually a part of "class initialization" rather than "instance initialization". Class initialization happens only if the class is being used for the first time while being instantiated. For example, if you have invoked a static method of a class or accessed a static field of that class earlier in the code, you have already used the class and the JVM would have performed initialization of this class at that time. Thus, there wouldn't be any need to initialize the class if you instantiate an object of this class now. Further, if the class has a superclass, then the JVM performs this step for the superclass first (if the superclass hasn't been initialized already) and only after the superclass is initialized and static blocks are executed, does the JVM proceed with this class. This process is followed recursively up to the java.lang.Object class.

2. All non static constants, variables, and blocks. Among themselves the order is the order in which they appear in the code.

3. Constructor.

Just like the class initialization, instance initialization also happens for the superclass first. That is, if the class has a superclass, then the JVM takes steps 2 and 3 given above for the superclass first and only after the superclass's instance members are initialized, does the JVM proceed with this class. This process is also followed recursively up to the java.lang.Object class.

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
- [x] (D)  `import com.foo.* ;`
- [ ] (E)  `import com.foo.X.LOGICID ;`

**Answer: D**

- **B:** Bad syntax. Package import does not use static keyword.
- **C:** This static import, although syntactically correct, will not help here because Y is accessing class X in X.LOGICID.
- **D:** This is required because Y is accessing class X. static import of LOGICID is NOT required because Y is accessing LOGICID through X ( X.LOGICID). Had it been just System.out.println(LOGICID), only one import statement: import static com.foo.X.\*; would have worked.
- **E:** Bad Syntax. Syntax for importing static fields is:  import static \<package>.\<classname>.\*; or import static \<package>.\<classname>.\<fieldname>;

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

- [x] (A)  `import static java.lang.Integer.*;`
- [ ] (B)  `static import java.lang.System.out;`
- [ ] (C)  `static import Integer.MAX_VALUE;`
- [x] (D)  `import static java.lang.System.*;`
- [ ] (E)  `static import java.lang.System.*;`

**Answer: A, D**

- **D:** The code uses `out.println` instead of `System.out.println` . `out` is a static field in `java.lang.System` class. That is why you need to import the static fields of java.lang.System.

**Explanation**

The order of keywords for a static import must be " `import static ...` ".

You can either import all the static members using `import static java.lang.Integer.*` or one specific member using

```java
import static java.lang.Integer.MAX_VALUE;
```

You must specify the full package name of the class that you are importing (just like the regular import statement). So, `import static Integer.*;` is wrong.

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
- [x] (D)  It will throw an Error at runtime.
- [ ] (E)  None of the above.

**Answer: D**

**Explanation**

When the program is run, the JVM looks for a method named `main()` which takes an array of `Strings` as input and returns nothing (i.e. the return type is `void`).

But in this case, it doesn't find such a method ( the given `main()` method is returning `long`!) so it gives out the following message:

```java
Error: Main method must return a value of type void in class TestClass, please
define the main method as:
   public static void main(String[] args)
```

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
- [x] (B)  // 3 and // 4
- [ ] (C)  // 2 and // 4
- [ ] (D)  // 2 and // 3

**Answer: B**

**Explanation**

// 1 is valid because it is a valid code that declares a class.

// 2 is a valid declaration of a method named main. Although, it is not a correct declaration for the standard main method that can be used to execute the class, but it is a valid method nevertheless.

// 3 is invalid syntax. It can be written as either `double x=10; double y;`  or `double x=10, y;` Note that even though x is a double and 10 is an int, it is valid because 10 will automatically be converted to a double. The reverse would not be valid i.e. `int x = 10.0;` will be invalid.

You need a cast for that: `int x = (int) 10.0;`

//4 is invalid because println is not a class name. So you cannot create an array of it. `println` is a method. So it should be written as `System.out.println();`

//5 is a valid declaration of a for loop.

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

- [x] (A)  7
- [ ] (B)  8
- [ ] (C)  10
- [ ] (D)  11
- [ ] (E)  12
- [ ] (F)  It will not compile.

**Answer: A**

**Explanation**

Remember that whenever both the operands of a mathematical operator (such as / and \*) are integral types except long (i.e. byte, char, short, and int), the result is always the integer value that remains after truncating the fractional value. For example, 5/3 is 1.6666 but the result will be 1 after removing the fractional part. Observe that there is no "rounding off" here.

In the expression given in this question, `starting` , `firstValue` , and `secondValue` are of type `byte`, `short` , and `int` respectively. Thus, the above rule is applicable here. Therefore, starting/2 will result in 1, firstValue/2 will result in 2, firstValue/3 will result in 1, and secondValue/2 will result in 3. The expression will therefore be equivalent to: (int) ( 1 + 2 + 1 ) + 3

=> (int)(4) + 3

=> 7

Although not important for this question, you should remember that the type of the result will be `int` even if both the operands are of a type that is smaller than an `int`. Thus, the following will not compile -

```java
byte b1 = 1;
byte b2 = 2;
byte b = b1 + b2; //result is of type int, which cannot be assigned directly to a byte
```

You have to use a cast:

```java
byte b = (byte) (b1 + b2); //OK now
```

Similarly, when one of the operands is of type `long`, `float` , or `double` and the other operand is of a smaller size, the result will be a `long`, `float` , or `double` respectively.

## Question 27

`enthuware.ocajp.i.v8.2.2012` - select 1 option

Which of the following statement(s) is/are correct?

- [ ] (A)  Java supports multiple type inheritance as well as multiple state inheritance.
- [x] (B)  Java supports multiple type inheritance but not multiple state inheritance.
- [ ] (C)  Java does not support multiple type inheritance but supports multiple state inheritance.
- [ ] (D)  Java does not support multiple type or state inheritance.

**Answer: B**

**Explanation**

Java allows a class to implement multiple interfaces. An interface is a "type" and does not contain any state. This implies that Java supports multiple type inheritance.

A class contains state and extending a class means inheriting the state. Since Java does not allow a class to extend from multiple classes, it means that Java does not support multiple state inheritance.

This is an important concept and is explained in more detail here:

<https://docs.oracle.com/javase/tutorial/java/IandI/multipleinheritance.html>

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
- [x] (B)  `import com.enthu.* ;`
- [x] (C)  `package com.enthu.rad ;`
- [x] (D)  `import com.* ;`
- [x] (E)  `import java.io.* ;`
- [ ] (F)  It is not required to import `java.io.*` or import `java.io.IOException` because `java.io` package is imported

  automatically.

**Answer: B, C, D, E**

- **A:** Bad syntax. A package statement can never have a \*. It should specify the exact package name.
- **C:** Since there is no import statement available for `com.enthu.rad` package, you must put the given class in `com.enthu.rad` package so that it will be accessible. Classes of the same package are always available to each other.
- **F:** Since the code is using `IOException` , the `java.io` package (or just `java.io.IOException` class) must be imported. Only `java.lang` package is imported automatically.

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
- [x] (C)  Declarations (1) and (4) cannot occur in the same class definition.
- [ ] (D)  Declarations (2) and (3) cannot occur in the same class definition.
- [x] (E)  Declarations (1) and (2) cannot occur in the same class definition.

**Answer: C, E**

- **B:** A static method can refer to a static field.
- **C:** because method f() is static and a is not.
- **E:** variable names must be different.

**Explanation**

Local variables can have same name as member variables. The local variables will simply shadow the member variables with the same names.

Declaration (4) defines a static method that tries to access a variable named 'a' which is not locally declared. Since the method is static, this access will only be valid if variable 'a' is declared static within the class. Therefore declarations (1) and (4) cannot occur in the same definition.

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

- [x] (A)  111 333 333
- [ ] (B)  333 333 333
- [ ] (C)  java.lang.NumberFormatException
- [ ] (D)  java.lang.Exception
- [ ] (E)  Compilation fails.

**Answer: A**

**Explanation**

Observe that a new local variable named global is defined within a try block. It is accessible only within the try block. It also shadows the instance field of the same name global within the try block. It is this variable that is used in parseInt. Therefore, value is set to 333.

However, when you print global in parse method, the global defined in the try block is out of scope and the instance field named global is used. Therefore, it prints 111.

There is no exception because 333 can be parsed into an int. If you pass a string that cannot be parsed into an int to the parseInt method, it will throw a java.lang.NumberFormatException.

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
- [x] (C)  `import static x.y.SM.foo ;`
- [ ] (D)  `import static x.y.SM.foo();`
- [x] (E)  `import static x.y.SM.* ;`

**Answer: C, E**

- **A:** x.y.\* means all the classes in package x.y. Classes cannot be imported using "import static". You must do `import x.y.*` for importing class. Further, importing a class will not give you a direct access to the members of the class. You will need to do `SM.foo()` , if you import `SM`.
- **B:** x.y.SM means you are trying to import class SM that belongs to package x.y. A class cannot be imported statically.
- **C:** This is valid because this statement is importing the static member foo of class x.y.SM.
- **D:** Even though foo is a method, you cannot put () in the import statement.
- **E:** This is valid because this statement is importing all the static members of class x.y.SM.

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
- [x] (C)  public abstract class Car{

  public abstract int getDailyRate();

  public abstract void printDetails();

  }
- [ ] (D)  public abstract class Car{

  public abstract int getDailyRate();

  public abstract void printDetails(){

  // code for printing details goes here

  }

  }

**Answer: C**

- **A:** Since Car class does not know the details of SUV and MiniVan, you can't provide the code for them in this class. Therefore, you should make this method abstract.
- **B:** This is invalid because of the lack of abstract keyword on the methods. This will not compile and is, therefore, an obviously wrong answer.
- **C:** As per the given information, Car could be an abstract class with two methods. You need to make these two methods abstract so that concrete classes such as SUV and MiniVan will be forced to provide appropriate implementations of these methods.
- **D:** A method that has code cannot be abstract and vice-versa. This will not compile and is, therefore, an obviously wrong answer.

**Explanation**

The problem statement is very ambiguous and there are multiple valid implementations. You will need to draw clues from the options and select the best option by eliminating options that are obviously wrong. Expect such questions in the exam.

## Question 33

`enthuware.ocajp.i.v8.2.1107` - select 2 options

Which of the following are correct about "encapsulation"?

- [ ] (A)  Encapsulation is same as polymorphism.
- [x] (B)  It helps make sure that clients have no accidental dependence on the choice of representation
- [x] (C)  It helps avoiding name clashes as internal variables are not visible outside.
- [ ] (D)  Encapsulation makes sure that messages are sent to the right object at run time.
- [ ] (E)  Encapsulation helps you inherit the properties of another class.

**Answer: B, C**

- **D:** This is dynamic binding, an outcome of polymorphism.

**Explanation**

Encapsulation is the technique used to package the information in such a way as to hide what should be hidden, and make visible what is intended to be visible. In simple terms, encapsulation generally means making the data variables private and providing public accessors.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
