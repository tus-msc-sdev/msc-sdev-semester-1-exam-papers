# Ops Decisions Questions

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Ops Decisions Questions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|------------------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 09:33:48                  |                    |                     |
| **Modification** | Oct 22, 2022 - 09:33:48                  |                    |                     |
|                  |                                          |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959598>
[o-link]: ../pdf/ops-decisions-questions-m-d959598.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/ops-decisions-questions-m-d959598.md>

---

**Enthuware OCA Java 8 practice: Operators and Decision Constructs** - 35 questions

> [!NOTE]
> Answers and explanations: [Ops Decisions Sols](ops-decisions-sols-m-d959598.md).

## Question 1

`enthuware.ocajp.i.v8.2.1325` - select 1 option

What will be the result of attempting to compile and run the following class?

```java
public class IfTest{
   public static void main(String args[]){
      if (true)
      if (false)
      System.out.println("True False");
      else
      System.out.println("True True");
   }
}
```

- [ ] (A)  The code will fail to compile because the syntax of the `if` statement is not correct.
- [ ] (B)  The code will fail to compile because the values in the condition bracket are invalid.
- [ ] (C)  The code will compile correctly and will not display anything.
- [ ] (D)  The code will compile correctly and will display `True True` .
- [ ] (E)  The code will compile correctly but will display `True False`

## Question 2

`enthuware.ocajp.i.v8.2.857` - select 2 options

Consider the following code:

```java
public class TestClass {
    //define tester method here
    public static void main(String[] args) throws Exception {
        TestClass tc = new TestClass();
        while(tc.tester()){
            System.out.println("running...");
        }
    }
}
```

Which of the following options would be a valid implementation of tester() method?

- [ ] (A)

  ```java
  public boolean tester(){
      return false;
  }
  ```
- [ ] (B)

  ```java
  public Boolean tester(){
       return false;
   }
  ```
- [ ] (C)

  ```java
  public tester(){
      return false;
  }
  ```
- [ ] (D)

  ```java
  public int tester(){
       return 0;
   }
  ```
- [ ] (E)

  ```java
  public String tester(){
        return "false";
    }
  ```

## Question 3

`enthuware.ocajp.i.v8.2.1464` - select 1 option

Given:

```java
public class LoopTest {
    int k = 5;
    public boolean checkIt(int k){
        return k-->0?true:false;
    }
    public void printThem(){
        while(checkIt(k)){
            System.out.print(k);
        }
    }
    public static void main(String[] args) {
        new LoopTest().printThem();
    }
}
```

What changes should be made so that the program will print 54321?

- [ ] (A)  No change is necessary.
- [ ] (B)  Replace `System.out.print(k);` with `System.out.print(k--);`
- [ ] (C)  Replace `System.out.print(k);` with `System.out.print(--k);`
- [ ] (D)  Replace `while(checkIt(k))` with `while(checkIt(--k))` .
- [ ] (E)  Replace return `k-->0?true:false;` with `return` this.k-->0?true:false;

## Question 4

`enthuware.ocajp.i.v8.2.1156` - select 1 option

What will the following class print when executed?

```java
class Test{
    static boolean a;
    static boolean b;
    static boolean c;
    public static void main (String[] args){
        boolean bool = (a = true) || (b = true) && (c = true);
        System.out.print(a + ", " + b + ", " + c);
    }
}
```

- [ ] (A)  true, false, true
- [ ] (B)  true, true, false
- [ ] (C)  true, false, false
- [ ] (D)  true, true, true

## Question 5

`enthuware.ocajp.i.v8.2.1269` - select 4 options

Which of the following will not give any error at compile time and run time?

- [ ] (A)  `if (8 == 81) {}`
- [ ] (B)  `if (x = 3) {}` // assume that x is an int
- [ ] (C)  `if (true) {}`
- [ ] (D)  `if (bool = false) {}`  //assume that bool is declared as a boolean
- [ ] (E)  `if (x == 10 ? true:false) { }` // assume that x is an int

## Question 6

`enthuware.ocajp.i.v8.2.1040` - select 1 option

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

- [ ] (A)  It will print 8, 25
- [ ] (B)  It will print 4, 5
- [ ] (C)  It will print 14, 5
- [ ] (D)  It will print 4, 25
- [ ] (E)  It will print 14, 25

## Question 7

`enthuware.ocajp.i.v8.2.1081` - select 3 options

Which of the following code snippets will print exactly 10?

```java
1.  Object t = new Integer(106);
    int k = ((Integer) t).intValue()/10;
    System.out.println(k);
2.  System.out.println(100/9.9);
3.  System.out.println(100/10.0);
4.  System.out.println(100/10);
5.  System.out.println(3 + 100/10*2-13);
```

- [ ] (A)  1
- [ ] (B)  2
- [ ] (C)  3
- [ ] (D)  4
- [ ] (E)  5

## Question 8

`enthuware.ocajp.i.v8.2.1088` - select 2 options

Consider:

`o1` and `o2` denote two object references to two different objects of the same class.

Which of the following statements are true?

- [ ] (A)  `o1.equals(o2)` will always be false.
- [ ] (B)  `o1.hashCode() == o2.hashCode()` will always be false.
- [ ] (C)  `o1 == o2` will always be false.
- [ ] (D)  Nothing can be said about `o1.equals(o2)` regarding what it will return based on the given information.
- [ ] (E)  Nothing can be said about `o1 == o2` .

## Question 9

`enthuware.ocajp.i.v8.2.1282` - select 1 option

What, if anything, is wrong with the following code?

```java
void test(int x){
   switch(x){
      case 1:
      case 2:
      case 0:
      default :
      case 4:
   }
}
```

- [ ] (A)  Data Type of 'x' is not valid to be used as an expression for the switch clause.
- [ ] (B)  The case label 0 must precede case label 1.
- [ ] (C)  Each case section must end with a break keyword.
- [ ] (D)  The default label must be the last label in the switch statement.
- [ ] (E)  There is nothing wrong with the code.

## Question 10

`enthuware.ocajp.i.v8.2.1402` - select 1 option

What will the following program print when run?

```java
public class Operators{
    public static int operators(){
        int x1 = -4;
        int x2 = x1--;
        int x3 = ++x2;
        if(x2 > x3){
            --x3;
        }else{
            x1++;
        }
        return x1 + x2 + x3;
    }
    public static void main(String[] args) {
        System.out.println(operators());
    }
}
```

- [ ] (A)  -9
- [ ] (B)  -10
- [ ] (C)  -11
- [ ] (D)  -12

## Question 11

`enthuware.ocajp.i.v8.2.986` - select 1 option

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

- [ ] (A)  True
- [ ] (B)  False

## Question 12

`enthuware.ocajp.i.v8.2.1212` - select 3 options

Which of the following expressions will evaluate to true if preceded by the following code?

```java
String a = "java";
    char[] b = { 'j', 'a', 'v', 'a' };
    String c = new String(b);
    String d = a;
```

- [ ] (A)  `(a == d)`
- [ ] (B)  `(b == d)`
- [ ] (C)  `(a == "java")`
- [ ] (D)  `a.equals(c)`

## Question 13

`enthuware.ocajp.i.v8.2.1440` - select 1 option

Given:

```java
public static boolean getBool(){
   return true;
}
public static String getString(){
   return "true";
}
public static void main(String args[]){
    switch( getBool() ){
         case true :
           System.out.println("true");
           break;
       default :
           System.out.println("none");
           break;
    }
}
```

What changes can be done so that it will print only true?

- [ ] (A)  No change is necessary.
- [ ] (B)  Call `getString` instead of `getBool` in the switch.
- [ ] (C)  Call `getString` instead of `getBool` in the switch and also change the case label from `true` to `"true"` .
- [ ] (D)  Remove the default section of the switch block.

## Question 14

`enthuware.ocajp.i.v8.2.1051` - select 1 option

Assuming that a valid integer will be passed in the command line as first argument, which statements regarding the following code are correct?

```java
public class TestClass{
   public static void main(String args[]){
      int x = Integer.parseInt(args[0]);
      switch(x){
         case x < 5 :   System.out.println("BIG"); break;
         case x > 5 :   System.out.println("SMALL");
         default :    System.out.println("CORRECT"); break;
      }
   }
}
```

- [ ] (A)  `BIG` will never be followed by `SMALL` .
- [ ] (B)  `SMALL` will never follow anything else.
- [ ] (C)  `SMALL` will always be followed by `CORRECT` .
- [ ] (D)  It will not compile.
- [ ] (E)  It will throw an exception at runtime.

## Question 15

`enthuware.ocajp.i.v8.2.1267` - select 1 option

Which of the following implementations of a `max()` method will correctly return the largest value?

- [ ] (A)

  ```java
  int max(int x, int y){
     return(  if(x > y){ x; } else{ y; }  );
  }
  ```
- [ ] (B)

  ```java
  int max(int x, int y){
     return( if(x > y){ return x; }  else{ return y; } );
  }
  ```
- [ ] (C)

  ```java
    int max(int x, int y){
       switch(x < y){
          case true:
                 return y;
          default :
                 return x;
       };
  }
  ```
- [ ] (D)

  ```java
  int max(int x, int y){
        if (x > y)  return x;
        return y;
  }
  ```
- [ ] (E)  None of the above.

## Question 16

`enthuware.ocajp.i.v8.2.1290` - select 1 option

Consider the following method:

```java
static int mx(int s){
    for(int i=0; i<3; i++){
        s = s + i;
    }
    return s;
}
```

and the following code snippet:

```java
int s = 5;
     s += s + mx(s) + ++s;
     System.out.println(s);
```

What will it print?

- [ ] (A)  21
- [ ] (B)  22
- [ ] (C)  23
- [ ] (D)  24
- [ ] (E)  25
- [ ] (F)  26

## Question 17

`enthuware.ocajp.i.v8.2.1111` - select 1 option

What is the result of executing the following fragment of code:

```java
boolean b1 = false;
boolean b2  = false;
if (b2 = b1 == false){
   System.out.println("true");
} else{
   System.out.println("false");
}
```

- [ ] (A)  Compile time error.
- [ ] (B)  It will print `true`
- [ ] (C)  It will print `false`
- [ ] (D)  Runtime error.
- [ ] (E)  It will print nothing.

## Question 18

`enthuware.ocajp.i.v8.2.1014` - select 1 option

What will the following program print?

```java
public class TestClass{
  public static void main(String[] args){
     Object obj1 = new Object();
     Object obj2 = obj1;
     if( obj1.equals(obj2) ) System.out.println("true");
     else  System.out.println("false");
  }
}
```

- [ ] (A)  true
- [ ] (B)  false
- [ ] (C)  It will not compile.
- [ ] (D)  It will compile but throw an exception at run time.
- [ ] (E)  None of the above.

## Question 19

`enthuware.ocajp.i.v8.2.929` - select 1 option

Consider the following lines of code:

```java
boolean greenLight = true;
boolean pedestrian = false;
boolean rightTurn = true;
boolean otherLane = false;
```

You can go ahead only if  the following expression evaluates to 'true' :

```java
(( (rightTurn && !pedestrian || otherLane) || ( ? && !pedestrian && greenLight ) )  == true )
```

What variables can you put in place of ' `?`' so that you can go ahead?

- [ ] (A)  rightTurn
- [ ] (B)  otherLane
- [ ] (C)  Any variable would do.
- [ ] (D)  None of the variable would allow to go.

## Question 20

`enthuware.ocajp.i.v8.2.918` - select 1 option

Given:

```java
int a = 1 + 2 + 3 * 4;
int b = 2 * 3 + 4;
int total = a + b;
```

What will be the value of total?

- [ ] (A)  34
- [ ] (B)  38
- [ ] (C)  29
- [ ] (D)  25

## Question 21

`enthuware.ocajp.i.v8.2.1173` - select 1 option

Consider the following class :

```java
public class Test{
   public static void main(String[] args){
      if (args[0].equals("open"))
         if (args[1].equals("someone"))
            System.out.println("Hello!");
      else System.out.println("Go away "+ args[1]);
    }
}
```

Which of the following statements are true if the above program is run with the command line : java Test closed

- [ ] (A)  It will throw `ArrayIndexOutOfBoundsException` at runtime.
- [ ] (B)  It will end without exceptions and will print nothing.
- [ ] (C)  It will print `Go away`
- [ ] (D)  It will print `Go away` and then will throw `ArrayIndexOutOfBoundsException`.
- [ ] (E)  None of the above.

## Question 22

`enthuware.ocajp.i.v8.2.1182` - select 1 option

What will be the output of the following class:

```java
public class TestClass{
  public void testRefs(String str, StringBuilder sb){
    str = str + sb.toString();
    sb.append(str);
    str = null;
    sb = null;
  }
  public static void main(String[] args){
    String s = "aaa";
    StringBuilder sb = new StringBuilder("bbb");
    new TestClass().testRefs(s, sb);
    System.out.println("s="+s+" sb="+sb);
  }
}
```

- [ ] (A)  `s=aaa sb=bbb`
- [ ] (B)  `s=null sb=null`
- [ ] (C)  `s=aaa sb=null`
- [ ] (D)  `s=null sb=bbbaaa`
- [ ] (E)  `s=aaa sb=bbbaaabbb`

## Question 23

`enthuware.ocajp.i.v8.2.1196` - select 3 options

Consider the following code snippet:

```java
XXXX m ;
//other code
  switch( m ){
     case 32  : System.out.println("32");   break;
     case 64  : System.out.println("64");   break;
     case 128 : System.out.println("128");  break;
  }
```

What type can 'm' be of so that the above code compiles and runs as expected ?

- [ ] (A)  `int m;`
- [ ] (B)  `long m;`
- [ ] (C)  `char m;`
- [ ] (D)  `byte m;`
- [ ] (E)  `short m;`

## Question 24

`enthuware.ocajp.i.v8.2.1082` - select 1 option

What will be the output when the following class is compiled and run?

```java
class ScopeTest{
   static int x = 5;
   public static void main(String[] args){
      int x  = ( x=3 ) * 4;  // 1
      System.out.println(x);
   }
}
```

- [ ] (A)  It will not compile because line //1 cannot be parsed correctly.
- [ ] (B)  It will not compile because x is used before initialization.
- [ ] (C)  It will not compile because there is an ambiguous reference to x.
- [ ] (D)  It will print 12.
- [ ] (E)  It will print 3 .

## Question 25

`enthuware.ocajp.i.v8.2.1397` - select 1 option

Given:

```java
public class CrazyMath {
    public static void main(String[] args) {
        int x = 10, y = 20;
        int dx, dy;
        try{
            dx = x % 5;
            dy =  y/dx;
        }catch(ArithmeticException ae){
            System.out.println("Caught AE");
            dx = 2;
            dy = y/dx;
        }
        x = x/dx;
        y = y/dy;
        System.out.println(dx+" "+dy);
        System.out.println(x+" "+y);
    }
}
```

What is the output?

- [ ] (A)

  ```java
  Caught AE
  2 10
  5 5
  ```
- [ ] (B)

  ```java
  Caught AE
  2 10
  5 2
  ```
- [ ] (C)  2 10

  5 2
- [ ] (D)  It will not compile.

## Question 26

`enthuware.ocajp.i.v8.2.1108` - select 1 option

What will the following program print?

```java
class Test{
   public static void main(String args[]){
      int k = 9, s = 5;
      switch(k){
         default :
         if( k == 10) { s = s*2; }
         else{
            s = s+4;
            break;
         }
         case 7 : s = s+3;
      }
      System.out.println(s);
   }
}
```

- [ ] (A)  5
- [ ] (B)  9
- [ ] (C)  12
- [ ] (D)  It will not compile.

## Question 27

`enthuware.ocajp.i.v8.2.1342` - select 3 options

Consider that `str` is a local variable of class `java.lang.String` .

Which of the following lines of code may throw a `NullPointerException` in certain situations? Or a tougher version of the question could be :

Which of the following lines of code are not an example of robust design ?

- [ ] (A)  `if ( (str != null) | ( i == str.length() ) )`
- [ ] (B)  `if ( (str == null) | ( i == str.length() ) )`
- [ ] (C)  `if ( (str != null) || (i == str.length() ) )`
- [ ] (D)  `if ( (str == null) || (i == str.length() ) )`

## Question 28

`enthuware.ocajp.i.v8.2.1418` - select 2 options

Consider the following code snippet:

```java
//INSERT LINE OF CODE HERE
  switch( condition ){
     case 1  : System.out.println("1");   break;
     case 2  : System.out.println("2");   break;
     case 3 : System.out.println("3");  break;
  }
```

What type can be inserted in the code above so that the above code compiles and runs as expected ?

- [ ] (A)  `int condition;`
- [ ] (B)  `long condition = 2;`
- [ ] (C)  `Integer condition = new Integer("1");`
- [ ] (D)  `String condition = "1";`
- [ ] (E)  `short condition = new Short(1);`
- [ ] (F)  `Byte condition = 1;`

## Question 29

`enthuware.ocajp.i.v8.2.965` - select 2 options

Consider the following program:

```java
public class TestClass{
   public static void main(String[] args)  {     calculate(2);    }
   public static void calculate(int x){
      String val;
      switch(x){
         case 2:
         default:
         val = "def";
      }
      System.out.println(val);
   }
}
```

What will happen if you try to compile and run the program?

- [ ] (A)  It will not compile saying that variable `val` may not have been initialized..
- [ ] (B)  It will compile and print `def`
- [ ] (C)  As such it will not compile but it will compile if `calculate(2);` is replaced by `calculate(3);`
- [ ] (D)  It will compile for any int values in `calculate(...);`

## Question 30

`enthuware.ocajp.i.v8.2.1065` - select 1 option

What will the following code print?

```java
boolean flag = true;
if(flag = false){
   System.out.println("1");
}else if(flag){
   System.out.println("2");
}else if(!flag){
   System.out.println("3");
}else    System.out.println("4");
```

- [ ] (A)  1
- [ ] (B)  2
- [ ] (C)  3
- [ ] (D)  4
- [ ] (E)  Compilation error.

## Question 31

`enthuware.ocajp.i.v8.2.1071` - select 1 option

What will be the output of the following code snippet?

```java
int a = 1;
int[] ia = new int[10];
int b = ia[a];
int c = b + a;
System.out.println(b = c);
```

- [ ] (A)  0
- [ ] (B)  1
- [ ] (C)  2
- [ ] (D)  true
- [ ] (E)  false

## Question 32

`enthuware.ocajp.i.v8.2.1038` - select 1 option

What will be the output of the following program?

```java
public class TestClass{
   public static void main(String args[ ] ){
      int i = 0 ;
      boolean bool1 = true ;
      boolean bool2 = false;
      boolean bool  = false;
      bool = ( bool2 &  method1(i++) ); //1
      bool = ( bool2 && method1(i++) ); //2
      bool = ( bool1 |  method1(i++) ); //3
      bool = ( bool1 || method1(i++) ); //4
      System.out.println(i);
   }
   public static boolean method1(int i){
       return i>0 ? true : false;
   }
}
```

- [ ] (A)  It will print 1.
- [ ] (B)  It will print 2.
- [ ] (C)  It will print 3.
- [ ] (D)  It will print 4.
- [ ] (E)  It will print 0.

## Question 33

`enthuware.ocajp.i.v8.2.1039` - select 1 option

What will the following method return if called with an argument of `7`?

```java
public int transformNumber(int n){
   int radix = 2;
   int output = 0;
   output += radix*n;
   radix = output/radix;
   if(output<14){
       return output;
   }
   else{
       output = output*radix/2;
       return output;
   }
   else {
       return output/2;
   }
}
```

- [ ] (A)  7
- [ ] (B)  14
- [ ] (C)  49
- [ ] (D)  Compilation fails.

## Question 34

`enthuware.ocajp.i.v8.2.1335` - select 1 option

Consider the code shown below:

```java
public class TestClass{
  public static int switchTest(int k){
     int j = 1;
     switch(k){
        case 1: j++;
        case 2: j++;
        case 3: j++;
        case 4: j++;
        case 5: j++;
        default : j++;
     }
     return j + k;
  }
  public static void main(String[] args){
     System.out.println( switchTest(4) );
  }
}
```

What will it print when compiled and run?

- [ ] (A)  5
- [ ] (B)  6
- [ ] (C)  7
- [ ] (D)  8
- [ ] (E)  9

## Question 35

`enthuware.ocajp.i.v8.2.1119` - select 1 option

Given:

```java
public class Switcher{
   public static void main(String[] args){
       switch(Integer.parseInt(args[1]))  //1
       {
          case 0 :
             boolean b = false;
             break;
          case 1 :
             b = true; //2
             break;
       }
       if(b) System.out.println(args[2]);
   }
}
```

What will the above program print if compiled and run using the following command line:

```java
java Switcher 1 2 3
```

- [ ] (A)  It will print 1
- [ ] (B)  It will print 2
- [ ] (C)  It will print 3
- [ ] (D)  It will not print anything.
- [ ] (E)  It will not compile because of //1.
- [ ] (F)  It will not compile because of //2.
- [ ] (G)  It will not compile for some other reason.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
