# Arrays Solutions

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Arrays Solutions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-----------------------------------|--------------------|---------------------|
| **Modification** | Oct 26, 2022 - 10:38:05           |                    |                     |
|                  |                                   |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959606>
[o-link]: ../pdf/arrays-solutions-m-d959606.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/arrays-solutions-m-d959606.md>

---

**Enthuware OCA Java 8 practice: Arrays** - 33 questions

> [!NOTE]
> The same questions without the answers: [Arrays Questions](arrays-questions-m-d959606.md).

> [!TIP]
> The correct options are ticked. Notes on individual options follow the answer, then Enthuware's explanation.

## Question 1

`enthuware.ocajp.i.v8.2.1354` - select 2 options

Which of the following option(s) correctly declare(s) a variable that can directly reference an array of 10 ints?

- [x] (A)  `int[ ] iA`
- [ ] (B)  `int[10] iA`
- [x] (C)  `int iA[ ]`
- [ ] (D)  `Object[ ] iA`
- [ ] (E)  `Object[10] iA`

**Answer: A, C**

- **B:** Size of the array is NEVER specified on the Left Hand Side.
- **D:** Here, iA is an array of Objects. It cannot hold an array of integers.
- **E:** Size of the array is NEVER specified on the LHS.

**Explanation**

Note that an array of integers IS an Object :

```java
Object obj = new int[]{ 1, 2, 3 }; // is valid.
```

But it is not an array of objects.

```java
Object[] o = new int[10]; // is not valid.
```

Difference between the placement of square brackets:

```java
int[] i, j; //here i and j are both array of integers.
int i[], j; //here only i is an array of integers. j is just an integer.
```

## Question 2

`enthuware.ocajp.i.v8.2.1326` - select 1 option

What will happen when the following code is compiled and run?

```java
class AX{
  static int[] x = new int[0];
  static{
   x[0] = 10;
  }
  public static void main(String[] args){
    AX ax = new AX();
  }
}
```

- [ ] (A)  It will throw `NullPointerException` at runtime.
- [ ] (B)  It will throw `ArrayIndexOutOfBoundsException` at runtime.
- [x] (C)  It will throw `ExceptionInInitializerError` at runtime.
- [ ] (D)  It will not compile.

**Answer: C**

- **C:** The following is the output when the program is run: java.lang.ExceptionInInitializerError Caused by: java.lang.ArrayIndexOutOfBoundsException: 0 at AX.\<clinit>(SM.java:6) Exception in thread "main" Java Result: 1
- **C:** Note that the program ends with `ExceptionInInitializerError` because any exception thrown in a static block is wrapped into `ExceptionInInitializerError` and then that `ExceptionInInitializerError` is thrown. Remember that a static or instance initializer can only throw a RuntimeException.
- **C:** If you try to throw a checked exception from a static block to the outside, the code will not compile.
- **C:** An instance block is allowed to throw a checked exception but only if that exception is declared in the throws clause of all the constructors of the class.

**Explanation**

Even though the line `x[0] = 10;` will throw java.lang.ArrayIndexOutOfBoundsException, JVM will wrap it and rethrow java.lang.ExceptionInInitializerError.

## Question 3

`enthuware.ocajp.i.v8.2.1029` - select 1 option

The following class will print 'index = 2' when compiled and run.

```java
class Test{
   public static int[ ] getArray() {  return null;  }
   public static void main(String[] args){
      int index = 1;
      try{
         getArray()[index=2]++;
      }
      catch (Exception e){  }  //empty catch
      System.out.println("index = " + index);
   }
}
```

- [x] (A)  True
- [ ] (B)  False

**Answer: A**

**Explanation**

If the array reference expression produces null instead of a reference to an array, then a NullPointerException is thrown at runtime, but only after all parts of the array reference expression have been evaluated and only if these evaluations completed normally.

This means, first index = 2 will be executed, which assigns 2 to index. After that null[2] is executed, which throws a NullPointerException. But this exception is caught by the catch block, which prints nothing. So it seems like NullPointerException is not thrown but it actually is.

In other words, the embedded assignment of 2 to index occurs before the check for array reference produced by getArray(). In an array access, the expression to the left of the brackets appears to be fully evaluated before any part of the expression within the brackets is evaluated. Note that if evaluation of the expression to the left of the brackets completes abruptly, no part of the expression within the brackets will appear to have been evaluated.

## Question 4

`enthuware.ocajp.i.v8.2.1443` - select 1 option

What will the following code print when compiled and run?

```java
public class OrderTest {
    public void initData(String[] arr){
        int ind = 0;
        for(String str : arr){
            str.concat(str+" "+ind);
            ind++;
        }
    }
    public void printData(String[] arr){
        for(String str : arr){
            System.out.println(str);
        }
    }
    public static void main(String[] args) {
        OrderTest ot = new OrderTest();
        String[] arr = new String[2];
        ot.initData(arr);
        ot.printData(arr);
    }
}
```

- [ ] (A)

  ```java
  null 0
  null 1
  ```
- [ ] (B)

  ```java
  0
  1
  ```
- [ ] (C)

  ```java
     0
     1
  (There is a space before 0 and 1)
  ```
- [ ] (D)

  ```java
  null
  null
  ```
- [x] (E)  It will throw a RuntimeException at run time.

**Answer: E**

- **E:** When you do `new String[2]`, you create a String array of two elements. `arr` is therefore not `null`. But each element of the array is not given any value and is therefore `null`. When you call a method on that element (i.e. `str.concat(str+" "+ind);` in `initData`), it will generate a `NullPointerException`, which is a `RuntimeException`.

## Question 5

`enthuware.ocajp.i.v8.2.987` - select 1 option

What will be the result of attempting to run the following program?

```java
public class StringArrayTest{
   public static void main(String args[]){
      String[][][] arr  ={{ { "a", "b" , "c"}, { "d", "e", null } },{ {"x"}, null },{{"y"}},{ { "z","p"}, {} }
      };
      System.out.println(arr[0][1][2]);
   }
}
```

- [ ] (A)  It will throw NullPointerBoundsException.
- [ ] (B)  It will throw ArrayIndexOutOfBoundsException.
- [x] (C)  It will print null.
- [ ] (D)  It will run without any error but will print nothing.
- [ ] (E)  None of the above.

**Answer: C**

- **A:** There is no such exception.

**Explanation**

arr[0][1][2] => [0] = { { "a", "b" , "c"}, { "d", "e", null } }, [1] = { "d", "e", null } and [2] = null. So it will print null.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/I6_iCkdoKic>

## Question 6

`enthuware.ocajp.i.v8.2.1398` - select 1 option

Given:

```java
public class FunWithArgs {
    public static void main(String[][] args) {
        System.out.println(args[0][1]);
    }
    public static void main(String[] args) {
        FunWithArgs fwa = new FunWithArgs();
        String[][] newargs = {args};
        fwa.main(newargs);
    }
}
```

The above program is compiled with the command line:

```java
javac FunWithArgs.java
```

and then run with:

```java
java FunWithArgs a b c
```

What will be the output?

- [ ] (A)  It will not compile.
- [ ] (B)  It will throw ArrayIndexOutOfBoundsException at run time.
- [x] (C)  It will print b
- [ ] (D)  It will print null

**Answer: C**

**Explanation**

There is no problem with the code. The main method is just overloaded.

When it is run, the main method with `String[]` will be called. This method then calls the main with `String[][]` with an argument `{ {"a", "b", "c"} }`

Thus, `args[0][1]` refers to `"b"`, which is what is printed.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/K6O6SVD80oY>

## Question 7

`enthuware.ocajp.i.v8.2.1404` - select 2 options

Consider the following code:

```java
//INSERT CODE HERE
a[0][0] = 1;
a[0][1] = 2;
a[1][0] = 3;
a[1][1] = 4;
a[1][2] = 5;
a[1][3] = 6;
```

What can be inserted independently in the above code so that it will compile and run without any error or exception?

- [ ] (A)  `int[][] a = new int[2][];`
- [x] (B)  `int[][] a = new int[2][4];`
- [ ] (C)  `int[][] a = new int[4][2];`
- [x] (D)

  ```java
  int[][] a = new int[2][];
  a[0] = new int[2];
  a[1] = new int[4];
  ```
- [ ] (E)

  ```java
  int[][] a = new int[4][];
  a[0] = new int[2];
  a[1] = new int[2];
  ```

**Answer: B, D**

- **A:** This will instantiate only the first dimension of the array. The elements in the second dimension will be null. In other words, a will be instantiated to two elements but a[0] and a[1] will be null and so a[0][0] (and access to all other such ints) will throw a NullPointerException.
- **B:** This is correct because it will instantiate both the dimensions of the array. i.e. a will be initialized with 2 references to int arrays a[0] and a[1]. Further, the arrays pointed to by a[0] and a[1] will also be initialized with size 4.
- **C:** This will initialize a to an array of size 4 and each element of this array will be initialized to an int array of size 2. Therefore, `a[0][2], a[0][3], a[1][2],` and `a[1][3]`,  will cause an `ArrayIndexOutOfBoundsException` to be thrown.
- **D:** Observe that this creates a jagged array. i.e. the elements in the second dimension of a are not of same length. The first element in the second dimension is only of length 2 while the second element is of length 4. Since the given code doesn't need `a[0][2] and a[0][3]`, it is ok.
- **E:** In this case, `a[1][2]` and `a[1][3]` will cause an `ArrayIndexOutOfBoundsException` to be thrown.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/xINTKMgvA0U>

## Question 8

`enthuware.ocajp.i.v8.2.1396` - select 1 option

What is the result of compiling and running the following program?

```java
public class Learner {
    public static void main(String[] args) {
        String[] dataArr = new String[4];
        dataArr[1] = "Bill";
        dataArr[2] = "Steve";
        dataArr[3] = "Larry";
        try{
            for(String data : dataArr){
                System.out.print(data+" ");
            }
        }catch(Exception e){
            System.out.println(e.getClass());
        }
    }
}
```

- [ ] (A)  Bill Steve Larry null
- [ ] (B)  Bill Steve Larry class java.lang.NullPointerException
- [ ] (C)  class java.lang.Exception Bill Steve Larry
- [ ] (D)  Bill Steve Larry class java.lang.Exception
- [x] (E)  null Bill Steve Larry

**Answer: E**

**Explanation**

Array indexing starts with 0. The first element therefore is at `dataArr[0]`, which is not set in this code. It is initialized by default to `null`. Hence, the code prints `null Bill Steve Larry`.

## Question 9

`enthuware.ocajp.i.v8.2.1191` - select 1 option

Which of the following code fragments will successfully initialize a two-dimensional array of chars named cA with a size such that cA[2][3] refers to a valid element?

```java
1.
  char[][] cA = {  { 'a', 'b', 'c' },  { 'a', 'b', 'c' }   };
2.
  char cA[][] = new char[3][];
  for (int i=0; i<cA.length; i++) cA[i] = new char[4];
3.
  char cA[][] = { new char[ ]{ 'a', 'b', 'c' }  ,   new char[ ]{ 'a', 'b', 'c' }  };
4
  char cA[3][2] = new char[][] {  { 'a', 'b', 'c' },   { 'a', 'b', 'c' }   };
5.
  char[][] cA = { "1234", "1234",  "1234"  };
```

- [ ] (A)  1, 3
- [ ] (B)  4, 5
- [ ] (C)  2, 3
- [ ] (D)  1, 2, 3
- [x] (E)  2

**Answer: E**

**Explanation**

Remember that array indexing starts with 0, therefore, to access element cA[2][3], cA must refer to an array whose length in the first dimension must be at least 3 and in the second dimension must be at least 4.

Options 1 and 3 declare a two dimensional array correctly but they create the dimensions of the array that they create are [2][3].  Thus, trying to access cA[2] will cause an ArrayIndexOutOfBoundsException.

Option 4 is syntactically incorrect. You cannot put array size information on left hand side of equals sign. The instantiation expression on the right hand side in option 5 creates a one dimensional array and that too of Strings and therefore, it cannot be assigned to cA. Note that a java String is not equivalent to a one dimensional array of chars. This leaves us with only one choice 2.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/K7z8wz7H7-0>

## Question 10

`enthuware.ocajp.i.v8.2.938` - select 1 option

What will the following program print?

```java
class Test{
   public static void main(String[] args){
      int i = 4;
      int ia[][][] = new int[i][i = 3][i];
      System.out.println( ia.length + ", " + ia[0].length+", "+ ia[0][0].length);
   }
}
```

- [ ] (A)  It will not compile.
- [ ] (B)  3, 4, 3
- [ ] (C)  3, 3, 3
- [ ] (D)  4, 3, 4
- [x] (E)  4, 3, 3

**Answer: E**

**Explanation**

In an array creation expression, there may be one or more dimension expressions, each within brackets. Each dimension expression is fully evaluated before any part of any dimension expression to its right. The first dimension is calculated as 4 before the second dimension expression sets 'i' to 3.

Note that if evaluation of a dimension expression completes abruptly, no part of any dimension expression to its right will appear to have been evaluated.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/dvxYL61Rbqs>

## Question 11

`enthuware.ocajp.i.v8.2.1296` - select 1 option

What will the following program print?

```java
public class TestClass{
  public static void main(String[] args){
    String str = "111";
    boolean[] bA = new boolean[1];
    if( bA[0] ) str = "222";
    System.out.println(str);
  }
}
```

- [x] (A)  111
- [ ] (B)  222
- [ ] (C)  It will not compile as `bA[0]` is uninitialized.
- [ ] (D)  It will throw an exception at runtime.
- [ ] (E)  None of the above.

**Answer: A**

**Explanation**

All the arrays are initialized to contain the default values of their type. This means,

`int[] iA = new int[10];` will contain 10 integers with a value of 0.

`Object[] oA = new Object[10];` will contain 10 object references pointing to `null`.

`boolean[] bA = new boolean[10]` will contain 10 booleans of value `false`.

So, as `bA[0]` is `false`, the if condition fails and `str` remains `111`.

## Question 12

`enthuware.ocajp.i.v8.2.1076` - select 1 option

What would be the result of compiling and running the following program?

```java
class SomeClass{
   public static void main(String args[]){
      int size = 10;
      int[] arr = new int[size];
      for (int i = 0 ; i < size ; ++i) System.out.println(arr[i]);
   }
}
```

- [ ] (A)  The code will fail to compile, because the `int[]` array declaration is incorrect.
- [ ] (B)  The program will compile, but will throw an `IndexArrayOutOfBoundsException` when run.
- [ ] (C)  The program will compile and run without error, and will print nothing.
- [ ] (D)  The program will compile and run without error and will print `null` ten times.
- [x] (E)  The program will compile and run without error and will print `0` ten times.

**Answer: E**

- **D:** Here, all the array elements are initialized to have 0.
- **E:** It correctly will declare and initialize an array of length `10` containing `int` values initialized to have `0`.

**Explanation**

Elements of Arrays of primitive types are initialized to their default value ( i.e. 0 for integral types, 0.0 for float/double and false for boolean)

Elements of Arrays of non-primitive types are initialized to null.

## Question 13

`enthuware.ocajp.i.v8.2.1137` - select 1 option

What will the following code snippet print?

```java
int index = 1;
String[] strArr = new String[5];
String   myStr  = strArr[index];
System.out.println(myStr);
```

- [ ] (A)  nothing
- [x] (B)  `null`
- [ ] (C)  It will throw `ArrayIndexOutOfBounds` at runtime.
- [ ] (D)  It will print some junk value.
- [ ] (E)  None of the above.

**Answer: B**

**Explanation**

When you create an array of Objects ( here, Strings) all the elements are initialized to null. So in the line 3, null is assigned to myStr.

Note that. empty string is "" ( String str = ""; ) and is not same as null.

## Question 14

`enthuware.ocajp.i.v8.2.1229` - select 4 options

Which of these array declarations and instantiations are legal?

- [x] (A)  `int[ ] a[ ] = new int [5][4] ;`
- [x] (B)  `int a[ ][ ] = new int [5][4] ;`
- [ ] (C)  `int a[ ][ ] = new int [ ][4] ;`
- [x] (D)  `int[ ] a[ ] = new int[4][ ] ;`
- [x] (E)  `int[ ][ ] a = new int[5][4] ;`

**Answer: A, B, D, E**

- **A:** This will create an array of length 5. Each element of this array will be an array of 4 ints.
- **B:** This will create an array of length 5. Each element of this array will be an array of 4 ints.
- **C:** The statement int[ ][4] will not compile, because the dimensions must be created from left to right.
- **D:** This will create an array of length 4. Each element of this array will be `null`. But you can assign an array of ints of any length to any of the elements. For example: a[0] = new int[10];//valid a[1] = new int[4];//valid a[2] = new int[]; //invalid because you must specify the length a[3] = new Object[] //invalid because a[3] can only refer to an array of ints.
- **D:** This shows that while creating a one dimensional array, the length must be specified but while creating multidimensional arrays, the length of the last dimension can be left unspecified. Further, the length of multiple higher dimensions after the first one can also be left unspecified if none of the dimensions are specified after it. So for example, `a[][][][] = new int[4][3][3][5];` is same as `a[][][][] = new int[4][][][];` (Note that the first dimension must be specified.)
- **D:** Thus,  multidimensional arrays do not have to be symmetrical.
- **E:** This will create an array of length 5. Each element of this array will be an array of 4 ints.

**Explanation**

The [] notation can be placed both before and after the variable name in an array declaration.

```java
int[] ia, ba;  // here ia and ba both are int arrays.
int ia[], ba; //here only ia is int array and ba is an int.
```

Multidimensional arrays are created by creating arrays that can contain references to other arrays .

## Question 15

`enthuware.ocajp.i.v8.2.1115` - select 1 option

Consider the following program...

```java
class ArrayTest{
   public static void main(String[] args){
      int ia[][] = { {1, 2}, null };
      for (int i = 0; i < 2; i++)
         for (int j = 0; j < 2; j++)
            System.out.println(ia[i][j]);
   }
}
```

Which of the following statements are true?

- [ ] (A)  It will not compile.
- [ ] (B)  It will throw an `ArrayIndexOutOfBoundsException` at Runtime.
- [x] (C)  It will throw a `NullPointerException` at Runtime.
- [ ] (D)  It will compile and run without throwing any exceptions.
- [ ] (E)  None of the above.

**Answer: C**

**Explanation**

It will throw a `NullPointerException` for `ia[1][0]` because `ia[1]` is `null`.

Note that `null` is not same as having less number of elements in an array than expected.

If you try to access `ia[2][0]`, it would have thrown `ArrayIndexOutOfBoundsException` because the length of `ia` is only 2 and so `ia[2]` tries to access an element out of that range. `ia[2]` is not `null`, it simply does not exist. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/rdqaDqd62cw>

## Question 16

`enthuware.ocajp.i.v8.2.913` - select 1 option

Which of the following statements about an array are correct?

- [ ] (A)  An array can dynamically grow in size.
- [ ] (B)  Arrays can be created only for primitive types.
- [ ] (C)  Every array has a built in property named 'size' which tells you the number of elements in the array.
- [ ] (D)  Every array has an implicit method named '`length`' which tells you the number of elements in the array.
- [x] (E)  Element indexing starts at 0.

**Answer: E**

- **A:** Arrays cannot grow in size once created. ArrayLists can do that.
- **B:** You can have arrays for objects also. For example: Object[] objArray = new Object[4]; String[] arrayOfStrings = { "a", "b" };
- **C:** It is named `length` and not `size`. `ArrayList` has a method named `size()` that returns the number of elements in the ArrayList.
- **C:** String[] sa = { "a", "b" }; int k = sa.length; //k will be assigned a value of 2.
- **C:** ArrayList al = new ArrayList(); int k = al.size(); //k will be assigned a value of 0.

## Question 17

`enthuware.ocajp.i.v8.2.1244` - select 2 options

Given the following program, which statements are true?

```java
// Filename: TestClass.java
public class TestClass{
   public static void main(String args[]){
      A[] a, a1;
      B[] b;
      a = new A[10]; a1  = a;
      b =  new B[20];
      a = b;  // 1
      b = (B[]) a;  // 2
      b = (B[]) a1; // 3
   }
}
class A { }
class B extends A { }
```

- [ ] (A)  Compile time error at line 3.
- [ ] (B)  The program will throw a java.lang.ClassCastException at the line labelled 2 when run.
- [x] (C)  The program will throw a java.lang.ClassCastException at the line labelled 3 when run.
- [ ] (D)  The program will compile and run if the (B[ ] ) cast in the line 2 and the whole line 3 is removed.
- [x] (E)  The cast at line 2 is needed.

**Answer: C, E**

**Explanation**

The line //1 will be allowed during compilation, since assignment is done from a subclass reference to a superclass reference. The cast in line //2 is needed because a superclass reference is assigned to a subclass reference variable. And this works at runtime because the object referenced to by a is actually of an array of B.

Now, the cast at line //3 tells the compiler not to worry, that I'm a good programmer and I know what I am doing and the object referenced by the super class reference (a1) will actually be of class B at run time. So there is no compile time error. But at run time, this fails because the actual object is not an array of B but is an array of A. You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/uW2fMTvnP78>

## Question 18

`enthuware.ocajp.i.v8.2.1316` - select 4 options

Which of the following statements will correctly create and initialize an array of Strings to non null elements?

- [ ] (A)  `String[] sA = new String[1] { "aaa"};`
- [x] (B)  `String[] sA = new String[] { "aaa"};`
- [x] (C)  `String[] sA = new String[1] ; sA[0] = "aaa";`
- [x] (D)  `String[] sA = {new String( "aaa")};`
- [x] (E)  `String[] sA = { "aaa"};`

**Answer: B, C, D, E**

- **A:** Array size cannot be given here as the array is being initialized in the declaration.

## Question 19

`enthuware.ocajp.i.v8.2.1202` - select 1 option

What would be the result of trying to compile and run the following program?

```java
public class Test{
   int[] ia = new int[1];
   Object oA[]  = new Object[1];
   boolean bool;
   public static void main(String args[]){
      Test test = new Test();
      System.out.println(test.ia[0] + "  " + test.oA[0]+"  "+test.bool);
   }
}
```

- [ ] (A)  The program will fail to compile, because of uninitialized variable 'bool'.
- [ ] (B)  The program will throw a java.lang.NullPointerException when run.
- [x] (C)  The program will print "0 null false".
- [ ] (D)  The program will print "0 null true".
- [ ] (E)  The program will print null and false but will print junk value for ia[0].

**Answer: C**

- **A:** No, All the instance variables are initialized by default values.
- **B:** No reason for this at all.
- **D:** All the variables, including the array elements, will be initialized to their default values.
- **E:** All the elements of the arrays of primitives are initialized to default values.

**Explanation**

Following are the default values that instance variables are initialized with if not initialized explicitly: types (byte, short, char, int, long, float, double) to 0 ( or 0.0 ).

All Object types to null.

boolean to false.

## Question 20

`enthuware.ocajp.i.v8.2.897` - select 1 option

Given the following code :

```java
public class TestClass {
    int[][] matrix = new int[2][3];
    int a[] = {1, 2, 3};
    int b[] = {4, 5, 6};
    public int compute(int x, int y){
        //1 : Insert Line of Code here
    }
    public void loadMatrix(){
        for(int x=0; x<matrix.length; x++){
            for(int y=0; y<matrix[x].length; y++){
                //2: Insert Line of Code here
            }
        }
    }
}
```

What can be inserted at //1 and //2?

- [ ] (A)

  ```java
  return a(x)*b(y);
  ```

  and

  ```java
  matrix(x, y) = compute(x, y);
  ```
- [ ] (B)

  ```java
  return a[x]*b[y];
  ```

  and

  ```java
  matrix[x, y] = compute(x, y);
  ```
- [x] (C)

  ```java
  return a[x]*b[y];
  ```

  and

  ```java
  matrix[x][y] = compute(x, y);
  ```
- [ ] (D)

  ```java
  return a(x)*b(y);
  ```

  and

  ```java
  matrix(x)(y) = compute(x, y);
  ```
- [ ] (E)

  ```java
  return a[x]*b[y];
  ```

  and

  ```java
  matrix[[x][y]] = compute(x, y);
  ```

**Answer: C**

- **A:** ( and ) are used to call a method on an object. To access array elements, you need to use [ and ].
- **D:** `a(x), b(y),` and `matrix(x)(y)` are invalid because a, b, and matrix are not methods.
- **E:** `[[x][y]]` is invalid syntax.

**Explanation**

The correct syntax to access any element within an array is to use the square brackets - `[ ]`. Thus, to access the first element in an array, you would use `array[0]`.

For a multi dimensional array, to reach an individual item, you need to specify index for each dimension. For example, since matrix is a two dimensional array, matrix is an array of array and `matrix[0]` will give you the first array of the arrays. `matrix[0][0]`will give you the first element of the first array of the arrays

`matrix[0][0]`will give you the first element of the first array of the arrays.

## Question 21

`enthuware.ocajp.i.v8.2.946` - select 1 option

What will be the result of attempting to compile and run the following class?

```java
public class TestClass{
    public static void main(String args[ ] ){
       int i = 1;
       int[] iArr = {1};
       incr(i) ;
       incr(iArr) ;
       System.out.println( "i = " + i + "  iArr[0] = " + iArr [ 0 ] ) ;
    }
    public static void incr(int   n ) { n++ ; }
    public static void incr(int[ ] n ) { n [ 0 ]++ ; }
}
```

- [ ] (A)  The code will print `i = 1 iArr[0] = 1`
- [x] (B)  The code will print `i = 1 iArr[0] = 2`
- [ ] (C)  The code will print `i = 2 iArr[0] = 1`
- [ ] (D)  The code will print `i = 2 iArr[0] = 2`
- [ ] (E)  The code will not compile.

**Answer: B**

- **E:** There is no problem with the code.

**Explanation**

Arrays are proper objects (i.e. `iArr instanceof Object` returns `true`) and Object references are passed by value (so effectively, it seems as though objects are being passed by reference).

So the value of reference of `iArr` is passed to the method `incr(int[] i);` This method changes the actual value of the int element at 0.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/b35eNdLEsZw>

## Question 22

`enthuware.ocajp.i.v8.2.1262` - select 1 option

Consider the following code snippet ...

```java
boolean[] b1 = new boolean[2];
boolean[] b2 = {true , false};
System.out.println( "" + (b1[0] == b2[0]) + ", "+ (b1[1] == b2[1])  );
```

What will it print ?

- [ ] (A)  It will not compile.
- [ ] (B)  It will throw ArrayIndexOutOfBoundsError at Runtime.
- [x] (C)  false, true
- [ ] (D)  true, false
- [ ] (E)  It will print false, false.

**Answer: C**

**Explanation**

Note that whenever you create an array all of its elements are automatically given defaults values. Numeric types are initialized to 0, objects are initialized to null, and booleans to false.

So if you have, float[ ] f = new float[3]; f[0], f[1] and f[2] will all be 0.0.

if you have Object[ ] o = new String[3]; o[0], o[1] and o[2] will all be null.

In this case, b1[0] and b1[1] are false.

whereas b2[0] and b2[1] are true and false.

So the answer is false and true.

## Question 23

`enthuware.ocajp.i.v8.2.1384` - select 1 option

Consider the following code:

```java
public class ArrayTest {
    static int[][] table = new int[2][3];
    public static void init() {
        for (int x = 0; x < table.length; x++) {
            for (int y = 0; y < table[x].length; y++) {
                //insert code to initialize
            }
        }
    }
    public static void multiply() {
        for (int x = 0; x < table.length; x++) {
            for (int y = 0; y < table[x].length; y++) {
                //insert code to multiply
            }
        }
    }
}
```

Which of the following options can be used in the code above so that the init method initializes each table element to the sum of its row and column number and the multiply method just multiplies the element value by 2?

- [ ] (A)

  ```java
  table[x, y] = x+y;
  ```

  and

  ```java
  table[x, y] = table[x, y]*2;
  ```
- [x] (B)

  ```java
  table[x][y] = x+y;
  ```

  and

  ```java
  table[x][y] = table[x][y]*2;
  ```
- [ ] (C)

  ```java
  table[[x] [y]] = x+y;
  ```

  and

  ```java
  table[[x] [y]] = table[[x] [y]]*2;
  ```
- [ ] (D)

  ```java
  table(x, y) = x+y;
  ```

  and

  ```java
  table(x, y) = table(x, y)*2;
  ```

**Answer: B**

- **B:** This code snippet illustrates correct syntax for accessing array elements in a multi dimensional array. All other options are syntactically incorrect and will not compile.

## Question 24

`enthuware.ocajp.i.v8.2.2015` - select 1 option

Which of the options will create and initialize a matrix of ints as shown below?

1

1

1

1

1

- [ ] (A)

  ```java
  int[][] matrix = new int[5][4];
  for(int i=1;i<=5; i++) matrix[i][1]  = 1;
  ```
- [x] (B)

  ```java
  int[][] matrix = new int[5][4];
  for(int i=0;i<5; i++) matrix[i][1]  = 1;
  ```
- [ ] (C)

  ```java
  int[][] matrix = new int[4][5];
  for(int i=1;i<=5; i++) matrix[i][1]  = 1;
  ```
- [ ] (D)

  ```java
  int[][] matrix = new int[5][4];
  for(int i=1;i<=5; i++) matrix[i][2]  = 1;
  ```

**Answer: B**

**Explanation**

You can visualize the given table in two ways -

1. As a table with 5 rows and 4 columns, where the second column of each row has a 1.

In this case, you can define your matrix as  new int[5][4]. Thus, the elements that you need to populate are: `[0][1], [1][1], [2][1], [3][1],` and `[4][1]`. This can be easily done using the for loop:

```java
for(int i=0; i<5;i++) matrix[i][1] = 1;
```

Remember that array indexing starts with 0. Therefore the addresses of the rows are from 0 to 4 and the address of the second column is 1.

2. As a transposed table with 4 rows and 5 columns, where all the columns of the second row has a 1. In this case, you can define your matrix as  new int[4][5]. Thus, the elements that you need to populate are: `[1][0], [1][1], [1][2], [1][3],` and `[1][4]`. This can be easily done using the for loop:

```java
for(int i=0; i<5;i++) matrix[1][i] = 1;
```

Remember that array indexing starts with 0. Therefore the address of second row is 1 and the addresses of the columns are from 0 to 4.

## Question 25

`enthuware.ocajp.i.v8.2.1286` - select 3 options

Consider the following array definitions:

```java
int[] array1, array2[];
int[][] array3;
int[] array4[], array5[];
```

Which of the following are valid statements?

- [x] (A)  `array2 = array3;`
- [x] (B)  `array2 = array4;`
- [ ] (C)  `array1 = array2;`
- [ ] (D)  `array4 = array1;`
- [x] (E)  `array5 = array3;`

**Answer: A, B, E**

**Explanation**

There is a subtle difference between: `int[] i;` and `int i[];` although in both the cases, i is an array of integers. The difference is if you declare multiple variables in the same statement such as: `int[] i, j;` and `int i[], j;`, j is not of the same type in the two cases.

In the first case, j is an array of integers while in the second case, j is just an integer. Therefore, in this question:

`array1` is an array of `int`

`array2, array3, array4,` and `array5`  are arrays of `int` arrays

Therefore, option 1, 2 and 5 are valid.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/HxjzjJOGPls>

## Question 26

`enthuware.ocajp.i.v8.2.1307` - select 2 options

Given:

```java
double daaa[][][] = new double[3][][];
double d = 100.0;
double[][] daa = new double[1][1];
```

Which of the following will not cause any problem at compile time or runtime?

- [ ] (A)  `daaa[0] = d;`
- [x] (B)  `daaa[0] = daa;`
- [ ] (C)  `daaa[0] = daa[0];`
- [ ] (D)  `daa[1][1] = d;`
- [x] (E)  `daa = daaa[0];`

**Answer: B, E**

- **A:** `daaa[0]` should be a 2 dimensional array because `daaa` is a 3 dimensional array.
- **C:** `daaa[0]` should be a 2 dimensional array while `daa[0]` is a one dimensional array.
- **D:** `daa[1][1]` will cause an `ArrayIndexOutOfBoundsException` because `daa`'s length is only 1 and the indexing starts from 0. To access the first element, you should use `daa[0][0]`.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/oglxXWZx95Q>

## Question 27

`enthuware.ocajp.i.v8.2.1498` - select 1 option

Given:

```java
String[][] matrix = new String[2][2];
matrix[0][0] = "petrol";
matrix[1][0] = "diesel";
matrix[0][1] = "manual";
matrix[1][1] = "auto";
```

Which option will print `petrol:diesel:manual:auto:`?

- [ ] (A)

  ```java
  for(String[] row : matrix)
      for (String spec : row)
          System.out.print(spec+":");
  ```
- [ ] (B)

  ```java
  for(int i = 0; i<2; i++) {
      for(int j = 0; j<2; j++){
          System.out.print(matrix[i][j]+":");
      }
  }
  ```
- [x] (C)

  ```java
  for(int i = 0; i<2; i++) {
      for(int j = 0; j<2; j++){
          System.out.print(matrix[j][i]+":");
      }
  }
  ```
- [ ] (D)

  ```java
  System.out.println("");
  for(int i = 1; i<2; i++) {
      for(int j = 1; j<2; j++){
          System.out.print(matrix[j][i]+":");
      }
  }
  ```
- [ ] (E)

  ```java
  System.out.println("");
  for(int i = 1; i<2; i++) {
      for(int j = 1; j<2; j++){
          System.out.print(matrix[i][j]+":");
      }
  }
  ```
- [ ] (F)

  ```java
  for(int i = 2; i>0; i--) {
      for(int j = 0; j<2; j++){
          System.out.print(matrix[j][i]+":");
      }
  }
  ```

**Answer: C**

- **A:** This will print `petrol:manual:diesel:auto:`.
- **B:** This will print `petrol:manual:diesel:auto:`.
- **E:** This will print just one element `auto`.
- **F:** It will throw an `ArrayIndexOutOfBoundsException` because when `i` is `2`, `matrix[0][2]` will be trying to access the third element of the array referred to by `matrix[0]`, which is out of bounds.

**Explanation**

Explanation

Array indexing starts with 0. Thus, the given code really creates the following array structure:

```java
matrix ==>  { matrix[0] , matrix[1] }
matrix[0] ==>  { matrix[0][0],  matrix[0][1]} ==> { "petrol", "manual"}
matrix[1] ==>  { matrix[1][0],  matrix[1][1]} ==> { "diesel", "auto"}
```

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/wMz9jin0ins>

## Question 28

`enthuware.ocajp.i.v8.2.1381` - select 1 option

What will the following code print when compiled and run?

```java
int [] [] array = {{0}, {0, 1}, {0, 1, 2}, {0, 1, 2, 3}, {0, 1, 2, 3, 4}};
int[] arr1 = array[4];
System.out.println (arr1[4][1]);
System.out.println (array[4][1]);
```

- [ ] (A)

  ```java
  1
  1
  ```
- [ ] (B)

  ```java
  1
  4
  ```
- [ ] (C)

  ```java
  4
  1
  ```
- [x] (D)  It will not compile.
- [ ] (E)  It will throw `ArrayIndexOutOfBoundsException` at run time.
- [ ] (F)  It will throw `IllegalArgumentException` at run time.

**Answer: D**

- **D:** `arr1` is an array of one dimension. But `arr1[4][1]` is trying to access it as a two dimensional array. This will, therefore, not compile.

**Explanation**

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/uCNuVuH9y80>

## Question 29

`enthuware.ocajp.i.v8.2.971` - select 1 option

What will be the result of trying to compile and execute the following program?

```java
public class TestClass{
   public static void main(String args[] ){
      int i = 0 ;
      int[] iA = {10, 20} ;
      iA[i] = i = 30 ;
      System.out.println(""+ iA[ 0 ] + " " + iA[ 1 ] + "  "+i) ;
    }
}
```

- [ ] (A)  It will throw ArrayIndexOutOfBoundsException at Runtime.
- [ ] (B)  Compile time Error.
- [ ] (C)  It will print 10 20 30
- [x] (D)  It will print 30 20 30
- [ ] (E)  It will print 0 20 30

**Answer: D**

**Explanation**

The statement iA[i] = i = 30 ; will be processed as follows:

iA[i] = i = 30; => iA[0] = i = 30 ;  =>  i = 30; iA[0] = i ; =>   iA[0] = 30 ;

Here is what JLS says on this:

1 Evaluate Left-Hand Operand First

2 Evaluate Operands before Operation

3 Evaluation Respects Parentheses and Precedence

4 Argument Lists are Evaluated Left-to-Right

For Arrays: First, the dimension expressions are evaluated, left-to-right. If any of the expression evaluations completes abruptly, the expressions to the right of it are not evaluated.

## Question 30

`enthuware.ocajp.i.v8.2.843` - select 1 option

Given the following declaration:

```java
int[][] twoD = { { 1, 2, 3} , { 4, 5, 6, 7}, { 8, 9, 10 } };
```

What will the following lines of code print?

```java
System.out.println(twoD[1].length);
System.out.println(twoD[2].getClass().isArray());
System.out.println(twoD[1][2]);
```

- [x] (A)

  ```java
  4
  true
  6
  ```
- [ ] (B)

  ```java
  3
  true
  3
  ```
- [ ] (C)

  ```java
  3
  false
  3
  ```
- [ ] (D)

  ```java
  4
  false
  6
  ```

**Answer: A**

**Explanation**

In Java, array numbering starts from 0. So in this case, `twoD` is an array containing 3 other arrays. `twoD[0]` is `{ 1, 2, 3}` , `twoD[1]` is `{ 4, 5, 6, 7}`, and `twoD[2]` is  `{ 8, 9, 10 }`. Thus, `twoD[1].length` is `4` and `twoD[1][2]` is the third element in `{ 4, 5, 6, 7}`, which is `6`. In Java, arrays are just like regular Objects and arrays of different types have different class names. For example, the class name of an `int[]` is `[I` and the class name for `int[][]` is `[[I`.

For array classes, the `isArray()` method of a Class returns true. For example, `twoD.getClass().isArray()` will return true. There are a few questions in the exam that require you to know about this.

You may want to check out the free video by Dr. Sean Kennedy explaining this question: <https://youtu.be/hiKf-rPFvfg>

## Question 31

`enthuware.ocajp.i.v8.2.1387` - select 1 option

Identify correct statements about a two dimensional array.

- [ ] (A)  It is like a rectangular matrix where number of rows and number of columns may be different but each row or each

  column have the same number of elements.
- [ ] (B)  It is like a square matrix where number of rows and number of columns are same and each row or each column have the

  same number of elements.
- [ ] (C)  The number of rows and columns must be specified at the time it is declared.
- [x] (D)  It is basically an array of arrays.

**Answer: D**

- **C:** Size of the dimensions is required to be specified only at the time of instantiation and not at the time of declaration. For example, int[][] ia; //this is a valid declaration. int[][] ia = new int[2][3];//This is a valid declaration and a valid instantiation
- **C:** Further, only the size of the first dimension is required to be specified at the time of instantiation for an array of more than one dimension. Sizes of the other dimensions may be left out. int[][] iaa=new int[3][]; int[][][] iaaa = new int[3][][]; //Both are valid. This is allowed because a multi dimensional array in Java is just an array of arrays. They do not have to be symmetric, that is, each sub array is an independent array and so they do not have to be of the same size. So, in the above example, `iaa[0]` can be initialized to `new int[5]`, and `ia[1]` to `new int[10]`, while `ia[2]` can be left `null`.

**Explanation**

Unlike some other languages, multi dimensional arrays in Java are not like matrices. They are just arrays of arrays. For example, if you have a two dimensional array then each element of this array is a one dimensional array. Each such array element is independent and therefore can be of different lengths (but not of different type).

## Question 32

`enthuware.ocajp.i.v8.2.1106` - select 1 option

Is it possible to create arrays of length zero?

- [x] (A)  Yes, you can create arrays of any type with length zero.
- [ ] (B)  Yes, but only for primitive datatypes.
- [ ] (C)  Yes, but only for arrays of object references.
- [ ] (D)  Yes, and it is same as a null Array.
- [ ] (E)  No, arrays of length zero do not exist in Java.

**Answer: A**

- **A:** Java allows arrays of length zero to be created.  Here is an example: int[] zeroLengthArray1 = new int[0]; System.out.println(zeroLengthArray1.length); //will print 0 String[] zeroLengthArray2 = new String[0]; System.out.println(zeroLengthArray2.length);  //will print 0
- **D:** A null pointer is different from an array of length zero. A reference being null or pointing to null means it is not pointing to anything at all. But an array of length zero is a valid object. Thus, a reference pointing to such an array is not pointing to null.
- **D:** For example, if you have `int[] intArr = new int[0];` then `(intArr == null)` is `false`.

**Explanation**

Example: When a Java program is run without any program arguments, the `String[] args` argument to `main()` gets an array of length Zero.

## Question 33

`enthuware.ocajp.i.v8.2.1207` - select 2 options

Which of the following are valid code fragments:

- [x] (A)  `new Object[]{ "aaa", new Object(), new ArrayList(), 10};`
- [ ] (B)  `new Object[]{ "aaa", new Object(), new ArrayList(), {} };`
- [x] (C)  `new Object[]{ "aaa", new Object(), new ArrayList(), new String[]{""} };`
- [ ] (D)  `new Object[1]{ new Object() };`

**Answer: A, C**

- **A:** 10 is a primitive and not an Object but due to auto-boxing it will be converted into an Integer object and that object will then be stored into the array of Objects.
- **B:** {} is not a valid way to create an Object here. However, it is valid while creating an array. For example, the following are valid: `String[] sa = { };` //assigns a valid String[] object of length 0 to sa `Object arr[][] = new Object[][] {new String[5], {} };` //assigns a valid Object[] object of length 0 to arr[1].
- **C:** Every array is an Object so new String[]{""} is also an Object and can be placed in an array of objects.
- **D:** You can't specify array length if you are initializing it at the same place.

**Explanation**

1. An array of objects can store Objects of any class.

2. Primitives (i.e. int, byte, char, short, boolean, long, double, and float) are NOT objects. 3. An array (of primitives as well as of objects) is an Object.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
