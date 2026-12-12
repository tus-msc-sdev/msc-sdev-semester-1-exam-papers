# DataTypes Q

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] DataTypes Q][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 09:08:36      |                    |                     |
| **Modification** | Oct 22, 2022 - 09:08:36      |                    |                     |
|                  |                              |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959596>
[o-link]: ../pdf/datatypes-q-m-d959596.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/datatypes-q-m-d959596.md>

---

**Enthuware OCA Java 8 practice: Data Types** - 36 questions

> [!NOTE]
> Answers and explanations: [DataTypes Sol](datatypes-sol-m-d959596.md).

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
- [ ] (D)  replace // LINE 6 with:

  ```java
  sq.side = 10;
  ```

## Question 2

`enthuware.ocajp.i.v8.2.1189` - select 4 options

Which of the following statements are acceptable?

- [ ] (A)

  ```java
  Object o = new java.io.File("a.txt");
  ```

  (Assume that `java.io.File` is a valid class with a constructor that takes a String.)
- [ ] (B)  `Boolean bool = false;`
- [ ] (C)  `char ch = 10;`
- [ ] (D)

  ```java
  Thread t = new Runnable();
  ```

  (Assume that Runnable is a valid interface.)
- [ ] (E)

  ```java
  Runnable r = new Thread();
  ```

  (Assume that Thread is a class that implements Runnable interface)

## Question 3

`enthuware.ocajp.i.v8.2.835` - select 2 options

Which of the following can be valid declarations of an integer variable?

- [ ] (A)  `global int x = 10;`
- [ ] (B)  `final int x = 10;`
- [ ] (C)  `public Int x = 10;`
- [ ] (D)  `Int x = 10;`
- [ ] (E)  `static int x = 10;`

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

- [ ] (A)  `static {System.out.println("Static"); }`
- [ ] (B)  `static { loop = 1; }`
- [ ] (C)  `static { loop += INTERVAL; }`
- [ ] (D)  `static { INTERVAL = 10; }`
- [ ] (E)  `{ flag = true; loop = 0; }`

## Question 5

`enthuware.ocajp.i.v8.2.1062` - select 1 option

The following code snippet will print 4.

```java
int i1 = 1, i2 = 2, i3 = 3;
int i4 = i1 + (i2=i3 );
System.out.println(i4);
```

- [ ] (A)  True
- [ ] (B)  False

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
- [ ] (E)  compilation error at //5
- [ ] (F)  Exception at run time.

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
- [ ] (C)  `i.equals(d);`
- [ ] (D)  `d.equals(ln);`
- [ ] (E)  `ln.equals(42);`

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
- [ ] (D)  It will throw `ArrayIndexOutOfBoundsException`.
- [ ] (E)  It will throw `NumberFormatException`

## Question 9

`enthuware.ocajp.i.v8.2.985` - select 3 options

Which of the following declarations are valid?

- [ ] (A)  `float f1 = 1.0;`
- [ ] (B)  `float f = 43e1;`
- [ ] (C)  `float f = -1;`
- [ ] (D)  `float f = 0x0123;`
- [ ] (E)  `float f = 4;`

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
- [ ] (C)  `mysq.setSide(20);`
- [ ] (D)  `side = 20;`
- [ ] (E)  `Square.mysq.side = 20;`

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
- [ ] (B)  The program will compile and will print -128 and -128 when run .
- [ ] (C)  The compiler will refuse to compile it because -128 is outside the legal range of values for a byte.
- [ ] (D)  The program will compile and will print 128 and -128 when run .
- [ ] (E)  The program will compile and will print 255 and -128 when run .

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
- [ ] (C)  only double
- [ ] (D)  double or float
- [ ] (E)  float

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
- [ ] (F)  Compilation fails at line //1 and //3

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
- [ ] (C)  6
- [ ] (D)  7
- [ ] (E)  Never till the program ends.

## Question 15

`enthuware.ocajp.i.v8.2.1272` - select 1 option

Which of these are NOT legal declarations within a class?

- [ ] (A)  `static int sa ;`
- [ ] (B)  `final Object[ ] objArr = { null } ;`
- [ ] (C)  `abstract int t ;`
- [ ] (D)  `abstract void format( ) ;`
- [ ] (E)  `final static private double PI = 3.14159265358979323846 ;`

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

- [ ] (A)  Insert after line 2 : `else local = "bad";`
- [ ] (B)  Insert after line 2 : `if(n <= 0) local = "bad";`
- [ ] (C)  Move line 1 and place it after line 0.
- [ ] (D)  change line 1 to : `final String local = "rocky";`
- [ ] (E)  The program already is without any errors.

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

- [ ] (A)  `0.0   false`
- [ ] (B)  `0.0f   false`
- [ ] (C)  `0.0 0 false`
- [ ] (D)  `0.0   true`
- [ ] (E)  `0.0f   true`
- [ ] (F)  `0.0f 0 true`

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
- [ ] (F)  `13 13 3.234567`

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
- [ ] (F)  Line 6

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
- [ ] (C)  Line 6
- [ ] (D)  Line 7
- [ ] (E)  Line 10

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

- [ ] (A)  There are no instances of M to be garbage collected till the program ends.
- [ ] (B)  A call to `n.makeThisNull()` marks the private instance of M for garbage collection.
- [ ] (C)  Setting `pM = null;` in `makeItNull()` , marks the private instance of M for garbage collection.
- [ ] (D)  `private` members of a class become eligible for garbage collection only when the instance of the class itself becomes

  eligible for garbage collection.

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
- [ ] (D)  Never in this method.
- [ ] (E)  Cannot be determined.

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
- [ ] (D)  Just after line 5.
- [ ] (E)  Just after line 6.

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
- [ ] (C)  `obj = null ;`
- [ ] (D)  `obj.finalize()`
- [ ] (E)  `obj.name = null; as well as obj = null;`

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
- [ ] (B)  not equal
- [ ] (C)  Compile time error at //1
- [ ] (D)  Runtime error at //1
- [ ] (E)  None of the above.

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
- [ ] (C)  6 and 20
- [ ] (D)  6 and 615
- [ ] (E)  It will not compile.

## Question 27

`enthuware.ocajp.i.v8.2.1415` - select 3 options

Which of the following comparisons will yield false?

- [ ] (A)  `Boolean.parseBoolean("true") == true`
- [ ] (B)  `Boolean.parseBoolean("TrUe") == new Boolean(null)`
- [ ] (C)  `new Boolean("TrUe") == new Boolean(true)`
- [ ] (D)  new Boolean() == false
- [ ] (E)  new Boolean("true") == Boolean.TRUE
- [ ] (F)  new Boolean("no") == false

## Question 28

`enthuware.ocajp.i.v8.2.892` - select 1 option

Which of the following are valid classes?

- [ ] (A)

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
- [ ] (E)  None of the constructors initialize Fruit's fruit `edible` .

## Question 30

`enthuware.ocajp.i.v8.2.1375` - select 1 option

Identify the valid code fragments when occurring by themselves within a method.

- [ ] (A)  `long y = 123_456_L;`
- [ ] (B)  `long z = _123_456L;`
- [ ] (C)  `float f1 = 123_.345_667F;`
- [ ] (D)  `float f2 = 123_345_667F;`
- [ ] (E)  None of the above declarations are valid.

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
- [ ] (D)  3 and 5
- [ ] (E)  5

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

- [ ] (A)  Modify lines //1 and //2 as : `static int MAX = 111; static final String CLASS_GUID = "XYZ123";`
- [ ] (B)  Add the following line just after //2 : `static {  MAX = 111; CLASS_GUID = "XYZ123"; }`
- [ ] (C)  Add the following line just before //1 : `{ MAX = 111; CLASS_GUID = "XYZ123"; }`
- [ ] (D)  Add the following line at //3 as well as //4 : `MAX = 111; CLASS_GUID = "XYZ123";`
- [ ] (E)  Only option 3 is valid.

## Question 33

`enthuware.ocajp.i.v8.2.944` - select 3 options

Which of the following are valid code snippets appearing in a method:

- [ ] (A)  int a = b = c = 100;
- [ ] (B)  int a, b, c; a = b = c = 100;
- [ ] (C)  int a, b, c=100;
- [ ] (D)  int a=100, b, c;
- [ ] (E)  int a= 100 = b = c;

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
- [ ] (C)  Hello World
- [ ] (D)  Hello World Good Bye
- [ ] (E)  Good Bye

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
- [ ] (C)  12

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
- [ ] (B)  `System.out.println(al.indexOf(1.0));`
- [ ] (C)  `System.out.println(al.contains("string"));`
- [ ] (D)  `Double d = al.get(al.length);`


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
