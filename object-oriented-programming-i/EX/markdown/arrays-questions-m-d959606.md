# Arrays Questions

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Arrays Questions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-----------------------------------|--------------------|---------------------|
| **Created**      | Oct 22, 2022 - 13:20:10           |                    |                     |
| **Modification** | Oct 22, 2022 - 13:20:10           |                    |                     |
|                  |                                   |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959606>
[o-link]: ../pdf/arrays-questions-m-d959606.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/arrays-questions-m-d959606.md>

---

**Enthuware OCA Java 8 practice: Arrays** - 33 questions

> [!NOTE]
> Answers and explanations: [Arrays Solutions](arrays-solutions-m-d959606.md).

## Question 1

`enthuware.ocajp.i.v8.2.1354` - select 2 options

Which of the following option(s) correctly declare(s) a variable that can directly reference an array of 10 ints?

- [ ] (A)  `int[ ] iA`
- [ ] (B)  `int[10] iA`
- [ ] (C)  `int iA[ ]`
- [ ] (D)  `Object[ ] iA`
- [ ] (E)  `Object[10] iA`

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
- [ ] (C)  It will throw `ExceptionInInitializerError` at runtime.
- [ ] (D)  It will not compile.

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

- [ ] (A)  True
- [ ] (B)  False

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
- [ ] (E)  It will throw a RuntimeException at run time.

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
- [ ] (C)  It will print null.
- [ ] (D)  It will run without any error but will print nothing.
- [ ] (E)  None of the above.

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
- [ ] (C)  It will print b
- [ ] (D)  It will print null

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
- [ ] (B)  `int[][] a = new int[2][4];`
- [ ] (C)  `int[][] a = new int[4][2];`
- [ ] (D)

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
- [ ] (E)  null Bill Steve Larry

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
- [ ] (E)  2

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
- [ ] (E)  4, 3, 3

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

- [ ] (A)  111
- [ ] (B)  222
- [ ] (C)  It will not compile as `bA[0]` is uninitialized.
- [ ] (D)  It will throw an exception at runtime.
- [ ] (E)  None of the above.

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
- [ ] (E)  The program will compile and run without error and will print `0` ten times.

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
- [ ] (B)  `null`
- [ ] (C)  It will throw `ArrayIndexOutOfBounds` at runtime.
- [ ] (D)  It will print some junk value.
- [ ] (E)  None of the above.

## Question 14

`enthuware.ocajp.i.v8.2.1229` - select 4 options

Which of these array declarations and instantiations are legal?

- [ ] (A)  `int[ ] a[ ] = new int [5][4] ;`
- [ ] (B)  `int a[ ][ ] = new int [5][4] ;`
- [ ] (C)  `int a[ ][ ] = new int [ ][4] ;`
- [ ] (D)  `int[ ] a[ ] = new int[4][ ] ;`
- [ ] (E)  `int[ ][ ] a = new int[5][4] ;`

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
- [ ] (C)  It will throw a `NullPointerException` at Runtime.
- [ ] (D)  It will compile and run without throwing any exceptions.
- [ ] (E)  None of the above.

## Question 16

`enthuware.ocajp.i.v8.2.913` - select 1 option

Which of the following statements about an array are correct?

- [ ] (A)  An array can dynamically grow in size.
- [ ] (B)  Arrays can be created only for primitive types.
- [ ] (C)  Every array has a built in property named 'size' which tells you the number of elements in the array.
- [ ] (D)  Every array has an implicit method named '`length`' which tells you the number of elements in the array.
- [ ] (E)  Element indexing starts at 0.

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
- [ ] (C)  The program will throw a java.lang.ClassCastException at the line labelled 3 when run.
- [ ] (D)  The program will compile and run if the (B[ ] ) cast in the line 2 and the whole line 3 is removed.
- [ ] (E)  The cast at line 2 is needed.

## Question 18

`enthuware.ocajp.i.v8.2.1316` - select 4 options

Which of the following statements will correctly create and initialize an array of Strings to non null elements?

- [ ] (A)  `String[] sA = new String[1] { "aaa"};`
- [ ] (B)  `String[] sA = new String[] { "aaa"};`
- [ ] (C)  `String[] sA = new String[1] ; sA[0] = "aaa";`
- [ ] (D)  `String[] sA = {new String( "aaa")};`
- [ ] (E)  `String[] sA = { "aaa"};`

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
- [ ] (C)  The program will print "0 null false".
- [ ] (D)  The program will print "0 null true".
- [ ] (E)  The program will print null and false but will print junk value for ia[0].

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
- [ ] (C)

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
- [ ] (B)  The code will print `i = 1 iArr[0] = 2`
- [ ] (C)  The code will print `i = 2 iArr[0] = 1`
- [ ] (D)  The code will print `i = 2 iArr[0] = 2`
- [ ] (E)  The code will not compile.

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
- [ ] (C)  false, true
- [ ] (D)  true, false
- [ ] (E)  It will print false, false.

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
- [ ] (B)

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
- [ ] (B)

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

## Question 25

`enthuware.ocajp.i.v8.2.1286` - select 3 options

Consider the following array definitions:

```java
int[] array1, array2[];
int[][] array3;
int[] array4[], array5[];
```

Which of the following are valid statements?

- [ ] (A)  `array2 = array3;`
- [ ] (B)  `array2 = array4;`
- [ ] (C)  `array1 = array2;`
- [ ] (D)  `array4 = array1;`
- [ ] (E)  `array5 = array3;`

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
- [ ] (B)  `daaa[0] = daa;`
- [ ] (C)  `daaa[0] = daa[0];`
- [ ] (D)  `daa[1][1] = d;`
- [ ] (E)  `daa = daaa[0];`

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
- [ ] (C)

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
- [ ] (D)  It will not compile.
- [ ] (E)  It will throw `ArrayIndexOutOfBoundsException` at run time.
- [ ] (F)  It will throw `IllegalArgumentException` at run time.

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
- [ ] (D)  It will print 30 20 30
- [ ] (E)  It will print 0 20 30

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

- [ ] (A)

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

## Question 31

`enthuware.ocajp.i.v8.2.1387` - select 1 option

Identify correct statements about a two dimensional array.

- [ ] (A)  It is like a rectangular matrix where number of rows and number of columns may be different but each row or each

  column have the same number of elements.
- [ ] (B)  It is like a square matrix where number of rows and number of columns are same and each row or each column have the

  same number of elements.
- [ ] (C)  The number of rows and columns must be specified at the time it is declared.
- [ ] (D)  It is basically an array of arrays.

## Question 32

`enthuware.ocajp.i.v8.2.1106` - select 1 option

Is it possible to create arrays of length zero?

- [ ] (A)  Yes, you can create arrays of any type with length zero.
- [ ] (B)  Yes, but only for primitive datatypes.
- [ ] (C)  Yes, but only for arrays of object references.
- [ ] (D)  Yes, and it is same as a null Array.
- [ ] (E)  No, arrays of length zero do not exist in Java.

## Question 33

`enthuware.ocajp.i.v8.2.1207` - select 2 options

Which of the following are valid code fragments:

- [ ] (A)  `new Object[]{ "aaa", new Object(), new ArrayList(), 10};`
- [ ] (B)  `new Object[]{ "aaa", new Object(), new ArrayList(), {} };`
- [ ] (C)  `new Object[]{ "aaa", new Object(), new ArrayList(), new String[]{""} };`
- [ ] (D)  `new Object[1]{ new Object() };`


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
