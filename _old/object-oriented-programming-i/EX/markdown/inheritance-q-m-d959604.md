# Inheritance Q

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Inheritance Q][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|--------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 13:10:42        |                    |                     |
| **Modification** | Oct 22, 2022 - 13:10:42        |                    |                     |
|                  |                                |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959604>
[o-link]: ../pdf/inheritance-q-m-d959604.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/inheritance-q-m-d959604.md>

---

**Enthuware OCA Java 8 practice: Inheritance** - 31 questions

> [!NOTE]
> Answers and explanations: [Inheritance S](inheritance-s-m-d959604.md).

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
- [ ] (E)  It will print 20 and then 10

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
- [ ] (C)  8  Accelerate : SportsCar
- [ ] (D)  9  Accelerate : SportsCar
- [ ] (E)  None of the above.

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
- [ ] (B)  It will print `hello` .
- [ ] (C)  Compile time error at `//1`.
- [ ] (D)  Compile time error at `//2`.
- [ ] (E)  Compile time error at `//3`.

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
- [ ] (C)  `g.play();` at //1 and `s.play("cosco");` at //2
- [ ] (D)  `g.play();` at //1 and `s.play();` at //2
- [ ] (E)  `g.play("cosco");` at //1 and `s.play("cosco");` at //2

## Question 5

`enthuware.ocajp.i.v8.2.1150` - select 2 options

Which of the following are valid declarations inside an interface independent of each other?

- [ ] (A)  `void compute();`
- [ ] (B)  `public void compute();`
- [ ] (C)  `public final void compute();`
- [ ] (D)  `static void compute();`
- [ ] (E)  `protected void compute();`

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
- [ ] (B)  There is nothing wrong with the code.
- [ ] (C)  The code will work fine only if `VALUE` is removed from one of the interfaces.
- [ ] (D)  The code will work fine only if `m1()` is removed from one of the interfaces.
- [ ] (E)  None of the above.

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
- [ ] (C)  class java.lang.String

  class java.util.ArrayList
- [ ] (D)  class java.lang.Object

  class java.util.ArrayList
- [ ] (E)  class java.lang.Object

  class java.util.List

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
- [ ] (D)  30, 40
- [ ] (E)  20, 30
- [ ] (F)  Compilation error.

## Question 9

`enthuware.ocajp.i.v8.2.1056` - select 1 option

Which one of these is a proper definition of a class TestClass that cannot be sub-classed?

- [ ] (A)  `final class TestClass { }`
- [ ] (B)  `abstract class TestClass { }`
- [ ] (C)  `native class TestClass { }`
- [ ] (D)  `static class TestClass { }`
- [ ] (E)  `private class TestClass { }`

## Question 10

`enthuware.ocajp.i.v8.2.1019` - select 1 option

You are modeling a class hierarchy for living things. You have a class `LivingThing` which has an abstract method `reproduce()` .

Now, you want to have 2 concrete subclasses of `LivingThing` - `Plant` and `Animal` . Both do reproduce but the mechanisms are different. What would you do?

- [ ] (A)  Overload the `reproduce` method in Plant and Animal classes
- [ ] (B)  Overload the `reproduce` method in LivingThing class.
- [ ] (C)  Override the `reproduce` method in Plant and Animal classes
- [ ] (D)  Either overload or override `reproduce` in `Plant` and `Animal` classes, it depends on the preference of the designer.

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
- [ ] (B)  The code will print `40` if //2 and //3 are commented out.
- [ ] (C)  The code will not compile because of `//1`.
- [ ] (D)  The code will compile if the line marked `//2` is commented out.
- [ ] (E)  None of these.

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
- [ ] (I) None of them will cause any error.

## Question 13

`enthuware.ocajp.i.v8.2.1476` - select 2 options

Which of the following are valid declarations inside an interface independent of each other?

- [ ] (A)  `default void compute();`
- [ ] (B)  `public void compute();`
- [ ] (C)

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
- [ ] (C)  `MyIface i = c;`
- [ ] (D)  `c = (C) b;`
- [ ] (E)  `b = a;`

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
- [ ] (C)  `b1 = (B1) b;`
- [ ] (D)  `b2 = (B2) b1;`
- [ ] (E)  `b1 = (B) b1;`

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
- [ ] (B)  class B will not compile if line 2 is uncommented.
- [ ] (C)  class B will not compile if line 1 and 2 are both uncommented.
- [ ] (D)  Only the second option is correct.
- [ ] (E)  Only the third option is correct.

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
- [ ] (B)  There is nothing wrong with the code.
- [ ] (C)  The code will work fine only if VALUE is removed from T2 interface.
- [ ] (D)  The code will work fine only if m1() is removed from either T2 or T3.
- [ ] (E)  None of the above.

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
- [ ] (B)

  ```java
  interface I2 extends I1{
     void analyse();
  }
  ```
- [ ] (C)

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

- [ ] (A)  Change `doStuff` in `Amazing` to throw only `IllegalArgumentException` .
- [ ] (B)  Change `doStuff` in `Great` to throw `FileNotFoundException` and `IllegalArgumentException` .
- [ ] (C)  Change `doStuff` in `Amazing` to throw only `IOException` .
- [ ] (D)  Change `doStuff` in `Great` to throw only `IOException` instead of `FileNotFoundException` .
- [ ] (E)  Replace `g.doStuff()` to `((Amazing) g).doStuff()` .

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
- [ ] (C)  double, double
- [ ] (D)  double, int
- [ ] (E)  Nothing, they are simply not compatible.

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
- [ ] (C)  It will print `0 4`
- [ ] (D)  It will print `4 4`
- [ ] (E)  None of the above.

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

- [ ] (A)  You cannot access class A's `m1()` from class C for the same object ( i.e. `this`).
- [ ] (B)  You can access class B's `m1()` using `super.m1()` from `class C` .
- [ ] (C)  You can access `class A` 's `m1()` using `( (A) this ).m1()` from `class C` .
- [ ] (D)  You can access `class A` 's `m1()` using `super.super.m1()` from `class C` .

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
- [ ] (B)  `protected B getB(){ return new C(); }`
- [ ] (C)  `C getB(){ return new C(); }`
- [ ] (D)  `A getB(){ return new A(); }`

## Question 24

`enthuware.ocajp.i.v8.2.1143` - select 3 options

Which of the given statements are correct for a method that overrides the following method:

```java
public Set getSet(int a) {...}
```

Assume that Set is an interface and HashSet is a class that implements Set.

- [ ] (A)  Its return type must be declared as `Set`.
- [ ] (B)  It may return `HashSet` .

  (Assume that `HashSet` implements `Set`)
- [ ] (C)  It can declare any Exception in throws clause
- [ ] (D)  It can declare any RuntimeException in throws clause.
- [ ] (E)  It can be abstract.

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
- [ ] (B)  `System.out.println(f.getName());`
- [ ] (C)  `System.out.println(((Eagle)f).name);`
- [ ] (D)  `System.out.println(((Bird)f).getName());`
- [ ] (E)  `System.out.println(Eagle.name);`
- [ ] (F)  `System.out.println(Eagle.getName(f));`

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

- [ ] (A)  `class B {}`
- [ ] (B)  `class B extends A {}`
- [ ] (C)  `class B extends A {  B()  {  System.out.println("i = " + i); }  }`
- [ ] (D)  `class B { B() {} }`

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
- [ ] (E)  It will print 0 when TestClass is run.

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
- [ ] (D)  The code will not compile.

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

- [ ] (A)  It will not compile.
- [ ] (B)  It will throw an exception when run.
- [ ] (C)  f is a Flyer

  e is a Bird
- [ ] (D)  f is a Flyer
- [ ] (E)  e is a Bird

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
- [ ] (D)  Neither of the two approaches presented above will work.
- [ ] (E)  Nothing needs to be done. It will compile as it is.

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
- [ ] (E)  Compile time error at `//3`


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
