# Ops Decisions Sols

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Ops Decisions Sols][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-------------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 09:34:29             |                    |                     |
| **Modification** | Oct 22, 2022 - 09:34:29             |                    |                     |
|                  |                                     |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959598>
[o-link]: ../pdf/ops-decisions-sols-m-d959598.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/ops-decisions-sols-m-d959598.md>

---

**Enthuware OCA Java 8 practice: Operators and Decision Constructs** - 35 questions

> [!NOTE]
> The same questions without the answers: [Ops Decisions Questions](ops-decisions-questions-m-d959598.md).

> [!TIP]
> The correct options are ticked. Notes on individual options follow the answer, then Enthuware's explanation.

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
- [x] (D)  The code will compile correctly and will display `True True` .
- [ ] (E)  The code will compile correctly but will display `True False`

**Answer: D**

- **A:** It is perfectly valid.
- **B:** Any expression that returns a boolean is valid. false and true are valid expressions that return boolean.

**Explanation**

This code can be rewritten as follows:

```java
public class IfTest{
    public static void main(String args[]) {
        if (true) {
            if (false) {
                System.out.println("True False");
            } else {
                System.out.println("True True");
            }
        }
    }
}
```

Notice how the last "else" is associated with the last "if" and not the first "if". Now, the first if condition returns true so the next 'if' will be executed. In the second 'if' the condition returns false so the else part will be evaluated which prints 'True True'.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/wroPakTbuJE>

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

- [x] (A)

  ```java
  public boolean tester(){
      return false;
  }
  ```
- [x] (B)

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

**Answer: A, B**

- **C:** return type is missing.
- **D:** It is a valid method but it will not work for while(tester()) because a while condition expects a boolean or Boolean value.
- **E:** A string cannot be used in while condition. So it has the same problem as above.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/B3xbsx_YkuY>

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
- [x] (B)  Replace `System.out.print(k);` with `System.out.print(k--);`
- [ ] (C)  Replace `System.out.print(k);` with `System.out.print(--k);`
- [ ] (D)  Replace `while(checkIt(k))` with `while(checkIt(--k))` .
- [ ] (E)  Replace return `k-->0?true:false;` with `return` this.k-->0?true:false;

**Answer: B**

- **A:** It will go in an infinite loop.
- **C:** It will print 43210.
- **D:** It will print 4321.
- **E:** This will print 43210.

**Explanation**

Observe that the method parameter `k` in `checkIt` shadows the instance variable `k`. Therefore, any changes made to `k` in `checkIt` will not affect the instance variable `k`. For `checkIt` method to access the instance variable `k`, you need to do `this.k` .

`k-->0` means, first compare the value of `k` with `0`, and then reduce it by 1. (As opposed to `--k>0` , which means, first reduce the value of `k` by `1` and then compare with 0).

In the `printThem` method, `k` refers to the instance variable. You need to reduce it by 1 after each iteration. Therefore, `System.out.print(k--);` will do.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/gP29NT0MRU0>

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
- [x] (C)  true, false, false
- [ ] (D)  true, true, true

**Answer: C**

**Explanation**

Java parses the expression from left to right. Once it realizes that the left operand of a conditional "or" operator has evaluated to true, it does not even try to evaluate the right side expression.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/Yy3I5eMZnXg>

## Question 5

`enthuware.ocajp.i.v8.2.1269` - select 4 options

Which of the following will not give any error at compile time and run time?

- [x] (A)  `if (8 == 81) {}`
- [ ] (B)  `if (x = 3) {}` // assume that x is an int
- [x] (C)  `if (true) {}`
- [x] (D)  `if (bool = false) {}`  //assume that bool is declared as a boolean
- [x] (E)  `if (x == 10 ? true:false) { }` // assume that x is an int

**Answer: A, C, D, E**

- **A:** `8 == 81` is a valid expression that returns false.
- **B:** Because the exp. x = 3 does not return a boolean.
- **D:** Because the expression 'bool = false' returns a boolean ( which happens to be false)

**Explanation**

All an `if(...)` needs is a `boolean` .

`x = 3` is not valid because the return value of this expression is 3 which is not a `boolean` . You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/VVixbqCa--o>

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
- [x] (E)  It will print 14, 25

**Answer: E**

**Explanation**

`a += (a =4)` is same as `a = a + (a=4)` .

First, a's value of 10 is kept aside and (a=4) is evaluated. The statement (a=4) assigns 4 to a and the whole statement returns the value 4. Thus, 10 and 4 are added and assigned back to a.

Same logic applies to `b = b + (b = 5);` as well.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/y4RQmWClZn4>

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

- [x] (A)  1
- [ ] (B)  2
- [ ] (C)  3
- [x] (D)  4
- [x] (E)  5

**Answer: A, D, E**

- **B:** Since one of the operands (9.9) is a double, it wil perform a real division and will print 10.1010101010101
- **C:** Since one of the operands (10.0) is a double, it will perform a real division and will print 10.0

**Explanation**

1. `int k = ((Integer) t).intValue()/10;`

Since both the operands of / are ints, it is a integer division. This means the resulting value is truncated (and not rounded). Therefore, the above statement will print 10 and not 11.

5. `3 + 100/10*2-13` will be parsed as: `3 + (100/10)*2-13` . This is because the precedence of / and \* is same (and is higher than + and -) and since the expression is evaluated from left to right, the operands are grouped on first come first served basis. [This is not the right terminology but you will be able to answer the questions if you remember this rule.] You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/1rg44temrmo>

## Question 8

`enthuware.ocajp.i.v8.2.1088` - select 2 options

Consider:

`o1` and `o2` denote two object references to two different objects of the same class.

Which of the following statements are true?

- [ ] (A)  `o1.equals(o2)` will always be false.
- [ ] (B)  `o1.hashCode() == o2.hashCode()` will always be false.
- [x] (C)  `o1 == o2` will always be false.
- [x] (D)  Nothing can be said about `o1.equals(o2)` regarding what it will return based on the given information.
- [ ] (E)  Nothing can be said about `o1 == o2` .

**Answer: C, D**

- **A:** It depends on how the equals method is overridden. If it is not overridden, then it will return false.
- **B:** `hashCode()` can be overridden and so the given statements is not true.
- **C:** The == operator compares whether the two references are pointing to the same object or not. Here, they are not, so it returns false.
- **D:** It depends on how the class implements this method.
- **E:** It will always return false if references are to two different objects.

**Explanation**

Note that both `equals()` and `hashCode()` methods can be overridden by the programmer so you can't say anything about what they will return without looking at the code.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/-AQxJtdVu8A>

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
- [x] (E)  There is nothing wrong with the code.

**Answer: E**

- **A:** x is an int and int is perfectly valid. long, double, boolean, and float are not valid.
- **B:** While ordering may be important for the logic being implemented in the code, technically, any order is valid.
- **C:** This is not necessary. If there is no break at the end of a case section, the control will fall through to the next case section (even if the case label doesn't match).
- **D:** Any order of case statements is valid.

**Explanation**

Rules for a switch statement

1. Only String, byte, char, short, int, (and their wrapper classes Byte, Character, Short, and Integer), and enums can be used as types of a switch variable. String is allowed since Java 7.

2. The case constants must be assignable to the switch variable. For example, if your switch variable is of class String, your case labels must use Strings as well.

3. The switch variable must be big enough to hold all the case constants. For example, if the switch variable is of type char, then none of the case constants can be greater than 65535 because a char's range is from 0 to 65535. For example, the following will not compile because 200 cannot be assigned to the variable b, which can only hold values from -128 to 127.

```java
byte b = 10;
switch(b){
    case 100 : System.out.print(100); //OK
    case 200 :  System.out.print(200); //will not compile
}
```

4. All case labels should be COMPILE TIME CONSTANTS. This means, you can have literals such as 'a', 5, 10, or a final variable, the value of which is computed at compile time such as int I = 2\*3; For example, the following is valid:

```java
int x = 10;
final int I = 2*3;
switch(x){
   case I : System.out.println(x); //this is valid because I is a compile time constant
}
```

5. No two of the case constant expressions associated with a switch statement may have the same value. 6. The default label is optional and at most one default label may be associated with the same switch statement. 6e de au t abes opt o a a d atost o e de au t abeay be assoc atedtt e sae stcstatee t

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
- [x] (B)  -10
- [ ] (C)  -11
- [ ] (D)  -12

**Answer: B**

**Explanation**

You will need to work out the values of the variables at each line on your worksheet to answer such questions. x1 is -4

x2 is (x1)-- => x2 is first assigned the value of x1 i.e. -4 and then x1 in decremented by 1 to become -5 x3  is ++(x2) => x2 becomes -3 first and  then its value i.e. -3 is assigned to x3

x2>x3 is false so x1++  => x1 becomes -4

therefore -4 + -3 + -3 => -10.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/R-3I_L3ybhA>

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

- [x] (A)  True
- [ ] (B)  False

**Answer: A**

**Explanation**

The following types can be used as a switch variable:

`byte, char, short, int, String`, and enums. Wrapper classes Byte, Character, Short, and Integer are allowed as well. Note that `long, float, double` , and `boolean` are not allowed.

All the case constants should be assignable to the switch variable type. i.e. had there been a case label of 128 ( case 128 : //some code ), it would not have compiled. Because the range of a byte is from -128 to 127 and so 128 is not assignable to 'x'.

The integral value of 'b' is 98, which is less than 127 so Line //1 is fine.

Note: Although it is not required for the exam to know the integral values of characters, it is good to know that all English letters (upper case as well as lower case) as well as 0-9 are below 127 and so are assignable to byte. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/NHiZz_WYimY>

## Question 12

`enthuware.ocajp.i.v8.2.1212` - select 3 options

Which of the following expressions will evaluate to true if preceded by the following code?

```java
String a = "java";
    char[] b = { 'j', 'a', 'v', 'a' };
    String c = new String(b);
    String d = a;
```

- [x] (A)  `(a == d)`
- [ ] (B)  `(b == d)`
- [x] (C)  `(a == "java")`
- [x] (D)  `a.equals(c)`

**Answer: A, C, D**

- **B:** b and d can not even be compared because they are of different types.
- **D:** Note that a == c will be false because doing 'new' creates an entirely new object.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/JmIXY2GgXvQ>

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
- [x] (C)  Call `getString` instead of `getBool` in the switch and also change the case label from `true` to `"true"` .
- [ ] (D)  Remove the default section of the switch block.

**Answer: C**

- **A:** You cannot use a boolean expression in a switch statement and for case statements. So, as it is, the given code will not compile.
- **C:** Strings can be used in a switch.
- **D:** Since there is a break; statement in the previous case block, there is no need to remove the default section. It will not execute anyway.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/08GJGPAxn8M>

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
- [x] (D)  It will not compile.
- [ ] (E)  It will throw an exception at runtime.

**Answer: D**

**Explanation**

It will say the following when compiled:

```java
TestClass.java: incompatible types
found   : boolean
required: int
case x < 5 :        System.out.println("BIG"); break;
TestClass.java: incompatible types
found   : boolean
required: int
case x > 5 :        System.out.println("SMALL");
```

This is because the type of the case labels must be consistent with the type of the switch condition. Here, switch condition is an int, so the case label values must be assignable to the switch condition variable. The expression x<5 is of type boolean, which cannot be assigned it x (since it is an int).

Further, the expression in a switch statement must be of the type char, byte, short, int, Character, Byte, Short, Integer, String, or an enum. It cannot be a boolean. This is another reason the given code will not compile. Further more, the expression in case must generate a constant value. Here, the value of the expression x<5 is not constant. It is variable. So it is invalid.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/KGr0QWAKU90>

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
- [x] (D)

  ```java
  int max(int x, int y){
        if (x > y)  return x;
        return y;
  }
  ```
- [ ] (E)  None of the above.

**Answer: D**

- **A:** The if statement does not return any value so it can not be used the way it is used in (1).
- **B:** It would work if the first return and the corresponding brackets is removed.
- **C:** Neither the switch expression nor the case labels can be of type boolean.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/BdCltRTzRBE>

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
- [x] (D)  24
- [ ] (E)  25
- [ ] (F)  26

**Answer: D**

- **D:** s += (expression) will be converted to s =  s + expression. So the given expression will become: s = s + s + mx(s) + ++s; s = 5 + 5 + mx(5) + 6; s = 5 + 5+ 8 + 6; s = 24;

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/m-nlSse1uCA>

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
- [x] (B)  It will print `true`
- [ ] (C)  It will print `false`
- [ ] (D)  Runtime error.
- [ ] (E)  It will print nothing.

**Answer: B**

**Explanation**

All that `if()` needs is a `boolean` , now `b1 == false` returns `true`, which is a `boolean` and since `b2 = true` is an expression and every expression has a return value (which is the Left Hand Side of the expression), it returns `true`, which is again a `boolean` .

FYI: the return value of expression  `i = 10;`  is `10` (an int).

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/G52XMUjF1Ys>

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

- [x] (A)  true
- [ ] (B)  false
- [ ] (C)  It will not compile.
- [ ] (D)  It will compile but throw an exception at run time.
- [ ] (E)  None of the above.

**Answer: A**

**Explanation**

Object class's `equals()` method just checks whether the two references are pointing to the same location or not. In this case they really are pointing to the same location because of `obj2 = obj1;` so it returns `true`. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/kr8nSOwBWrU>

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
- [x] (C)  Any variable would do.
- [ ] (D)  None of the variable would allow to go.

**Answer: C**

- **C:** since the part before second || is true, the next part is not even evaluated.

**Explanation**

Observe that `(rightTurn && !pedestrian || otherLane)` is `true`, therefore `( ? && !pedestrian && greenLight )` does not matter.

`||` and `&&` are short circuit operators. So, if the first part of the expression ( i.e. part before || ) is true ( or false for && ) the other part is not evaluated at all.

Note that this is not true for | and &. In that case, the whole expression will be evaluated even if the value of the expression can be known by just evaluating first part.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/Dfqr3_PDA_c>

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
- [x] (D)  25

**Answer: D**

- **D:** Multiplication has more precedence than addition. So this will be evaluated as: int a = 1 + 2 + (3 \* 4); 3+12 15
- **D:** int b = 2 \* 3 + 4; 6+4 10
- **D:** So, `total = 25`

**Explanation**

You may get a few very simple questions about operator preference. Simple school math trick of BODMAS can be used to evaluate the expressions.

B Brackets first

O Orders (i.e. Powers and Square Roots, etc.)

DM Division and Multiplication (left-to-right)

AS Addition and Subtraction (left-to-right)

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/_NU1dAHZ-C0>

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
- [x] (B)  It will end without exceptions and will print nothing.
- [ ] (C)  It will print `Go away`
- [ ] (D)  It will print `Go away` and then will throw `ArrayIndexOutOfBoundsException`.
- [ ] (E)  None of the above.

**Answer: B**

**Explanation**

As in C and C++, the Java if statement suffers from the so-called "dangling else problem," The problem is that both the outer if statement and the inner if statement might conceivably own the else clause.

In this example, one might be tempted to assume that the programmer intended the else clause to belong to the outer if statement.

The Java language, like C and C++ and many languages before them, arbitrarily decree that an else clause belongs to the innermost if so as the first if() condition fails (args[0] not being "open") there is no else associated to execute. So, the program does nothing. The else actually is associated with the second if. So had the command line been : `java Test open` , it would have executed the second if and thrown `ArrayIndexOutOfBoundsException`. If the command line had been:

`java Test open xyz` , it would execute the else part(which is associated with the second if) and would have printed `"Go` `away xyz"` .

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
- [x] (E)  `s=aaa sb=bbbaaabbb`

**Answer: E**

**Explanation**

Always remember that Strings are immutable, you cannot change them. In this case, `s` refers to `"aaa"` , and no matter what `testRefs()` method does, the variable `s` of `main()` will keep pointing to the same string `"aaa"` . `StringBuilder` on the other hand, is mutable. So, initially `sb` is pointing to a `StringBuilder` object containing `"bbb"` . Its reference is passed to the `testRefs()` method. In that method, we change the local variable str to point to a new string `"aaa"+"bbb" = "aaabbb"` . Then we append this to `sb`. Therefore sb now contains `"bbbaaabbb"` . Setting the local reference `str` and `sb` (in method `testRefs()` ) to `null`, does not affect the variables `s` and `sb` of the `main()` method.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/WIY5PuRnBsg>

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

- [x] (A)  `int m;`
- [ ] (B)  `long m;`
- [x] (C)  `char m;`
- [ ] (D)  `byte m;`
- [x] (E)  `short m;`

**Answer: A, C, E**

- **A:** m can hold all the case values.
- **B:** long, float, double, and boolean can never be used as a switch variable.
- **C:** m can hold all the case values.
- **D:** m will not be able to hold 128. a byte's range is -128 to 127.
- **E:** m can hold all the case values.

**Explanation**

Rules for a switch statement

1. Only String, byte, char, short, int, (and their wrapper classes Byte, Character, Short, and Integer), and enums can be used as types of a switch variable. String is allowed since Java 7.

2. The case constants must be assignable to the switch variable. For example, if your switch variable is of class String, your case labels must use Strings as well.

3. The switch variable must be big enough to hold all the case constants. For example, if the switch variable is of type char, then none of the case constants can be greater than 65535 because a char's range is from 0 to 65535. For example, the following will not compile because 200 cannot be assigned to the variable b, which can only hold values from -128 to 127.

```java
byte b = 10;
switch(b){
    case 100 : System.out.print(100); //OK
    case 200 :  System.out.print(200); //will not compile
}
```

4. All case labels should be COMPILE TIME CONSTANTS. This means, you can have literals such as 'a', 5, 10, or a final variable, the value of which is computed at compile time such as int I = 2\*3; For example, the following is valid:

```java
int x = 10;
final int I = 2*3;
switch(x){
   case I : System.out.println(x); //this is valid because I is a compile time constant
}
```

5. No two of the case constant expressions associated with a switch statement may have the same value. 6 The default label is optional and at most one default label may be associated with the same switch statement 6. The default label is optional and at most one default label may be associated with the same switch statement.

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
- [x] (D)  It will print 12.
- [ ] (E)  It will print 3 .

**Answer: D**

- **B:** It is not.
- **C:** There is no conflict for resolution of x. The local 'x' simply shadows the member variable 'x'.

**Explanation**

x is first initialized by x = 3, then the value of this expression (i.e. "x = 3"), which is 3, is multiplied by 4 and is again assigned to x. So it prints 12.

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
- [x] (B)

  ```java
  Caught AE
  2 10
  5 2
  ```
- [ ] (C)  2 10

  5 2
- [ ] (D)  It will not compile.

**Answer: B**

**Explanation**

% is the modulus operator. It returns the remainder of a division. Thus, dx = x%5 assigns 0 to dx because 5 divides 10 perfectly (no remainder).

y/dx therefore throws an ArithmeticException because of division by 0, which is caught by the catch block. In the catch block, "Caught AE" is printed" and then dx is set to 2 and dy becomes 20/2 i.e.10 x = x/dx => x becomes 10/2 i.e. 5 and y = y/dy => becomes 20/10 i.e. 2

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
- [x] (B)  9
- [ ] (C)  12
- [ ] (D)  It will not compile.

**Answer: B**

- **B:** Since 9 does not match any of the case labels, it is accepted by default block. In this block, the else part is executed, which sets s to the value of s+4, i.e. 9. Since there is a break in the else block, case 7: is not executed.

## Question 27

`enthuware.ocajp.i.v8.2.1342` - select 3 options

Consider that `str` is a local variable of class `java.lang.String` .

Which of the following lines of code may throw a `NullPointerException` in certain situations? Or a tougher version of the question could be :

Which of the following lines of code are not an example of robust design ?

- [x] (A)  `if ( (str != null) | ( i == str.length() ) )`
- [x] (B)  `if ( (str == null) | ( i == str.length() ) )`
- [x] (C)  `if ( (str != null) || (i == str.length() ) )`
- [ ] (D)  `if ( (str == null) || (i == str.length() ) )`

**Answer: A, B, C**

- **A:** `(i == str.length())` will always be executed so if 'str' is null, then str.length() will throw a NullPointerException.
- **B:** `(i == str.length())` will always be executed so if 'str' is null, then str.length() will throw a NullPointerException.
- **C:** `(i == str.length())` will only be evaluated if (str != null) is false, and (str != null) will be false if 'str' is null. So it will also throw a NullPointerException.
- **D:** `(i == str.length())` will only be evaluated if (str == null) is false, and (str == null) will be false if 'str' is NOT null. So it will NEVER throw a NullPointerException.

**Explanation**

The concept is : `||` and `&&` are short circuiting operation i.e. if the value of the expression can be known by just seeing the first part then the remaining part is not evaluated while `|` and `&` will always let all the parts evaluates. Let's break this down in two cases:

1. Say  `str = null;`

for a, the first part is false and `str.length()` throws `NullPointerException` because str is null. for b, the first part of it is true but it will still evaluate the second part  and as str is null, str.length() throws NullPointerException. Had it been || instead of |, the second part would not have been evaluated and no exception would have been thrown.

for c, the first part of it is false and it will also evaluate the second part which will throw a NullPointerException as str is null. for d, the first part is true, so the second part is not evaluated.

2. Say,  `str = "somestring";` //i.e. str is not null.

for a, the first part is true, so is the second part. No exception is thrown.  Note that second part will still be evaluated although by looking at the first part itself we can tell that the whole expression will return true. for b, the first part is false, and the second part is also true. No exception is thrown.

for c, first part is true, so second part is not evaluated at all. No exception is thrown. for d, first part is false, so it will evaluate second part. No exception is thrown as str is not null. It would be nice if you try to run the following program to understand the concept :

(Uncomment only one of the commented lines one by one).

```java
public class TestClass {
   public static void main(String[] args) {
      int i = 0;
      String s = "";
      //s = null;
      if ((s != null) | ( i==s.length())) {}
      System.out.println("A");
      //s = null;
      if ((s == null) | ( i==s.length())) {}
      System.out.println("B");
      //s = null;
      if ((s != null) || (i==s.length())) {}
      System.out.println("C");
      s = null;
      if ((s == null) || (i==s.length())) {}
      System.out.println("D");
   }
}
```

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
- [x] (C)  `Integer condition = new Integer("1");`
- [ ] (D)  `String condition = "1";`
- [ ] (E)  `short condition = new Short(1);`
- [x] (F)  `Byte condition = 1;`

**Answer: C, F**

- **A:** It will not compile because condition is not initialized before it is used in the switch.
- **B:** long, float, double, and boolean can never be used as a switch variable.
- **D:** Although a String can be used in a switch statement, it will not work here because the case statements in the given code do not use Strings.
- **E:** This is almost a valid option but for the fact that 1 is an int and you can't instantiate a Short object with an int argument. It will, therefore, not compile. `short condition = new Short((short)1);` would have been valid.

**Explanation**

\<a href="sref:2_switch_points">Rules for switch statement\</a>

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
- [x] (B)  It will compile and print `def`
- [ ] (C)  As such it will not compile but it will compile if `calculate(2);` is replaced by `calculate(3);`
- [x] (D)  It will compile for any int values in `calculate(...);`

**Answer: B, D**

**Explanation**

When you try to access a local variable, the compiler makes sure that it is initialized in all the cases. If it finds that there is a case in which it may not be initialized then it flags an error. For example:

```java
int i;
if( somecondition) i = 20;
int k = i;
```

Here, if some condition returns `false` , then i remains uninitialized hence the compiler flags an error. In the given question:

As there is no `break` after `case 2` , `val` will always be initialized in the `switch` block. So it will compile and run fine. Note that it will not compile if `break` is placed after `case 2` because the compiler will figure out that in certain cases `val` may be left uninitialized.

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
- [x] (C)  3
- [ ] (D)  4
- [ ] (E)  Compilation error.

**Answer: C**

**Explanation**

At the beginning, flag is true. In the first if, we do flag = false. Notice that it is not flag == false. It is a single =, which assigns false to flag. Thus, flag becomes false and the condition becomes false therefore 1 is not printed. In the first 'else if', again since flag is false, 2 is not printed. In second 'else if', !flag implies !false, which is true, so 3 is printed. Finally, since an else-if condition has been satisfied, the last else is not executed.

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
- [x] (B)  1
- [ ] (C)  2
- [ ] (D)  true
- [ ] (E)  false

**Answer: B**

**Explanation**

1. All the elements of an array of primitives are automatically initialized by default values, which is 0 for numeric types and false for boolean.

Therefore, ia[1] is 0.

2. = is not same as ==. The statement b = c assigns c (whose value is 1) to b. which is then printed.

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
- [x] (B)  It will print 2.
- [ ] (C)  It will print 3.
- [ ] (D)  It will print 4.
- [ ] (E)  It will print 0.

**Answer: B**

**Explanation**

& and | do not short circuit the expression but && and || do.

As the value of all the expressions ( 1 through 4) can be determined just by looking at the first part, && and || do not evaluate the rest of the expression, so method1() is not called for 2 and 4.

Hence the value of i is incremented only twice.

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
- [x] (D)  Compilation fails.

**Answer: D**

- **D:** The if-else-else is invalid. It should be if , else if, else.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/CidQTtROFq8>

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
- [x] (D)  8
- [ ] (E)  9

**Answer: D**

**Explanation**

The control in the case falls through till reaches the break statement.

Here, switch(4) will take the control to case 4:.

Now since there is no break statement, all the statements till the end will be executed. So j will be incremented 3 time making it 4. finally 4 + 4 i.e. 8 will be returned.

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
- [x] (G)  It will not compile for some other reason.

**Answer: G**

- **E:** There is no problem here because Integer.parseInt() returns an int.
- **F:** There is no problem here. b is in scope for the rest of the switch block.
- **G:** It will not compile because of `if(b)` because `b` is declared in the switch block and it is out of scope after the switch block ends. Pay close attention to question text. It may seem to test you on one concept but actually it could be testing something entirely different.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
