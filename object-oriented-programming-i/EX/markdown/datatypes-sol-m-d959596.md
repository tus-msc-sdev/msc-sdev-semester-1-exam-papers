# DataTypes Sol

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] DataTypes Sol][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|--------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 09:09:01        |                    |                     |
| **Modification** | Oct 22, 2022 - 09:09:01        |                    |                     |
|                  |                                |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959596>
[o-link]: ../pdf/datatypes-sol-m-d959596.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/datatypes-sol-m-d959596.md>

---

**Enthuware OCA Java 8 practice: Data Types** - 36 questions

> [!NOTE]
> The same questions without the answers: [DataTypes Q](datatypes-q-m-d959596.md).

> [!TIP]
> The correct options are ticked. Notes on individual options follow the answer, then Enthuware's explanation.

## Question 1

`enthuware.ocajp.i.v8.2.917` - select 1 option

Given:

```java
public class Square {
    private double side = 0;  // LINE 2
    public static void main(String[] args) {   // LINE 4
        Square sq = new Square();  // LINE 5
        side = 10;  // LINE 6
   }
}
```

What can be done to make this code compile and run?

- [ ] (A)  replace // LINE 2 with:

  ```java
  private int side = 0;
  ```
- [ ] (B)  replace // LINE 2 with:

  ```java
  public int side = 0;
  ```
- [ ] (C)  replace // LINE 5 with:

  ```java
  double sq = new Square();
  ```
- [x] (D)  replace // LINE 6 with:

  ```java
  sq.side = 10;
  ```

**Answer: D**

- **D:** `side` is not a "global variable" that you can access directly (Note that Java doesn't have the concept of a global variable). `side` is an instance field in `Square` class, which means, only objects of Square class will have this field. Therefore, you need to specify which Square object's `side` you are trying to access. You are doing that here by using the reference `sq` that points to an instance of Square class.
- **D:** Remember that private members of a class are accessible from the same class. The main method is within Square class and that is why you can access the side field of Square class from this method.
- **D:** An integer can be assigned to a double without a cast but not vice versa.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/1ftxOKxpzRM>

## Question 2

`enthuware.ocajp.i.v8.2.1189` - select 4 options

Which of the following statements are acceptable?

- [x] (A)

  ```java
  Object o = new java.io.File("a.txt");
  ```

  (Assume that `java.io.File` is a valid class with a constructor that takes a String.)
- [x] (B)  `Boolean bool = false;`
- [x] (C)  `char ch = 10;`
- [ ] (D)

  ```java
  Thread t = new Runnable();
  ```

  (Assume that Runnable is a valid interface.)
- [x] (E)

  ```java
  Runnable r = new Thread();
  ```

  (Assume that Thread is a class that implements Runnable interface)

**Answer: A, B, C, E**

- **A:** This is valid because every object in Java is an Object.
- **B:** bool is a variable of type Boolean and not of a primitive type boolean however this is still valid because Java performs auto-boxing (and unboxing) for primitives and their wrapper types which allows false to be automatically be boxed into a Boolean false object.
- **C:** Because 10 can fit into a char.
- **D:** Since Runnable is an interface, it cannot be instantiated like this. But you can do : Runnable r = new Runnable(){ public void run(){ } };
- **E:** Since Thread implements Runnable, this is a valid assignment.

## Question 3

`enthuware.ocajp.i.v8.2.835` - select 2 options

Which of the following can be valid declarations of an integer variable?

- [ ] (A)  `global int x = 10;`
- [x] (B)  `final int x = 10;`
- [ ] (C)  `public Int x = 10;`
- [ ] (D)  `Int x = 10;`
- [x] (E)  `static int x = 10;`

**Answer: B, E**

- **A:** global is an invalid modifier. There is nothing like global in java. The closest you can get is static.
- **C:** Int with a capital I is invalid.
- **D:** Int with a capital I is invalid.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/OrW2g-kPUW8>

## Question 4

`enthuware.ocajp.i.v8.2.982` - select 4 options

Given the following class, which of the given blocks can be inserted at line 1 without errors?

```java
public class InitClass{
       private static int loop = 15 ;
       static final int INTERVAL = 10 ;
       boolean flag ;
       //line 1
}
```

- [x] (A)  `static {System.out.println("Static"); }`
- [x] (B)  `static { loop = 1; }`
- [x] (C)  `static { loop += INTERVAL; }`
- [ ] (D)  `static { INTERVAL = 10; }`
- [x] (E)  `{ flag = true; loop = 0; }`

**Answer: A, B, C, E**

- **D:** `INTERVAL` is final and so it can never be changed after it is given a value.
- **E:** `flag` is not static and so it can be accessed only from a non-static block. `loop` is static so can be accessed from any block.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/rSURs6cReBc>

## Question 5

`enthuware.ocajp.i.v8.2.1062` - select 1 option

The following code snippet will print 4.

```java
int i1 = 1, i2 = 2, i3 = 3;
int i4 = i1 + (i2=i3 );
System.out.println(i4);
```

- [x] (A)  True
- [ ] (B)  False

**Answer: A**

**Explanation**

First the value of i1 is evaluated (i.e. 1). Now, `i2` is assigned the value of `i3` i.e. `i2` becomes `3`. Finally `i4` gets 1 +3 i.e. 4. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/z95srkImW60>

## Question 6

`enthuware.ocajp.i.v8.2.1421` - select 1 option

What will the following code print when compiled and run?

```java
public class Discounter {
    static double percent; //1
    int offset = 10, base= 50; //2
    public static double calc(double value) {
        int coupon, offset, base; //3
        if(percent <10){ //4
            coupon = 15;
            offset = 20;
            base = 10;
        }
        return coupon*offset*base*value/100; //5
    }
    public static void main(String[] args) {
        System.out.println(calc(100));
    }
}
```

- [ ] (A)  3000
- [ ] (B)  3000.0
- [ ] (C)  compilation error at //3
- [ ] (D)  compilation error at //4
- [x] (E)  compilation error at //5
- [ ] (F)  Exception at run time.

**Answer: E**

**Explanation**

Remember that static and instance variables are automatically assigned a value even if you don't initialize them explicitly but local variables must be initialized explicitly before they are used.

Now, observe that the `calc` method declares local variables `coupon, offset,` and `base` but does not assign them a value. Even though at run time, we know that since `percent` is 0 and is thus < 10, a value will be assigned to these variables, the compiler doesn't know this because the compiler doesn't take values of "variables" into consideration while determining the flow of control. It only considers the values of compile time constants. Therefore, as far as the compiler is concerned, `coupon, offset,` and `base` may remain uninitialized before they are used.

Having uninitialized variables itself is not a problem. So there is no compilation error at //3. However, using them before they are initialized is a problem and therefore the compiler flags an error at //5.

Had percent been defined as final ( `static final double percent = 0;` ), the code would work and print `3000.0` . You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/otbcOmaq1vk>

## Question 7

`enthuware.ocajp.i.v8.2.1104` - select 3 options

Consider the following lines of code:

```java
Integer i = new Integer(42);
Long ln = new Long(42);
Double d = new Double(42.0);
```

Which of the following options are valid code fragments?

- [ ] (A)  `i == ln;`
- [ ] (B)  `ln == d;`
- [x] (C)  `i.equals(d);`
- [x] (D)  `d.equals(ln);`
- [x] (E)  `ln.equals(42);`

**Answer: C, D, E**

- **A:** This will fail at compile time
- **B:** This will fail at compile time
- **E:** Due to auto-boxing int 42 is converted into an Integer object containing 42. So this is valid. It will return false though because ln is a Long and 42 is boxed into an Integer.

**Explanation**

The concept to understand here is as follows -

If the compiler can figure out that something can NEVER happen, then it flags an error. In this question, the compiler knows that ln, i or d can never point to the same object in any case because they are references to different classes of objects that have no relation ( superclass/subclass ) between themselves.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/nf2dAkzAqXs>

## Question 8

`enthuware.ocajp.i.v8.2.1242` - select 1 option

Given:

```java
public class TestClass{
     public static void main(String[] args){
     int i = Integer.parseInt(args[1]);
     System.out.println(args[i]);
   }
}
```

What will happen when you compile and run the above program using the following command line:

```java
java TestClass 1 2
```

- [ ] (A)  It will print `1`
- [ ] (B)  It will print `2`
- [ ] (C)  It will print some junk value.
- [x] (D)  It will throw `ArrayIndexOutOfBoundsException`.
- [ ] (E)  It will throw `NumberFormatException`

**Answer: D**

- **E:** Note: `NumberFormatException` extends `IllegalArgumentException` , which in turn extends `RuntimeException` .

**Explanation**

1. Arrays are indexed from 0.

2. In java, the name of the class is not the first element of args.

So, when the command line is : `java TestClass 1 2` , `args[0]` is 1 and `args[1]` is 2.

When you try to access `args[2]` , It will throw an `ArrayIndexOutOfBoundsException` because the array length is only 2 so `args[2]` is out of bounds.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/O0ZSgxGtB0Q>

## Question 9

`enthuware.ocajp.i.v8.2.985` - select 3 options

Which of the following declarations are valid?

- [ ] (A)  `float f1 = 1.0;`
- [ ] (B)  `float f = 43e1;`
- [x] (C)  `float f = -1;`
- [x] (D)  `float f = 0x0123;`
- [x] (E)  `float f = 4;`

**Answer: C, D, E**

- **A:** 1.0 is a double.
- **B:** 43e1 is a double.

**Explanation**

Although the values in the option 1 and 2 are compile time constants and the values i.e. 1.0 and 43e1 can fit into a float, implicit narrowing does not happen because implicit narrowing is permitted only among byte, char, short, and int. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/I2uli6KsiaQ>

## Question 10

`enthuware.ocajp.i.v8.2.890` - select 1 option

Given:

```java
class Square {
    private double side = 0;
    String color;
    public Square(double length){
        this.side = length;
    }
    public double getSide() {  return side;    }
    public void setSide(double side) {  this.side = side;   }
}
public class TestClass {
    public static void main(String[] args) throws Exception {
        Square mysq = new Square(10);
        mysq.color = "red";
        //set mysq's side to 20
    }
}
```

Which of the following statements will set the side of Square object referred by mysq to 20?

- [ ] (A)  `mysq.side = 20;`
- [ ] (B)  `mysq = new Square(20);`
- [x] (C)  `mysq.setSide(20);`
- [ ] (D)  `side = 20;`
- [ ] (E)  `Square.mysq.side = 20;`

**Answer: C**

- **A:** Since side is a private variable, you cannot access it from outside Square class.
- **B:** This will create a new Square object.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/IMpj5SSOIVY>

## Question 11

`enthuware.ocajp.i.v8.2.1332` - select 1 option

What happens when you try to compile and run the following program?

```java
public class CastTest{
   public static void main(String args[ ] ){
      byte b = -128 ;
      int i = b ;
      b = (byte) i;
      System.out.println(i+" "+b);
   }
}
```

- [ ] (A)  The compiler will refuse to compile it because i and b are of different types cannot be assigned to each other.
- [x] (B)  The program will compile and will print -128 and -128 when run .
- [ ] (C)  The compiler will refuse to compile it because -128 is outside the legal range of values for a byte.
- [ ] (D)  The program will compile and will print 128 and -128 when run .
- [ ] (E)  The program will compile and will print 255 and -128 when run .

**Answer: B**

- **B:** A byte can ALWAYS be assigned to an int.
- **C:** Range of byte is -128 to 127

**Explanation**

`byte` and `int` both hold signed values. So when `b` is assigned to `i`, the sign is preserved. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/-BmXWN71tw0>

## Question 12

`enthuware.ocajp.i.v8.2.1319` - select 1 option

Given the following code snippet:

```java
int rate = 10;
int t = 5;
XXX amount = 1000.0;
for(int i=0; i<t; i++){
   amount = amount*(1 - rate/100);
}
```

What can XXX be?

- [ ] (A)  int
- [ ] (B)  long
- [x] (C)  only double
- [ ] (D)  double or float
- [ ] (E)  float

**Answer: C**

**Explanation**

There is no need for analyzing the whole code. `XXX amount = 1000.0;` will be valid only if XXX is double. Note that the options do not include wrapper classes. Otherwise, Double is also valid because of auto boxing. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/5SargDzqK6w>

## Question 13

`enthuware.ocajp.i.v8.2.1379` - select 1 option

Identify correct statement(s) about the following code:

```java
int value = 1,000,000; //1
switch(value){
    case 1_000_000 : System.out.println("A million 1"); //2
        break;
    case 1000000 : System.out.println("A million 2"); //3
        break;
}
```

- [ ] (A)  It will print `A million 1` when compiled and run.
- [ ] (B)  It will print `A million 2` when compiled and run.
- [ ] (C)  Compilation fails only at line //1
- [ ] (D)  Compilation fails only at line //2
- [ ] (E)  Compilation fails only at line //3
- [x] (F)  Compilation fails at line //1 and //3

**Answer: F**

**Explanation**

1. You may use underscores (but not commas) to format a number for better code readability. So //1 is invalid. 2. Adding underscores doesn't actually change the number. The compiler ignores the underscores. So 1_000_000 and 1000000 are actually same and you cannot have two case blocks with the same value. Therefore, the second case at //3 is invalid.

You may use underscore for all kinds of numbers including long, double, float, binary, as well as hex.  For example, the following are all valid numbers -

```java
int hex = 0xCAFE_BABE;
float f = 9898_7878.333_333f;
int bin = 0b1111_0000_1100_1100;
```

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/B9Lhdqq5yY4>

## Question 14

`enthuware.ocajp.i.v8.2.921` - select 1 option

Consider the following code:

```java
class MyClass { }
public class TestClass{
   MyClass getMyClassObject(){
      MyClass mc = new MyClass(); //1
         return mc; //2
   }
   public static void main(String[] args){
      TestClass tc = new TestClass(); //3
      MyClass x = tc.getMyClassObject(); //4
      System.out.println("got myclass object"); //5
      x = new MyClass(); //6
      System.out.println("done"); //7
   }
}
```

After what line the MyClass object created at line 1 will be eligible for garbage collection?

- [ ] (A)  2
- [ ] (B)  5
- [x] (C)  6
- [ ] (D)  7
- [ ] (E)  Never till the program ends.

**Answer: C**

- **C:** At line 6, x starts pointing to a new MyClassObject and no reference to the original MyClass object is left.

**Explanation**

The official exam objectives now explicitly mention Garbage collection. All you need to know is: 1. An object can be made eligible for garbage collection by making sure there are no references pointing to that object. 2. You cannot directly invoke the garbage collector. You can suggest the JVM to perform garbage collection by calling System.gc();

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/8KhChKzBmjM>

## Question 15

`enthuware.ocajp.i.v8.2.1272` - select 1 option

Which of these are NOT legal declarations within a class?

- [ ] (A)  `static int sa ;`
- [ ] (B)  `final Object[ ] objArr = { null } ;`
- [x] (C)  `abstract int t ;`
- [ ] (D)  `abstract void format( ) ;`
- [ ] (E)  `final static private double PI = 3.14159265358979323846 ;`

**Answer: C**

- **B:** Declares and defines an array of Objects of length 1.
- **C:** Variables can't be declared as abstract or native.

**Explanation**

`static` and `final` are valid modifiers for both member field and method declarations within a class. `transient` and `volatile` modifiers are only valid for member field declarations.

`abstract` and `native` are only valid for member methods.

Note: a class declaration can have only `final` , `abstract` and `public` as modifiers, unless it is a nested class, in which case, it can be declared `private` or  `protected` as well.

Within a method, a local variable may be declared as `final` .

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/9f3yrOEiVPM>

## Question 16

`enthuware.ocajp.i.v8.2.1118` - select 2 options

Which of the changes given in options can be done (independent of each other) to let the following code compile and run without errors when its `generateReport` method is called?

```java
class SomeClass{
   String s1 = "green mile";   // 0
   public void generateReport( int n ){
      String local;   // 1
      if( n > 0 ) local = "good";   //2
      System.out.println( s1+" = " + local );   //3
   }
}
```

- [x] (A)  Insert after line 2 : `else local = "bad";`
- [ ] (B)  Insert after line 2 : `if(n <= 0) local = "bad";`
- [x] (C)  Move line 1 and place it after line 0.
- [ ] (D)  change line 1 to : `final String local = "rocky";`
- [ ] (E)  The program already is without any errors.

**Answer: A, C**

- **D:** Making it final will not let //2 compile as it would then try to modify a final variable.

**Explanation**

The problem is that `local` is declared inside a method is therefore local to that method. It is called a local variable (also known as automatic variable) and it cannot be used before initialized. Further, it will not be initialized unless you initialize it explicitly because local variables are not initialized by the JVM on its own. The compiler spots the usage of such uninitialized variables and ends with an error message.

1. Making it a member variable (choice "Move line 1 and place it after line 0.") will initialize it to `null`. 2. Putting an else part (choice "Insert after line 2 : `else local = "bad";` ") will ensure that it is initialized to either ' `good`' or '`bad`'. So this also works.

Choice "Insert after line 2 : `if(n <= 0) local = "bad";`" doesn't work because the second `'if'` will actually be another statement and is not considered as a part of first `'if'`. So, compiler doesn't realize that ' `local` ' will be initialized even though it does get initialized.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/MwVJBI2VV4Q>

## Question 17

`enthuware.ocajp.i.v8.2.2017` - select 1 option

What will the following code print?

```java
public class TestClass{
  static char ch;
  static float f;
  static boolean bool;
  public static void main(String[] args){
    System.out.print(f);
    System.out.print(" ");
    System.out.print(ch);
    System.out.print(" ");
    System.out.print(bool);
}
}
```

- [x] (A)  `0.0   false`
- [ ] (B)  `0.0f   false`
- [ ] (C)  `0.0 0 false`
- [ ] (D)  `0.0   true`
- [ ] (E)  `0.0f   true`
- [ ] (F)  `0.0f 0 true`

**Answer: A**

**Explanation**

This question tests you on two aspects -

1. the default values that are given to variables of various primitive types. You should remember that all numeric types, including char, get the value of `0` (or `0.0` for `float` and `double` ) and `boolean` gets the value of `false` . 2. how the value is printed by `System.out.print` method - `java.lang.System` class has a public static variable named `out`, which is of class `java.io.PrintStream` .  The `PrintStream` class has multiple `print/println` methods for printing out primitive values as well as objects.

For `byte, short,` and `int`, these print/println methods simply print the integer value as it is. For `char`, the print/println methods translate the character into one or more bytes according to the platform's default character encoding. That is why while printing a char value of 0, a blank space is printed instead of 0 (even though the char's integral value is 0).

For `long, float,` and `double` values, these print/println methods use the respective primitive wrapper class's `toString` method to get the `String` representation of that primitive. For example, to print the value of a float variable `f`, it internally calls `Float.toString(f)` . Now, this method doesn't append an `"f"` at the end of a float value. That is why a float value of `0.0` is printed as `0.0` and not `0.0f`.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/R-k5RJLBJ84>

## Question 18

`enthuware.ocajp.i.v8.2.1378` - select 1 option

What will the following code print?

```java
public class TestClass {
    public static void main(String[] args) {
        int x = 1____3;   //1
        long y = 1_3;     //2
        float z = 3.234_567f; //3
        System.out.println(x+" "+y+" "+z);
    }
}
```

- [ ] (A)  Compilation error at //1
- [ ] (B)  Compilation error at //2
- [ ] (C)  Compilation error at //3
- [ ] (D)  Compilation error at //1 and //3
- [ ] (E)  `10003 103 3.234567`
- [x] (F)  `13 13 3.234567`

**Answer: F**

- **F:** The number at //1 and //2 are actually the same. Although confusing, it is legal to have multiple underscores between two digits.

**Explanation**

You may use underscore for all kinds of numbers including long, double, float, binary, as well as hex.  For example, the following are all valid numbers -

```java
int hex = 0xCAFE_BABE;
float f = 9898_7878.333_333f;
int bin = 0b1111_0000_1100_1100;
```

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/6btWGuPBAjA>

## Question 19

`enthuware.ocajp.i.v8.2.920` - select 1 option

Which is the earliest line in the following code after which the object created on line // 1 can be garbage collected, assuming no compiler optimizations are done?

```java
public class NewClass{
   private Object o;
   void doSomething(Object s){  o = s;   }
   public static void main(String args[]){
      Object obj = new Object(); // 1
      NewClass tc = new NewClass(); //2
      tc.doSomething(obj); //3
      obj = new Object();    //4
      obj = null;    //5
      tc.doSomething(obj); //6
   }
}
```

- [ ] (A)  Line 1
- [ ] (B)  Line 2
- [ ] (C)  Line 3
- [ ] (D)  Line 4
- [ ] (E)  Line 5
- [x] (F)  Line 6

**Answer: F**

- **F:** Before this line the object is being pointed to by at least one variable.

**Explanation**

The official exam objectives now explicitly mention Garbage collection.  All you need to know is: 1. An object can be made eligible for garbage collection by making sure there are no references pointing to that object. 2. You cannot directly invoke the garbage collector. You can suggest the JVM to perform garbage collection by calling

```java
System.gc();
```

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/7gk8WK4zskA>

## Question 20

`enthuware.ocajp.i.v8.2.922` - select 1 option

In the following code, after which statement (earliest), the object originally held in s, may be garbage collected ?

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
10      s = null;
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

- [ ] (A)  It will not be Garbage Collected till the end of the program.
- [ ] (B)  Line 5
- [x] (C)  Line 6
- [ ] (D)  Line 7
- [ ] (E)  Line 10

**Answer: C**

**Explanation**

In this case, since there is only one reference to Student object, as soon as it is set to null, the object held by the reference is eligible for GC, here it is done at line 6.

Note that although an object is created at line 7 with same parameters, it is a different object and it will be eligible for GC after line 10.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/t-JRkpwc1Kc>

## Question 21

`enthuware.ocajp.i.v8.2.923` - select 1 option

Given the following code:

```java
class M { }
class N{
   private M m = new M();
   public void makeItNull(M pM){
      pM = null;
   }
   public void makeThisNull(){
      makeItNull(m);
   }
   public static void main(String[] args){
      N n = new N();
      n.makeThisNull();
   }
}
```

Which of the following statements are correct?

- [x] (A)  There are no instances of M to be garbage collected till the program ends.
- [ ] (B)  A call to `n.makeThisNull()` marks the private instance of M for garbage collection.
- [ ] (C)  Setting `pM = null;` in `makeItNull()` , marks the private instance of M for garbage collection.
- [ ] (D)  `private` members of a class become eligible for garbage collection only when the instance of the class itself becomes

  eligible for garbage collection.

**Answer: A**

- **B:** `n.makeThisNull()`  internally calls `makeItNull(m)` , which sets is method parameter pM to null. However, remember that, in Java, every call is pass by value. Therefore, when `makeItNull(m)` is called, the value of `m` is passed to the method and not `m` itself. The method parameter `pM` is therefore is not same as m but a new variable that points to the same object as the one pointed to by `m`. It is that variable `pM` which is set to null. The original `m` still keeps pointing to the same object as it was. Therefore, the instance of M will not be marked for garbage collection.
- **C:** `pM` is just a method parameter (a copy of the original reference) that is passed to `makeItNull()` . So setting it to null will not affect the original variable.
- **D:** This is not true. Any instance can be made eligible by setting all its references to `null`. For example, in the following code, the Object instance referred to by 'o', can be made eligible for garbage collection by calling `setNull()` , even if the instance of X itself is not eligible for garbage collection.
- **D:** class X{ Object o = new Object(); public void setNull(){ o = null; } }
- **D:** On the other hand, if the container object becomes eligible for GC and if there are no references to the contained objects outside of the container, the contained objects also become eligible for GC. For example, in the following code, both  - the instance of X and the object instance contained inside X, will become eligible for garbage collection:
- **D:** ... X x = new X(); x = null; ...

**Explanation**

The official exam objectives now explicitly mention Garbage collection. All you need to know is: jpygy

1. An object can be made eligible for garbage collection by making sure there are no references pointing to that object. 2. You cannot directly invoke the garbage collector. You can suggest the JVM to perform garbage collection by calling System.gc();

## Question 22

`enthuware.ocajp.i.v8.2.919` - select 1 option

After which line will the object created at line XXX be eligible for garbage collection?

```java
public Object getObject(Object a) //0
   {
Object b = new Object();  //XXX
Object c, d = new Object(); //1
c = b; //2
b = a = null; //3
return c; //4
}
```

- [ ] (A)  //2
- [ ] (B)  //3
- [ ] (C)  //4
- [x] (D)  Never in this method.
- [ ] (E)  Cannot be determined.

**Answer: D**

**Explanation**

Note that at line 2, c is assigned the reference of b. i.e. c starts pointing to the object created at //XXX. So even if at //3 b and a are set to null, the object is not without any reference.

Also, at //4 c is being returned. So the object referred to by c cannot be garbage collected in this method!

## Question 23

`enthuware.ocajp.i.v8.2.883` - select 1 option

When is the Object created at line //1 eligible for garbage collection?

```java
public class TestClass{
  public Object getObject(){
     Object obj = new String("aaaaa");   //1
     Object objArr[] = new Object[1]; //2
     objArr[0] = obj; //3
     obj = null;      //4
     objArr[0] = null;//5
     return obj;      //6
  }
}
```

- [ ] (A)  Just after line 2.
- [ ] (B)  Just after line 3.
- [ ] (C)  Just after line 4.
- [x] (D)  Just after line 5.
- [ ] (E)  Just after line 6.

**Answer: D**

**Explanation**

The official exam objectives now explicitly mention Garbage collection.  All you need to know is: 1. An object can be made eligible for garbage collection by making sure there are no references pointing to that object. 2. You cannot directly invoke the garbage collector. You can suggest the JVM to perform garbage collection by calling System.gc();

After line 3, both, `obj` and `objArr[0]` are pointing to the same String object.

After line 4, `obj` points to `null` but `objArr[0]` is still pointing to the String object. After line 5, `objArr[0]` also starts pointing to `null` so there is no reference left that is pointing to the String object. So it is now available for Garbage collection.

## Question 24

`enthuware.ocajp.i.v8.2.884` - select 1 option

Consider the following code snippet:

```java
public class Test{
  void test(){
      MyClass obj = new MyClass();
      obj.name = "jack";
      // 1 insert code here
  }
}
//In MyClass.java
public class MyClass{
  int value;
  String name;
}
```

What can be inserted at // 1, which will make the object referred to by obj eligible for garbage collection?

- [ ] (A)  `obj.destroy() ;`
- [ ] (B)  `Runtime.getRuntime().gc();`
- [x] (C)  `obj = null ;`
- [ ] (D)  `obj.finalize()`
- [ ] (E)  `obj.name = null; as well as obj = null;`

**Answer: C**

- **B:** Execution of garbage collector doesn't make an object eligible for garbage collection. So even if you try to invoke the garbage collector, it will not destroy the object that is not eligible for garbage collection. Also remember that calling System.gc() or Runtime.getRuntime().gc() will not necessarily run the garbage collector. It only requests the JVM to perform garbage collection but there is no guarantee that the JVM will do it.
- **B:** By the way, System.gc() is equivalent to Runtime.getRuntime().gc().
- **C:** This will make the object eligible for GC because there are no other references to it.
- **E:** You don't need to do obj.name=null;

**Explanation**

The official exam objectives now explicitly mention Garbage collection.  All you need to know is: 1. An object can be made eligible for garbage collection by making sure there are no references pointing to that object. 2. You cannot directly invoke the garbage collector. You can suggest the JVM to perform garbage collection by calling System.gc();

Nothing can ensure that an object will definitely be destroyed by the garbage collector. You can at most make an object eligible for GC by making sure that there are no references to it.

## Question 25

`enthuware.ocajp.i.v8.2.1259` - select 1 option

Note: Although Wrapper classes are not explicitly mentioned in the exam objectives, we have seen some candidates get questions on this aspect of Wrapper classes.

What will be the output of the following program?

```java
public class EqualTest{
   public static void main(String args[]){
      Integer i = new Integer(1) ;
      Long m = new Long(1);
      if( i.equals(m)) System.out.println("equal");   // 1
      else System.out.println("not equal");
   }
}
```

- [ ] (A)  equal
- [x] (B)  not equal
- [ ] (C)  Compile time error at //1
- [ ] (D)  Runtime error at //1
- [ ] (E)  None of the above.

**Answer: B**

**Explanation**

Signature of equals method is : `boolean equals(Object o);` So it can take any object.

The equals methods of all wrapper classes first check if the two object are of same class or not. If not, they immediately return `false` . Hence it will print `not equal` .

## Question 26

`enthuware.ocajp.i.v8.2.1027` - select 1 option

What will the following code print when run?

```java
public class TestClass{
    public static Integer wiggler(Integer x){
       Integer y = x + 10;
       x++;
       System.out.println(x);
       return y;
    }
    public static void main(String[] args){
       Integer dataWrapper = new Integer(5);
       Integer value = wiggler(dataWrapper);
       System.out.println(dataWrapper+value);
    }
}
```

- [ ] (A)  5 and 20
- [ ] (B)  6 and 515
- [x] (C)  6 and 20
- [ ] (D)  6 and 615
- [ ] (E)  It will not compile.

**Answer: C**

**Explanation**

1. Wrapper objects are always immutable. Therefore, when `dataWrapper` is passed into `wiggler()` method, it is never changed even when `x++;` is executed. However, `x`, which was pointing to the same object as `dataWrapper` , is assigned a new Integer object (different from `dataWrapper` ) containing 6.

2. If both the operands of the + operator are numeric, it adds the two operands. Here, the two operands are Integer 5 and Integer 15, so it unboxes them, adds them, and prints 20.

## Question 27

`enthuware.ocajp.i.v8.2.1415` - select 3 options

Which of the following comparisons will yield false?

- [ ] (A)  `Boolean.parseBoolean("true") == true`
- [x] (B)  `Boolean.parseBoolean("TrUe") == new Boolean(null)`
- [x] (C)  `new Boolean("TrUe") == new Boolean(true)`
- [ ] (D)  new Boolean() == false
- [x] (E)  new Boolean("true") == Boolean.TRUE
- [ ] (F)  new Boolean("no") == false

**Answer: B, C, E**

- **B:** This will yield false because `parseBoolean("TrUe")` will return `true` and `new Boolean(null)` will return a Boolean wrapper object containing `false` .
- **C:** Even though both the sides have a Boolean wrapper containing true, the expression will yield false because they point to two different Boolean wrapper objects.
- **D:** This will not compile because Boolean class does not have a no-args constructor.
- **E:** Even though both the sides have a Boolean wrapper containing true, the expression will yield false because they point to two different Boolean wrapper objects.
- **F:** Any string other than " `true`" (ignoring case) will produce a Boolean containing `false` . Therefore, this expression will yield `true`.

**Explanation**

You need to remember the following points about Boolean:

1. Boolean class has two constructors - `Boolean(String)` and `Boolean(boolean)`

The String constructor allocates a Boolean object representing the value `true` if the string argument is not null and is equal, ignoring case, to the string `"true"` . Otherwise, allocate a Boolean object representing the value false. Examples: `new` `Boolean("True")` produces a Boolean object that represents true. `new Boolean("yes")` produces a Boolean object that represents `false` .

The boolean constructor is self explanatory.

2. Boolean class has two static helper methods for creating booleans - `parseBoolean` and `valueOf` . `Boolean.parseBoolean(String )` method returns a primitive boolean and not a `Boolean` object (Note - Same is with the case with other parseXXX methods such as `Integer.parseInt` - they return primitives and not objects). The boolean returned represents the value true if the string argument is not null and is equal, ignoring case, to the string `"true"` . `Boolean.valueOf(String )` and its overloaded `Boolean.valueOf(boolean )` version, on the other hand, work similarly but return a reference to either `Boolean.TRUE` or `Boolean.FALSE` wrapper objects. Observe that they dont create a new `Boolean` object but just return the static constants TRUE or FALSE defined in Boolean class. 3. When you use the equality operator ( == ) with booleans, if exactly one of the operands is a Boolean wrapper, it is first unboxed into a boolean primitive and then the two are compared (JLS 15.21.2). If both are Boolean wrappers, then their references are compared just like in the case of other objects. Thus, `new Boolean("true") == new Boolean("true")` is false, but `new Boolean("true") == Boolean.parseBoolean("true")` is true.

## Question 28

`enthuware.ocajp.i.v8.2.892` - select 1 option

Which of the following are valid classes?

- [x] (A)

  ```java
  public class ImaginaryNumber extends Number {
  //implementation for abstract methods of the base class
  }
  ```
- [ ] (B)

  ```java
  public class ThreeWayBoolean extends Boolean {
  //implementation for abstract methods of the base class
  }
  ```
- [ ] (C)

  ```java
  public class NewSystem extends System {
  //implementation for abstract methods of the base class
  }
  ```
- [ ] (D)

  ```java
  public class ReverseString extends String {
  //implementation for abstract methods of the base class
  }
  ```

**Answer: A**

- **A:** `Number` is not a final class so you can extend it.

**Explanation**

`String, StringBuilder, and StringBuffer` - all are final classes.

1. Remember that wrapper classes for primitives (`java.lang.Boolean, java.lang.Integer, java.lang.Long,` `java.lang.Short` etc.) are also final and so they cannot be extended.

2. `java.lang.Number` , however, is not final. `Integer, Long, Double` etc. extend Number. 3. `java.lang.System` is final as well.

## Question 29

`enthuware.ocajp.i.v8.2.1497` - select 1 option

Given:

```java
package abc;
class Fruit{
    int seeds;
    String taste;
    boolean edible;
}
class TropicalFruit extends Fruit{
    double weight;
    TropicalFruit(){
        seeds = 0;
        taste = "sweet";
        weight = 10.0;
    }
}
class Banana extends TropicalFruit{
    double calories;
    Banana(){
        seeds = 10;
        weight = 20.0;
        calories = 200;
    }
}
public class TestClass {
    public static void main(String[] args) {
        Banana b = new Banana();
        System.out.println(b.edible+" "+b.weight+" "+b.calories);
    }
}
```

Which constructor initializes Fruit's field `edible` ?

- [ ] (A)  Only the no-args constructor of Banana.
- [ ] (B)  Only the default constructor of Fruit.
- [ ] (C)  Only the no-args constructor of TropicalFruit.
- [ ] (D)  Only the default constructor of Object class.
- [x] (E)  None of the constructors initialize Fruit's fruit `edible` .

**Answer: E**

**Explanation**

Note: This is not a well written question but some candidates have reported getting similar question without the last option. As explained below, the last option is correct. But if this option is not available, the correct option is anybody's guess. 1. The "default" constructor for a class is provided by the compiler if a class does not declare any constructor explicitly. It does not take any argument and it does not contain any code except a call to super(). Thus, it does not initialize any field. Class `Fruit` does not declare any constructor explicitly, and so, it gets the default constructor from the compiler. However, it does not contain any code to initialize the fields of the `Fruit` class.

2. A class is free to provide a no-args constructor explicitly as well. This constructor may contain code to initialize its fields (as done by classes `TropicaFruit` and `Banana` ).

3. All instance and static fields of a class are always initialized to their default values (integral types to 0, boolean to false, and reference types to null) by the JVM. Thus, even though there is no code that initializes the fields of the Fruit class, they are initilized by the JVM as soon as an instance of Fruit (or any of its subclasses) is created. Therefore, technically, none of the constructors given in the code or the default constructor of `Fruit` , initializes the `Fruit` 's `edible` .

## Question 30

`enthuware.ocajp.i.v8.2.1375` - select 1 option

Identify the valid code fragments when occurring by themselves within a method.

- [ ] (A)  `long y = 123_456_L;`
- [ ] (B)  `long z = _123_456L;`
- [ ] (C)  `float f1 = 123_.345_667F;`
- [x] (D)  `float f2 = 123_345_667F;`
- [ ] (E)  None of the above declarations are valid.

**Answer: D**

- **A:** An underscore can only occur in between two digits. So the _ before L is invalid.
- **B:** An underscore can only occur in between two digits. So the _ before 1 is invalid. _123_456L is a valid variable name though. So the following code is valid: int _123_456L = 10; long z = _123_456L; An exception to this rule is that multiple continuous underscores can appear between two digits. For example, `2____3` is as good as `2_3` and is same as `23`.
- **C:** An underscore can only occur in between two digits. So the _ before . is invalid.

**Explanation**

You may use underscore for all kinds of numbers including long, double, float, binary, as well as hex.  For example, the following are all valid numbers -

```java
int hex = 0xCAFE_BABE;
float f = 9898_7878.333_333f;
int bin = 0b1111_0000_1100_1100;
```

## Question 31

`enthuware.ocajp.i.v8.2.909` - select 1 option

Which of the following declarations is/are valid:

```java
1.  bool b = null;
2. boolean b = 1;
3. boolean b = true|false;
4 bool b = (10<11);
5. boolean b = true||false;
```

- [ ] (A)  1 and 4
- [ ] (B)  2, 3, and 5
- [ ] (C)  2 and 3
- [x] (D)  3 and 5
- [ ] (E)  5

**Answer: D**

**Explanation**

`bool` is an invalid keyword. Therefore, 1 and 4 can't be right. (Although 1 could be right if `bool` were a user defined class but as per Java coding conventions, a class name should start with a capital letter.)

`boolean b = 1;` is wrong because you can only assign `true` or `false` to a `boolean` variable. 1 is an integral value it cannot be converted to `boolean` . Also note that `boolean b = null;` would be invalid as well because `null` is not a true or false value. A primitive (whether it is a boolean or an int or a double), can never be assigned `null`. `boolean b = true|false;` and `boolean b = true||false;` are both valid and the difference between true|false and true||false is not material in this case. However, there is a lot of difference between | (and &) and || (and &&) as explained below:

|| and && perform short circuit evaluation, while & and | do not. Which means, if you use the || and && forms, Java will not bother to evaluate the right-hand operand if the result of the expression can be known by just evaluating the left hand operand.

Consider the following example.

```java
Boolean b = true;
if(b || foo.timeConsumingCall()) {
  //entered here without calling timeConsumingCall()
}
```

Another example:

```java
String s = null;
if(s != null && s.isEmpty())  //No NullPointerException because string.isEmpty() is not called.
//If you use & instead of && , s.isEmpty will be called and a NullPointerException will be
thrown.{
   ...
}
```

## Question 32

`enthuware.ocajp.i.v8.2.1243` - select 2 options

Which of the following are correct ways to initialize the static variables MAX and CLASS_GUID ?

```java
class Widget{
   static int MAX;     //1
   static final String CLASS_GUID;   // 2
   Widget(){
       //3
   }
   Widget(int k){
       //4
   }
}
```

- [x] (A)  Modify lines //1 and //2 as : `static int MAX = 111; static final String CLASS_GUID = "XYZ123";`
- [x] (B)  Add the following line just after //2 : `static {  MAX = 111; CLASS_GUID = "XYZ123"; }`
- [ ] (C)  Add the following line just before //1 : `{ MAX = 111; CLASS_GUID = "XYZ123"; }`
- [ ] (D)  Add the following line at //3 as well as //4 : `MAX = 111; CLASS_GUID = "XYZ123";`
- [ ] (E)  Only option 3 is valid.

**Answer: A, B**

- **A:** You can initialize both the variables at declaration itself.
- **B:** Initializing the static variables in a static block ensures that they are initialized even when no instance of the class is created.
- **C:** This is not a static initializer and so will not be executed until an instance is created.
- **D:** This works for non-static final fields but not for static final fields.

**Explanation**

The rules are:

1. static variables can be left without being explicitly initialized. (They will get default values). 2. final variables must be explicitly initialized.

Now, here `CLASS_GUID` is a 'static final' variable and not just final or static. As static fields can be accessed even without creating an instance of the class, it is entirely possible that this field can be accessed before even a  single instance is created. In this case, no constructor or non-static initializer had ever been called. And so, the field (as it is final and so must be initialized explicitly) remains uninitialized. This causes the compiler to complain.

Had `CLASS_GUID` been just a final variable, option 4 would work but as it is also static, it cannot wait till the constructor executes to be initialized.

## Question 33

`enthuware.ocajp.i.v8.2.944` - select 3 options

Which of the following are valid code snippets appearing in a method:

- [ ] (A)  int a = b = c = 100;
- [x] (B)  int a, b, c; a = b = c = 100;
- [x] (C)  int a, b, c=100;
- [x] (D)  int a=100, b, c;
- [ ] (E)  int a= 100 = b = c;

**Answer: B, C, D**

- **A:** Chaining to use a value of a variable at the time of declaration is not allowed. Had b and c been already declared, it would have been valid. For example, the following is valid: int  b = 0, c = 0; int a = b = c = 100; Even the following is valid: int  b , c;  //Not initializing b and c here. int a = b = c = 100; //declaring a and initializing c, b, and a at the same time. Notice the order of initialization of the variables - c is initialized first, b is initialized next by assigning to it the value of c. Finally, a is initialized.

**Explanation**

Java does not allow chained initialization in declaration so option 1 and 5 are not valid.

## Question 34

`enthuware.ocajp.i.v8.2.1199` - select 1 option

Given:

```java
public class TestClass{
  public static int getSwitch(String str){
      return (int) Math.round( Double.parseDouble(str.substring(1, str.length()-1)) );
  }
  public static void main(String args []){
    switch(getSwitch(args[0])){
      case 0 : System.out.print("Hello ");
      case 1 : System.out.print("World"); break;
      default : System.out.print("Good Bye");
    }
  }
}
```

What will be printed by the above code if it is run with command line:

```java
java TestClass --0.50
```

(There are two minuses before 0.)

- [ ] (A)  Hello
- [ ] (B)  World
- [x] (C)  Hello World
- [ ] (D)  Hello World Good Bye
- [ ] (E)  Good Bye

**Answer: C**

**Explanation**

`str.substring(1, str.length()-1)` => `"--0.50".substring(1, (6-1) )` => `-0.5`

```java
Math.round(-0.5) = 0.0
```

so `getSwitch(...)` returns 0 if passed an argument of `"--0.50"` .

Now, there is no "break" in case 0 of switch. so the control falls through to the next case ( i.e. case 1) after printing Hello. At case 1, it prints World. And since there is a break. default is not executed.

Observe that rounding is a standard mathematical procedure where the number that lies exactly between two numbers always rounds up to the higher one. So .5 rounds to 1 and -.5 rounds to 0.

## Question 35

`enthuware.ocajp.i.v8.2.1371` - select 1 option

Given the following declarations:

```java
int a = 5, b = 7, k = 0;
Integer m = null;
```

and the following statements:

```java
k = new Integer(a) + new Integer(b);  //1
k = new Integer(a) + b; //2
k = a + new Integer(b); //3
m = new Integer(a) + new Integer(b); //4
```

Executed independent of each other, what will be the value of k (for //1, //2, and //3) and m (for //4) after execution of each of these statements?

- [ ] (A)  12

  will not compile

  will not compile

  12
- [ ] (B)  will not compile

  will not compile

  will not compile

  12
- [x] (C)  12

  12

  12

  12
- [ ] (D)  will not compile

  will not compile

  will not compile

  will not compile
- [ ] (E)  12

  12

  12

  will not compile

**Answer: C**

**Explanation**

In all of these statements, auto-unboxing of integers will occur. For the last statement, after unboxing a and b, the value 12 will be boxed into an Integer object.

## Question 36

`enthuware.ocajp.i.v8.2.925` - select 2 options

Given:

```java
import java.util.*;
public class TestClass {
    public static void main(String[] args) throws Exception {
        ArrayList<Double> al = new ArrayList<>();
        //INSERT CODE HERE
     }
}
```

What can be inserted in the above code so that it can compile without any error?

- [ ] (A)  `al.add(111);`
- [x] (B)  `System.out.println(al.indexOf(1.0));`
- [x] (C)  `System.out.println(al.contains("string"));`
- [ ] (D)  `Double d = al.get(al.length);`

**Answer: B, C**

- **A:** You cannot box an int into a Double object.
- **B:** `indexOf` 's accepts Object as a parameter. Although 1.0 is not an object, it will be boxed into a Double object.
- **D:** `ArrayList` does not have a field named `length` . It does have a method named `size()` though. So you can do: `Double d = al.get(al.size());` It will compile but will throw `IndexOutOfBoundsException` at run time in this case because `al.size()` will return 0 and `al.get(0)` will try to get the first element in the list.

**Explanation**

Note that `al` is declared as `ArrayList<Double>` , therefore the `add` method is typed to accept only a `Double` .


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
