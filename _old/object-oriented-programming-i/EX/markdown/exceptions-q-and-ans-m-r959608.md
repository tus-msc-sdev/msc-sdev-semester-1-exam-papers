# 8 - Exceptions ( Q and Solutions pdf)

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 8 - Exceptions ( Q and Solutions pdf)][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|--------------------------------------------------------|--------------------|---------------------|
| **Modification** | Nov 28, 2023 - 16:00:40                                |                    |                     |
|                  |                                                        |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=959608>
[o-link]: ../pdf/exceptions-q-and-ans-m-r959608.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/exceptions-q-and-ans-m-r959608.md>

---

**Enthuware OCA Java 8 practice: Exceptions** - 37 questions

> [!TIP]
> The correct options are ticked. Notes on individual options follow the answer, then Enthuware's explanation.

## Question 1

`enthuware.ocajp.i.v8.2.1223` - select 3 options

Consider the following hierarchy of Exception classes :

```java
java.lang.RuntimeException
  +-------- IndexOutOfBoundsException
                  +---------ArrayIndexOutOfBoundsException, StringIndexOutOfBoundsException
```

Which of the following statements are correct for a method that can throw `ArrayIndexOutOfBounds` as well as `StringIndexOutOfBounds` Exceptions but does not have try catch blocks to catch the same?

- [ ] (A)  The method calling this method will either have to catch these 2 exceptions or declare them in its `throws` clause.
- [x] (B)  It is ok if it declares just `throws ArrayIndexOutOfBoundsException`
- [ ] (C)  It must declare `throws ArrayIndexOutOfBoundsException, StringIndexOutOfBoundsException`
- [x] (D)  It is ok if it declares just `throws IndexOutOfBoundsException`
- [x] (E)  It does not need to declare any throws clause.

**Answer: B, D, E**

**Explanation**

Note that both the exceptions are `RuntimeExceptions` so there is no need to catch these. But it is ok even if the method declares them explicitly.

## Question 2

`enthuware.ocajp.i.v8.2.1046` - select 3 options

What will be the output of the following program:

```java
public class TestClass{
   public static void main(String args[]){
      try{
         m1();
      }catch(IndexOutOfBoundsException e){
         System.out.println("1");
         throw new NullPointerException();
      }catch(NullPointerException e){
         System.out.println("2");
         return;
      }catch (Exception e) {
         System.out.println("3");
      }finally{
         System.out.println("4");
      }
      System.out.println("END");
   }
   static void m1(){
      System.out.println("m1 Starts");
      throw new IndexOutOfBoundsException( "Big Bang " );
   }
}
```

- [x] (A)  The program will print `m1 Starts` .
- [x] (B)  The program will print `m1 Starts, 1` and `4`, in that order.
- [ ] (C)  The program will print `m1 Starts, 1` and `2`, in that order.
- [ ] (D)  The program will print `m1 Starts, 1, 2` and `4` in that order.
- [x] (E)  `END` will not be printed.

**Answer: A, B, E**

**Explanation**

The `IndexOutOfBoundsException` is handled by the first catch block. Inside this block, a new `NullPointerException` is thrown. As this exception is not thrown inside the try block, it will not be caught by any of the remaining catch blocks. It will actually be sent to the caller of the `main()` method after the `finally` block is executed. (Hence '4' in the output.) The code that prints `END` is never reached, since the `NullPointerException` remains uncaught after the execution of the finally block.

At the end a stack trace for the `NullPointerException` will be printed.

## Question 3

`enthuware.ocajp.i.v8.2.1311` - select 1 option

Which exact exception class will the following class throw when compiled and run?

```java
class Test{
   public static void main(String[] args) throws Exception{
      int[] a = null;
      int i = a [ m1() ];
   }
   public static int m1() throws Exception{
      throw new Exception("Some Exception");
   }
}
```

- [ ] (A)  NullPointerException
- [ ] (B)  ArrayIndexOutOfBoundsException
- [x] (C)  Exception
- [ ] (D)  RuntimeException

**Answer: C**

**Explanation**

A `NullPointerException` never occurs because the index expression must be completely evaluated before any part of the indexing operation occurs, and that includes the check as to whether the value of the left-hand operand is null. If the array reference expression produces `null` instead of a reference to an array, then a `NullPointerException` is thrown at runtime, but only after all parts of the array reference expression have been evaluated and only if these evaluations completed normally.

In an array access, the expression to the left of the brackets appears to be fully evaluated before any part of the expression within the brackets is evaluated.

Note that if evaluation of the expression to the left of the brackets completes abruptly, no part of the expression within the brackets will appear to have been evaluated.

Here, `m1()` is called first, which throws Exception and so `a` is never accessed and `NullPointerException` is never thrown. Meaning of "the expression to the left of the brackets appears to be fully evaluated":

Consider this line of code:

```java
Object o = getArray()[getIndex()];
```

(Assume that the method getArray returns an object array and getIndex returns an int)

1. The expression to the left of the brackets is evaluated first. So, first `getArray()` will be called. This gives the reference to the array. It could be `null` as well. (But if the `getArray()` method throws an exception, the rest of the statement will not be evaluated i.e. `getIndex()` will not be called.)

2. Now, the expression in the brackets is evaluated, therefore, `getIndex()` will be called, which will give you the index. If `getIndex()` throws an exception then step 3 will not happen.

3. Finally, the index will be applied on the array (whose reference was returned in step 1). At this time, if the array reference is `null`, you will get a `NullPointerException` .

## Question 4

`enthuware.ocajp.i.v8.2.1385` - select 1 option

What will the following code print when compiled and run?

(Assume that MySpecialException is an unchecked exception.)

```java
1. public class ExceptionTest {
2.    public static void main(String[] args) {
3.        try {
4.            doSomething();
5.        } catch (MySpecialException e) {
6.            System.out.println(e);
7.        }
8.    }
9.
10.    static void doSomething() {
11.        int[] array = new int[4];
12.        array[4] = 4;
13.        doSomethingElse();
14.    }
15.
16.    static void doSomethingElse() {
17.        throw new MySpecialException("Sorry, can't do something else");
18.    }
}
```

- [ ] (A)  It will not compile.
- [x] (B)

  ```java
  Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: 4
      at ExceptionTest.doSomething(ExceptionTest.java:12)
      at ExceptionTest.main(ExceptionTest.java:4)
  ```
- [ ] (C)

  ```java
  Exception in thread "main" MySpecialException: 4
      at ExceptionTest.doSomethingElse(ExceptionTest.java:17)
      at ExceptionTest.doSomething(ExceptionTest.java:12)
      at ExceptionTest.main(ExceptionTest.java:4)
  ```
- [ ] (D)

  ```java
  Exception in thread "main" MySpecialException: Sorry, can't do something else
      at ExceptionTest.doSomethingElse(ExceptionTest.java:17)
      at ExceptionTest.doSomething(ExceptionTest.java:12)
      at ExceptionTest.main(ExceptionTest.java:4)
  ```
- [ ] (E)

  ```java
  Exception in thread "main" MySpecialException: Sorry, can't do something else
      at ExceptionTest.doSomethingElse(ExceptionTest.java:17)
      at ExceptionTest.doSomething(ExceptionTest.java:13)
      at ExceptionTest.main(ExceptionTest.java:4)
  ```

**Answer: B**

**Explanation**

Since the length of array is only 4, you can't do `array[4]` , because that would access the 5th element. Hence, an `ArrayIndexOutOfBoundsException` will be thrown at line 12. Line 13 will not even be executed. Since the exception is not caught anywhere, it will be thrown out to the JVM, which will print the stack trace of the exception.

## Question 5

`enthuware.ocajp.i.v8.2.967` - select 1 option

What will the following code print when compiled and run?

```java
abstract class Calculator{
   abstract void calculate();
   public static void main(String[] args){
      System.out.println("calculating");
      Calculator x = null;
      x.calculate();
   }
}
```

- [ ] (A)  It will not compile.
- [ ] (B)  It will not print anything and will throw `NullPointerException`
- [x] (C)  It will print `calculating` and then throw `NullPointerException` .
- [ ] (D)  It will print `calculating` and will throw `NoSuchMethodError`
- [ ] (E)  It will print `calculating` and will throw `MethodNotImplementedException`

**Answer: C**

- **A:** It will compile without any issue.
- **C:** After printing, when it tries to call `calculate()` on `x`, it will throw `NullPointerException` since `x` is `null`.

## Question 6

`enthuware.ocajp.i.v8.2.1412` - select 1 option

Checked exceptions are meant for...

- [x] (A)  exceptional conditions external to an application that a well written application should anticipate and from which it can

  recover.
- [ ] (B)  exceptional conditions external to the program  that a well written program cannot anticipate but should recover from.
- [ ] (C)  exceptional conditions from which recovery is difficult or impossible.
- [ ] (D)  exceptional situations internal to an application that the application can anticipate but cannot recover from.

**Answer: A**

- **A:** Note that here recovery doesn't necessarily mean to keep functioning normally. It means that the program shouldn't just crash. If it absolutely cannot proceed, it should notify the user appropriately and then end gracefully.
- **C:** Errors are meant for this purpose.
- **D:** Generally, if the exception is caused by problems internal to the program, a RuntimeException is used.

**Explanation**

There are multiple view points regarding checked and and unchecked exceptions. As per the official Java tutorial ( <http://docs.oracle.com/javase/tutorial/essential/exceptions/runtime.html> ) :  If a client can reasonably be expected to recover from an exception, make it a checked exception. If a client cannot do anything to recover from the exception, make it an unchecked exception.

Here, the client basically means the caller of a method.

Another way to look at exceptions is to see the cause of the exception in terms of whether it is internal or external to the program's code. For example, an incorrectly written code may try to access a reference pointing to null, or it may try to access an array beyond its length. These are internal sources of exception. Here, using runtime exceptions is appropriate because ideally these problems should be identified while testing and should not occur when the program is ready for deployment.

On the other hand, a program interacting with files may not be able to do its job at all if a file is not available but it should anticipate this situation. This is an external source of an exception and has nothing to do with a program's code as such. It is therefore appropriate to use a checked exception here.

## Question 7

`enthuware.ocajp.i.v8.2.1236` - select 1 option

What will the following program print?

```java
public class TestClass{
  public static void main(String[] args){
     int x = 1;
     int y = 0;
     if( x/y ) System.out.println("Good");
     else  System.out.println("Bad");
  }
}
```

- [ ] (A)  Good
- [ ] (B)  Bad
- [ ] (C)  Exception at runtime saying division by Zero.
- [x] (D)  It will not compile.
- [ ] (E)  None of the above.

**Answer: D**

- **D:** You need a boolean in the 'if' condition. Here, compiler sees that there is no way x/y can produce a boolean so it generates an error at compile time.

## Question 8

`enthuware.ocajp.i.v8.2.864` - select 2 options

Java Exceptions is a mechanism ..

- [ ] (A)  for dealing with unexpected user inputs.
- [x] (B)  that you can use to determine what to do when something unexpected happens.
- [x] (C)  for logging unexpected behavior.
- [ ] (D)  to ensure that the program runs even if something unexpected happens.
- [ ] (E)  that the VM uses to exit the program when something unexpected happens.

**Answer: B, C**

- **B:** Exceptions provide the means to separate the details of what to do when something out of the ordinary happens from the main logic of a program. Once you get an exception, you can catch it and in the catch block you can determine what actions should be taken based on the situation. Thus, the actions that you have to take under exceptional circumstances are isolated from the main flow of the program and improves clarity of the code.
- **C:** once you catch an exception, you can log the details.
- **D:** While it is possible to keep the program "running", in case of an exception, that is not what exceptions mechanism is meant for. Exceptions provide the means to separate the details of what to do when something out of the ordinary happens from the main logic of a program.

**Explanation**

The actual exam contains several questions on exceptions that contain vague statements. It is not possible to determine what exactly is meant by a particular option and so our answers are based on our interpretation of the options. To answer such questions, we recommend you to go through the following trail that explains the exceptions from Oracle's perspective: <http://docs.oracle.com/javase/tutorial/essential/exceptions/>

## Question 9

`enthuware.ocajp.i.v8.2.1254` - select 1 option

What will the following code print when run?

```java
public class Test{
static String j = "";
public static void method( int i){
  try{
   if(i == 2){
     throw new Exception();
   }
   j += "1";
  }
  catch (Exception e){
   j += "2";
   return;
  }
  finally{
   j += "3";
  }
  j += "4";
}
public static void main(String args[]){
  method(1);
  method(2);
  System.out.println(j);
}
}
```

- [ ] (A)  13432
- [x] (B)  13423
- [ ] (C)  14324
- [ ] (D)  12434
- [ ] (E)  12342

**Answer: B**

**Explanation**

Try to follow the flow of control :

1. in method(1) : i is not 2 so, j gets "1" then finally is executed which makes j = "13" and then the last statement (j +=4) is executed which makes j = "134".

2. in method(2) : i is 2, so it goes in the if block which throws an exception. So none of the statements of try block are executed and control goes to catch which makes j = "1342", then finally makes j = "13423" and the control is returned. Note that the last statement ( j+=4) is not executed as there was an exception thrown in the try block, which cause the control to go to the catch block, which in turn has a return.

## Question 10

`enthuware.ocajp.i.v8.2.1348` - select 1 option

Which digits and in what order will be printed when the following program is run?

```java
public class TestClass{
   public static void main(String args[]){
      int k = 0;
      try{
         int i = 5/k;
      }
      catch (ArithmeticException e){
         System.out.println("1");
      }
      catch (RuntimeException e){
         System.out.println("2");
         return ;
      }
      catch (Exception e){
         System.out.println("3");
      }
      finally{
         System.out.println("4");
      }
      System.out.println("5");
   }
}
```

- [ ] (A)  The program will print 5.
- [ ] (B)  The program will print 1 and 4, in that order.
- [ ] (C)  The program will print 1, 2 and 4, in that order.
- [x] (D)  The program will print 1, 4 and 5, in that order.
- [ ] (E)  The program will print 1,2, 4 and 5, in that order.

**Answer: D**

**Explanation**

Division by 0 throws a `java.lang.ArithmeticException`, which is a `RuntimeException` . This is caught by the first catch clause because it is the first block that can handle `ArithmeticException` . This prints 1. Now, as the exception is already handled, control goes to finally which prints 4 and then the try/catch/finally ends and 5 is printed. Remember : finally is always executed even if try or catch return; (Except when there is System.exit() in try or catch.)

## Question 11

`enthuware.ocajp.i.v8.2.1172` - select 2 options

Considering the following program, which of the options are true?

```java
public class FinallyTest{
   public static void main(String args[]){
      try{
          if (args.length == 0) return;
          else throw new Exception("Some Exception");
      }
      catch(Exception e){
          System.out.println("Exception in Main");
      }
      finally{
          System.out.println("The end");
      }
   }
}
```

- [x] (A)  If run with no arguments, the program will only print 'The end'.
- [ ] (B)  If run with one argument, the program will only print 'The end'.
- [x] (C)  If run with one argument, the program will print 'Exception in Main' and 'The end'.
- [ ] (D)  If run with one argument, the program will only print 'Exception in Main'.
- [ ] (E)  If run with no arguments, the program will not print anything.
- [ ] (F)  If run with no arguments, the program will generate a stack trace on the console.

**Answer: A, C**

**Explanation**

There are two points to understand here:

1. Even if the program is executed without any arguments, the 'args' is NOT NULL. In such case it will be initialized to an array of Strings containing zero elements.

2. The finally block is always executed, no matter how control leaves the try block. Only if, in a try or catch block, System.exit() is called then finally will not be executed.

## Question 12

`enthuware.ocajp.i.v8.2.1260` - select 1 option

What will be the output of the following class.

```java
class Test{
   public static void main(String[] args){
      int j = 1;
      try{
         int i = doIt() / (j = 2);
      } catch (Exception e){
         System.out.println(" j = " + j);
      }
   }
   public static int doIt() throws Exception {  throw new Exception("FORGET IT");  }
}
```

- [x] (A)  It will print `j = 1;`
- [ ] (B)  It will print `j = 2;`
- [ ] (C)  The value of j cannot be determined.
- [ ] (D)  It will not compile.
- [ ] (E)  None of the above.

**Answer: A**

**Explanation**

If evaluation of the left-hand operand of a binary operator completes abruptly, no part of the right-hand operand appears to have been evaluated.

So, as `doIt()` throws exception, `j = 2` never gets executed.

## Question 13

`enthuware.ocajp.i.v8.2.1048` - select 1 option

What will be the result of attempting to compile and run the following program?

```java
public class TestClass{
   public static void main(String args[]){
      try{
         RuntimeException re = null;
         throw re;
      }
      catch(Exception e){
         System.out.println(e);
      }
   }
}
```

- [ ] (A)  The code will fail to compile, since `RuntimeException` cannot be caught by catching an Exception.
- [ ] (B)  The program will fail to compile, since `re` is `null`.
- [ ] (C)  The program will compile without error and will print `java.lang.RuntimeException` when run.
- [x] (D)  The program will compile without error and will print `java.lang.NullPointerException` when run.
- [ ] (E)  The program will compile without error and will run and print `null`.

**Answer: D**

- **A:** `RuntimeException` can be caught by `catch(Exception e)` statement because `RuntimeException` is a subclass of `Exception` .
- **D:** A `NullPointerException` will be thrown if the expression given to the throw statement results in a null pointer.

**Explanation**

The try block generates `NullPointerException` which will be caught by the catch block.

## Question 14

`enthuware.ocajp.i.v8.2.1347` - select 3 options

Consider the following code...

```java
class MyException extends Exception {}
public class TestClass{
     public void myMethod() throws XXXX{
         throw new MyException();
     }
}
```

What can replace XXXX?

- [x] (A)  MyException
- [x] (B)  Exception
- [ ] (C)  No throws clause is necessary
- [x] (D)  Throwable
- [ ] (E)  RuntimeException

**Answer: A, B, D**

- **B:** Because Exception is a superclass of MyException.
- **C:** It is needed because MyException is a checked exception. Any exception that extends java.lang.Exception but is not a subclass of java.lang.RuntimeException is a checked exception.
- **D:** Because Throwable is a super class of Exception.

**Explanation**

You can use `Throwable` as well as `Exception` as both of them are super classes of `MyException` . `RuntimeException` (and its subclasses such as `NullPointerException` and `ArrayIndexOutOfBoundsException`) is not a checked exception. So it cannot cover for `MyException` which is a checked exception.

You cannot use `Error` as well because it is not in the hierarchy of `MyException` , which is Object <- Throwable <- Exception <- MyException.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/zHm08AMZ5N4>

## Question 15

`enthuware.ocajp.i.v8.2.1350` - select 1 option

What will the following code snippet print:

```java
Float f = null;
try{
   f = Float.valueOf("12.3");
   String s = f.toString();
   int i = Integer.parseInt(s);
   System.out.println(""+i);
}
catch(Exception e){
   System.out.println("trouble : "+f);
}
```

- [ ] (A)  12
- [ ] (B)  13
- [ ] (C)  trouble : null
- [x] (D)  trouble : 12.3
- [ ] (E)  trouble : 0.0

**Answer: D**

**Explanation**

`f = Float.valueOf("12.3");` executes without any problem.

`int i = Integer.parseInt(s);` throws a `NumberFormatException` because `12.3` is not an integer. Thus, the catch block prints trouble : `12.3`

## Question 16

`enthuware.ocajp.i.v8.2.1365` - select 4 options

Which of the following standard java exception classes extend `java.lang.RuntimeException`?

- [x] (A)  `java.lang.SecurityException`
- [x] (B)  `java.lang.ClassCastException`
- [x] (C)  `java.lang.NullPointerException`
- [ ] (D)  `java.lang.CloneNotSupportedException`
- [x] (E)  `java.lang.IndexOutOfBoundsException`

**Answer: A, B, C, E**

- **A:** `SecurityException extends RuntimeException`: It is thrown by the security manager upon security violation. For example, when a java program runs in a sandbox (such as an applet) and it tries to use prohibited APIs such as File I/O, the security manager throws this exception. Since this exception is explicitly thrown using the new keyword by a security manager class, it can be considered to be thrown by the application programmer.
- **B:** `ClassCastException extends RuntimeException`: Usually thrown by the JVM. Thrown to indicate that the code has attempted to cast an object to a subclass of which it is not an instance. For example, the following code generates a `ClassCastException` : Object x = new Integer(0); System.out.println((String)x);
- **C:** `NullPointerException extends RuntimeException`: Usually thrown by the JVM. Thrown when an application attempts to use `null` in a case where an object is required. These include: Calling the instance method of a null object. Accessing or modifying the field of a null object. Taking the length of null as if it were an array. Accessing or modifying the slots of null as if it were an array. Throwing null as if it were a Throwable value. Applications should throw instances of this class to indicate other illegal uses of the null object.
- **D:** public class CloneNotSupportedException extends Exception Thrown to indicate that the clone method in class Object has been called to clone an object, but that the object's class does not implement the Cloneable interface. Applications that override the clone method can also throw this exception to indicate that an object could not or should not be cloned.
- **E:** `IndexOutOfBoundsException extends RuntimeException`: Usually thrown by the JVM. Thrown to indicate that an index of some sort (such as to an array, to a string, or to a vector) is out of range.  Applications can subclass this class to indicate similar exceptions. `ArrayIndexOutOfBoundsException and StringIndexOutOfBoundsException` both extend `IndexOutOfBoundsException`.

**Explanation**

The other two exceptions you should know about are:

`IllegalArgumentException` extends `RuntimeException` : If a parameter passed to a method is not valid. Usually thrown by the application.

`IllegalStateException extends RuntimeException`: Signals that a method has been invoked at an illegal or inappropriate time. In other words, the Java environment or Java application is not in an appropriate state for the requested operation. Usually thrown by the application.

## Question 17

`enthuware.ocajp.i.v8.2.1006` - select 1 option

What will be the result of compiling and running the following program ?

```java
class NewException extends Exception {}
class AnotherException extends Exception {}
public class ExceptionTest{
   public static void main(String [] args) throws Exception{
      try{
         m2();
      }
      finally{ m3(); }
    }
    public static void m2() throws NewException{  throw new NewException();  }
    public static void m3() throws AnotherException{  throw new AnotherException();  }
}
```

- [x] (A)  It will compile but will throw `AnotherException` when run.
- [ ] (B)  It will compile but will throw `NewException` when run.
- [ ] (C)  It will compile and run without throwing any exceptions.
- [ ] (D)  It will not compile.
- [ ] (E)  None of the above.

**Answer: A**

**Explanation**

`m2()` throws `NewException` , which is not caught anywhere. But before exiting out of the main method, finally must be executed. Since finally throw `AnotherException` (due to a call to `m3()` ), the `NewException` thrown in the try block ( due to call to `m2()` ) is ignored and `AnotherException` is thrown from the main method.

## Question 18

`enthuware.ocajp.i.v8.2.1000` - select 1 option

What will the following code print when run?

```java
public class Test {
    static String s = "";
    public static void m0(int a, int b) {
        s += a;
        m2();
        m1(b);
    }
    public static void m1(int i) {
        s += i;
    }
    public static void m2() {
        throw new NullPointerException("aa");
    }
    public static void m() {
        m0(1, 2);
        m1(3);
    }
    public static void main(String args[]) {
        try {
            m();
        } catch (Exception e) {
        }
        System.out.println(s);
    }
}
```

- [x] (A)  1
- [ ] (B)  12
- [ ] (C)  123
- [ ] (D)  2
- [ ] (E)  It will throw exception at runtime.

**Answer: A**

**Explanation**

Try to follow the control flow:

1. `m()` calls `m0(1, 2)` .

2. `m0(1, 2)` first executes `s += 1` (so s is now 1) and then calls `m2()`.

3. Now, `m2()` throws an exception which is not caught by `m2()` so it is propagated back to `m0(1, 2)` . Since, within m0 method, the call to `m2()` is not wrapped in a try catch block, this exception further propagates up to `m()`. ( The next line in `m0(1, 2)` , which is `m1(2)` , is not executed ).

4. Again, `m()` also does not have the try catch block so the same exception is further propagated up to the`main()` method. ga,`()` a so doesota e t e t y catcb ocso t e sae e cept os u t e p opagated up to t e`a()`et od (The next line in `m()`, which is a call to `m1(3)` is not called).

4. In main method, the call to `m()` is wrapped in a try catch block and so the exception is handled here. 5. Finally, s stays as "1".

The point to note here is that if you do not catch an exception, it is propagated up the stack of method calls until it is handled. If nobody handles it, the JVM handles that exception and kills the thread. If that thread is the only user thread running, the program ends.

## Question 19

`enthuware.ocajp.i.v8.2.1301` - select 1 option

What is wrong with the following code written in a single file named TestClass.java?

```java
class SomeThrowable extends Throwable { }
class MyThrowable extends SomeThrowable { }
public class TestClass{
   public static void main(String args[]) throws SomeThrowable{
      try{
         m1();
      }catch(SomeThrowable e){
         throw e;
      }finally{
         System.out.println("Done");
      }
   }
   public static void m1() throws MyThrowable{
      throw new MyThrowable();
   }
}
```

- [ ] (A)  The main declares that it throws `SomeThrowable` but throws `MyThrowable` .
- [ ] (B)  You cannot have more than 2 classes in one file.
- [ ] (C)  The catch block in the main method must declare that it catches `MyThrowable` rather than `SomeThrowable` .
- [x] (D)  There is nothing wrong with the code and `Done` will be printed.

**Answer: D**

- **A:** That's OK. You can put a Super class in the throws clause and then you can throw any subclass exception.
- **B:** You sure can. The only limitation is you can have only one top level public class in a file.
- **C:** You can catch a subclass exception in the catch clause that catches a super class.
- **D:** `Done` will be followed by an exception. Finally is always executed (Only exception is `System.exit();` )

## Question 20

`enthuware.ocajp.i.v8.2.959` - select 1 option

What will the following class print ?

```java
class Test{
   public static void main(String[] args){
      int[][] a = { { 00, 01 }, { 10, 11 } };
      int i = 99;
      try {
         a[val()][i = 1]++;
      } catch (Exception e) {
         System.out.println( i+", "+a[1][1]);
      }
   }
   static int val() throws Exception {
     throw new Exception("unimplemented");
   }
}
```

- [x] (A)  99 , 11
- [ ] (B)  1 , 11
- [ ] (C)  1 and an unknown value.
- [ ] (D)  99 and an unknown value.
- [ ] (E)  It will throw an exception at Run time.

**Answer: A**

**Explanation**

If evaluation of a dimension expression completes abruptly, no part of any dimension expression to its right will appear to have been evaluated.

Thus, while evaluating `a[val()][i=1]++` ,  `val()` throws an exception and `i=1` will not be executed. Therefore, `i` remains `99` and `a[1][1]` will print `11`.

## Question 21

`enthuware.ocajp.i.v8.2.1372` - select 1 option

Identify the exceptions that will be received when the following code snippets are executed. 1. `int factorial(int n){`

```java
    if(n==1) return 1;
   else return n*factorial(n-1);
}
```

Assume that it is called with a very large integer.

2. `void printMe(Object[] oa){`

```java
   for(int i=0; i<=oa.length; i++)
   System.out.println(oa[i]);
}
```

Assume that it is called as such: `printMe(null);`

3. `Object m1(){`

```java
   return new Object();
}
void m2(){
   String s = (String) m1();
}
```

Assume that method m2 is invoked.

- [ ] (A)  ClassCastException

  ArrayIndexOutOfBoundsException

  StackOverflowError
- [ ] (B)  ClassCastException

  ArrayIndexOutOfBoundsException

  SecurityException
- [ ] (C)  No Exception Will Be Thrown

  SecurityException

  Will Not Compile
- [ ] (D)  StackOverflowError

  NullPointerException

  No Exception Will Be Thrown
- [ ] (E)  StackOverflowError

  ArrayIndexOutOfBoundsException

  ClassCastException
- [ ] (F)  StackOverflowError

  NullPointerException

  NullPointerException
- [ ] (G)  SecurityException

  NullPointerException

  No Exception Will Be Thrown
- [x] (H)  StackOverflowError

  NullPointerException

  ClassCastException

**Answer: H**

**Explanation**

Please read ExceptionClassSummary document in the "Study References" section.

pyy

## Question 22

`enthuware.ocajp.i.v8.2.1005` - select 1 option

Consider the following code:

```java
class A {
    public void doA(int k) throws Exception {  // 0
        for(int i=0; i< 10; i++) {
            if(i == k) throw new Exception("Index of k is "+i); // 1
        }
    }
    public void doB(boolean f) { // 2
        if(f) {
            doA(15); // 3
        }
        else return;
    }
    public static void main(String[] args) { // 4
        A a = new A();
        a.doB(args.length>0); // 5
    }
 }
```

Which of the following statements are correct?

- [ ] (A)  This will compile and run without any errors or exception.
- [ ] (B)  This will compile if `throws Exception` is added at line //2
- [ ] (C)  This will compile if `throws Exception` is added at line //4
- [x] (D)  This will compile if `throws Exception` is added at line //2 as well as //4
- [ ] (E)  This will compile if  line marked // 1 is enclosed in a try - catch block.

**Answer: D**

- **E:** Even if // 1 is enclosed in a try block, the method still has `throws Exception` in its declaration, which will force the caller of this method to either declare `Exception` in its throws clause or put the call within a try block.

**Explanation**

Any checked exceptions must either be handled using a try block or the method that generates the exception must declare that it throws that exception.

In this case, `doA()` declares that it throws `Exception` . `doB()` is calling `doA` but it is not handling the exception generated by `doA()` . So, it must declare that it throws `Exception` . Now, the `main()` method is calling `doB()` , which generates an exception (due to a call to `doA()` ). Therefore, `main()` must also either wrap the call to `doB()` in a try block or declare it in its `throws` clause.

The `main(String[] args)` method is the last point in your program where any unhandled checked exception can bubble up to. After that the exception is thrown to the JVM and the JVM kills the thread.

## Question 23

`enthuware.ocajp.i.v8.2.1200` - select 4 options

What can be done to get the following code to compile and run? (Assume that the options are independent of each other.)

```java
public float parseFloat( String s ){
     float f = 0.0f;      // 1
     try{
          f = Float.valueOf( s ).floatValue();    // 2
          return f ;      // 3
     }
     catch(NumberFormatException nfe){
        f = Float.NaN ;    // 4
       return f;     // 5
     }
     finally {
         return f;     // 6
     }
     return f ;    // 7
 }
```

- [x] (A)  Remove line 3, 6
- [ ] (B)  Remove line 5
- [x] (C)  Remove line 5, 6
- [x] (D)  Remove line 7
- [x] (E)  Remove line 3, 7

**Answer: A, C, D, E**

**Explanation**

Basically, an unreachable statement causes a compilation error (There is one exception: `if(false) { ... }` is valid.). As such, line 7 is unreachable because of the return statement in finally. This is because finally is always executed and there it returns a value, so there is no way line 7 can be executed!

When you remove the lines suggested by the options, all the lines of code are executed in one case or another. For example, in option 1, if you comment line 3 and 6, Line 7 will be executed if no exception is thrown in the try block. We suggest you to try working out other scenarios yourself in a similar manner.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/0lxF2s2NOiI>

## Question 24

`enthuware.ocajp.i.v8.2.895` - select 2 options

What two changes can you do, independent of each other, to make the following code compile:

```java
//assume appropriate imports
class PortConnector {
    public PortConnector(int port) {
        if (Math.random() > 0.5) {
            throw new IOException();
        }
        throw new RuntimeException();
    }
}
public class TestClass {
    public static void main(String[] args) {
        try {
            PortConnector pc = new PortConnector(10);
        } catch (RuntimeException re) {
            re.printStackTrace();
        }
    }
}
```

- [ ] (A)  add `throws IOException` to the `main` method.
- [ ] (B)  add `throws IOException` to `PortConnector` constructor.
- [x] (C)  add `throws IOException` to the `main` method as well as to `PortConnector` constructor.
- [ ] (D)  Change `RuntimeException` to `java.io.IOException` .
- [x] (E)  add `throws Exception` to `PortConnector` constructor and change `catch(RuntimeException re)` to

  `catch(Exception re)` in the main method.

**Answer: C, E**

**Explanation**

`IOException` is a checked exception and since the `PortConnector` constructor throws `IOException` , this exception (or its superclass) must be present in the throws clause of the constructor.

Now, the `main` method has two options, either catch `IOException` (or whatever exception PortConnector throws) in its catch block (i.e. option 5) or put that exception in its throws clause (i.e. option 3).

## Question 25

`enthuware.ocajp.i.v8.2.880` - select 2 options

Which of the following are standard Java exception classes?

- [x] (A)  `java.io.FileNotFoundException`
- [ ] (B)  `java.io.InputException`
- [ ] (C)  `java.lang.CPUError`
- [ ] (D)  `java.lang.MemoryException`
- [x] (E)  `java.lang.SecurityException`

**Answer: A, E**

- **B:** There is an `java.io.IOException` but no InputException or OutputException.
- **C:** There is no such class.
- **D:** There is a java.lang.OutOfMemoryError but no MemoryException. There is also a java.lang.StackOverflowError.
- **E:** Java has a `java.lang.SecurityException`. This exception extends `RuntimeException` and is thrown by the security manager upon security violation. For example, when a java program runs in a sandbox (such as an applet) and it tries to use prohibited APIs such as File I/O, the security manager throws this exception. Since this exception is explicitly thrown using the new keyword by a security manager class, it can be considered to be thrown by the application programmer.

## Question 26

`enthuware.ocajp.i.v8.2.881` - select 2 options

Java's Exception mechanism helps in which of the following ways?

- [x] (A)  It allows creation of new exceptions that are custom to a particular application domain.
- [x] (B)  It improves code because error handling code is clearly separated from the main program logic.
- [ ] (C)  It enhances the security of the application by reporting errors in the logs.
- [ ] (D)  It improves the code because the exception is handled right at the place where it occured.
- [ ] (E)  It provides a vast set of standard exceptions that covers all possible exceptions.

**Answer: A, B**

- **A:** You can define your own exceptions based on your application business domain. For example, in a banking application, you might want to create a InsufficientFundsException. This increases code clarity as compared to having a single (or a few standard) exception class(es) and looking at the exception code to determine what happened.
- **B:** The error handling logic is put in the catch block, which makes the main flow of the program clean and easily understandable.
- **C:** Exception handling as such has nothing to do with the security of the application but good exception handling in an application can prevent security holes.
- **D:** Just the opposite is true. It improves the code because the code does not have to include error handling code if it is not capable of handling it. It can propagate the exception up the chain and so that the exception can be handled somewhere at a more appropriate place.
- **E:** Although it does provide a vast set of standard exceptions, they cannot cover all scenarios. But you can always create new exceptions tailored for your application.

## Question 27

`enthuware.ocajp.i.v8.2.984` - select 1 option

Following is a supposedly robust method to parse an input for a float :

```java
public float parseFloat(String s){
   float f = 0.0f;
   try{
      f = Float.valueOf(s).floatValue();
      return f ;
   }
   catch(NumberFormatException nfe){
      System.out.println("Invalid input " + s);
      f = Float.NaN ;
      return f;
   }
   finally { System.out.println("finally");  }
   return f ;
}
```

Which of the following statements about the above method is/are true?

- [ ] (A)  If input is `"0.1"` then it will return `0.1` and print `finally` .
- [ ] (B)  If input is `"0x.1"` then it will return `Float.NaN` and print `Invalid input 0x.1` and `finally` .
- [ ] (C)  If input is `"1"` then it will return `1.0` and print `finally` .
- [ ] (D)  If input is `"0x1"` then it will return `0.0` and print `Invalid input 0x1` and `finally` .
- [x] (E)  The code will not compile.

**Answer: E**

- **E:** Note that the return statement after finally block is unreachable. Otherwise, if this line were not there, choices 1, 2, 3 are valid.

## Question 28

`enthuware.ocajp.i.v8.2.826` - select 1 option

What will be the output when the following program is run?

```java
package exceptions;
public class TestClass {
    public static void main(String[] args) {
        try{
            doTest();
        }
        catch(MyException me){
            System.out.println(me);
        }
    }
    static void doTest() throws MyException{
        int[] array = new int[10];
        array[10] = 1000;
        doAnotherTest();
    }
    static void doAnotherTest() throws MyException{
        throw new MyException("Exception from doAnotherTest");
    }
}
class MyException extends Exception {
    public MyException(String msg){
     super(msg);
    }
}
```

(Assume that there is no error in the line numbers given in the options.)

- [x] (A)

  ```java
  Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: 10
      at exceptions.TestClass.doTest(TestClass.java:14)
      at exceptions.TestClass.main(TestClass.java:5)
  ```
- [ ] (B)  `Error in thread "main" java.lang.ArrayIndexOutOfBoundsException`
- [ ] (C)  `exceptions.MyException: Exception from doAnotherTest`
- [ ] (D)

  ```java
  exceptions.MyException: Exception from doAnotherTest
      at exceptions.TestClass.doAnotherTest(TestClass.java:29)
      at exceptions.TestClass.doTest(TestClass.java:25)
      at exceptions.TestClass.main(TestClass.java:14)
  ```

**Answer: A**

- **A:** You are creating an array of length 10. Since array numbering starts with 0, the last element would be `array[9]` . `array[10]` would be outside the range of the array and therefore an `ArrayIndexOutOfBoundsException` will be thrown, which cannot be caught by `catch(MyException )` clause. The exception is thus thrown out of the main method and is handled by the JVM's uncaught exception handling mechanism, which prints the stack trace.
- **B:** `java.lang.ArrayIndexOutOfBoundsException` extends `java.lang.IndexOutOfBoundsException`, which extends `java.lang.RuntimeException`, and which in turn extends `java.lang.Exception` . Therefore, `ArrayIndexOutOfBoundsException` is an Exception and not an Error.

**Explanation**

Note that there are a few questions in the exam that test your knowledge about how exception messages are printed Note that there are a few questions in the exam that test your knowledge about how exception messages are printed. When you use `System.out.println(exception)`, a stack trace is not printed. Just the name of the exception class and the message is printed.

When you use `exception.printStackTrace()`, a complete chain of the names of the methods called, along with the line numbers, is printed. It contains the names of the methods in the chain of method calls that led to the place where the exception was created going back up to the point where the thread, in which the exception was created, was started.

## Question 29

`enthuware.ocajp.i.v8.2.827` - select 1 option

What will be the output when the following program is run?

```java
package exceptions;
public class TestClass{
    public static void main(String[] args) {
        try{
            hello();
        }
        catch(MyException me){
            System.out.println(me);
        }
    }
    static void hello() throws MyException{
        int[] dear = new int[7];
        dear[0] = 747;
        foo();
    }
    static void foo() throws MyException{
        throw new MyException("Exception from foo");
    }
}
class MyException extends Exception {
    public MyException(String msg){
        super(msg);
    }
}
```

(Assume that line numbers printed in the messages given below are correct.)

- [ ] (A)

  ```java
  Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: 10
      at exceptions.TestClass.doTest(TestClass.java:24)
      at exceptions.TestClass.main(TestClass.java:14)
  ```
- [ ] (B)  `Error in thread "main" java.lang.ArrayIndexOutOfBoundsException`
- [x] (C)  `exceptions.MyException: Exception from foo`
- [ ] (D)

  ```java
  exceptions.MyException: Exception from foo
      at exceptions.TestClass.foo(TestClass.java:29)
      at exceptions.TestClass.hello(TestClass.java:25)
      at exceptions.TestClass.main(TestClass.java:14)
  ```

**Answer: C**

- **A:** You are creating an array of length 7. Since array numbering starts with 0, the first element would be array[0]. So ArrayIndexOutOfBoundsException will NOT be thrown.
- **B:** java.lang.ArrayIndexOutOfBoundsException extends java.lang.RuntimeException, which in turn extends java.lang.Exception. Therefore, ArrayIndexOutOfBoundsException is an Exception and not an Error.
- **D:** me.printStackTrace() would have produced this output.

**Explanation**

Note that there are a few questions in the exam that test your knowledge about how exception messages are printed. When you use `System.out.println(exception)`, a stack trace is not printed. Just the name of the exception class and the y`yp(p)`,pp

message is printed.

When you use `exception.printStackTrace()`, a complete chain of the names of the methods called, along with the line numbers, is printed. It contains the names of the methods in the chain of method calls that led to the place where the exception was created going back up to the point where the thread, in which the exception was created, was started.

## Question 30

`enthuware.ocajp.i.v8.2.1148` - select 1 option

What will the following code print?

```java
public class Test{
   public int luckyNumber(int seed){
      if(seed > 10) return seed%10;
         int x = 0;
            try{
               if(seed%2 == 0) throw new Exception("No Even no.");
               else return x;
            }
            catch(Exception e){
               return 3;
            }
            finally{
               return 7;
            }
         }
        public static void main(String args[]){
           int amount = 100, seed = 6;
           switch( new Test().luckyNumber(6) ){
               case 3: amount = amount * 2;
               case 7: amount = amount * 2;
               case 6: amount = amount + amount;
               default :
           }
          System.out.println(amount);
       }
}
```

- [ ] (A)  It will not compile.
- [ ] (B)  It will throw an exception at runtime.
- [ ] (C)  800
- [ ] (D)  200
- [x] (E)  400

**Answer: E**

**Explanation**

When you pass 6 to `luckyNumber()` , `if(seed%2 == 0) throw new Exception("No Even no.");` is executed and the exception is caught by the catch block where it tries to `return 3;` But as there is a finally associated with the try/catch block, it is executed before anything is returned. Now, as finally has `return 7;` , this value supersedes 3. In fact, this method will always return 7 if seed <= 10.

Now, in the switch there is no break statement. So both -

```java
case 7: amount = amount * 2;
```

and

```java
case 6: amount = amount + amount;
```

are executed. so the final amount becomes 400.

## Question 31

`enthuware.ocajp.i.v8.2.1323` - select 1 option

What is the result of compiling and running this code?

```java
class MyException extends Throwable{}
class MyException1 extends MyException{}
class MyException2 extends MyException{}
class MyException3 extends MyException2{}
public class ExceptionTest{
   void myMethod() throws MyException{
      throw new MyException3();
   }
   public static void main(String[] args){
      ExceptionTest et = new ExceptionTest();
      try{
         et.myMethod();
      }
      catch(MyException me){
         System.out.println("MyException thrown");
      }
      catch(MyException3 me3){
         System.out.println("MyException3 thrown");
      }
      finally{
         System.out.println(" Done");
      }
   }
}
```

- [ ] (A)  MyException thrown
- [ ] (B)  MyException3 thrown
- [ ] (C)  MyException thrown Done
- [ ] (D)  MyException3 thrown Done
- [x] (E)  It fails to compile

**Answer: E**

**Explanation**

You can have multiple catch blocks to catch different kinds of exceptions, including exceptions that are subclasses of other exceptions. However, the catch clause for more specific exceptions (i.e. a SubClassException) should come before the catch clause for more general exceptions ( i.e. a SuperClassException). Failure to do so results in a compiler error as the more specific exception is unreachable.

In this case, catch for `MyException3` cannot follow catch for `MyException` because if `MyException3` is thrown, it will be caught by the catch clause for `MyException` . And so, there is no way the catch clause for `MyException3` can ever execute. And so it becomes an unreachable statement.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/OAUgIZjI_Oo>

## Question 32

`enthuware.ocajp.i.v8.2.1210` - select 2 options

Consider the following code snippet:

```java
void m1() throws Exception{
   try{
      // line1
   }
   catch (IOException e){
       throw new SQLException();
   }
   catch(SQLException e){
       throw new InstantiationException();
   }
   finally{
      throw new CloneNotSupportedException();   // this is not a RuntimeException.
   }
}
```

Which of the following statements are true?

- [ ] (A)  If `IOException` gets thrown at line1, then the whole method will end up throwing `SQLException` .
- [x] (B)  If `IOException` gets thrown at line1, then the whole method will end up throwing `CloneNotSupportedException`.
- [ ] (C)  If `IOException` gets thrown at line1, then the whole method will end up throwing `InstantiationException` .
- [x] (D)  If no exception is thrown at line1, then the whole method will end up throwing `CloneNotSupportedException`.
- [ ] (E)  If `SQLException` gets thrown at line1, then the whole method will end up throwing `InstantiationException` .

**Answer: B, D**

**Explanation**

The fundamental concepts at play here are:

1. The Exception that is thrown the last, is the Exception that is thrown by the method to the caller. So, when no exception or any exception is thrown at line 1, the control goes to finally or some catch block. Now, even if the catch blocks throws some exception, the control goes to finally. The finally block throws CloneNotSupportedException, so the method ends up throwing CloneNotSupportedException. Other exceptions thrown by the code prior to this point are lost. 2. Exception thrown by a catch cannot be caught by the following catch blocks at the same level. So, if IOException is thrown at line 1, the control goes to first catch which throws SQLException. Now, although there is a catch for SQLException, it won't catch the exception because it is at the same level. So, the control goes to the finally and same process as explained above continues. Any exceptions thrown before this exception are lost.

## Question 33

`enthuware.ocajp.i.v8.2.1093` - select 2 options

Which statements regarding the following code are correct ?

```java
class Base{
   void method1() throws java.io.IOException, NullPointerException{
      someMethod("arguments");
      // some I/O operations
   }
   int someMethod(String str){
      if(str == null) throw new NullPointerException();
      else return str.length();
   }
}
public class NewBase extends Base{
      void method1(){
           someMethod("args");
      }
}
```

- [x] (A)  `method1` in class NewBase does not need to specify any exceptions.
- [ ] (B)  The code will not compile because `RuntimeExceptions` cannot be specified in the throws clause.
- [ ] (C)  `method1` in class `NewBase` must at least specify `IOException` in its throws clause.
- [ ] (D)  `method1` in class `NewBase` must at least specify `NullPointerException` in its throws clause.
- [x] (E)  There is no problem with the code.

**Answer: A, E**

- **B:** Any Exception can be specified in the throws clause.
- **D:** This is not needed because `NullPointerException` is a `RuntimeException` .

**Explanation**

Overriding method only needs to specify a subset of the list of exception classes the overridden method can throw. A set of no classes is a valid subset of that list.

Remember that  `NullPointerException` is a subclass of `RuntimeException` , while `IOException` is a subclass of `Exception` .

## Question 34

`enthuware.ocajp.i.v8.2.1097` - select 1 option

What will be the output of the following program?

```java
class TestClass{
   public static void main(String[] args) throws Exception{
      try{
         amethod();
         System.out.println("try ");
      }
      catch(Exception e){
         System.out.print("catch ");
      }
      finally   {
         System.out.print("finally ");
      }
      System.out.print("out ");
   }
   public static void amethod(){ }
}
```

- [ ] (A)  `try finally`
- [x] (B)  `try finally out`
- [ ] (C)  `try out`
- [ ] (D)  `catch finally out`
- [ ] (E)  It will not compile because `amethod()` does not throw any exception.

**Answer: B**

**Explanation**

Since the method `amethod()` does not throw any exception, `try` is printed and the control goes to finally which prints `finally` . After that `out` is printed.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/iDJSIN5sqpc>

## Question 35

`enthuware.ocajp.i.v8.2.1255` - select 1 option

What will be the result of attempting to compile and run the following program?

```java
class TestClass{
   public static void main(String args[]){
      int i = 0;
      loop :         // 1
      {
         System.out.println("Loop Lable line");
         try{
            for (  ;  true ;  i++ ){
               if( i >5) break loop;       // 2
            }
         }
         catch(Exception e){
            System.out.println("Exception in loop.");
         }
         finally{
            System.out.println("In Finally");      // 3
         }
      }
   }
}
```

- [ ] (A)  Compilation error at line 1 as this is an invalid syntax for defining a label.
- [ ] (B)  Compilation error at line 2 as 'loop' is not visible here.
- [x] (C)  No compilation error and line 3 will be executed.
- [ ] (D)  No compilation error and line 3 will NOT be executed.
- [ ] (E)  Only the line with the label loop will be printed.

**Answer: C**

- **A:** You can apply a label to any code block or a block level statement (such as a `for` statement) but not to declarations. For example: `loopX : int i = 10;`
- **C:** Even if the break takes the control out of the block, the finally clause will be executed.

**Explanation**

A `break` without a label breaks the current loop (i.e. no iterations any more) and a break with a label tries to pass the control to the given label.

'Tries to' means that if the break is in a try block and the try block has a finally clause associated with it then it will be executed.

## Question 36

`enthuware.ocajp.i.v8.2.1026` - select 2 options

Given the class

```java
// Filename: Test.java
public class Test{
   public static void main(String args[]){
      for(int i = 0; i< args.length; i++){
         System.out.print("  "+args[i]);
      }
   }
}
```

Now consider the following 3 options for running the program:

```java
a: java Test
b: java Test param1
c: java Test param1 param2
```

Which of the following statements are true?

- [ ] (A)  The program will throw `java.lang.ArrayIndexOutOfBoundsException` on option a.
- [ ] (B)  The program will throw `java.lang.NullPointerException` on option a.
- [ ] (C)  The program will print `Test param1` on option b.
- [x] (D)  It will print `param1 param2` on option c.
- [x] (E)  It will not print anything on option a.

**Answer: D, E**

- **C:** Unlike in C++, Name of the file is not passed in args because for a public class it is always same as the name of the class.

**Explanation**

It will not throw `NullPointerException` because `args[]` is never `null`. If no argument is given (as in option a) then the length of args is 0.

## Question 37

`enthuware.ocajp.i.v8.2.1276` - select 1 option

What is wrong with the following code?

```java
class MyException extends Exception {}
public class TestClass{
   public static void main(String[] args){
      TestClass tc = new TestClass();
      try{
         tc.m1();
      }
      catch (MyException e){
         tc.m1();
      }
      finally{
         tc.m2();
      }
   }
   public void m1() throws MyException{
      throw new MyException();
   }
   public void m2() throws RuntimeException{
      throw new NullPointerException();
   }
}
```

- [ ] (A)  It will not compile because you cannot throw an exception in finally block.
- [ ] (B)  It will not compile because you cannot throw an exception in catch block.
- [ ] (C)  It will not compile because NullPointerException cannot be created this way.
- [x] (D)  It will not compile because of unhandled exception.
- [ ] (E)  It will compile but will throw an exception when run.

**Answer: D**

- **A:** You can, but then you have to declare it in the method's throws clause.
- **B:** You can, but then you have to declare it in the method's throws clause.
- **C:** It does have a no args constructor.

**Explanation**

The catch block is throwing a checked exception (i.e. non-RuntimeException) which must be handled by either a try catch block or declared in the throws clause of the enclosing method.

Note that finally is also throwing an exception here, but it is a RuntimeException so there is no need to handle it or declare it in the throws clause.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/7LaszpsS1Wc>


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
