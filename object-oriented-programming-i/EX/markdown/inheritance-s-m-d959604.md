# Inheritance S

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Inheritance S][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|--------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 13:11:10        |                    |                     |
| **Modification** | Oct 22, 2022 - 13:11:10        |                    |                     |
|                  |                                |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959604>
[o-link]: ../pdf/inheritance-s-m-d959604.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/inheritance-s-m-d959604.md>

---

**Enthuware OCA Java 8 practice: Inheritance** - 31 questions

> [!NOTE]
> The same questions without the answers: [Inheritance Q](inheritance-q-m-d959604.md).

> [!TIP]
> The correct options are ticked. Notes on individual options follow the answer, then Enthuware's explanation.

## Question 1

`enthuware.ocajp.i.v8.2.1291` - select 1 option

What will be the result of attempting to compile and run class B?

```java
class A{
   final int fi = 10;
}
public class B extends A{
   int fi = 15;
   public static void main(String[] args){
       B b = new B();
       b.fi = 20;
       System.out.println(b.fi);
       System.out.println(  (  (A) b  ).fi  );
   }
}
```

- [ ] (A)  It will not compile.
- [ ] (B)  It will print 10 and then 10
- [ ] (C)  It will print 20 and then 20
- [ ] (D)  It will print 10 and then 20
- [x] (E)  It will print 20 and then 10

**Answer: E**

**Explanation**

Note that a final variable can be hidden. Here, although fi in A is final, it is hidden by fi of B. So `b.fi = 20;` is valid since B's fi is not final.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/br371lidQVc>

## Question 2

`enthuware.ocajp.i.v8.2.970` - select 1 option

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

What will be printed when SportsCar is run?

- [ ] (A)  8  Accelerate : Car
- [ ] (B)  9  Accelerate : Car
- [x] (C)  8  Accelerate : SportsCar
- [ ] (D)  9  Accelerate : SportsCar
- [ ] (E)  None of the above.

**Answer: C**

**Explanation**

The concept is : variables are hidden and methods are overridden.

Method to be executed depends on the class of the actual object the variable is referencing to. Here, c refers to object of class SportsCar so SportsCar's accelerate() is selected.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/MEBpM1d7FOw>

## Question 3

`enthuware.ocajp.i.v8.2.1086` - select 1 option

What will be the result of compiling and running the following code?

```java
class Base{
   public Object getValue(){ return new Object(); } //1
}
class Base2 extends Base{
   public String getValue(){ return "hello"; } //2
}
public class TestClass{
   public static void main(String[] args){
      Base b = new Base2();
      System.out.println(b.getValue()); //3
   }
}
```

- [ ] (A)  It will print the hash code of the object.
- [x] (B)  It will print `hello` .
- [ ] (C)  Compile time error at `//1`.
- [ ] (D)  Compile time error at `//2`.
- [ ] (E)  Compile time error at `//3`.

**Answer: B**

- **B:** Covariant returns are allowed since Java 1.5, which means that an overriding method can change the return type to a subclass of the return type declared in the overridden method. But remember than covarient returns does not apply to primitives.

**Explanation**

Observe that at run time `b` points to an object of class `Base2` . Further, `Base2` overrides `getValue()` . Therefore, `Base2` 's `getValue()` will be invoked and it will return `hello` .

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/ycQobqjyMG8>

## Question 4

`enthuware.ocajp.i.v8.2.996` - select 2 options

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

Which of the given options can be inserted at //1 and //2?

- [ ] (A)  It will not compile as it is.
- [ ] (B)  It will throw an `Exception` at runtime if it is run as it is.
- [x] (C)  `g.play();` at //1 and `s.play("cosco");` at //2
- [x] (D)  `g.play();` at //1 and `s.play();` at //2
- [ ] (E)  `g.play("cosco");` at //1 and `s.play("cosco");` at //2

**Answer: C, D**

- **A:** There is no problem with the existing code.
- **B:** `Soccer s = (Soccer) g;` is a valid because `g` does refer to an object of class `Soccer` at run time. So there will be no exception at run time.
- **C:** This is valid because `g` is of type `Game`, which has the no-args play method and `s` is of type `Soccer` , which has defined `play(String )` method.
- **D:** This is valid because `g` is of type `Game`, which has the no-args play method and `s` is of type `Soccer` , which inherits that method.
- **E:** `g.play("cosco")` is not valid because even though the object referred to by `g` is of class `Soccer` , the reference type of `g` is `Game`, which does not have `play(String )` method.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/EhaU2egTQmE>

## Question 5

`enthuware.ocajp.i.v8.2.1150` - select 2 options

Which of the following are valid declarations inside an interface independent of each other?

- [x] (A)  `void compute();`
- [x] (B)  `public void compute();`
- [ ] (C)  `public final void compute();`
- [ ] (D)  `static void compute();`
- [ ] (E)  `protected void compute();`

**Answer: A, B**

- **A:** All interface methods have to be public. No access control keyword in the method declaration also means public in an interface. (Note that the absence of access control keyword in the method declaration in a class means package protected.)
- **C:** final is not allowed.
- **D:** An interface can have a static method but the method must have a body in that case.
- **E:** All interface methods have to be public.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/2JgfBoZg4fc>

## Question 6

`enthuware.ocajp.i.v8.2.1072` - select 1 option

What, if anything, is wrong with the following code?

```java
//Filename: TestClass.java
class TestClass implements T1, T2{
   public void m1(){}
}
interface T1{
   int VALUE = 1;
   void m1();
}
interface T2{
   int VALUE = 2;
   void m1();
}
```

- [ ] (A)  `TestClass` cannot implement them both because it leads to ambiguity.
- [x] (B)  There is nothing wrong with the code.
- [ ] (C)  The code will work fine only if `VALUE` is removed from one of the interfaces.
- [ ] (D)  The code will work fine only if `m1()` is removed from one of the interfaces.
- [ ] (E)  None of the above.

**Answer: B**

**Explanation**

Having ambiguous fields or methods does not cause any problems by itself but referring to such fields/methods in an ambiguous way will cause a compile time error. So you cannot call : `System.out.println(VALUE);` because it will be ambiguous (there are two `VALUE` definitions). But the following lines are valid :

```java
TestClass tc = new TestClass();
System.out.println(( ( T1) tc).VALUE);
```

However, explicit cast is not required for calling the method m1() : `( ( T2) tc).m1();`

`tc.m1()` is also fine because even though `m1()` is declared in both the interfaces, the definition to both resolves unambiguously to only one `m1()`, which is defined in TestClass.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/wRodgtZ6ZSM>

## Question 7

`enthuware.ocajp.i.v8.2.1399` - select 1 option

What will the following code print when compiled and run?

```java
import java.util.*;
public class ClassnameTest {
    public static void main(String[] args) {
        List<String> list = new ArrayList<>();
        StringBuilder sb = new StringBuilder("mrx");
        String s = sb.toString();
        list.add(s);
        System.out.println(s.getClass());
        System.out.println(list.getClass());
    }
}
```

- [ ] (A)  class java.lang.String

  class java.util.List
- [ ] (B)  class java.lang.String

  class java.util.Collection
- [x] (C)  class java.lang.String

  class java.util.ArrayList
- [ ] (D)  class java.lang.Object

  class java.util.ArrayList
- [ ] (E)  class java.lang.Object

  class java.util.List

**Answer: C**

**Explanation**

The `getClass` method always returns the `Class` object for the actual object on which the method is called irrespective of the type of the reference. Since `s` refers to an object of class `String` , `s.getClass` returns `Class` object for `String`  and similarly `list.getClass` returns `Class` object for `ArrayList` .

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/ju7RWABS_9Q>

## Question 8

`enthuware.ocajp.i.v8.2.1320` - select 1 option

What will the following code print when compiled and run?

```java
class ABCD{
   int x = 10;
   static int y = 20;
}
class MNOP extends ABCD{
   int x = 30;
   static int y = 40;
}
public class TestClass {
   public static void main(String[] args) {
     System.out.println(new MNOP().x+", "+new MNOP().y);
   }
}
```

- [ ] (A)  10, 40
- [ ] (B)  30, 20
- [ ] (C)  10, 20
- [x] (D)  30, 40
- [ ] (E)  20, 30
- [ ] (F)  Compilation error.

**Answer: D**

**Explanation**

Access to static and instance fields and static methods depends on the class of reference variable and not the actual object to which the variable points to. Observe that this is opposite of what happens in the case of instance methods.  In case of instance methods the method of the actual class of the object is called.

Therefore, in case of `System.out.println(new MNOP().x);` the reference is of type MNOP and so MNOP's x will be accessed.

Had it been like this:

```java
ABCD a = new MNOP();
System.out.println(a.x);
System.out.println(a.y);
```

ABCD's x and y would have been accessed because a is of type ABCD even though the actual object is of type MNOP. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/5kY35dkMOqY>

## Question 9

`enthuware.ocajp.i.v8.2.1056` - select 1 option

Which one of these is a proper definition of a class TestClass that cannot be sub-classed?

- [x] (A)  `final class TestClass { }`
- [ ] (B)  `abstract class TestClass { }`
- [ ] (C)  `native class TestClass { }`
- [ ] (D)  `static class TestClass { }`
- [ ] (E)  `private class TestClass { }`

**Answer: A**

**Explanation**

A final class cannot be subclassed.

Although declaring a method static usually implies that it is also final, this is not true for classes. An inner class can be declared static and still be extended.

Note that for classes, final means it cannot be extended, while for methods, final means it cannot be overridden in a subclass.

The native keyword can only be used on methods, not on classes and or variables.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/szcD_GXyos0>

## Question 10

`enthuware.ocajp.i.v8.2.1019` - select 1 option

You are modeling a class hierarchy for living things. You have a class `LivingThing` which has an abstract method `reproduce()` .

Now, you want to have 2 concrete subclasses of `LivingThing` - `Plant` and `Animal` . Both do reproduce but the mechanisms are different. What would you do?

- [ ] (A)  Overload the `reproduce` method in Plant and Animal classes
- [ ] (B)  Overload the `reproduce` method in LivingThing class.
- [x] (C)  Override the `reproduce` method in Plant and Animal classes
- [ ] (D)  Either overload or override `reproduce` in `Plant` and `Animal` classes, it depends on the preference of the designer.

**Answer: C**

**Explanation**

This kind of scenario where the subclass HAS the behavior of the base class but implements it in a different way is called as overriding. Here, both `Plant` and `Animal` reproduce, so they have the behavior of the base class but they do it differently, so you have to override the base class method in their code. Inheritance is always involved in overriding. Overloading is quite different, when you want to do similar (not same) things but the inputs are different then you overload a method. For example, you may have two add methods:

`add(int i1, int i2)` and `add(ComplexNo c1, ComplexNo c2)`. Here both are doing similar things (that is why both are named as add) but inputs are different. Both are two entirely different methods and there is no inheritance involved. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/ZkBSQCHncOg>

## Question 11

`enthuware.ocajp.i.v8.2.1015` - select 1 option

Which statement regarding the following code is correct?

```java
class A{
   public int i = 10;
   private int j = 20;
}
class B extends A{
   private int i = 30; //1
   public int k = 40;
}
class C extends B{
}
public class TestClass{
   public static void main(String args[]){
      C c = new C();
      System.out.println(c.i); //2
      System.out.println(c.j); //3
      System.out.println(c.k);
   }
}
```

- [ ] (A)  The code will print `10` and `40` if //3 is commented out.
- [x] (B)  The code will print `40` if //2 and //3 are commented out.
- [ ] (C)  The code will not compile because of `//1`.
- [ ] (D)  The code will compile if the line marked `//2` is commented out.
- [ ] (E)  None of these.

**Answer: B**

- **D:** Just commenting out //2 is not enough. It will still fail compilation because of //3.

**Explanation**

You cannot access `c.i` because i is private in B. But you can access `( (A)c).i` because `i` is public in A. Remember that member variables are hidden and not overridden. So, B's i hides A's i and since B's i is private, you can't access A's i unless you cast the reference to A.

You cannot access `c.j` because `j` is private in A.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/pSR21iqtmfc>

## Question 12

`enthuware.ocajp.i.v8.2.1144` - select 1 option

Consider the following interface definition:

```java
public interface ConstTest{
public int A = 1; //1
int B = 1;          //2
static int C = 1;  //3
final int D = 1;  //4
public static int E = 1; //5
public final int F = 1;  //6
static final int G = 1;    //7
public static final int H = 1; //8
}
```

Which line(s) will cause a compilation error?

- [ ] (A)  1
- [ ] (B)  2
- [ ] (C)  3
- [ ] (D)  4
- [ ] (E)  5
- [ ] (F)  6
- [ ] (G)  7
- [ ] (H)  8
- [x] (I) None of them will cause any error.

**Answer: I**

- **I:** Any field in an interface is implicitly public, static, and final, whether these keywords are specified or not.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/wWN_SXWihR0>

## Question 13

`enthuware.ocajp.i.v8.2.1476` - select 2 options

Which of the following are valid declarations inside an interface independent of each other?

- [ ] (A)  `default void compute();`
- [x] (B)  `public void compute();`
- [x] (C)

  ```java
  static void compute(){
     System.out.println("computing...");
  }
  ```
- [ ] (D)  `static void compute();`
- [ ] (E)

  ```java
  default static void compute(){
     System.out.println("computing...");
  };
  ```

**Answer: B, C**

- **A:** When you mark a method in an interface as default, you are basically trying to provide a default implementation of that method so that any class that implements this interface doesn't necessarily have to provide its own implementation. Thus, a default method without a method body doesn't make sense. `default void compute(){ }` would be valid.
- **A:** Remember that default keyword can occur for a method only in an interface and NOT in an abstract class.
- **C:** This is a valid static method in an interface. Note that all members of an interface (i.e. fields as well as methods) are always public.
- **D:** An interface can have a static method but the method must have a body in that case because a static method cannot be abstract.
- **E:** An interface method cannot be default and static at the same time because a default method is always an instance method.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/SC6QWLSdrEo>

## Question 14

`enthuware.ocajp.i.v8.2.1149` - select 1 option

Given the following class definitions :

```java
interface MyIface{};
class A {};
class B extends A implements MyIface{};
class C implements MyIface{};
```

and the following object instantiations:

```java
A a = new A();
B b = new B();
C c = new C();
```

Which of the following assignments are legal at compile time?

- [ ] (A)  `b = c;`
- [ ] (B)  `c = b;`
- [x] (C)  `MyIface i = c;`
- [ ] (D)  `c = (C) b;`
- [ ] (E)  `b = a;`

**Answer: C**

- **A:** There is no relation between b and c.
- **B:** There is no relation between b and c.
- **C:** Because C implements MyIFace.
- **D:** Compiler can see that in no case can an object referred to by b can be of class c. So it is a compile time error.
- **E:** It will fail at compile time because a is of class A and can potentially refer to an object of class A, which cannot be assigned to b, which is a variable of class B. To make it compile, you have to put an explicit cast, which assures the compiler that a will point to an object of class B (or a subclass of B) at run time. Note that, in this case, an explicit cast can take it through the compiler but it will then fail at run time because a does not actually refer to an object of class B (or a subclass of B), so the JVM will throw a ClassCastException.

**Explanation**

The statements `c = b` and `b = c` are illegal, since neither of the classes C and B is a subclass of the other. Even though a cast is provided, the statement `c = (C) b` is illegal because the object referred to by b cannot ever be of type C. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/7L63uzhmY3E>

## Question 15

`enthuware.ocajp.i.v8.2.1250` - select 1 option

Which statements, when inserted in the code below, will cause an exception at run time?

```java
class B {}
class B1 extends B {}
class B2 extends B {}
public class ExtendsTest{
  public static void main(String args[]){
     B b = new B();
     B1 b1 = new B1();
     B2 b2 = new B2();
     // insert statement here
  }
}
```

- [ ] (A)  `b = b1;`
- [ ] (B)  `b2 = b;`
- [x] (C)  `b1 = (B1) b;`
- [ ] (D)  `b2 = (B2) b1;`
- [ ] (E)  `b1 = (B) b1;`

**Answer: C**

- **A:** There won't be a problem anytime because B1 is a B
- **B:** It fails at Compile time as an object referenced by b may not be a B2, so an explicit cast will be needed.
- **C:** It will pass at compile time but fail at run time as the actual object referenced by b is not a B1. By casting b to (B1), you are telling the compiler that the object referred to by b will be of class B1 at runtime. The compiler accepts that because it is possible for b to refer to an object of class B1 since B1 is-a B. However, at run time, b is pointing to an object of class B. B is not B1, so the JVM will throw a ClassCastException.
- **D:** It will not compile because b1 can never point to an object of class B2.
- **E:** This won't compile. By casting b1 to B, you are telling the compiler that b1 points to an object of class B. But you are then trying to assign this reference to b1, which is of class B1. Compiler will complain against this assignment because there is no guarantee that an object of class B will also be of class B1. To be able to assign an object of class B to a reference of class B1, you need to confirm to the compiler that the reference will actually point to an object of class B1. Therefore, another cast is needed. i.e. `b1 = (B1) (B) b1;`

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/Yv9lvuTp78s>

## Question 16

`enthuware.ocajp.i.v8.2.931` - select 2 options

Consider the following classes :

```java
class A{
    public static void sM1() {  System.out.println("In base static"); }
}
class B extends A{
Line 1 --> // public static void sM1() {  System.out.println("In sub static"); }
Line 2 --> // public  void sM1() {  System.out.println("In sub non-static"); }
}
```

Which of the following statements are true?

- [ ] (A)  class B will not compile if line 1 is uncommented.
- [x] (B)  class B will not compile if line 2 is uncommented.
- [x] (C)  class B will not compile if line 1 and 2 are both uncommented.
- [ ] (D)  Only the second option is correct.
- [ ] (E)  Only the third option is correct.

**Answer: B, C**

- **A:** static method sM1() can be shadowed by a static method sM1() in the subclass.
- **B:** static method cannot be overridden by a non-static method and vice versa

**Explanation**

Another concept (although not related to this question but about static methods) is that static methods are never overridden. They are hidden just like static or non-static fields. For example,

```java
class A{
  int i = 10;
  public static void m1(){  }
  public void m2() { }
}
class B extends A{
  int i = 20;
  public static void m1() {  }
  public void m2() { }
}
```

Here, UNLIKE m2, m1() of B does not override m1() of A, it just hides m1() of A, as proven by the following code:

```java
A a  = new B();
System.out.println(a.i)  //will print 10 instead of 20
a.m1();  //will call A's m1
a.m2();  //will call B's m2 as m2() is not static and so overrides A's m2()
```

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/y-72cTHB4d4>

## Question 17

`enthuware.ocajp.i.v8.2.900` - select 1 option

What, if anything, is wrong with the following code?

```java
interface T1{
}
interface T2{
   int VALUE = 10;
   void m1();
}
interface T3 extends T1, T2{
   public void m1();
   public void m1(int x);
}
```

- [ ] (A)  T3 cannot implement both T1 and T2 because it leads to ambiguity.
- [x] (B)  There is nothing wrong with the code.
- [ ] (C)  The code will work fine only if VALUE is removed from T2 interface.
- [ ] (D)  The code will work fine only if m1() is removed from either T2 or T3.
- [ ] (E)  None of the above.

**Answer: B**

**Explanation**

Having ambiguous fields or methods does not cause any problem by itself (except in the case of default methods) but referring to such fields or methods in an ambiguous way will cause a compile time error.

Having `m1()` in T3 is also fine because even though `m1()` is declared in `T2` as well as `T3` , the definition to both resolves unambiguously to only one `m1()`. Explicit cast is not required for calling the method `m1()` : `( ( T2) t).m1();` `m1(int x)` is valid because it is a totally independent method declared by `T3`.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/i8OJ71bbulU>

## Question 18

`enthuware.ocajp.i.v8.2.1231` - select 2 options

Given the following interface definition, which definitions are valid?

```java
interface I1{
   void setValue(String s);
   String getValue();
}
```

- [ ] (A)

  ```java
  class A extends I1{
     String s;
     void setValue(String val) { s = val; }
     String getValue() { return s; }
  }
  ```
- [x] (B)

  ```java
  interface I2 extends I1{
     void analyse();
  }
  ```
- [x] (C)

  ```java
  abstract class B implements I1{
     int getValue(int i) { return 0; }
  }
  ```
- [ ] (D)

  ```java
  interface I3 implements I1{
     void perform_work();
  }
  ```

**Answer: B, C**

- **A:** Classes do not `extend` interfaces, they implement interfaces.
- **D:** Interfaces do not `implement` anything, they can extend multiple interfaces.

**Explanation**

The `getValue(int i)` method of class B in option c, is different than the method defined in the interface because their parameters are different. Therefore, this class does not actually implement the method of the interface and that is why it needs to be declared abstract. Further, they have "default" access whereas the interface methods are always public. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/z-9SU7G1iDc>

## Question 19

`enthuware.ocajp.i.v8.2.839` - select 2 options

How can you fix the following code to make it compile:

```java
import java.io.*;
class Great {
    public void doStuff() throws FileNotFoundException{
    }
}
class Amazing extends Great {
  public void doStuff() throws IOException, IllegalArgumentException{
  }
}
public class TestClass {
    public static void main(String[] args) throws IOException{
        Great g = new Amazing();
        g.doStuff();
    }
}
```

Assume that changes suggested in a option are to be applied independent of other options.

- [x] (A)  Change `doStuff` in `Amazing` to throw only `IllegalArgumentException` .
- [ ] (B)  Change `doStuff` in `Great` to throw `FileNotFoundException` and `IllegalArgumentException` .
- [ ] (C)  Change `doStuff` in `Amazing` to throw only `IOException` .
- [x] (D)  Change `doStuff` in `Great` to throw only `IOException` instead of `FileNotFoundException` .
- [ ] (E)  Replace `g.doStuff()` to `((Amazing) g).doStuff()` .

**Answer: A, D**

- **A:** `IllegalArgumentException` extends from `RuntimeException` . So you don't have to worry about it at least at compile time. You may or may not declare it in the throws clause. The caller doesn't have to catch it anyway. The overriding method in the subclass is free to not throw any checked exception at all even if the overridden method throws a checked exception. No exception is a valid subset of exceptions thrown by the overridden method.

**Explanation**

The rule is that an overriding method cannot throw an exception that is a super class of the exception thrown by the overridden method.

Now, `FileNotFoundException` is a subclass of `IOException` . Therefore, Amazing's `doStuff()` cannot throw `IOException` if the base class's `doStuff` throws only `FileNotFoundException` .

Think of it this way:

```java
FileNotFoundException fne = new IOException(); // Will this work? No, because an IOException is NOT a
FileNotFoundException.
IOException ioe = new FileNotFoundException(); // Will this work? Yes, because a FileNotFoundException
is an IOException.
```

Therefore, overriding method must not throw an exception that cannot be assigned to a variable whose class is the class of the overridden method's exception.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/bpc8ljrglmg>

## Question 20

`enthuware.ocajp.i.v8.2.1154` - select 1 option

Consider the following code:

```java
class A{
 public XXX m1(int a){
   return a*10/4-30;
 }
}
class A2 extends A{
 public YYY m1(int a){
   return a*10/4.0;
 }
}
```

What can be substituted for XXX and YYY so that it can compile without any problems?

- [ ] (A)  int, int
- [ ] (B)  int, double
- [x] (C)  double, double
- [ ] (D)  double, int
- [ ] (E)  Nothing, they are simply not compatible.

**Answer: C**

- **A:** `a*10/4.0;` generates a double so, A2's m1() cannot return an int. (It will need a cast otherwise: `return (int)` (a\*10/4.0);)
- **B:** The return type should be same for overridden and overriding method.
- **C:** `a*10/4-30;` generates an int which can be returned as a double without any cast.
- **D:** The return type should be same for overridden and overriding method.

**Explanation**

Note that when a method returns objects (as opposed to primitives, like in this question), the principle of covariant returns applies. Meaning, the overriding method is allowed to return a subclass of the return type defined in the overridden method. Thus, if a base class's method is: `public A m();` then a subclass is free to override it with: `public A1 m();` if A1 extends A.

## Question 21

`enthuware.ocajp.i.v8.2.1337` - select 1 option

Consider the following code:

```java
class A{
   A() {  print();   }
   void print() { System.out.print("A "); }
}
class B extends A{
   int i =   4;
   public static void main(String[] args){
      A a = new B();
      a.print();
   }
   void print() { System.out.print(i+" "); }
}
```

What will be the output when class B is run ?

- [ ] (A)  It will print `A 4`
- [ ] (B)  It will print `A A`
- [x] (C)  It will print `0 4`
- [ ] (D)  It will print `4 4`
- [ ] (E)  None of the above.

**Answer: C**

**Explanation**

Note that method `print()` is overridden in class B. Due to polymorphism, the method to be executed is selected depending on the class of the actual object.

Here, when an object of class B is created, first B's default constructor (which is not visible in the code but is automatically provided by the compiler because B does not define any constructor explicitly) is called. The first line of this constructor is a call to super(), which invokes A's constructor. A's constructor in turn calls `print()` . Now, print is a non-private instance method and is therefore polymorphic, which means, the selection of the method to be executed depends on the class of actual object on which it is invoked. Here, since the class of actual object is B, B's `print` is selected instead of A's `print` . At this point of time, variable i has not been initialized (because we are still in the middle of initializing A), so its default value i.e. 0 is printed.

Finally, 4 is printed.

NOTE: Try this code after declaring `i` in class B as `final` and observe the output.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/r5JNrKkcc1c>

## Question 22

`enthuware.ocajp.i.v8.2.1222` - select 2 options

Consider the following class hierarchy

```java
class A{
   public void m1() {   }
}
class B extends A{
   public void m1() {   }
}
class C extends B{
   public void m1(){
      /*  //1
      ... lot of code.
      */
   }
}
```

- [x] (A)  You cannot access class A's `m1()` from class C for the same object ( i.e. `this`).
- [x] (B)  You can access class B's `m1()` using `super.m1()` from `class C` .
- [ ] (C)  You can access `class A` 's `m1()` using `( (A) this ).m1()` from `class C` .
- [ ] (D)  You can access `class A` 's `m1()` using `super.super.m1()` from `class C` .

**Answer: A, B**

- **C:** Note that selection of method to be executed depends upon the actual object class. So no matter what you do, in `class C` you can only access C's `m1()` even by casting this to B or A. So, this option will not work.

**Explanation**

`super.super` is an invalid construct. So, there is no way you can access `m1()` of A from C.

## Question 23

`enthuware.ocajp.i.v8.2.1145` - select 2 options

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

Which of the following methods can be inserted in class Y?

- [ ] (A)  `public C getB(){ return new B(); }`
- [x] (B)  `protected B getB(){ return new C(); }`
- [x] (C)  `C getB(){ return new C(); }`
- [ ] (D)  `A getB(){ return new A(); }`

**Answer: B, C**

- **A:** Its return type is specified as C, but it is actually returning an object of type B. Since B is NOT a C, this will not compile.
- **B:** Since C is-a B, this is valid. Also, an overriding method can be made less restrictive. protected is less restrictive than 'default' access.
- **C:** Covariant returns are allowed in Java 1.5, which means that an overriding method can change the return type of the overridden method to a subclass of the original return type. Here, C is a subclass of B. So this is valid.
- **D:** An overriding method cannot return a superclass object of the return type defined in the overridden method. A subclass is allowed in Java 1.5.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/Zvu4NPYFr-k>

## Question 24

`enthuware.ocajp.i.v8.2.1143` - select 3 options

Which of the given statements are correct for a method that overrides the following method:

```java
public Set getSet(int a) {...}
```

Assume that Set is an interface and HashSet is a class that implements Set.

- [ ] (A)  Its return type must be declared as `Set`.
- [x] (B)  It may return `HashSet` .

  (Assume that `HashSet` implements `Set`)
- [ ] (C)  It can declare any Exception in throws clause
- [x] (D)  It can declare any RuntimeException in throws clause.
- [x] (E)  It can be abstract.

**Answer: B, D, E**

- **A:** Return type may also be a subclass/subinterface. So it can also return `SortedSet, TreeSet, HashSet,` or any other class/interface that implements/extends a `Set`.
- **C:** Since the original (overridden) method does not have any throws clause, the overriding method cannot declare any checked exceptions.
- **D:** A method can throw any unchecked exception (that is, an exception that extends java.lang.RuntimeException or java.lang.Error) even without declaring it in its throws clause. The compiler doesn't check whether a given block of code throws such an exception and whether such an exception is properly handled. That is why such exceptions are called "unchecked" exceptions.
- **E:** Yes, you can make it abstract!! You would have to make the class as abstract as well though.

**Explanation**

To override a method in the subclass, the overriding method (i.e. the one in the subclass) MUST HAVE: .same name

.same return type in case of primitives (a subclass is allowed for classes, this is also known as covariant return types). .same type and order of parameters

.it may throw only those exceptions that are declared in the throws clause of the superclass's method or exceptions that are subclasses of the declared exceptions. It may also choose NOT to throw any exception.

The names of the parameter types do not matter. For example, void `methodX(int i)` is same as void `methodX(int k)`

## Question 25

`enthuware.ocajp.i.v8.2.910` - select 3 options

Consider the following code:

```java
interface Flyer{ String getName(); }
class Bird implements Flyer{
    public String name;
    public Bird(String name){
        this.name = name;
    }
    public String getName(){ return name; }
}
class Eagle extends Bird {
    public Eagle(String name){
        super(name);
    }
}
public class TestClass {
    public static void main(String[] args) throws Exception {
        Flyer f = new Eagle("American Bald Eagle");
        //PRINT NAME HERE
   }
}
```

Which of the following lines of code will print the name of the Eagle object?

- [ ] (A)  `System.out.println(f.name);`
- [x] (B)  `System.out.println(f.getName());`
- [x] (C)  `System.out.println(((Eagle)f).name);`
- [x] (D)  `System.out.println(((Bird)f).getName());`
- [ ] (E)  `System.out.println(Eagle.name);`
- [ ] (F)  `System.out.println(Eagle.getName(f));`

**Answer: B, C, D**

- **E:** name is not a static field in class Eagle.
- **F:** This option doesn't make any sense.

**Explanation**

While accessing a method or variable, the compiler will only allow you to access a method or variable that is visible through the class of the reference.

When you try to use `f.name` , the class of the reference f is `Flyer` and `Flyer` has no field named " `name`", thus, it will not compile. But when you cast f to `Bird` (or `Eagle` ), the compiler sees that the class `Bird` (or `Eagle` , because `Eagle` inherits from `Bird`) does have a field named " `name`" so `((Eagle)f).name or ((Bird)f).name` will work fine. `f.getName()` will work because `Flyer` does have a `getName()` method.

Yt thkt thfidbDSKdl i ithitihtt//tb /1hFj4 8U B0

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/1hFj4y8UqB0>

## Question 26

`enthuware.ocajp.i.v8.2.1208` - select 2 options

Given the following class definition:

```java
class A{
  protected int i;
  A(int i) {    this.i = i;    }
}
// 1 : Insert code here
```

Which of the following would be a valid class that can be inserted at //1 ?

- [x] (A)  `class B {}`
- [ ] (B)  `class B extends A {}`
- [ ] (C)  `class B extends A {  B()  {  System.out.println("i = " + i); }  }`
- [x] (D)  `class B { B() {} }`

**Answer: A, D**

- **B:** Since class B does not have any constructor, the compiler will try to insert the default constructor, which will look like this: B(){ super();  //Notice that it is trying to call the no args constructor of the super class, A. } Since A doesn't have any no-args constructor, the above code will fail to compile.
- **C:** It has the same problem as the one above.

**Explanation**

Notice that class A does not define a no-argument constructor. Also note that the class B does not define a constructor. Thus, class B relies on the default constructor B(). Class B's default constructor looks like this:

```java
B() {} //It is not public because class B is not public
```

However, Constructors implicitly (if an explicit call to the superclass's constructor is not present) call their superclass's constructor super(). So, class B's default constructor actually looks like this:

```java
 B(){
  super();
}
```

Now, since class A does not define a no-argument constructor the above code will not compile. However, class B would be correct if changed to:

```java
class B extends A{
  B(){
    super(1); // pass it any integer
  }
  // or
  B(int number){
    super(number);
  }
}
```

You could also add a no-argument constructor to class A and leave class B as is.

## Question 27

`enthuware.ocajp.i.v8.2.1403` - select 1 option

Given:

```java
//in file Movable.java
package p1;
public interface Movable {
  int location = 0;
  void move(int by);
  public void moveBack(int by);
}
//in file Donkey.java
package p2;
import p1.Movable;
public class Donkey implements Movable{
    int location = 200;
    public void move(int by) {
        location = location+by;
    }
    public void moveBack(int by) {
        location = location-by;
    }
}
//in file TestClass.java
package px;
import p1.Movable;
import p2.Donkey;
public class TestClass {
    public static void main(String[] args) {
        Movable m = new Donkey();
        m.move(10);
        m.moveBack(20);
        System.out.println(m.location);
    }
}
```

Identify the correct statement(s).

- [ ] (A)  Donkey.java will not compile.
- [ ] (B)  TestClass.java will not compile.
- [ ] (C)  Movable.java will not compile.
- [ ] (D)  It will print 190 when TestClass is run.
- [x] (E)  It will print 0 when TestClass is run.

**Answer: E**

**Explanation**

There is no problem with the code. All variables in an interface are implicitly public, static, and final. All methods in an interface are public. There is no need to define them so explicitly. Therefore, the `location` variable in `Movable` is public and static and the `move()` method is public.

Now, when you call `m.move(10)` and `m.moveBack(20)` , the instance member `location` of `Donkey` is updated to `190` ,y,`y`p

because  the reference m refers to a `Donkey` at run time and so `move` and `moveBack` methods of Donkey are invoked at runtime. However, when you print `m.location` , it is the `Movable` 's location (which is never updated) that is printed.

## Question 28

`enthuware.ocajp.i.v8.2.854` - select 1 option

What will be printed when the following code is compiled and run?

```java
class A {
    public int getCode(){ return 2;}
}
class AA extends A {
  public long getCode(){ return 3;}
}
public class TestClass {
    public static void main(String[] args) throws Exception {
         A a = new A();
        A aa = new AA();
        System.out.println(a.getCode()+" "+aa.getCode());
    }
    public int getCode() {
        return 1;
    }
}
```

- [ ] (A)  2 3
- [ ] (B)  2 2
- [ ] (C)  It will throw an exception at run time.
- [x] (D)  The code will not compile.

**Answer: D**

- **D:** Class AA is trying to override `getCode()` method of class A but its return type is incompatible with the A's `getCode` .
- **D:** When the return type of the overridden method (i.e. the method in the base/super class) is a primitive, the return type of the overriding method (i.e. the method in the sub class) must match the return type of the overridden method.
- **D:** In case of Objects, the base class method can have a covariant return type, which means, it can return either return the same class or a sub class object. For example, if base class method is: public A getA(){ ... } a subclass can override it with: `public AA getA(){ ... }` because AA is a subclass of A.

## Question 29

`enthuware.ocajp.i.v8.2.838` - select 1 option

Consider the following code:

```java
interface Flyer{ }
class Bird implements Flyer { }
class Eagle extends Bird { }
class Bat { }
public class TestClass {
    public static void main(String[] args) {
        Flyer f = new Eagle();
        Eagle e = new Eagle();
        Bat b = new Bat();
        if(f instanceof Flyer) System.out.println("f is a Flyer");
        if(e instanceof Bird) System.out.println("e is a Bird");
        if(b instanceof Bird) System.out.println("b is a Bird");
    }
}
```

What will be printed when the above code is compiled and run?

- [x] (A)  It will not compile.
- [ ] (B)  It will throw an exception when run.
- [ ] (C)  f is a Flyer

  e is a Bird
- [ ] (D)  f is a Flyer
- [ ] (E)  e is a Bird

**Answer: A**

- **A:** b points to an object of class Bat, which does not extend from Bird. Now, it is possible for b to point to an object of any subclass of Bat. However, it is not possible for that sub class to extend Bird (because a class can at most extend from only one class). Therefore, it is not possible for b to point to an object of a class that "is a" Bird. The compiler figures out this fact at compile time itself and so the code fails to compile.
- **C:** At run time, f points to an object of class Eagle. Now, Eagle extends Bird, which implements Flyer so f instanceof Flyer returns true.
- **C:** e points to an object of class Eagle. Eagle extends Bird. Therefore, e instanceof Bird will also return true.

**Explanation**

Note that there is no compilation issue with `b instanceof Flyer` because `Flyer` is an interface and it is possible for b to point to an object of a class that is a sub class of `Bat` and also implements `Flyer` . So the compiler doesn't complain. If you make `Bat` class as final, `b instanceof Flyer` will not compile because the compiler knows that it is not possible for b to point to an object of a class that implements `Flyer` .

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/csVLQh4zudk>

## Question 30

`enthuware.ocajp.i.v8.2.1493` - select 1 option

Consider the following code:

```java
interface Bar{
    void bar();
}
abstract class FooBase{
  public static void bar(){
     System.out.println("In static bar");
  }
}
public class Foo extends FooBase implements Bar {
}
```

What can be done to the above code so that it will compile without any error?

- [ ] (A)  Add this method in class Foo -

  ```java
  public void bar(){ };
  ```
- [ ] (B)  Make the bar method in Bar interface default like this -

  ```java
  default void bar() { }
  ```
- [ ] (C)  Either of the two approaches presented above will work.
- [x] (D)  Neither of the two approaches presented above will work.
- [ ] (E)  Nothing needs to be done. It will compile as it is.

**Answer: D**

**Explanation**

The problem with the code is that since `Foo` extends `FooBase` , `Foo` gets the static method `bar()` from `FooBase` in its scope and since `Foo` also says it implements `Bar` interface, it needs to have an instance method `bar()` with the same signature. This causes a conflict. A class cannot have two methods with the same signature in its scope where one is static and one is instance. Therefore, class `Foo` cannot be a subclass of `FooBase` and implement `Bar` at the same time. Making the bar method in `Bar` interface a default method will not help either.  Because even though class `Foo` will not need have a definition of the bar method in `Foo` class itself, it will inherit that method from the Bar interface and the same conflict will occur.

One way to fix the problem is to make the static `bar` method in class `FooBase` private. In this case, class `Foo` will not have this method in its scope and will therefore be free to implement an instance method with the same signature.

## Question 31

`enthuware.ocajp.i.v8.2.1037` - select 1 option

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

- [ ] (A)  `sub - MethodA` and `sub - MethodB`
- [ ] (B)  `base - MethodA` and `sub - MethodB`
- [ ] (C)  Compile time error at `//1`
- [ ] (D)  Compile time error at `//2`
- [x] (E)  Compile time error at `//3`

**Answer: E**

**Explanation**

The point to understand here is, `b` is declared to be a reference of class Base and `methodB()` is not defined in Base. So the compiler cannot accept the statement `b.methodB()` because it only verifies the validity of a call by looking at the declared class of the reference.

For example, the compiler is able to verify that `b.methodA()` is a valid call because class Base has method `methodA` . But it does not "bind" the call. Call binding is done at runtime by the jvm and the jvm looks for the actual class of object referenced by the variable before invoking the method.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
