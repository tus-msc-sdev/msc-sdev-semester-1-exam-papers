# Loops Questions

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Loops Questions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|----------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 12:33:59          |                    |                     |
| **Modification** | Oct 22, 2022 - 12:33:59          |                    |                     |
|                  |                                  |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959600>
[o-link]: ../pdf/loops-questions-m-d959600.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/loops-questions-m-d959600.md>

---

**Enthuware OCA Java 8 practice: Loops** - 36 questions

> [!NOTE]
> Answers and explanations: [Loops Solutions](loops-solutions-m-d959600.md).

## Question 1

`enthuware.ocajp.i.v8.2.848` - select 1 option

What will the following code print when compiled and run:

```java
public class TestClass {
    public static void main(String[] args){
        int k = 2;
        do{
            System.out.println(k);
        }while(--k>0);
    }
}
```

- [ ] (A)  `1`
- [ ] (B)

  ```java
  1
  0
  ```
- [ ] (C)

  ```java
  2
  1
  ```
- [ ] (D)

  ```java
  2
  1
  0
  ```
- [ ] (E)  It will keeping printing numbers in an infinite loop.
- [ ] (F)  It will not compile.

## Question 2

`enthuware.ocajp.i.v8.2.963` - select 1 option

Consider the following code snippet:

```java
for(int i=INT1; i<INT2; i++){
    System.out.println(i);
}
```

INT1 and INT2 can be any two integers.

Which of the following will produce the same result?

- [ ] (A)  `for(int i=INT1; i<INT2; System.out.println(++i));`
- [ ] (B)  `for(int i=INT1; i++<INT2; System.out.println(i));`
- [ ] (C)  `int i=INT1; while(i++<INT2) { System.out.println(i); }`
- [ ] (D)  `int i=INT1; do { System.out.println(i); }while(i++<INT2);`
- [ ] (E)  None of these.

## Question 3

`enthuware.ocajp.i.v8.2.1224` - select 1 option

Consider the following code for the main() method:

```java
public static void main(String[] args) throws Exception{
   int i = 1, j = 10;
   do {
      if (i++ > --j) continue;
   } while (i < 5);
   System.out.println("i=" + i + " j=" + j);
}
```

What will be the output when the above code is executed?

- [ ] (A)  i=6 j=6
- [ ] (B)  i=5 j=6
- [ ] (C)  i=5 j=5
- [ ] (D)  i=6 j=5
- [ ] (E)  None of these.

## Question 4

`enthuware.ocajp.i.v8.2.1057` - select 1 option

What will the following code print?

```java
void crazyLoop(){
   int c = 0;
   JACK: while (c < 8){
       JILL: System.out.println(c);
       if (c > 3) break JILL; else c++;
   }
}
```

- [ ] (A)  It will not compile.
- [ ] (B)  It will throw an exception at runtime.
- [ ] (C)  It will print numbers from 0 to 8
- [ ] (D)  It will print numbers from 0 to 3
- [ ] (E)  It will print numbers from 0 to 4

## Question 5

`enthuware.ocajp.i.v8.2.1279` - select 3 options

Which of the following code snippets will compile without any errors?

(Assume that the statement `int x = 0;` exists prior to the statements below.)

- [ ] (A)  `while (false) { x=3; }`
- [ ] (B)  `if (false) { x=3; }`
- [ ] (C)  `do{ x = 3; } while(false);`
- [ ] (D)  `for( int i = 0; i< 0; i++) x = 3;`

## Question 6

`enthuware.ocajp.i.v8.2.1395` - select 1 option

Given:

```java
public class SimpleLoop {
    public static void main(String[] args) {
        int i=0, j=10;
        int count = 0;
        while (i<j) {
            i++;
            j--;
            count++;
        }
        System.out.println(i+" "+j+" "+count);
    }
}
```

What is the result?

- [ ] (A)  6 4 5
- [ ] (B)  6 5 5
- [ ] (C)  6 5 6
- [ ] (D)  6 4 6
- [ ] (E)  5 5 5

## Question 7

`enthuware.ocajp.i.v8.2.1227` - select 3 options

Given the following code, which of these statements are true?

```java
class TestClass{
   public static void main(String args[]){
      int k = 0;
      int m = 0;
      for ( int i = 0; i <= 3; i++){
         k++;
         if ( i == 2){
            // line 1
         }
         m++;
      }
      System.out.println( k + ", " + m );
   }
}
```

- [ ] (A)  It will print 3, 2 when line 1 is replaced by break;
- [ ] (B)  It will print 3, 2 when line 1 is replaced by continue.
- [ ] (C)  It will print 4, 3 when line 1 is replaced by continue.
- [ ] (D)  It will print 4, 4 when line 1 is replaced by i = m++;
- [ ] (E)  It will print 3, 3 when line 1 is replaced by i = 4;

## Question 8

`enthuware.ocajp.i.v8.2.1042` - select 1 option

Consider the following method which is called with an argument of 7:

```java
public void method1(int i){
   int j = (i*30 - 2)/100;
   POINT1 : for(;j<10; j++){
       boolean flag  = false;
       while(!flag){
if(Math.random()>0.5) break POINT1;
       }
   }
  while(j>0){
     System.out.println(j--);
     if(j == 4) break POINT1;
   }
}
```

What will it print?

(Assume that Math.random() return a double between 0.0 and 1.0, not including 1.0)

- [ ] (A)  It will print `1` and `2`
- [ ] (B)  It will print `1` to N where N is a random number.
- [ ] (C)  It will not compile.
- [ ] (D)  It will throw an exception at runtime.

## Question 9

`enthuware.ocajp.i.v8.2.1044` - select 1 option

What will be the output if you run the following program?

```java
public class TestClass{
   public static void main(String args[]){
      int i;
      int j;
      for (i = 0, j = 0 ; j < 1 ; ++j , i++){
         System.out.println( i + " " + j );
      }
      System.out.println( i + " " + j );
   }
}
```

- [ ] (A)  `0 0` will be printed twice.
- [ ] (B)  `1 1` will be printed once.
- [ ] (C)  `0 1` will be printed followed by `1 2`.
- [ ] (D)  `0 0` will be printed followed by `1 1`.
- [ ] (E)  It will print `0 0` and then `0 1`.

## Question 10

`enthuware.ocajp.i.v8.2.1388` - select 1 option

Consider the following code:

```java
String[] dataList = {"x", "y", "z"};
for (String dataElement : dataList) {
    int innerCounter = 0;
    while (innerCounter < dataList.length) {
        System.out.println(dataElement + ", " + innerCounter);
        innerCounter++;
    }
}
```

How many times will the output contain 2?

- [ ] (A)  0
- [ ] (B)  1
- [ ] (C)  2
- [ ] (D)  3
- [ ] (E)  4
- [ ] (F)  It will fail to compile.

## Question 11

`enthuware.ocajp.i.v8.2.1268` - select 1 option

Which of these for statements are valid?

```java
1. for (int i=5; i=0; i--) { }
2.  int j=5;
      for(int i=0, j+=5;  i<j ; i++) {  j--;  }
3. int i, j;
    for (j=10; i<j; j--) { i += 2; }
4. int i=10;
    for ( ; i>0 ; i--) { }
5. for (int i=0, j=10; i<j; i++, --j) {;}
```

- [ ] (A)  1, 2
- [ ] (B)  3, 4
- [ ] (C)  1, 5
- [ ] (D)  4, 5
- [ ] (E)  5

## Question 12

`enthuware.ocajp.i.v8.2.1386` - select 2 options

What can be inserted in the following code so that it will print exactly 2345 when compiled and run?

```java
public class FlowTest {
    static int[] data = {1, 2, 3, 4, 5};
    public static void main(String[] args) {
        for (int i : data) {
            if (i < 2) {
                //insert code1 here
            }
            System.out.print(i);
            if (i == 3) {
                //insert code2 here
            }
        }
    }
}
```

- [ ] (A)

  ```java
  break;
  ```

  and

  ```java
  //nothing is required
  ```
- [ ] (B)

  ```java
  continue;
  and
  //nothing is required
  ```
- [ ] (C)

  ```java
  continue;
  ```

  and

  ```java
  continue;
  ```
- [ ] (D)

  ```java
  break;
  ```

  and

  ```java
  continue;
  ```
- [ ] (E)

  ```java
  break;
  ```

  and

  ```java
  break;
  ```

## Question 13

`enthuware.ocajp.i.v8.2.1032` - select 1 option

What will the following code print?

```java
public class BreakTest{
  public static void main(String[] args){
    int i = 0, j = 5;
    lab1 : for( ; ; i++){
      for( ; ; --j)  if( i >j ) break lab1;
    }
    System.out.println(" i = "+i+", j = "+j);
  }
}
```

- [ ] (A)  `i = 1, j = -1`
- [ ] (B)  `i = 1, j = 4`
- [ ] (C)  `i = 0, j = 4`
- [ ] (D)  `i = 0, j = -1`
- [ ] (E)  It will not compile.

## Question 14

`enthuware.ocajp.i.v8.2.1454` - select 1 option

You have been given an array of objects and you need to process this array as follows -

1. Call a method on each object from first to last one by one.

2. Call a method on each object from last to first one by one.

3. Call a method on only those objects at even index (0, 2, 4, 6, etc.)

Which of the following are correct?

- [ ] (A)  Enhanced for loops can be used for all the three tasks.
- [ ] (B)  Enhanced for loop can be used for only the first task. For the rest, standard for loops can be used.
- [ ] (C)  Standard for loops can be used for tasks 1 and 2 but not 3.
- [ ] (D)  All the tasks can be performed either by using only standard for loops or by using only enhanced for loops.
- [ ] (E)  Neither standard for loops nor enhanced for loops can be used for all three tasks.

## Question 15

`enthuware.ocajp.i.v8.2.1233` - select 1 option

What will the following program print?

```java
class Test{
    public static void main(String args[]){
        int c = 0;
        boolean flag = true;
        for(int i = 0; i < 3; i++){
            while(flag){
                c++;
                if(i>c || c>5) flag = false;
            }
        }
        System.out.println(c);
    }
}
```

- [ ] (A)  3
- [ ] (B)  4
- [ ] (C)  5
- [ ] (D)  6
- [ ] (E)  7

## Question 16

`enthuware.ocajp.i.v8.2.1420` - select 1 option

What will the following code print when compiled and run?

```java
int[][] ab = { {1, 2, 3}, {4, 5} };
for(int i=0; i<ab.length; i++){
    for(int j=0; j<ab[i].length; j++){
        System.out.print(ab[i][j]+" ");
        if(ab[i][j] == 2){
            break;
        }
    }
    continue;
}
```

- [ ] (A)  1 2 3 4 5
- [ ] (B)  1 2
- [ ] (C)  1 3 4 5
- [ ] (D)  1 2 4 5
- [ ] (E)  2 3 5
- [ ] (F)  It will not compile.

## Question 17

`enthuware.ocajp.i.v8.2.849` - select 1 option

What will the following code print when run?

```java
public class TestClass {
    public static void main(String[] args) throws Exception {
        String[] sa = {"a", "b", "c"};
        for(String s :  sa){
            if("b".equals(s)) continue;
            System.out.println(s);
            if("b".equals(s)) break;
            System.out.println(s+" again");
        }
    }
}
```

- [ ] (A)

  ```java
  a
  a again
  c
  c again
  ```
- [ ] (B)

  ```java
  a
  a again
  b
  ```
- [ ] (C)

  ```java
  a
  a again
  b
  b again
  ```
- [ ] (D)

  ```java
  c
  c again
  ```

## Question 18

`enthuware.ocajp.i.v8.2.1099` - select 1 option

What will be the result of attempting to compile and run the following program?

```java
public class TestClass{
   public static void main(String args[]){
      int x  = 0;
      labelA:   for (int i=10; i<0; i--){
         int j = 0;
         labelB:
         while (j < 10){
            if (j > i) break labelB;
            if (i == j){
               x++;
               continue labelA;
            }
            j++;
         }
         x--;
      }
      System.out.println(x);
   }
}
```

- [ ] (A)  It will not compile.
- [ ] (B)  It will go in infinite loop when run.
- [ ] (C)  The program will write 10 to the standard output.
- [ ] (D)  The program will write 0 to the standard output.
- [ ] (E)  None of the above.

## Question 19

`enthuware.ocajp.i.v8.2.1299` - select 1 option

What will the following program print?

```java
class Test{
   public static void main(String args[]){
      int var = 20, i=0;
      do{
         while(true){
         if( i++ > var) break;
         }
      }while(i<var--);
      System.out.println(var);
   }
}
```

- [ ] (A)  19
- [ ] (B)  20
- [ ] (C)  21
- [ ] (D)  22
- [ ] (E)  It will enter an infinite loop.

## Question 20

`enthuware.ocajp.i.v8.2.1413` - select 1 option

What will the following code print when compiled and run?

```java
public class TestClass{
   public static void main(String[] args){
        int[] arr = { 1, 2, 3, 4, 5, 6 };
        int counter = 0;
        for (int value : arr) {
           if (counter >= 5) {
               break;
           } else {
            continue;
           }
           if (value > 4) {
             arr[counter] = value + 1;
           }
           counter++;
        }
        System.out.println(arr[counter]);
   }
}
```

- [ ] (A)  It will not compile.
- [ ] (B)  It will throw an exception at run time.
- [ ] (C)  5
- [ ] (D)  6
- [ ] (E)  7
- [ ] (F)  8

## Question 21

`enthuware.ocajp.i.v8.2.1050` - select 1 option

What will be the result of attempting to compile and run the following program?

```java
class TestClass{
   public static void main(String args[]){
      int i = 0;
      for (i=1 ;  i<5  ; i++) continue;  //(1)
      for (i=0 ;       ; i++) break;       //(2)
      for (    ; i<5?false:true ;    );     //(3)
   }
}
```

- [ ] (A)  The code will compile without error and will terminate without problem when run.
- [ ] (B)  The code will fail to compile, since the `continue` can't be used this way.
- [ ] (C)  The code will fail to compile, since the `break` can't be used this way.
- [ ] (D)  The code will fail to compile, since the `for` statement in line 2 is invalid.
- [ ] (E)  The code will compile without error but will never terminate.

## Question 22

`enthuware.ocajp.i.v8.2.1010` - select 1 option

What will the following program print?

```java
public class TestClass{
  public static void main(String[] args){
     for : for(int i = 0; i< 10; i++){
        for (int j = 0; j< 10; j++){
             if ( i+ j > 10 )  break for;
        }
        System.out.println( "hello");
     }
  }
}
```

- [ ] (A)  It will print `hello` 6 times.
- [ ] (B)  It will not compile.
- [ ] (C)  It will print `hello` 2 times.
- [ ] (D)  It will print `hello` 5 times.
- [ ] (E)  It will print `hello` 4 times.

## Question 23

`enthuware.ocajp.i.v8.2.1270` - select 1 option

What will be the result of attempting to compile and run the following program?

```java
class TestClass{
   public static void main(String args[]){
      boolean b = false;
      int i = 1;
      do{
         i++ ;
      } while (b = !b);
      System.out.println( i );
   }
}
```

- [ ] (A)  The code will fail to compile, 'while' has an invalid condition expression.
- [ ] (B)  It will compile but will throw an exception at runtime.
- [ ] (C)  It will print 3.
- [ ] (D)  It will go in an infinite loop.
- [ ] (E)  It will print 1.

## Question 24

`enthuware.ocajp.i.v8.2.1391` - select 1 option

Given:

```java
package loops;
public class JustLooping {
    private int j;
    void showJ(){
        while(j<=5){
            for(int j=1; j <= 5;){
                System.out.print(j+" ");
                j++;
            }
            j++;
        }
    }
    public static void main(String[] args) {
        new JustLooping().showJ();
    }
}
```

What is the result?

- [ ] (A)  It will not compile.
- [ ] (B)  It will print 1 2 3 4 5 five times.
- [ ] (C)  It will print 1 3 5 five times.
- [ ] (D)  It will print 1 2 3 4 5 once.
- [ ] (E)  It will print 1 2 3 4 5 six times.

## Question 25

`enthuware.ocajp.i.v8.2.1245` - select 4 options

Consider the following class :

```java
class Test{
   public static void main(String[] args){
      for (int i = 0; i < 10; i++) System.out.print(i + " ");  //1
      for (int i = 10; i > 0; i--) System.out.print(i + " ");  //2
      int i = 20;                  //3
      System.out.print(i + " ");   //4
   }
}
```

Which of the following statements are true?

- [ ] (A)  As such, the class will compile and print "20 " (without quotes) at the end of its output.
- [ ] (B)  It will not compile if line 3 is removed.
- [ ] (C)  It will not compile if line 3 is removed and placed before line 1.
- [ ] (D)  It will not compile if line 4 is removed and placed before line 3.
- [ ] (E)  Only Option 2, 3, and 4 are correct.

## Question 26

`enthuware.ocajp.i.v8.2.1411` - select 1 option

What will the following code print when compiled and run?

```java
public class DaysTest{
    static String[] days = {"monday", "tuesday", "wednesday", "thursday", "friday", "saturday",
"sunday" };
    public static void main(String[] args) {
        int index = 0;
        for(String day : days){
            if(index == 3){
                break;
            }else {
                 continue;
            }
            index++;
            if(days[index].length()>3){
                days[index] = day.substring(0,3);
            }
        }
        System.out.println(days[index]);
    }
}
```

- [ ] (A)  `mon`
- [ ] (B)  `thu`
- [ ] (C)  `fri`
- [ ] (D)  It will not compile.
- [ ] (E)  It will throw an exception at run time.

## Question 27

`enthuware.ocajp.i.v8.2.960` - select 1 option

What will the following code print when compiled and run?

```java
class Test{
    public static void main(String args[]){
        int c = 0;
        A: for(int i = 0; i < 2; i++){
            B: for(int j = 0; j < 2; j++){
                C: for(int k = 0; k < 3; k++){
                    c++;
                    if(k>j) break;
                }
            }
        }
        System.out.println(c);
    }
}
```

- [ ] (A)  7
- [ ] (B)  8
- [ ] (C)  9
- [ ] (D)  10
- [ ] (E)  11

## Question 28

`enthuware.ocajp.i.v8.2.1083` - select 1 option

What will the following program print?

```java
class LoopTest{
    public static void main(String args[]) {
        int counter = 0;
        outer:
        for (int i = 0; i < 3; i++) {
            middle:
            for (int j = 0; j < 3; j++) {
                inner:
                for (int k = 0; k < 3; k++) {
                    if (k - j > 0) {
                        break middle;
                    }
                    counter++;
                }
            }
        }
        System.out.println(counter);
    }
}
```

- [ ] (A)  2
- [ ] (B)  3
- [ ] (C)  6
- [ ] (D)  7
- [ ] (E)  9

## Question 29

`enthuware.ocajp.i.v8.2.1356` - select 1 option

How many times will the line marked //1 be called in the following code?

```java
int x = 10;
do{
 x--;
 System.out.println(x);  // 1
}while(x<10);
```

- [ ] (A)  0
- [ ] (B)  1
- [ ] (C)  9
- [ ] (D)  10
- [ ] (E)  None of these.

## Question 30

`enthuware.ocajp.i.v8.2.1120` - select 1 option

What will the following program snippet print?

```java
int i=0, j=11;
do{
   if(i > j) { break; }
   j--;
}while( ++i < 5);
System.out.println(i+"  "+j);
```

- [ ] (A)  5 5
- [ ] (B)  5 6
- [ ] (C)  6 6
- [ ] (D)  6 5
- [ ] (E)  4 5

## Question 31

`enthuware.ocajp.i.v8.2.1013` - select 1 option

Using a break in a while loop causes the loop to break the current iteration and start the next iteration of the loop.

- [ ] (A)  True
- [ ] (B)  False

## Question 32

`enthuware.ocajp.i.v8.2.1281` - select 1 option

Which of the following statements regarding 'break' and 'continue' are true?

- [ ] (A)  break without a label, can occur only in a switch, while, do, or for statement.
- [ ] (B)  continue without a label, can occur only in a switch, while, do, or for statement.
- [ ] (C)  break can never occur without a label.
- [ ] (D)  continue can never occur WITH a label.
- [ ] (E)  None of the above.

## Question 33

`enthuware.ocajp.i.v8.2.916` - select 1 option

Consider the following code written by a new developer:

```java
while(true){
        //additional valid code
        if(isDone()) break;
}
```

What can be done to make this code more readable?

- [ ] (A)  Use a for loop
- [ ] (B)  Use the enhanced for loop
- [ ] (C)  use do-while instead of while.
- [ ] (D)  Use continue instead of break.

## Question 34

`enthuware.ocajp.i.v8.2.1352` - select 1 option

Using a `continue` in a while loop causes the loop to break the current iteration and start the next iteration of the loop.

- [ ] (A)  True
- [ ] (B)  False

## Question 35

`enthuware.ocajp.i.v8.2.1090` - select 1 option

What is the effect of compiling and running the code shown in exhibit?

```java
public class TestClass{
   public static void main (String args []){
      int sum = 0;
      for (int i = 0, j = 10; sum > 20; ++i, --j)      // 1
      {
         sum = sum+ i + j;
      }
      System.out.println("Sum = " + sum);
   }
}
```

- [ ] (A)  Compile time error at line 1.
- [ ] (B)  It will print Sum = 0
- [ ] (C)  It will print Sum = 20
- [ ] (D)  Runtime error.
- [ ] (E)  None of the above.

## Question 36

`enthuware.ocajp.i.v8.2.1016` - select 1 option

What will the following code snippet print?

```java
int count = 0, sum = 0;
do{
       if(count % 3 == 0) continue;
       sum+=count;
}
while(count++ < 11);
System.out.println(sum);
```

- [ ] (A)  49
- [ ] (B)  48
- [ ] (C)  37
- [ ] (D)  36
- [ ] (E)  38


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
