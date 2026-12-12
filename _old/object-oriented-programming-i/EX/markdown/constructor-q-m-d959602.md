# Constructor Q

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Constructor Q][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|--------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 12:51:31        |                    |                     |
| **Modification** | Oct 22, 2022 - 12:51:31        |                    |                     |
|                  |                                |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959602>
[o-link]: ../pdf/constructor-q-m-d959602.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/constructor-q-m-d959602.md>

---

**Enthuware OCA Java 8 practice: Constructors, Methods and Encapsulation** - 28 questions

> [!NOTE]
> Answers and explanations: [Constructor Sol](constructor-sol-m-d959602.md).

## Question 1

`enthuware.ocajp.i.v8.2.1355` - select 2 options

Given the following code, which of the constructors shown in the options can be added to class B without causing a compilation to fail?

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

- [ ] (A)  `B( ) { }`
- [ ] (B)  `B(int y ) { j = y; }`
- [ ] (C)  `B(int y ) { super(y*2 ); j = y; }`
- [ ] (D)  `B(int y ) { i = y; j = y*2; }`
- [ ] (E)  `B(int z ) { this(z, z); }`

## Question 2

`enthuware.ocajp.i.v8.2.1228` - select 1 option

What will be the result of attempting to compile and run the following class?

```java
public class InitTest{
   static String s1 = sM1("a");{
      s1 = sM1("b");
   }
   static{
      s1 = sM1("c");
   }
   public static void main(String args[]){
      InitTest it = new InitTest();
   }
   private static String sM1(String s){
      System.out.println(s);  return s;
   }
}
```

- [ ] (A)  The program will fail to compile.
- [ ] (B)  The program will compile without error and will print `a, c` and `b` in that order when run.
- [ ] (C)  The program will compile without error and will print `a, b` and `c` in that order when run.
- [ ] (D)  The program will compile without error and will print `c, a` and `b` in that order when run.
- [ ] (E)  The program will compile without error and will print `b, c` and `a` in that order when run.

## Question 3

`enthuware.ocajp.i.v8.2.1075` - select 1 option

Given the following source code, which of the lines that are commented out may be reinserted without introducing errors?

```java
abstract class Bang{
 //abstract void f();  //(0)
   final    void g(){}
 //final    void h(){} //(1)
   protected static int i;
   private int j;
}
final class BigBang extends Bang{
 //BigBang(int n) { m = n; } //(2)
   public static void main(String args[]){
      Bang mc = new BigBang();
   }
   void h(){}
 //void k(){ i++; } //(3)
 //void l(){ j++; } //(4)
   int m;
}
```

- [ ] (A)  `final void h( ) { } //(1)`
- [ ] (B)  `BigBang(int n) { m = n; }  //(2)`
- [ ] (C)  `void k( ) { i++; }   //(3)`
- [ ] (D)  `void l( ) { j++; }  //(4)`
- [ ] (E)  `abstract void f( ) ;  //(0)`

## Question 4

`enthuware.ocajp.i.v8.2.939` - select 1 option

Which of the following are true regarding overloading of a method?

- [ ] (A)  An overloading method must have a different parameter list and same return type as that of the overloaded method.
- [ ] (B)  If there is another method with the same name but with a different number of arguments in a class then that method

  can be called as overloaded.
- [ ] (C)  If there is another method with the same name and same number and type of arguments but with a different return

  type in a class then that method can be called as overloaded.
- [ ] (D)  An overloaded method means a method with the same name and same number and type of arguments exists in the

  super class and sub class.

## Question 5

`enthuware.ocajp.i.v8.2.1370` - select 1 option

What will the following code print when run?

```java
class Baap {
    public int h = 4;
    public int getH() {
        System.out.println("Baap " + h);
        return h;
    }
}
public class Beta extends Baap {
    public int h = 44;
    public int getH() {
        System.out.println("Beta " + h);
        return h;
    }
    public static void main(String[] args) {
        Baap b = new Beta();
        System.out.println(b.h + " " + b.getH());
        Beta bb = (Beta) b;
        System.out.println(bb.h + " " + bb.getH());
    }
}
```

- [ ] (A)

  ```java
  Beta 44
  4 44
  Baap 44
  44 44
  ```
- [ ] (B)

  ```java
  Baap 44
  4 44
  Beta 44
  44 44
  ```
- [ ] (C)

  ```java
  Beta 44
  4 44
  Beta 44
  4 44
  ```
- [ ] (D)

  ```java
  Beta 44
  4 44
  Beta 44
  44 44
  ```

## Question 6

`enthuware.ocajp.i.v8.2.990` - select 4 options

Consider the following classes...

```java
class Teacher{
      void teach(String student){
          /* lots of code */
      }
}
class Prof extends Teacher{
        //1
}
```

Which of the following methods can be inserted at line //1 ?

- [ ] (A)  `public void teach() throws Exception`
- [ ] (B)  `private void teach(int i) throws Exception`
- [ ] (C)  `protected void teach(String s)`
- [ ] (D)  `public final void teach(String s)`
- [ ] (E)  `public abstract void teach(String s)`

## Question 7

`enthuware.ocajp.i.v8.2.978` - select 2 options

Given the following definition of class, which member variables are accessible from OUTSIDE the package com.enthu.qb?

```java
package com.enthu.qb;
public class TestClass{
   int i;
   public int j;
   protected int k;
   private int l;
}
```

- [ ] (A)  Member variable i.
- [ ] (B)  Member variable j.
- [ ] (C)  Member variable k.
- [ ] (D)  Member variable k, but only for subclasses.
- [ ] (E)  Member variable l.

## Question 8

`enthuware.ocajp.i.v8.2.1275` - select 2 options

How can you declare 'i' so that it is not visible outside the package `test`.

```java
package test;
public class Test{
   XXX int i;
   /*  irrelevant code */
}
```

- [ ] (A)  private
- [ ] (B)  public
- [ ] (C)  protected
- [ ] (D)  No access modifier
- [ ] (E)  friend

## Question 9

`enthuware.ocajp.i.v8.2.1460` - select 1 option

Consider the following class...

```java
public class ParamTest {
  public static void printSum(int a, int b){
      System.out.println("In int "+(a+b));
  }
  public static void printSum(Integer a, Integer b){
      System.out.println("In Integer "+(a+b));
  }
  public static void printSum(double a, double b){
      System.out.println("In double "+(a+b));
  }
  public static void main(String[] args) {
      printSum(1, 2);
  }
}
```

What will be printed?

- [ ] (A)  In int 3
- [ ] (B)  In Integer 3
- [ ] (C)  In double 3.0
- [ ] (D)  In double 3
- [ ] (E)  It will not compile.

## Question 10

`enthuware.ocajp.i.v8.2.1349` - select 1 option

Given a class named Test, which of these would be valid definitions for a constructor for the class?

- [ ] (A)  `Test(Test b) { }`
- [ ] (B)  `Test Test( ) { }`
- [ ] (C)  `private final Test( ) { }`
- [ ] (D)  `void Test( ) { }`
- [ ] (E)  `public static void Test(String args[ ] ) { }`

## Question 11

`enthuware.ocajp.i.v8.2.863` - select 1 option

Consider the following code appearing in the same file:

```java
class Data {
    private int x = 0, y = 0;
    public Data(int x, int y){
        this.x = x; this.y = y;
    }
}
public class TestClass {
    public static void main(String[] args) throws Exception {
        Data d = new Data(1, 1);
        //add code here
    }
}
```

Which of the following options when applied individually will change the Data object currently referred to by the variable d to contain 2, 2 as values for its data fields?

- [ ] (A)  Add the following two statements :

  ```java
  d.x = 2;
  d.y = 2;
  ```
- [ ] (B)  Add the following statement:

  ```java
  d = new Data(2, 2);
  ```
- [ ] (C)  Add the following two statements:

  ```java
  d.x += 1;
  d.y += 1;
  ```
- [ ] (D)  Add the following method to Data class:

  ```java
  public void setValues(int x, int y){
    this.x.setInt(x);   this.y.setInt(y);
  }
  ```

  Then add the following statement:

  ```java
  d.setValues(2, 2);
  ```
- [ ] (E)  Add the following method to Data class:

  ```java
  public void setValues(int x, int y){
    this.x = x;   this.y = y;
  }
  ```

  Then add the following statement:

  ```java
  d.setValues(2, 2);
  ```

## Question 12

`enthuware.ocajp.i.v8.2.957` - select 1 option

What will the following program print?

```java
public class TestClass{
  static int someInt = 10;
  public static void changeIt(int a){
    a = 20;
  }
  public static void main(String[] args){
    changeIt(someInt);
    System.out.println(someInt);
  }
}
```

- [ ] (A)  10
- [ ] (B)  20
- [ ] (C)  It will not compile.
- [ ] (D)  It will throw an exception at runtime.
- [ ] (E)  None of the above.

## Question 13

`enthuware.ocajp.i.v8.2.1312` - select 1 option

Which of the following code fragments are valid method declarations?

- [ ] (A)  void method1{ }
- [ ] (B)  void method2( ) { }
- [ ] (C)  void method3(void){ }
- [ ] (D)  method4{ }
- [ ] (E)  method5(void){ }

## Question 14

`enthuware.ocajp.i.v8.2.831` - select 1 option

What will the following program print when run?

```java
public class ChangeTest {
    private int myValue = 0;
    public void showOne(int myValue){
        myValue = myValue;
        System.out.println(this.myValue);
    }
    public void showTwo(int myValue){
        this.myValue = myValue;
        System.out.println(this.myValue);
    }
    public static void main(String[] args) {
        ChangeTest ct = new ChangeTest();
        ct.showOne(100);
        ct.showTwo(200);
    }
}
```

- [ ] (A)  0 followed by 100.
- [ ] (B)  100 followed by 100.
- [ ] (C)  0 followed by 200.
- [ ] (D)  100 followed by 200.

## Question 15

`enthuware.ocajp.i.v8.2.832` - select 1 option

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
        ct.showOne(100);
        System.out.println(ct.myValue);
        ct.showTwo(200);
        System.out.println(ct.myValue);
    }
}
```

- [ ] (A)  0 followed by 100.
- [ ] (B)  100 followed by 100.
- [ ] (C)  0 followed by 200.
- [ ] (D)  100 followed by 200.

## Question 16

`enthuware.ocajp.i.v8.2.924` - select 1 option

Consider the following class...

```java
class TestClass{
    void probe(Integer x) { System.out.println("In Integer"); } //2
    void probe(Object x) { System.out.println("In Object"); } //3
    void probe(Long x) { System.out.println("In Long"); } //4
    public static void main(String[] args){
        String a = "hello";
        new TestClass().probe(a);
    }
}
```

What will be printed?

- [ ] (A)  In Integer
- [ ] (B)  In Object
- [ ] (C)  In Long
- [ ] (D)  It will not compile

## Question 17

`enthuware.ocajp.i.v8.2.1098` - select 1 option

What will be the result of attempting to compile the following program?

```java
public class TestClass{
   long l1;
   public void TestClass(long pLong) { l1 = pLong ; }  //(1)
   public static void main(String args[]){
      TestClass a, b ;
      a = new TestClass();  //(2)
      b = new TestClass(5);  //(3)
   }
}
```

- [ ] (A)  A compilation error will be encountered at (1), since constructors should not specify a return value.
- [ ] (B)  A compilation error will be encountered at (2), since the class does not have a default constructor.
- [ ] (C)  A compilation error will be encountered at (3).
- [ ] (D)  The program will compile correctly.
- [ ] (E)  It will not compile because parameter type of the constructor is different than the type of value passed to it.

## Question 18

`enthuware.ocajp.i.v8.2.1092` - select 1 option

What will the following class print when compiled and run?

```java
class Holder{
   int value = 1;
   Holder link;
   public Holder(int val){ this.value = val; }
   public static void main(String[] args){
final Holder a = new Holder(5);
Holder b = new Holder(10);
a.link = b;
b.link = setIt(a, b);
System.out.println(a.link.value+" "+b.link.value);
   }
   public static Holder setIt(final Holder x, final Holder y){
       x.link = y.link;
       return x;
   }
}
```

- [ ] (A)  It will not compile because 'a' is final.
- [ ] (B)  It will not compile because method setIt() cannot change x.link.
- [ ] (C)  It will print 5, 10.
- [ ] (D)  It will print 10, 10.
- [ ] (E)  It will throw an exception when run.

## Question 19

`enthuware.ocajp.i.v8.3.1486` - select 1 option

What will happen on running the following program?

```java
public class DatabaseWrapper
{
  static String url = "jdbc://derby://localhost:1527//mydb";
  static DatabaseWrapper getDatabase()
  {
     System.out.println("Getting DB");
     return null;
  }
  public static void main(String[ ] args)
  {
    System.out.println( getDatabase().url );
  }
}
```

- [ ] (A)  It will print `Getting DB` and `jdbc://derby://localhost:1527//mydb` without throwing an exception.
- [ ] (B)  It will throw a `NullpointerException` at Runtime.
- [ ] (C)  It will print `jdbc://derby://localhost:1527//mydb` but will NOT print `Getting DB` .
- [ ] (D)  It will print `Getting DB` and then throw a `NullPointerException` .
- [ ] (E)  It will print nothing.

## Question 20

`enthuware.ocajp.i.v8.2.1100` - select 2 options

Consider the following class:

```java
class TestClass{
    void probe(int... x) { System.out.println("In ..."); }  //1
    void probe(Integer x) { System.out.println("In Integer"); } //2
    void probe(long x) { System.out.println("In long"); } //3
    void probe(Long x) { System.out.println("In LONG"); } //4
    public static void main(String[] args){
        Integer a = 4; new TestClass().probe(a); //5
        int b = 4; new TestClass().probe(b); //6
    }
}
```

What will it print when compiled and run?

- [ ] (A)  In Integer and In long
- [ ] (B)  In ... and In LONG, if //2 and //3 are commented out.
- [ ] (C)  In Integer and In ..., if //4 is commented out.
- [ ] (D)  It will not compile, if //1, //2, and //3 are commented out.
- [ ] (E)  In LONG and In long, if //1 and //2 are commented out.

## Question 21

`enthuware.ocajp.i.v8.2.1343` - select 1 option

Consider the following class...

```java
class TestClass{
   int x;
   public static void main(String[] args){
      // lot of code.
   }
}
```

- [ ] (A)  By declaring x as static, main can access `this.x`
- [ ] (B)  By declaring x as public, main can access `this.x`
- [ ] (C)  By declaring x as protected, main can access `this.x`
- [ ] (D)  main cannot access `this.x` as it is declared now.
- [ ] (E)  By declaring x as private, main can access `this.x`

## Question 22

`enthuware.ocajp.i.v8.2.906` - select 1 option

Given:

```java
class Triangle{
    public int base;
    public int height;
    private final double ANGLE;
    public  void setAngle(double a){  ANGLE = a;  }
    public static void main(String[] args) {
        Triangle t = new Triangle();
        t.setAngle(90);
    }
}
```

Identify the correct statement(s).

- [ ] (A)  the value of `ANGLE` will not be set to `90` by the `setAngle` method.
- [ ] (B)  An exception will be thrown at run time.
- [ ] (C)  The code will work as expected setting the value of `ANGLE` to `90`.
- [ ] (D)  The code will not compile.

## Question 23

`enthuware.ocajp.i.v8.2.1373` - select 1 option

Complete the following code by filling the two blanks -

```java
class XXX{
    public void m() throws Exception{
        throw new Exception();
    }
}
class YYY extends XXX{
    public void m(){ }
    public static void main(String[] args) {
        ________  obj = new ______();
        obj.m();
    }
}
```

- [ ] (A)  XXX XXX
- [ ] (B)  XXX YYY
- [ ] (C)  YYY XXX
- [ ] (D)  YYY YYY

## Question 24

`enthuware.ocajp.i.v8.2.1483` - select 1 option

What should be placed in the two blanks so that the following code will compile without errors:

```java
class XXX{
    public void m() {
        throw new RuntimeException();
    }
}
class YYY extends XXX{
    public void m() throws Exception{
      throw new Exception();
    }
}
public class TestClass {
    public static void main(String[] args) {
        ______ obj = new ______();
        obj.m();
    }
}
```

- [ ] (A)  XXX and YYY
- [ ] (B)  XXX and XXX
- [ ] (C)  YYY and YYY
- [ ] (D)  YYY and XXX
- [ ] (E)  None of the options will make the code compile.

## Question 25

`enthuware.ocajp.i.v8.2.1406` - select 1 option

What will the following code print when run?

```java
public class Noobs {
    public void m(int a){
        System.out.println("In int ");
    }
    public void m(char c){
        System.out.println("In char ");
    }
    public static void main(String[] args) {
        Noobs n = new Noobs();
        int a = 'a';
        char c = 6;
        n.m(a);
        n.m(c);
    }
}
```

- [ ] (A)  In int

  In char
- [ ] (B)  In char

  In int
- [ ] (C)  In int

  In int
- [ ] (D)  In char

  In char
- [ ] (E)  It will not compile.

## Question 26

`enthuware.ocajp.i.v8.2.855` - select 1 option

What will be printed when the following code is compiled and run?

```java
public class LoadTest{
    public static void main(String[] args) throws Exception {
         LoadTest t = new LoadTest();
         int i = t.getLoad();
         double d = t.getLoad();
         System.out.println( i + d );
    }
    public int getLoad() {
        return 1;
    }
    public double getLoad(){
        return 3.0;
    }
}
```

- [ ] (A)  13.0
- [ ] (B)  4.0
- [ ] (C)  4
- [ ] (D)  The code will not compile.

## Question 27

`enthuware.ocajp.i.v8.2.1188` - select 1 option

What should be the return type of the following method?

```java
public RETURNTYPE methodX( byte by){
    double d = 10.0;
    return (long) by/d*3;
}
```

- [ ] (A)  int
- [ ] (B)  long
- [ ] (C)  double
- [ ] (D)  float
- [ ] (E)  byte

## Question 28

`enthuware.ocajp.i.v8.2.1494` - select 1 option

What will the following code print when compiled and run?

```java
interface Pow{
    static void wow(){
        System.out.println("In Pow.wow");
    }
}
abstract class Wow{
   static void wow(){
       System.out.println("In Wow.wow");
  }
}
public class Powwow extends Wow implements Pow {
    public static void main(String[] args) {
        Powwow f = new Powwow();
        f.wow();
    }
}
```

- [ ] (A)  `In Wow.wow`
- [ ] (B)  `In Pow.wow`
- [ ] (C)  It will print `In Pow.wow` if `f.wow()` is replaced with `((Pow)f).wow();`
- [ ] (D)  It will not compile.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
