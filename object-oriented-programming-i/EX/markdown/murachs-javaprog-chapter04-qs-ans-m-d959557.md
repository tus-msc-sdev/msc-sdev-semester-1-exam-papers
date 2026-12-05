# murachs_javaprog_chapter04 qs + ans

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File | [![pdf] murachs_javaprog_chapter04 qs + ans][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------|------------------------------------------------------|--------------------|---------------------|
|      | [![rtf] Original][o-link]                            |                    |                     |
|      |                                                      |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[rtf]: https://the-moodler.github.io/assets/v/latest/file-icons/r/rtf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959557>
[o-link]: ../data/murachs-javaprog-chapter04-qs-ans-m-d959557.rtf
[p-link]: ../pdf/murachs-javaprog-chapter04-qs-ans-m-d959557.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/murachs-javaprog-chapter04-qs-ans-m-d959557.md>

---

**Java Programming - Chapter 4: How to code control statements**

> [!NOTE]
> The same questions without the answers: [murachs_javaprog_chapter04 qs](murachs-javaprog-chapter04-qs-m-r959556.md).

## Multiple Choice

1. Consider the following condition. It will be true when

   ```java
   (!endProgram.equalsIgnoreCase("n"))
   ```

   - [ ] (a) the value of endProgram equals “n”
   - [ ] (b) the value of end Program equals “n” or “N”
   - [ ] (c) the value of endProgram doesn’t equal “n”
   - [x] (d) the value of endProgram doesn’t equal “n” or “N”

   ANS: D PTS: 1 DIF: 2

2. In a do-while loop, the Boolean expression is tested

   - [ ] (a) before the loop is executed
   - [x] (b) after the loop is executed
   - [ ] (c) both before and after the loop is executed

   ANS: B PTS: 1 DIF: 1

3. In a while loop, the Boolean expression is tested

   - [x] (a) before the loop is executed
   - [ ] (b) after the loop is executed
   - [ ] (c) both before and after the loop is executed

   ANS: A PTS: 1 DIF: 1

4. Which of the values below will *not* be printed to the console when this code is executed?

   ```java
   for (int i = 0; i < 3; i++)
   {
       for (int j = 0; j < 2; j++)
       {
           if (i == j)
               continue;
           System.out.println("i = " + i + " j = " + j);
       }
   }
   ```

   - [ ] (a) i = 0 j = 1
   - [ ] (b) i = 1 j = 0
   - [ ] (c) i = 2 j = 0
   - [ ] (d) i = 2 j = 1
   - [x] (e) i = 1 j = 1

   ANS: E PTS: 1 DIF: 3

5. Which of the values below will *not* be printed to the console when this code is executed?

   ```java
   outer: for (int i = 0; i < 3; i++)
   {
       for (int j = 0; j < 2; j++)
       {
           if (i == j)
               continue outer;
           System.out.println("i = " + i + " j = " + j);
       }
   }
   ```

   - [x] (a) i = 0 j = 1
   - [ ] (b) i = 1 j = 0
   - [ ] (c) i = 2 j = 0
   - [ ] (d) i = 2 j = 1

   ANS: A PTS: 1 DIF: 3

6. Assume the user enters “X” at the first console prompt when the following code is executed. The numOfEntries will be

   ```java
   String option = "";
   int numOfEntries = 0;
   do
   {
       numOfEntries++;
       System.out.print("Enter 'C' to continue.");
       option = sc.next();
   }
   while (choice.equalsIgnoreCase("C"));
   ```

   - [x] (a) equal to one
   - [ ] (b) equal to zero
   - [ ] (c) greater than one

   ANS: A PTS: 1 DIF: 2

   > [!NOTE]
   > As printed, this doesn't compile: the loop tests `choice`, but the variable is `option`. With `option.equalsIgnoreCase("C")` the answer is A: a do-while loop always runs once.

7. In the statement that follows, x can NOT be what data type?

   ```java
   switch(x){statements}
   ```

   - [ ] (a) `int`
   - [ ] (b) string
   - [x] (c) `long`
   - [ ] (d) `byte`

   ANS: C PTS: 1 DIF: 2

8. What is the value of maxNumber after the code that follows is executed?

   ```java
   int number = 0;
   int maxNumber = 0;
   for (int i = 0; i <= 10; i++)
   {
       number = (int)(Math.random() * 100);
       if (number >= maxNumber)
       {
           maxNumber = number;
       }
   }
   ```

   - [ ] (a) the largest of ten random numbers from 0 to 99
   - [x] (b) the largest of eleven random numbers from 0 to 99
   - [ ] (c) the largest of ten random numbers from 100 to 1000
   - [ ] (d) the largest of eleven random numbers from 100 to 1000

   ANS: B PTS: 1 DIF: 2

9. If the variables named price and rate are doubles and qty is an `int`, what is a possible declaration for the getTax method that’s called by the statement that follows?

   ```java
   double tax = TaxCalculator.getTax(price, rate, qty);
   ```

   - [ ] (a) **`static void getTax(double price, double rate, int qty)`**
   - [x] (b) **`static double getTax(double x, double y, int z)`**
   - [ ] (c) **`static double getTax(price, rate, qty)`**
   - [ ] (d) **`static double getTax(double price, int qty, double rate)`**

   ANS: B PTS: 1 DIF: 1

10. Unlike a data type, a reference type

    - [ ] (a) contains data
    - [ ] (b) points to the data in another variable
    - [x] (c) points to the data in another area of internal storage
    - [ ] (d) none of the above

    ANS: C PTS: 1 DIF: 1

11. You can use a logical operator to

    - [ ] (a) combine two Boolean expressions
    - [ ] (b) determine if two expressions are equal
    - [ ] (c) reverse the value of an expression
    - [x] (d) both a and c
    - [ ] (e) all of the above

    ANS: D PTS: 1 DIF: 1

12. If you use a `short`-circuit operator to combine two expressions

    - [ ] (a) both expressions are always evaluated
    - [x] (b) the second expression is evaluated only if it can affect the result
    - [ ] (c) the first expression is evaluated only if it can affect the result
    - [ ] (d) the result of the expressions are reversed

    ANS: B PTS: 1 DIF: 1

13. Unlike an if/else statement, a switch statement

    - [ ] (a) can’t test for a default condition
    - [ ] (b) can’t be nested within another switch statement
    - [x] (c) can’t perform an operation based on the result of a Boolean expression

    ANS: C PTS: 1 DIF: 1

14. What must you do if you code an infinite loop in an application?

    - [ ] (a) Use a counter variable to determine when the loop ends
    - [ ] (b) Use a Boolean expression to determine when the loop ends
    - [ ] (c) Code just a single statement within the loop
    - [x] (d) Stop the application to end the loop

    ANS: D PTS: 1 DIF: 1

15. Which of the following statements do you use to jump to the end of an outer loop from an inner loop?

    - [ ] (a) continue
    - [ ] (b) labeled continue
    - [ ] (c) break
    - [x] (d) labeled break

    ANS: D PTS: 1 DIF: 1

16. Which of the following statements do you use to jump to the top of an outer loop from an inner loop?

    - [ ] (a) continue
    - [x] (b) labeled continue
    - [ ] (c) break
    - [ ] (d) labeled break

    ANS: B PTS: 1 DIF: 1

17. You code an access modifier on a `static` method to indicate if it

    - [ ] (a) accepts parameters
    - [x] (b) can be called from other classes
    - [ ] (c) returns a value
    - [ ] (d) is overloaded

    ANS: B PTS: 1 DIF: 1

18. When you call a method with a parameter list, the arguments in the argument list

    - [ ] (a) must be coded in the same sequence as the parameters
    - [ ] (b) must be declared with the same data types as the parameters
    - [ ] (c) have the same names as the parameters
    - [ ] (d) all of the above
    - [x] (e) a and b only

    ANS: E PTS: 1 DIF: 1

19. How many lines are printed on the console when the following for loop is executed?

    ```java
    for (int i = 2; i < 10; i++)
    {
        System.out.println(i);
    }
    ```

    - [x] (a) 8
    - [ ] (b) 9
    - [ ] (c) 10
    - [ ] (d) 7

    ANS: A PTS: 1 DIF: 1

20. How many lines are printed on the console when the following for loop is executed?

    ```java
    for (int j = 10; j < 40; j *= 2)
    {
        System.out.println(j);
    }
    ```

    - [ ] (a) 1
    - [x] (b) 2
    - [ ] (c) 3
    - [ ] (d) 4

    ANS: B PTS: 1 DIF: 1

21. How many lines are printed on the console when the following for loops are executed?

    ```java
    for (int i = 1; i < 5; i += 2)
    {
        for (int j = 0; j < i; j++)
        {
            System.out.println(j);
        }
    }
    ```

    - [ ] (a) 2
    - [x] (b) 4
    - [ ] (c) 5
    - [ ] (d) 20

    ANS: B PTS: 1 DIF: 2

22. What is the value of x after the following statements are executed?

    ```java
    int x = 5;
    switch(x)
    {
        case 5:
            x += 2;
        case 6:
            x++;
            break;
        default:
            x *= 2;
            break;
    }
    ```

    - [ ] (a) 6
    - [ ] (b) 7
    - [x] (c) 8
    - [ ] (d) 10
    - [ ] (e) 16

    ANS: C PTS: 1 DIF: 2

23. Assume that the variable named entry has a starting value of 9 and number has a value of 3. What is the value of entry after the following statements are executed?

    ```java
    if ((entry > 9) || (entry/number == 3))
        entry--;
    else if (entry == 9)
        entry++;
    else
        entry = 3;
    ```

    - [ ] (a) 3
    - [x] (b) 8
    - [ ] (c) 9
    - [ ] (d) 10

    ANS: B PTS: 1 DIF: 2

24. What is the value of the variable named counter after the statements that follow are executed?

    ```java
    double percent = 0.54;
    boolean valid = true;
    int counter = 1;
    if ((percent > 0.50) && (valid == true))
    {
        counter += 2;
        if (valid == true)
            counter++;
        else if (percent >= 0.50)
            counter += 3;
    }
    else
        counter++;
    ```

    - [ ] (a) 2
    - [ ] (b) 3
    - [x] (c) 4
    - [ ] (d) 7

    ANS: C PTS: 1 DIF: 2

25. What is the third line printed to the console in the code that follows?

    ```java
    int items = 3;
    for (int i = 1; i <= items; i++)
    {
        int result = 1;
        for (int j = i; j >= 1; j--)
        {
            result *= j;
        }
        System.out.println("Factorial " + i + " = " + result);
    }
    ```

    - [ ] (a) Factorial 1 = 1
    - [ ] (b) Factorial 2 = 4
    - [x] (c) Factorial 3 = 6
    - [ ] (d) Factorial 4 = 24

    ANS: C PTS: 1 DIF: 3

26. What is the third line printed to the console in the code that follows?

    ```java
    int items = 3;
    for (int i = 1; i <= items; i++)
    {
        int result = 1;
        int j = i;
        while (j >= 1)
        {
           result *= j;
           j--;
        }
        System.out.println("Factorial " + i + " = " + result);
    }
    ```

    - [ ] (a) Factorial 1 = 1
    - [ ] (b) Factorial 2 = 4
    - [x] (c) Factorial 3 = 6
    - [ ] (d) Factorial 4 = 24

    **Code example 4-1**

    int limit = 0;

    for (int i = 10; i >= limit; i -= 2)

    {

        for (int j = i; j <= 1; j++)

        {

            System.out.println("In inner for loop");

        }

        System.out.println("In outer for loop");

    }

    ANS: C PTS: 1 DIF: 3

27. (Refer to code example 4-1.) How many times does “In inner for loop” print to the console?

    - [ ] (a) 0
    - [ ] (b) 1
    - [x] (c) 2
    - [ ] (d) 5
    - [ ] (e) 7

    ANS: C PTS: 1 DIF: 3

28. (Refer to code example 4-1.) How many times does “In outer for loop” print to the console?

    - [x] (a) 6
    - [ ] (b) 8
    - [ ] (c) 10
    - [ ] (d) 11

    ANS: A PTS: 1 DIF: 2

29. If number is 20, what is printed to the console after this code is executed?

    ```java
    for (int i = 3; i <= number; i += 2)
    {
        if (number % i == 0)
        {
            System.out.println(i);
            if (i == number)
                System.out.println("special");
            break;
        }
    }
    ```

    - [x] (a) 5
    - [ ] (b) 5 special
    - [ ] (c) 2
    - [ ] (d) 20 special
    - [ ] (e) 5 5 special

    ANS: A PTS: 1 DIF: 2

30. What is the value of routeNumber after the following statement is executed if the value of zipCode is 93705?

    ```java
    switch (zipCode)
    {
        case 93705:
        case 93706:
            routeNumber = 1;
            break;
        case 93710:
        case 93720:
            routeNumber = 2;
            break;
        default:
            routeNumber = 0;
            break;
    }
    ```

    - [ ] (a) 0
    - [x] (b) 1
    - [ ] (c) 2
    - [ ] (d) undefined

    ANS: B PTS: 1 DIF: 2

## Completion

1. To combine two or more Boolean expressions into a single expression, you use ____________ operators.

   ANS:

   logical

   PTS: 1 DIF: 1

2. A loop that continues indefinitely is called an ____________ loop.

   ANS:

   infinite

   PTS: 1 DIF: 1

3. The combination of a method’s name and its parameter list is called the ____________ of the method.

   ANS:

   signature

   PTS: 1 DIF: 2

4. An object such as a string is called a ____________ type.

   ANS:

   reference

   PTS: 1 DIF: 2

5. The practice of coding a statement within another statement is called ____________.

   ANS:

   nesting

   PTS: 1 DIF: 1

6. To execute the statements in a loop a specified number of times, you can use a ____________ variable.

   ANS:

   counter

   PTS: 1 DIF: 1

7. You can divide the code for an application into logical parts by moving some of the code from the `main` method to other ____________________.

   ANS:

   static methods

   PTS: 1 DIF: 2

8. The ____________________ for a method determines whether or not the method can be called by other classes.

   ANS:

   access modifier

   PTS: 1 DIF: 2

9. If a method returns a value, the code within the method must include a ____________________.

   ANS:

   return statement

   PTS: 1 DIF: 1

10. When you call a method, you must include the ____________ required by the method.

    ANS:

    arguments

    parameters

    PTS: 1 DIF: 1

## Problem

1. Code an if/else statement that tests the value of a string variable named shippingMethod to determine if it has a value of “UPS,” “FEDEX,” or another value. If the value is “UPS,” code another if/else statement that tests the value of a `double` variable named weight. If the value of weight is less than or equal to 5, set a `double` variable named shippingBase to 4.95. If weight is greater than 5 and less than or equal to 10, set the shippingBase variable to 7.95. And if weight is greater than 10, set shippingBase to 10.95. If the value of shippingMethod is “FEDEX,” set shippingBase to 7.95. And if shippingMethod is another value, set shippingBase to 9.95.

   ANS:

   ```java
   if (shippingMethod.equals("UPS"))
   {
       if (weight <= 5.0)
           shippingBase = 4.95;
       else if (weight <= 10.0)
           shippingBase = 7.95;
       else
           shippingBase = 10.95;
   }
   else if (shippingMethod.equals("FEDEX"))
       shippingBase = 7.95;
   else
       shippingBase = 9.95;
   ```

   PTS: 1 DIF: 3

2. Code an if/else statement that tests the value of a string variable named shippingMethod to determine if it has a value of “UPS,” “FEDEX,” or another value. If the value is “UPS,” call a method named getUPSShipping that accepts a `double` value that represents a weight and an integer that represents a zip code and returns a `double` value that represents the shipping cost. Call similar methods named getFedExShipping and getOtherShipping depending on the value of shippingMethod. Assume that the weight and zip code values are stored in variables named weight and zipCode. Store the result in a variable named shippingCost.

   ANS:

   ```java
   if (shippingMethod.equals("UPS"))
       shippingCost = getUPSShipping(weight, zipCode);
   else if (shippingMethod.equals("FEDEX"))
       shippingCost = getFedExShipping(weight, zipCode);
   else
       shippingCost = getOtherShipping(weight, zipCode);
   ```

   PTS: 1 DIF: 3

3. Code a `private` `static` method named getUPSShipping that accepts a `double` value named weight and an integer named zipCode and returns a `double` value. This method should set the value of a `double` variable named shippingCost based on the weight and zipCode values and then return the shippingCost variable to the calling method. To start, this method should set shippingCost to 4.95 if the weight is less than or equal to 5, to 7.95 if the weight is greater than 5 and less than or equal to 10, and to 10.95 if the cost is greater than 10. Then, it should add 1.50 to shippingCost if zipCode is greater than or equal to 25000 and less than or equal to 50000; 2.50 if shippingCost if zipCode is greater than 50000 and less than or equal to 75000; and 3.50 otherwise.

   ANS:

   ```java
   private static double getUPSShipping(double weight, int zipCode)
   {
       double shippingCost = 0.0;
       if (weight <= 5.0)
           shippingCost = 4.95;
       else if (weight <= 10.0)
           shippingCost = 7.95;
       else
           shippingCost = 10.95;
       if (zipCode >= 25000 & zipCode <= 50000)
           shippingCost += 1.5;
       else if (zipCode > 50000 & zipCode <= 75000)
           shippingCost += 2.5;
       else
           shippingCost += 3.5;
       return shippingCost;
   }
   ```

   PTS: 1 DIF: 3

4. Code a switch statement that tests the value of an `int` variable named weightInt. This variable contains the weight of a shipment rounded up to the nearest multiple of 5. If the value of weightInt is equal to 5, set a `double` variable named shippingBase to 4.95. If weightInt is equal to 10, set the shippingBase variable to 7.95. If weightInt is equal to 15 or 20, set shippingBase to 10.95. If weightInt is equal to any other number, set shippingBase to 14.95.

   ANS:

   ```java
   switch (weightInt)
   {
       case 5:
           shippingBase = 4.95;
           break;
       case 10:
           shippingBase = 7.95;
           break;
       case 15:
       case 20:
           shippingBase = 10.95;
           break;
       default:
           shippingBase = 14.95;
           break;
   }
   ```

   PTS: 1 DIF: 3

5. Code a while loop that calculates the sum of the integers that are multiples of 5 starting with 5 and ending with 100. Each time the sum is increased, print it on a line at the console. Be sure to declare and initialize any required variables.

   ANS:

   ```java
   int i = 5;
   int sum = 0;
   while (i <= 100)
   {
       sum += i;
       System.out.println(sum);
       i += 5;
   }
   ```

   PTS: 1 DIF: 3

6. Code a do while loop that continues executing until the value of a string variable named code is equal to “X” or “x”. Within the loop, display the prompt “Enter a code or ‘x’ to exit: ”. Then, accept the value of the code variable. Assume that a `Scanner` object named sc has already been declared and that the code variable has been initialized to a value of an empty string.

   ANS:

   ```java
   do
   {
       System.out.print("Enter a code or 'x' to exit: ");
       code = sc.next();
   }
   while (!code.equalsIgnoreCase("x"));
   ```

   PTS: 1 DIF: 3

7. Code a for loop that adds the integers that are multiples of 5 starting with 50 and ending with 5. Each time the sum is increased, print it on a line at the console. Be sure to declare and initialize any required variables.

   ANS:

   ```java
   int sum = 0;
   for (int i = 50; i > 0; i -= 5)
   {
       sum += i;
       System.out.println(sum);
   }
   ```

   PTS: 1 DIF: 3

8. Code nested for loops that calculate the area of a rectangle that can range in size from a length and width of 1 to a length and width of 10. Print the area for each width for a given length on a single line at the console followed by a space. Be sure to declare and initialize any required variables.

   ANS:

   ```java
   int area = 0;
   for (int length = 1; length <= 10; length++)
   {
       for (int width = 1; width <= 10; width ++)
       {
           area = length * width;
           System.out.print(area + " ");
       }
       System.out.println();
   }
   ```

   PTS: 1 DIF: 3

9. Code a `private` `static` method named printMessage that accepts a `String` parameter that represents the message. The method should simply print the message followed by a blank line at the console.

   ANS:

   ```java
   private static void printMessage(String message)
   {
       System.out.println(message);
       System.out.println();
   }
   ```

   PTS: 1 DIF: 3

10. Write a statement that calls the printMessage method you wrote in problem 9 so that it prints the message “Chapter 4 Test”.

    ANS:

    ```java
    printMessage("Chapter 4 Test");
    ```

    PTS: 1 DIF: 2


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
