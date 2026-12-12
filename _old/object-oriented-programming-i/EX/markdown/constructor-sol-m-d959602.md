# Constructor Sol

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Constructor Sol][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|----------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 12:51:58          |                    |                     |
| **Modification** | Oct 22, 2022 - 12:51:58          |                    |                     |
|                  |                                  |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959602>
[o-link]: ../pdf/constructor-sol-m-d959602.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/constructor-sol-m-d959602.md>

---

**Enthuware OCA Java 8 practice: Constructors, Methods and Encapsulation** - 28 questions

> [!NOTE]
> The same questions without the answers: [Constructor Q](constructor-q-m-d959602.md).

> [!TIP]
> The correct options are ticked. Notes on individual options follow the answer, then Enthuware's explanation.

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
- [x] (C)  `B(int y ) { super(y*2 ); j = y; }`
- [ ] (D)  `B(int y ) { i = y; j = y*2; }`
- [x] (E)  `B(int z ) { this(z, z); }`

**Answer: C, E**

**Explanation**

1. Remember that an instance of a class is also an instance of its parent class. Therefore, as a part of constructing an instance of a subclass, the JVM has to initialize those parts of the instance that are inherited from the super class as well. Further, the parts inherited from the super class need to be initialized first because the subclass may depend on them. Since it is the job of a constructor to initialize an instance, a constructor of the super class has to be invoked before the constructor of the subclass can proceed. The compiler ensures that at least one constructor of the super class is invoked if you do not explicitly call a super class's constructor by adding `super();` (i.e. a call to the no-args constructor) as the first line of the sub class constructor. It automatically adds this call IF and ONLY IF the subclass's constructor does not explicitly call any of the super class's constructor in the first line of its code.

Now, if the super class (which means class A in this question) does not have a no-args constructor, the call to `super();` will fail. Hence, choices `B( ) { }, B(int y ) { j = y; }` and `B(int y ) { i = y; j = y*2; }` are not valid because these constructors do not explicitly invoke the super class's construct and the compiler automatically inserts a call to `super()` in them but A does not have a no-args constructor.

Choice `B(int y ) { super(y*2 ); j = y; }` is valid because it explicitly calls `super( int )` , which is available in A. 2. Instead of calling a super class's constructor using `super(<args>)` , you can also call another constructor of the sub class in the first line (as given in choice `B(int z ) { this(z, z); }` ). The first line of this constructor is a call to `this(int,` `int)`, which causes `B(int, int)` to be invoked and B(int, int) calls `super(int)` . So the super class A is correctly instantiated before the sub class B begins initialization.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/gWfjxcrp4eY>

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
- [x] (B)  The program will compile without error and will print `a, c` and `b` in that order when run.
- [ ] (C)  The program will compile without error and will print `a, b` and `c` in that order when run.
- [ ] (D)  The program will compile without error and will print `c, a` and `b` in that order when run.
- [ ] (E)  The program will compile without error and will print `b, c` and `a` in that order when run.

**Answer: B**

**Explanation**

First, static statements/blocks are called IN THE ORDER they are defined. (Hence, a and c will be printed.) Next, instance initializer statements/blocks are called IN THE ORDER they are defined. Finally, the constructor is called. So, then it prints b.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/W5-P_BfyrOc>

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
- [x] (C)  `void k( ) { i++; }   //(3)`
- [ ] (D)  `void l( ) { j++; }  //(4)`
- [ ] (E)  `abstract void f( ) ;  //(0)`

**Answer: C**

- **A:** It will fail because BigBang will try to override a final method.
- **B:** It will fail since BigBang will no longer have a default constructor that is used in the main( ) method.
- **D:** It will fail since the method will try to access a private member 'j' of the superclass.
- **E:** If this line is inserted, then either the class BigBang will have to be declared abstract or it has to implement method f().

**Explanation**

Default constructor (having no arguments) is automatically created only if the class does not define any constructors. So as soon as //2 is inserted the default constructor will not be created.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/59XvkQHBMzU>

## Question 4

`enthuware.ocajp.i.v8.2.939` - select 1 option

Which of the following are true regarding overloading of a method?

- [ ] (A)  An overloading method must have a different parameter list and same return type as that of the overloaded method.
- [x] (B)  If there is another method with the same name but with a different number of arguments in a class then that method

  can be called as overloaded.
- [ ] (C)  If there is another method with the same name and same number and type of arguments but with a different return

  type in a class then that method can be called as overloaded.
- [ ] (D)  An overloaded method means a method with the same name and same number and type of arguments exists in the

  super class and sub class.

**Answer: B**

- **A:** There is no restriction on the return type. If the parameters are different then the methods are totally different (other than the name) so their return types can be anything.
- **C:** For overloading a method, the "signature" of the overloaded methods must be different. In simple terms, a method signature includes method name and the number and type of arguments that it takes. So if the parameter list of the two methods with the same name are different either in terms of number or in terms of the types of the parameters, then they are overloaded.
- **C:** For example: Method m1 is overloaded if you have two methods : `void m1(int k); and void m1(double d);` or if you have: void m1(int k); and void m1(int k, double d);
- **C:** Note that return type is not considered a part of the method signature.
- **D:** This is called overriding and not overloading.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/iHLkdHs4OSk>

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
- [x] (D)

  ```java
  Beta 44
  4 44
  Beta 44
  44 44
  ```

**Answer: D**

**Explanation**

Always remember: Instance methods are overridden and variables (and static methods) are hidden. Which instance method is invoked depends on the class of the actual object, while which field (and static method) is accessed depends on the class of the variable.

Here, `b` refers to an object of class `Beta` so `b.getH()` will always call the overridden (subclass's method). However, the type of reference of `b` is `Baap`. so `b.h` will always refer to `Baap`'s `h`.

Further, inside Beta's `getH()` , `Beta`'s `h` will be accessed instead of `Baap`'s `h` because you are accessing `this.h` ('`this`' is implicit) and the type of `this` is Beta.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/ZwqC9JHiAjA>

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

- [x] (A)  `public void teach() throws Exception`
- [x] (B)  `private void teach(int i) throws Exception`
- [x] (C)  `protected void teach(String s)`
- [x] (D)  `public final void teach(String s)`
- [ ] (E)  `public abstract void teach(String s)`

**Answer: A, B, C, D**

- **A:** It overloads the `teach()` method instead of overriding it.
- **B:** It overloads the `teach()` method instead of overriding it.
- **C:** This overrides Teacher's teach method. The overriding method can have more visibility. (It cannot have less. Here, it cannot be private.)
- **D:** Overriding method may be made final.
- **E:** This is wrong because class Prof has not been declared as abstract. Note that otherwise it is OK to override a method by an abstract method.

**Explanation**

Note that 'protected' is less restrictive than default 'no modifier'. So choice 3 is valid. "public abstract void teach(String s)" would have been valid if class Prof had been declared abstract.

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
- [x] (B)  Member variable j.
- [ ] (C)  Member variable k.
- [x] (D)  Member variable k, but only for subclasses.
- [ ] (E)  Member variable l.

**Answer: B, D**

- **A:** No modifier means package( or default access) and is only accessible inside the package.
- **B:** public things (classes, methods and fields) are accessible from anywhere.
- **C:** Only if the accessing class is a subclass of TestClass.
- **D:** protected things (methods and fields) can be accessed from within the package and from subclasses
- **E:** private things are accessible only from the class that has it.

**Explanation**

```java
public > protected > package (i.e. no modifier) > private
```

where `public` is least restrictive and `private` is most restrictive.

Remember:

`protected` is less restrictive than package access. So a method(or field) declared as protected will be accessible from a subclass even if the subclass is not in the same package.

The same is not true for package access.

A top level class can only have either `public` or no access modifier but a method or field can have all the four. Note that `static` , `final` , `native` and `synchronized` are not considered as access modifiers.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/U3YZziY2W6A>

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

- [x] (A)  private
- [ ] (B)  public
- [ ] (C)  protected
- [x] (D)  No access modifier
- [ ] (E)  friend

**Answer: A, D**

- **A:** Note that the question does not require that 'i' should be accessible from test package. So private is fine.
- **B:** Marking it public will make it accessible from all classes in all packages.
- **C:** It will make it available to a subclass even if the subclass is in a different package.
- **E:** There is no such modifier in Java.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/vHIm-oCTaWc>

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

- [x] (A)  In int 3
- [ ] (B)  In Integer 3
- [ ] (C)  In double 3.0
- [ ] (D)  In double 3
- [ ] (E)  It will not compile.

**Answer: A**

**Explanation**

The call to `printSum(1, 2)` will be bound to `printSum(int, int)` because 1 and 2 are ints, which are exact match to int, int.

Note that if `printSum(int, int)` method were not there in the code, `printSum(double, double)` would have been invoked instead of `printSum(Integer, Integer)` because widening is preferred over boxing/unboxing. We advise you to run this program and try out various combinations. The exam has questions on this pattern. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/-qCbQThU40M>

## Question 10

`enthuware.ocajp.i.v8.2.1349` - select 1 option

Given a class named Test, which of these would be valid definitions for a constructor for the class?

- [x] (A)  `Test(Test b) { }`
- [ ] (B)  `Test Test( ) { }`
- [ ] (C)  `private final Test( ) { }`
- [ ] (D)  `void Test( ) { }`
- [ ] (E)  `public static void Test(String args[ ] ) { }`

**Answer: A**

- **A:** The constructor can take the same type as a parameter.
- **B:** A constructor cannot return anything.
- **C:** A constructor cannot be final, static or abstract.
- **D:** A constructor cannot return anything. Not even void.
- **E:** A constructor cannot be final, static or abstract.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/RgYKmt9p40k>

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
- [x] (E)  Add the following method to Data class:

  ```java
  public void setValues(int x, int y){
    this.x = x;   this.y = y;
  }
  ```

  Then add the following statement:

  ```java
  d.setValues(2, 2);
  ```

**Answer: E**

- **A:** Note that x and y are private in class Data. Therefore, you cannot access these members from any other class.
- **B:** This will create a new Data object and will not change the original Data object referred to be d.
- **C:** Note that x and y are private in class Data. Therefore, you cannot access these members from any other class.
- **D:** x is primitive int.You cannot call any methods on a primitive. so this.x.setInt(...) or this.y.setInt(...) don't make any sense.
- **E:** This is a good example of encapsulation where the data members of Data class are private and there is a method in Data class to manipulate its data. Compare this approach to making x and y as public and letting other classes directly modify the values.

**Explanation**

p

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/O7_RjuYCyfY>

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

- [x] (A)  10
- [ ] (B)  20
- [ ] (C)  It will not compile.
- [ ] (D)  It will throw an exception at runtime.
- [ ] (E)  None of the above.

**Answer: A**

**Explanation**

In case of primitives such as an int, it is the value of the primitive that is passed. For example, in this question, when you pass `someInt` to `changeIt` method, you are actually passing the value `10` to the method, which is then assigned to method variable ' `a`'. In the method, you assign `20` to '`a`'. However, this does not change the value contained in `someInt` . `someInt` still contains `10`. Therefore, `10` is printed.

Theoretically, java supports Pass by Value for everything ( i.e. primitives as well as Objects). . Primitives are always passed by value.

. Object "references" are passed by value. So it looks like the object is passed by reference but actually it is the value of the reference that is passed.

An  example:

```java
        Object o1 = new Object(); //Let us say, the object is stored at memory location 15000.
        //Since o1 actually stores the address of the memory location where the object is stored, it
contains 15000.
```

Now, when you call someMethod(o1); the value 15000 is passed to the method.

Inside the method someMethod():

```java
        someMethod( Object localVar) {
            /*localVar now contains 15000, which means it also points to the same memory location
where the object is stored.
            Therefore, when you call a method on localVar, it will be executed on the same object.
            However, when you change the value of localVar itself, for example if you do localVar=null,
            it then starts pointing to a different memory location. But the original variable o1 still
            contains 15000 so it still points to the same object. */
        }
```

If you need even more detailed explanation, please check <http://www.javaranch.com/campfire/StoryPassBy.jsp> You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/SnrS00wN2L0>

## Question 13

`enthuware.ocajp.i.v8.2.1312` - select 1 option

Which of the following code fragments are valid method declarations?

- [ ] (A)  void method1{ }
- [x] (B)  void method2( ) { }
- [ ] (C)  void method3(void){ }
- [ ] (D)  method4{ }
- [ ] (E)  method5(void){ }

**Answer: B**

- **A:** It does not have () after method1.
- **C:** The keyword void is not a valid type for a parameter.
- **D:** Methods must specify a return type and '( )'. If the method does not want to return a value, it should specify void.
- **E:** If the method does not take any parameter, it should have empty brackets instead of void.

**Explanation**

A valid method declaration MUST specify a return type, all other things are optional.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/Tzq1W7H51SQ>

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
- [x] (C)  0 followed by 200.
- [ ] (D)  100 followed by 200.

**Answer: C**

**Explanation**

There are a couple of important concepts in this question:

1. Within an instance method, you can access the current object of the same class using '`this`'. Therefore, when you access `this.myValue` , you are accessing the instance member `myValue` of the `ChangeTest` instance. 2. Within the `showOne()` method, there are two variables accessible with the same name myValue. If you declare a local variable (or a method parameter) with the same name as the instance field name, the local variable "shadows" the member field. One is the method parameter and another is the member field of ChangeTest object. Ideally, you should be able to access the member field in the method directly by using the name of the member (in this example, `myValue` ). However, because of shadowing, when you use myValue, it refers to the local variable instead of the instance field. Therefore, when you do : `myValue = myValue;` you are actually assigning the value contained in method parameter myValue to itself. You are not changing the member field myValue. Hence, when you do

`System.out.println(this.myValue);` in the next line, it prints 0.

Now, in `showTwo()` , you are assigning the value contained in `myValue` (i.e. 200) to `this.myValue` , which is the instance member.  Therefore, in the next line, when you print `this.myValue` , it prints 200.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/NtVE1QU3Oto>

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
- [x] (C)  0 followed by 200.
- [ ] (D)  100 followed by 200.

**Answer: C**

**Explanation**

There are a couple of important concepts in this question:

1. Within an instance method, you can access the current object of the same class using '`this`'. Therefore, when you access `this.myValue` , you are accessing the instance member `myValue` of the `ChangeTest` instance. 2. If you declare a local variable (or a method parameter) with the same name as the instance field name, the local variable "shadows" the member field. Ideally, you should be able to access the member field in the method directly by using the name of the member (in this example, `myValue` ). However, because of shadowing, when you use `myValue` , it refers to the local variable instead of the instance field.

Within the `showOne()` method, there are two variables accessible with the same name `myValue` . One is the method parameter and another is the member field of `ChangeTest` object. Ideally, you should be able to access the member field in the method directly by using the name `myValue` but in this case, the method parameter shadows the member field because it has the same name. So when you use `myValue` , you are actually using the method parameter instead of the member field. Therefore, when you do : `myValue = myValue;` you are actually assigning the value contained in method parameter myValue to itself. You are not changing the member field `myValue` . Hence, when you do `System.out.println(ct);` in the next line, it prints `0`.

Now, in `showTwo()` , you are assigning the value contained in `myValue` (i.e. `200`) to `this.myValue` , which is the instance member.  Therefore, in the next line, when you print ct.myValue, it prints `200`.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/jFbWUHJebLQ>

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
- [x] (B)  In Object
- [ ] (C)  In Long
- [ ] (D)  It will not compile

**Answer: B**

**Explanation**

Here, we have three overloaded probe methods but there is no probe method that takes a String parameter. The only one that is able to accept a String is the one that takes Object as a parameter. So that method will be called. A String cannot be assigned to a variable of class Integer or Long variable, but it can be assigned to a variable of class Object.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/LAi3Hinm1BA>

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
- [x] (C)  A compilation error will be encountered at (3).
- [ ] (D)  The program will compile correctly.
- [ ] (E)  It will not compile because parameter type of the constructor is different than the type of value passed to it.

**Answer: C**

- **A:** But it becomes a valid method if you give a return type.
- **B:** The class has an implicit default constructor since the class doesn't have any constructor defined.
- **C:** Because (1) is a method and not a constructor. So there is no constructor that take a parameter.
- **E:** If (1) was a valid constructor 'int' would be promoted to long at the time of passing.

**Explanation**

The declaration at `(1)` declares a method, not a constructor because it has a return value. The method happens to have the same name as the class, but that is ok.

The class has an implicit default constructor since the class contains no constructor declarations. This allows the instantiation at `(2)` to work.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/V-kVbD1e7MY>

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
- [x] (E)  It will throw an exception when run.

**Answer: E**

- **A:** 'a' is final is true, but that only means that a will keep pointing to the same object for the entire life of the program. The object's internal fields, however, can change.
- **B:** Since x and y are final, the method cannot change x and y to point to some other object but it can change the objects' internal fields.
- **E:** When method setIt() executes, x.link = y.link, x.link becomes null because y.link is null so a.link.value throws NullPointerException.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/5whaqkZGa4I>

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

- [x] (A)  It will print `Getting DB` and `jdbc://derby://localhost:1527//mydb` without throwing an exception.
- [ ] (B)  It will throw a `NullpointerException` at Runtime.
- [ ] (C)  It will print `jdbc://derby://localhost:1527//mydb` but will NOT print `Getting DB` .
- [ ] (D)  It will print `Getting DB` and then throw a `NullPointerException` .
- [ ] (E)  It will print nothing.

**Answer: A**

**Explanation**

Note the method signature. It returns a reference to an object of class `DatabaseWrapper` . Thus, `getDatabase().url` means we are accessing `url` field of the object returned by the method. Now, since the class of the object returned by the method is DatabaseWrapper and the field `url` is a static field of the class, the compiler creates the instruction for the JVM to access this field directly using the class reference instead of the object reference returned by the method at runtime. Thus, the JVM does not need to depend on the actual object returned by the method at run time to access `url`. So even if the method returns null at run time, it doesn't matter because the JVM doesn't even access the reference returned by the method.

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

- [x] (A)  In Integer and In long
- [ ] (B)  In ... and In LONG, if //2 and //3 are commented out.
- [ ] (C)  In Integer and In ..., if //4 is commented out.
- [x] (D)  It will not compile, if //1, //2, and //3 are commented out.
- [ ] (E)  In LONG and In long, if //1 and //2 are commented out.

**Answer: A, D**

**Explanation**

To answer this type of questions, you need to know the following rules:

1. The compiler always tries to choose the most specific method available with least number of modifications to the arguments.

2. Java designers have decided that old code should work exactly as it used to work before boxing-unboxing functionality became available.

3. Widening is preferred to boxing/unboxing (because of rule 2), which in turn, is preferred over var-args. Thus,

1.

`probe(Integer)` will be bound to `probe(Integer)` (exact match). If that is not available, it will be bound to `probe(long)` , and then with `probe(int...)` in that order of preference.

`probe(long)` is preferred over `probe(int...)` because unboxing an Integer gives an int and in pre 1.5 code `probe(long)` is compatible with an int (Rule 2).

It is never bound to `probe(Long )` because `Integer` and `Long` are different object types and there is no IS-A relation between them. (This holds true for any two wrapper classes).

It could, however, be bound to `probe(Object )` (if it existed), because `Integer` IS-A `Object` . 2.

`probe(int)` is bound to `probe(long)` (because of Rule 2) , then to `probe(Integer )` because boxing an `int` qives you an `Integer` , which matches exactly to `probe(Integer)` , and then to `probe(int...)` .

It is never bound to `probe(Long )` because int is not compatible with `Long`.

We advise you to run this program and try out various combinations. The exam has questions on this pattern but they are not this tough. If you have a basic understanding, you should be ok.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/Ztd_TucXgzg>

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
- [x] (D)  main cannot access `this.x` as it is declared now.
- [ ] (E)  By declaring x as private, main can access `this.x`

**Answer: D**

- **D:** Because main() is a static method. It does not have 'this'!

**Explanation**

It is not possible to access x from main without making it static. Because main is a static method and only static members are accessible from static methods. There is no 'this' available in main so none of the this.x are valid.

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
- [x] (D)  The code will not compile.

**Answer: D**

**Explanation**

The given code has two problems:

1. If you declare a field to be `final` , it must be explicitly initialized by the time the creation of an object of the class is complete. So you can either initialize it immediately:

```java
private final double ANGLE = 0;
```

or you can initialize it in the constructor or an instance block.

2. Since `ANGLE` is `final` , you can't change its value once it is set. Therefore the `setAngle` method will also not compile. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/PmDT1EUYrPA>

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
- [x] (D)  YYY YYY

**Answer: D**

**Explanation**

This question is based on two concepts -

1. The overriding method may choose to have no `throws` clause even if the overridden method has a `throws` clause. Thus, the method m in YYY is valid.

2. Whether a call needs to be wrapped in a try/catch or whether the enclosing method requires a throws clause depends on the class of the reference and not the class of the actual object. This is because it is the compiler that checks whether a call needs to have exception handling and the compiler knows only about the declared class of a variable. It doesn't know about the actual object referred to by that variable (which is known only to JVM at run time).

Here, if you define `obj` of type `XXX`, the call `obj.m()` will have to be wrapped into a try/catch because `main()` doesn't have a throws clause. But if you define `obj` of class `YYY`, there is no need of try catch because `YYY's` `m()` does not throw an exception.

Now, if the declared class of `obj` is `YYY`, you cannot assign it an object of class `XXX` because `XXX` is a superclass of `YYY`. So the only option left is to do:

```java
YYY obj = new YYY();
```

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
- [x] (E)  None of the options will make the code compile.

**Answer: E**

- **E:** Remember that an overriding method can only throw a subset of checked exceptions declared in the throws clause of the overridden method. Here, method m in XXX does not declare any checked exception in its throws clause, therefore, method m in YYY cannot declare any checked exception in its throws clause either. Class YYY will, therefore, not compile.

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

- [x] (A)  In int

  In char
- [ ] (B)  In char

  In int
- [ ] (C)  In int

  In int
- [ ] (D)  In char

  In char
- [ ] (E)  It will not compile.

**Answer: A**

**Explanation**

It looks confusing but it is a simple question. Remember that whenever two methods are applicable for a method call, the one that is most specific to the argument is chosen.

In case of `m(a), a` is an int, which cannot be passed as a char (because an int cannot fit into a char). Therefore, only `m(int)` is applicable.

In case of `m(c), c` is a char, which can be passed as an int as well as a char. Therefore, both the methods are applicable. However, `m(char)` is most specific therefore that is chosen over `m(int)` .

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
- [x] (D)  The code will not compile.

**Answer: D**

- **D:** You cannot have more than one method in a class with the same signature. Method signature includes method name and the argument list but does not include return type. Therefore, the two `getLoad()` methods have the same signature and will not compile.
- **D:** This shows that method overloading cannot be done on the basis of the return types.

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
- [x] (C)  double
- [ ] (D)  float
- [ ] (E)  byte

**Answer: C**

**Explanation**

Note that the cast (long) applies to ' `by`' not to the whole expression.

```java
( (long) by ) / d * 3;
```

Now, division operation on long gives you a `double` . So the return type should be `double` . You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/51inq8AYPl8>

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

- [x] (A)  `In Wow.wow`
- [ ] (B)  `In Pow.wow`
- [ ] (C)  It will print `In Pow.wow` if `f.wow()` is replaced with `((Pow)f).wow();`
- [ ] (D)  It will not compile.

**Answer: A**

- **A:** Observe that `f` is reference variable of type `Powwow` . Since `Powwow` extends `Wow`, `Powwow` inherits the static method `wow()` from `Wow`. Java allows a static method of a class to be invoked using a reference variable and so `f.wow()` invoke's `Wow`'s `wow()` .
- **A:** Static methods of a interface are not inherited in the same way by an implementing class. Therefore, the static method `wow()` defined in the interface `Pow`, cannot be accessed through a reference variable. It can only be accessed using the name of the interface i.e. using `Pow.wow()` .
- **C:** It will not compile if you make this change because it is illegal to invoke a static method of an interface using a reference variable. If you want to invoke a static method of an interface, you need to use the name of the interface. For example, Pow.wow();
- **C:** You can use a reference variable to invoke a static method of a class or super class though. So this is valid: `((Wow)f).wow();` even though it is not a good practice to use a reference to invoke a static method.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/v5wAQCqxqtY>


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
