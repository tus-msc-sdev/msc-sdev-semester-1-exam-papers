# Loops Solutions

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Loops Solutions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|----------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 12:34:31          |                    |                     |
| **Modification** | Oct 22, 2022 - 12:34:31          |                    |                     |
|                  |                                  |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959600>
[o-link]: ../pdf/loops-solutions-m-d959600.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/loops-solutions-m-d959600.md>

---

**Enthuware OCA Java 8 practice: Loops** - 36 questions

> [!NOTE]
> The same questions without the answers: [Loops Questions](loops-questions-m-d959600.md).

> [!TIP]
> The correct options are ticked. Notes on individual options follow the answer, then Enthuware's explanation.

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
- [x] (C)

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

**Answer: C**

- **C:** `--k>0` implies, decrement the value of k and then compare with 0. Therefore, the loop will only execute twice, printing 2 and 1.
- **C:** Had it been `k-->0` , it would imply, first compare k with 0, and then decrement k. In this case, the loop would execute thrice, printing 2, 1, and 0.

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
- [x] (E)  None of these.

**Answer: E**

- **A:** Prints: 2 and 3
- **B:** Prints: 2 and 3
- **C:** Prints: 2 and 3
- **D:** Prints: 1 2 and 3

**Explanation**

In such a question it is best to take a sample data such as INT1=1 and INT2=3 and execute the loops mentally. Eliminate the wrong options. In this case, the original loop will print:

=====ORIGINAL ====

1

2

Outputs of all the options are given above (Ignoring the line breaks).

Thus, none of them is same as the original.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/dr8H-wTtySc>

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
- [x] (B)  i=5 j=6
- [ ] (C)  i=5 j=5
- [ ] (D)  i=6 j=5
- [ ] (E)  None of these.

**Answer: B**

**Explanation**

To understand the flow, let us put a print statement in the code:

```java
int i = 1, j = 10;
 int k =1;
 do {
    System.out.println("Iteration "+k+": i=" + i + " j=" + j);
    k++;
    if (i++ > --j) continue;
 } while (i < 5);
 System.out.println("i=" + i + " j=" + j);
```

It generates the following output:

```java
Iteration 1: i=1 j=10
Iteration 2: i=2 j=9
Iteration 3: i=3 j=8
Iteration 4: i=4 j=7
i=5 j=6
```

In the iteration 1, the if comparison goes like this:

`if (1++ > --10 ) continue; => if( 1 > 9 )` . The values of i and j after the if statement are 2 and 9 In the iteration 2, the if comparison goes like this:

`if (2++ > --9 ) continue; => if( 2 > 8 )` . The values of i and j after the if statement are 3 and 8 In the iteration 3, the if comparison goes like this:

`if (3++ > --8 ) continue; => if( 3 > 7 )` . The values of i and j after the if statement are 4 and 7 In the iteration 4, the if comparison goes like this:

`if (4++ > --7 ) continue; => if( 4 > 6 )` . The values of i and j after the if statement are 5 and 6 Now, i is not < 5 so the `while(i<5)` check fails and the loop terminates. So the final values are 5 and 6. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/CQwjr7nMCV8>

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

- [x] (A)  It will not compile.
- [ ] (B)  It will throw an exception at runtime.
- [ ] (C)  It will print numbers from 0 to 8
- [ ] (D)  It will print numbers from 0 to 3
- [ ] (E)  It will print numbers from 0 to 4

**Answer: A**

- **A:** Because `break JILL;` would be valid only when it is within the block of code under the scope of the label `JILL`. In this case, the scope of `JILL` extends only up till `System.out.println(c);` and `break JILL;` is out of the scope of the label.

## Question 5

`enthuware.ocajp.i.v8.2.1279` - select 3 options

Which of the following code snippets will compile without any errors?

(Assume that the statement `int x = 0;` exists prior to the statements below.)

- [ ] (A)  `while (false) { x=3; }`
- [x] (B)  `if (false) { x=3; }`
- [x] (C)  `do{ x = 3; } while(false);`
- [x] (D)  `for( int i = 0; i< 0; i++) x = 3;`

**Answer: B, C, D**

- **C:** In a do- while, the block is ALWAYS executed at least once because the condition check is done after the block is executed. Unlike a while loop, where the condition is checked before the execution of the block.

**Explanation**

while `(false) { x=3; }` is a compile-time error because the statement `x=3;` is not reachable; Similarly, `for( int i = 0; false; i++) x = 3;` is also a compile time error because `x= 3` is unreachable. In `if(false){ x=3; },` although the body of the condition is unreachable, this is not an error because the JLS explicitly defines this as an exception to the rule. It allows this construct to support optimizations through the conditional compilation. For example,

```java
if(DEBUG){ System.out.println("beginning task 1"); }
```

Here, the DEBUG variable can be set to false in the code while generating the production version of the class file, which will allow the compiler to optimize the code by removing the whole if statement entirely from the class file.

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
- [x] (E)  5 5 5

**Answer: E**

**Explanation**

In such type of questions, you will need to work out the values of the loop variables for every iteration (unless you can recognize the pattern) on your worksheet.

Beginning i=0, j=10, count = 0

Iteration 1: i\<j is true, i becomes 1, j becomes 9, count becomes 1

Iteration 2: i\<j is true, i becomes 2, j becomes 8, count becomes 2

Iteration 3: i\<j is true, i becomes 3, j becomes 7, count becomes 3

Iteration 4: i\<j is true, i becomes 4, j becomes 6, count becomes 4

Iteration 5: i\<j is true, i becomes 5, j becomes 5, count becomes 5

Iteration 6: i\<j is false so the while loop is not entered.

Print 5 5 5.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/sHy_QfeFzs0>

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

- [x] (A)  It will print 3, 2 when line 1 is replaced by break;
- [ ] (B)  It will print 3, 2 when line 1 is replaced by continue.
- [x] (C)  It will print 4, 3 when line 1 is replaced by continue.
- [ ] (D)  It will print 4, 4 when line 1 is replaced by i = m++;
- [x] (E)  It will print 3, 3 when line 1 is replaced by i = 4;

**Answer: A, C, E**

- **D:** It will print 4, 5

**Explanation**

This is a simple loop. All you need to do is execute each statement in your head. For example, if line 1 is replaced by break:

```java
1. k=0, m=0
2. iteration 1: i=0
    2.1 k = 1
    2.2 i == 2 is false
    2.3 m = 1
3. iteration 2: i = 1
    3.1 k=2
    3.2 i==2 is false
    3.3 m = 2
4. iteration 3: i = 2
    4.1 k=3
    4.2 i==2 is true
    4.3 break
5. print 3, 2
```

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/yzEdnOYpCP0>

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
- [x] (C)  It will not compile.
- [ ] (D)  It will throw an exception at runtime.

**Answer: C**

- **C:** Remember that a labeled break or continue statement must always exist inside the loop where the label is declared. Here, `if(j == 4) break POINT1;` is a labelled break that is occurring in the second loop while the label POINT1 is declared for the first loop.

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
- [x] (D)  `0 0` will be printed followed by `1 1`.
- [ ] (E)  It will print `0 0` and then `0 1`.

**Answer: D**

**Explanation**

`j` will be less than `1` for only the first iteration. So, first it will print `0, 0`. Next, `i` and `j` are incremented. Because `j` is not less than `1` at the start of the loop, the condition fails and it comes out of the loop. Finally, it will print `1,1`.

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
- [x] (D)  3
- [ ] (E)  4
- [ ] (F)  It will fail to compile.

**Answer: D**

**Explanation**

The while loop runs three times for each element in the dataList. So it will print 2 three times. Here is the complete output:

```java
x, 0
x, 1
x, 2
y, 0
y, 1
y, 2
z, 0
z, 1
z, 2
```

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/ON3lBRrrlOo>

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
- [x] (D)  4, 5
- [ ] (E)  5

**Answer: D**

- **C:** 1 is not valid.

**Explanation**

No 1.

uses '=' instead of '==' for condition which is invalid. The loop condition must be of type boolean. No 2.

uses 'j +=5'. Now, this statement is preceded by 'int i=0,' and that means we are trying to declare variable j. But it is already declared before the for loop. If we remove the int in the initialization part and declare i before the loop then it will work. But if we remove the statement int j = 5; it will not work because compiler will try to do j = j+5 and you can't use the variable before it is initialized. Although the compiler gives a message 'Invalid declaration' for j += 5, it really means the above mentioned thing.

No 3. i is uninitialized.

No 4. is valid. It contains empty initialization part.

No 5.

This is perfectly valid. You can have any number of comma separated statements in initialization and incrementation part. The condition part must contain a single expression that returns a boolean.

All a for loop needs is two semi colons :-

for( ; ; ) {} This is a valid for loop that never ends. A more concise form for the same is : for( ; ; );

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
- [x] (B)

  ```java
  continue;
  and
  //nothing is required
  ```
- [x] (C)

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

**Answer: B, C**

**Explanation**

This is a very simple loop to follow if you know what break and continue do.

break breaks the nearest outer loop. Once a break is encountered, no further iterations of that loop will execute. continue simply starts the next iteration of the loop. Once a continue is encountered, rest of the statements within that loop are ignored (not executed ) and the next iteration is started.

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
- [x] (D)  `i = 0, j = -1`
- [ ] (E)  It will not compile.

**Answer: D**

**Explanation**

The values of i and j in the inner most for loop change as follows:

```java
i = 0 j = 5
i = 0 j = 4
i = 0 j = 3
i = 0 j = 2
i = 0 j = 1
i = 0 j = 0
i = 0 j = -1
```

Therefore, the final println prints `i = 0, j = -1`

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/U3qAkgRV7P8>

## Question 14

`enthuware.ocajp.i.v8.2.1454` - select 1 option

You have been given an array of objects and you need to process this array as follows -

1. Call a method on each object from first to last one by one.

2. Call a method on each object from last to first one by one.

3. Call a method on only those objects at even index (0, 2, 4, 6, etc.)

Which of the following are correct?

- [ ] (A)  Enhanced for loops can be used for all the three tasks.
- [x] (B)  Enhanced for loop can be used for only the first task. For the rest, standard for loops can be used.
- [ ] (C)  Standard for loops can be used for tasks 1 and 2 but not 3.
- [ ] (D)  All the tasks can be performed either by using only standard for loops or by using only enhanced for loops.
- [ ] (E)  Neither standard for loops nor enhanced for loops can be used for all three tasks.

**Answer: B**

**Explanation**

The enhanced for loop is tailor made for processing each element of a collection (or an array) in order. Most importantly, it does not give you an iterating variable that you can manipulate and that makes it impossible to change the order or to skip an element. Therefore, tasks 2 and 3 cannot be done by an enhanced for loop.

The standard for loop is very flexible. It can do pretty much anything. Here is how you can do task 2 and 3 using a standard for loop -

```java
//processing in reverse
for(int i=arr.length-1; i>=0; i--){
  arr[i].m1();
}
//processing alternate
for(int i=0; i<arr.length; i=i+2){
  arr[i].m1();
}
```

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
- [x] (D)  6
- [ ] (E)  7

**Answer: D**

**Explanation**

In the first iteration of for loop, the while loop keeps running till c becomes 6. Now, for all next for loop iteration, the while loop never runs as the flag is false. So final value of c is 6.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/Y3J01bHPcFo>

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
- [x] (D)  1 2 4 5
- [ ] (E)  2 3 5
- [ ] (F)  It will not compile.

**Answer: D**

**Explanation**

For answering such questions, it is best to use a pen and a paper and start executing the code line by line. The i of the outer loop runs from 0 to < ab.length, which is 2. i.e. i will be 0 and then 1. The j of the inner loop runs from 0 to < ab[i].length, which is 3 for the first iteration of the outer for loop and 2 for the second iteration of the outer for loop.

Thus, for the first iteration of the outer for loop - the inner for loop prints ab[0][0] i.e. 1 , ab[0][1] i.e. 2 and then since the if condition is satisfied, the inner loop ends and thesecond iteration of the outer for loop begins. For the second iteration of the outer for loop - the inner for loop prints ab[1][0] i.e. 4 , ab[1][1] i.e. 5. The continue statement in this case is redundant because there is no statement left to execute after continue in the for loop anyway.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/G82d3hMwYZc>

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

- [x] (A)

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

**Answer: A**

**Explanation**

To determine the output you have to run through the loop one iteration at a time in your mind: Iteration 1: s is "a". It is not equal to "b" so, it will print "a", and then "a again".

Iteration 2: s is "b". It is equal to "b", so the first if will execute "continue", which mean the rest of the code in the loop will not be executed (thus b and b again will not be printed), and the next iteration will start. Note that the second if is not executed at all because of the continue in the first if.

Iteration 3: s is "c", both the if conditions are not satisfied. So "c" and "c again" will be printed.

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
- [x] (D)  The program will write 0 to the standard output.
- [ ] (E)  None of the above.

**Answer: D**

**Explanation**

This is just a simple code that is meant to confuse you.

Notice the for statement: for `(int i=10; i<0; i--)` . i is being initialized to 10 and the test is i<0, which is false. Therefore, the control will never get inside the for loop, none of the weird code will be executed, and x will remain 0, which is what is printed.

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

- [x] (A)  19
- [ ] (B)  20
- [ ] (C)  21
- [ ] (D)  22
- [ ] (E)  It will enter an infinite loop.

**Answer: A**

**Explanation**

When the first iteration of outer do-while loop starts, var is 20. Now, the inner loop executes till i becomes 21. Now, the condition for outer do-while is checked, while( 22 < 20 ), [i is 22 because of the last i++>var check], thereby making var 19. And as the condition is false, the outer loop also ends.

So, 19 is printed.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/b-XG-qsGy1c>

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

- [x] (A)  It will not compile.
- [ ] (B)  It will throw an exception at run time.
- [ ] (C)  5
- [ ] (D)  6
- [ ] (E)  7
- [ ] (F)  8

**Answer: A**

- **A:** Observe that the line  `if (value > 4) {` and the rest of the code in the for loop will not execute in any case. It is therefore unreachable code and the compiler will complain about it.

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

- [x] (A)  The code will compile without error and will terminate without problem when run.
- [ ] (B)  The code will fail to compile, since the `continue` can't be used this way.
- [ ] (C)  The code will fail to compile, since the `break` can't be used this way.
- [ ] (D)  The code will fail to compile, since the `for` statement in line 2 is invalid.
- [ ] (E)  The code will compile without error but will never terminate.

**Answer: A**

- **E:** the condition part is 'false' so the control will never go inside the loop.

**Explanation**

A continue statement can occur in and only in loops i.e. for/enhanced-for, while, and do-while loop. A continue statement means: Forget about the rest of the statements in the loop and start the next iteration.

So,

`for (i=1 ;  i<5  ; i++) continue;` just increments the value of i up to 5 because of i++. `for (i=0 ;       ; i++) break;` iterates only once because of the break so the value of i becomes 0. `for (    ; i<5?false:true ;    );` never iterates because i is less than 5 (it is 0 because of //2) and the condition expression is false!

At the end of the code, the value of i is 0.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/OWIiund498w>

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
- [x] (B)  It will not compile.
- [ ] (C)  It will print `hello` 2 times.
- [ ] (D)  It will print `hello` 5 times.
- [ ] (E)  It will print `hello` 4 times.

**Answer: B**

**Explanation**

Note that for is a keyword and so cannot be used as a label. But you can use any other identifier as a label. For example, The following code is valid even though String is a class name and String is also used as an identifier!

```java
String String = "";   //This is valid.
String : for(int i = 0; i< 10; i++) //This is valid too!
{
   for (int j = 0; j< 10; j++){
        if ( i+ j > 10 )  break String;
   }
  System.out.println( "hello");
 }
```

It will print hello 2 times.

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
- [x] (C)  It will print 3.
- [ ] (D)  It will go in an infinite loop.
- [ ] (E)  It will print 1.

**Answer: C**

- **A:** It is perfectly valid because b = !b; returns a boolean, which is what is needed for while condition.
- **C:** The loop body is executed twice and the program will print 3.

**Explanation**

Unlike the 'while(){}' loop, the 'do {} while()' loop executes at least once because the condition is checked after the iteration.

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
- [x] (E)  It will print 1 2 3 4 5 six times.

**Answer: E**

- **A:** There is no problem with the code. The variable j declared in the for loop shadows the instance member j inside the for loop.

**Explanation**

The point to note here is that the j in for loop is different from the instance member j. Therefore, j++ occuring in the for loop doesn't affect the while loop. The for loop prints 1 2 3 4 5.

The while loop runs for the values 0 to 5 i.e. 6 iterations. Thus, 1 2 3 4 5 is printed 6 times. Note that after the end of the while loop the value of j is 6.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/-5gIlATMqKQ>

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

- [x] (A)  As such, the class will compile and print "20 " (without quotes) at the end of its output.
- [x] (B)  It will not compile if line 3 is removed.
- [x] (C)  It will not compile if line 3 is removed and placed before line 1.
- [x] (D)  It will not compile if line 4 is removed and placed before line 3.
- [ ] (E)  Only Option 2, 3, and 4 are correct.

**Answer: A, B, C, D**

- **B:** If //3 is removed, 'i' will be undefined for //4

**Explanation**

The scope of a local variable declared in 'for' statement is the rest of the 'for' statement, including its own initializer. So, when line 3 is placed before line 1, there is a redeclaration of i in the first for() which is not legal. As such, the scope of i's declared in for() is just within the 'for' blocks. So placing line 4 before line 3 will not work since 'i' is not in scope there.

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
- [x] (D)  It will not compile.
- [ ] (E)  It will throw an exception at run time.

**Answer: D**

**Explanation**

Notice the statement :

```java
if(index == 3){
                break;
            }else {
                 continue;
            }
```

In no situation can the control go beyond this statement in the for loop. Therefore,  rest of the statements in the for loop are unreachable and so the code will not compile.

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
- [x] (D)  10
- [ ] (E)  11

**Answer: D**

**Explanation**

The point to note here is that a break without any label breaks the innermost outer loop. So in this case, whenever k>j, the C loop breaks.

You should run the program and follow it step by step to understand how it progresses.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/c7i8E4Qu1Cg>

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
- [x] (B)  3
- [ ] (C)  6
- [ ] (D)  7
- [ ] (E)  9

**Answer: B**

**Explanation**

To understand how this loop works let us put some extra print statements in the innermost loop:

```java
System.out.println("i="+i+" j="+j+" k="+k);
if(k-j>0){
     System.out.println("breaking middle "+j);
     break middle;
}
counter++;
```

This is what it prints:

```java
i=0 j=0 k=0
i=0 j=0 k=1
breaking middle 0
i=1 j=0 k=0
i=1 j=0 k=1
breaking middle 0
i=2 j=0 k=0
i=2 j=0 k=1
breaking middle 0
3
```

The key is that the middle loop is broken as soon as k-j becomes > 0. This happens on every second iteration of inner loop when k is 1 and j is 0 Now when middle is broken inner cannot continue So the next iteration of outer starts when k is 1 and j is 0. Now, when middle is broken inner cannot continue. So the next iteration of outer starts. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/VHARNn8AgAw>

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
- [x] (E)  None of these.

**Answer: E**

**Explanation**

A do-while loop is always executed at least once. So in the first iteration, x is decremented and becomes 9. Now the while condition is tested, which returns true because 9 is less than 10. So the loop is executed again with x = 9. In the loop, x is decremented to 8 and the condition is tested again, which again returns true because 8 is less than 10. As you can see, x keeps on decreasing by one in each iteration and every time the condition x<10 returns true. However, after x reaches -2147483648, which is its MIN_VALUE, it cannot decrease any further and at this time when x-- is executed, the value rolls over to 2147483647, which is Integer.MAX_VALUE. At this time, the condition x<10 fails and the loop terminates.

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
- [x] (B)  5 6
- [ ] (C)  6 6
- [ ] (D)  6 5
- [ ] (E)  4 5

**Answer: B**

**Explanation**

++i < 5 means, increment the value of i and then compare with 5.

Now, Try to work out the values of i and j at every iteration.

To start with, i=0 and j=11. At the time of evaluation of the while condition, i and j are as follows: 1. j = 10 and i=1 (loop will continue because i<5) (Remember that comparison will happen AFTER increment i because it is ++i and not i++.

2. j = 9 and i=2 (loop will continue because i<5).

3. j = 8 and i=3 (loop will continue because i<5).

4. j = 7 and i=4 (loop will continue because i<5).

5. j = 6 and i=5 (loop will NOT continue because i not <5).

So it will print 5 6. (It is print i first and then j).

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/9IbV4LF8ILw>

## Question 31

`enthuware.ocajp.i.v8.2.1013` - select 1 option

Using a break in a while loop causes the loop to break the current iteration and start the next iteration of the loop.

- [ ] (A)  True
- [x] (B)  False

**Answer: B**

**Explanation**

The break statement is to break out of any loop completely. So the current iteration and any other remaining iterations of the loop will not execute.

Control is transferred to the first statement after the loop.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/CmgUxOW5MDw>

## Question 32

`enthuware.ocajp.i.v8.2.1281` - select 1 option

Which of the following statements regarding 'break' and 'continue' are true?

- [x] (A)  break without a label, can occur only in a switch, while, do, or for statement.
- [ ] (B)  continue without a label, can occur only in a switch, while, do, or for statement.
- [ ] (C)  break can never occur without a label.
- [ ] (D)  continue can never occur WITH a label.
- [ ] (E)  None of the above.

**Answer: A**

- **B:** It cannot occur in a switch.

**Explanation**

A break statement with no label attempts to transfer control to the innermost enclosing switch, while, do, or for statement; this statement, which is called the break target, then immediately completes normally. If no switch, while, do, or for statement encloses the break statement, a compile-time error occurs.

A break statement with label Identifier attempts to transfer control to the enclosing labeled statement  that has the same Identifier as its label; this statement, which is called the break target, then immediately completes normally. In this case, the break target need not be a while, do, for, or switch statement.

A continue statement with no label attempts to transfer control to the innermost enclosing while, do, or for statement; this statement, which is called the continue target, then immediately ends the current iteration and begins a new one. If no while, do, or for statement encloses the continue statement, a compile-time error occurs.

A continue statement with label Identifier attempts to transfer control to the enclosing labelled statement that has the same Identifier as its label; that statement, which is called the continue target, then immediately ends the current iteration and begins a new one. The continue target must be a while, do, or for statement or a compile-time error occurs. If no labelled statement with Identifier as its label contains the continue statement, a compile-time error occurs.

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
- [x] (C)  use do-while instead of while.
- [ ] (D)  Use continue instead of break.

**Answer: C**

- **A:** The following is how it can be done using a for loop: for(;!isDone();) { //additional valid code }
- **C:** In the current state, the actual loop breaker condition is coded far away from the while condition. This reduces readability because it isn't immediately known when the loop breaks. Therefore, it should be changed to: do{ } while( !isDone() );

## Question 34

`enthuware.ocajp.i.v8.2.1352` - select 1 option

Using a `continue` in a while loop causes the loop to break the current iteration and start the next iteration of the loop.

- [x] (A)  True
- [ ] (B)  False

**Answer: A**

**Explanation**

A `continue` causes the next iteration of the loop to start without executing the remaining statements in the loop. The updation section (if it is a for loop) and the condition is also checked before the next iteration of the loop is started.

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
- [x] (B)  It will print Sum = 0
- [ ] (C)  It will print Sum = 20
- [ ] (D)  Runtime error.
- [ ] (E)  None of the above.

**Answer: B**

- **B:** Note that the loop condition is sum >20 and not sum <20.
- **C:** Note that the loop condition is sum >20 and not sum <20.

**Explanation**

Read the questions carefully. This is very important. Some questions are easy but you need to read them carefully.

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
- [x] (B)  48
- [ ] (C)  37
- [ ] (D)  36
- [ ] (E)  38

**Answer: B**

**Explanation**

1. The while condition uses post increment operator, which means count is first compared with 11 (and based on this comparison a decision is made whether to execute the loop again or not) and then incremented. So when count is 10, the condition 10<11 is true (that means the loop needs to be executed again) and count is incremented to 11. 2. When count is completely divisible by 3, (i.e. when count is 0, 3, 6, 9) `sum+=count;` is not executed. Thus, the result is the summation of:

1 2 4 5 7 8 10 11

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/0f_D4bxBGKY>


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
