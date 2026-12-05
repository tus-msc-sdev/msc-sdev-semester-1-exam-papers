# murachs_javaprog_chapter04 qs

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File | [![pdf] murachs_javaprog_chapter04 qs][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------|------------------------------------------------|--------------------|---------------------|
|      | [![rtf] Original][o-link]                      |                    |                     |
|      |                                                |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[rtf]: https://the-moodler.github.io/assets/v/latest/file-icons/r/rtf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=959556>
[o-link]: ../data/murachs-javaprog-chapter04-qs-m-r959556.rtf
[p-link]: ../pdf/murachs-javaprog-chapter04-qs-m-r959556.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/murachs-javaprog-chapter04-qs-m-r959556.md>

---

**Java Programming - Chapter 4: How to code control statements**

> [!NOTE]
> The answers, with the same numbering: [murachs_javaprog_chapter04 qs + ans](murachs-javaprog-chapter04-qs-ans-m-d959557.md).

## Multiple Choice

1. Consider the following condition. It will be true when

   ```java
   (!endProgram.equalsIgnoreCase("n"))
   ```

   - [ ] (a) the value of endProgram equals “n”
   - [ ] (b) the value of end Program equals “n” or “N”
   - [ ] (c) the value of endProgram doesn’t equal “n”
   - [ ] (d) the value of endProgram doesn’t equal “n” or “N”

2. In a do-while loop, the Boolean expression is tested

   - [ ] (a) before the loop is executed
   - [ ] (b) after the loop is executed
   - [ ] (c) both before and after the loop is executed

3. In a while loop, the Boolean expression is tested

   - [ ] (a) before the loop is executed
   - [ ] (b) after the loop is executed
   - [ ] (c) both before and after the loop is executed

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
   - [ ] (e) i = 1 j = 1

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

   - [ ] (a) i = 0 j = 1
   - [ ] (b) i = 1 j = 0
   - [ ] (c) i = 2 j = 0
   - [ ] (d) i = 2 j = 1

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

   - [ ] (a) equal to one
   - [ ] (b) equal to zero
   - [ ] (c) greater than one

   > [!NOTE]
   > As printed, this doesn't compile: the loop tests `choice`, but the variable is `option`. Read it as `option.equalsIgnoreCase("C")`.

7. In the statement that follows, x can NOT be what data type?

   ```java
   switch(x){statements}
   ```

   - [ ] (a) `int`
   - [ ] (b) string
   - [ ] (c) `long`
   - [ ] (d) `byte`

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
   - [ ] (b) the largest of eleven random numbers from 0 to 99
   - [ ] (c) the largest of ten random numbers from 100 to 1000
   - [ ] (d) the largest of eleven random numbers from 100 to 1000

9. If the variables named price and rate are doubles and qty is an `int`, what is a possible declaration for the getTax method that’s called by the statement that follows?

   ```java
   double tax = TaxCalculator.getTax(price, rate, qty);
   ```

   - [ ] (a) **`static void getTax(double price, double rate, int qty)`**
   - [ ] (b) **`static double getTax(double x, double y, int z)`**
   - [ ] (c) **`static double getTax(price, rate, qty)`**
   - [ ] (d) **`static double getTax(double price, int qty, double rate)`**

10. Unlike a data type, a reference type

    - [ ] (a) contains data
    - [ ] (b) points to the data in another variable
    - [ ] (c) points to the data in another area of internal storage
    - [ ] (d) none of the above

11. You can use a logical operator to

    - [ ] (a) combine two Boolean expressions
    - [ ] (b) determine if two expressions are equal
    - [ ] (c) reverse the value of an expression
    - [ ] (d) both a and c
    - [ ] (e) all of the above

12. If you use a `short`-circuit operator to combine two expressions

    - [ ] (a) both expressions are always evaluated
    - [ ] (b) the second expression is evaluated only if it can affect the result
    - [ ] (c) the first expression is evaluated only if it can affect the result
    - [ ] (d) the result of the expressions are reversed

13. Unlike an if/else statement, a switch statement

    - [ ] (a) can’t test for a default condition
    - [ ] (b) can’t be nested within another switch statement
    - [ ] (c) can’t perform an operation based on the result of a Boolean expression

14. What must you do if you code an infinite loop in an application?

    - [ ] (a) Use a counter variable to determine when the loop ends
    - [ ] (b) Use a Boolean expression to determine when the loop ends
    - [ ] (c) Code just a single statement within the loop
    - [ ] (d) Stop the application to end the loop

15. Which of the following statements do you use to jump to the end of an outer loop from an inner loop?

    - [ ] (a) continue
    - [ ] (b) labeled continue
    - [ ] (c) break
    - [ ] (d) labeled break

16. Which of the following statements do you use to jump to the top of an outer loop from an inner loop?

    - [ ] (a) continue
    - [ ] (b) labeled continue
    - [ ] (c) break
    - [ ] (d) labeled break

17. You code an access modifier on a `static` method to indicate if it

    - [ ] (a) accepts parameters
    - [ ] (b) can be called from other classes
    - [ ] (c) returns a value
    - [ ] (d) is overloaded

18. When you call a method with a parameter list, the arguments in the argument list

    - [ ] (a) must be coded in the same sequence as the parameters
    - [ ] (b) must be declared with the same data types as the parameters
    - [ ] (c) have the same names as the parameters
    - [ ] (d) all of the above
    - [ ] (e) a and b only

19. How many lines are printed on the console when the following for loop is executed?

    ```java
    for (int i = 2; i < 10; i++)
    {
        System.out.println(i);
    }
    ```

    - [ ] (a) 8
    - [ ] (b) 9
    - [ ] (c) 10
    - [ ] (d) 7

20. How many lines are printed on the console when the following for loop is executed?

    ```java
    for (int j = 10; j < 40; j *= 2)
    {
        System.out.println(j);
    }
    ```

    - [ ] (a) 1
    - [ ] (b) 2
    - [ ] (c) 3
    - [ ] (d) 4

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
    - [ ] (b) 4
    - [ ] (c) 5
    - [ ] (d) 20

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
    - [ ] (c) 8
    - [ ] (d) 10
    - [ ] (e) 16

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
    - [ ] (b) 8
    - [ ] (c) 9
    - [ ] (d) 10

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
    - [ ] (c) 4
    - [ ] (d) 7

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
    - [ ] (c) Factorial 3 = 6
    - [ ] (d) Factorial 4 = 24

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
    - [ ] (c) Factorial 3 = 6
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

27. (Refer to code example 4-1.) How many times does “In inner for loop” print to the console?

    - [ ] (a) 0
    - [ ] (b) 1
    - [ ] (c) 2
    - [ ] (d) 5
    - [ ] (e) 7

28. (Refer to code example 4-1.) How many times does “In outer for loop” print to the console?

    - [ ] (a) 6
    - [ ] (b) 8
    - [ ] (c) 10
    - [ ] (d) 11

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

    - [ ] (a) 5
    - [ ] (b) 5 special
    - [ ] (c) 2
    - [ ] (d) 20 special
    - [ ] (e) 5 5 special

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
    - [ ] (b) 1
    - [ ] (c) 2
    - [ ] (d) undefined

## Completion

1. To combine two or more Boolean expressions into a single expression, you use ____________ operators.

2. A loop that continues indefinitely is called an ____________ loop.

3. The combination of a method’s name and its parameter list is called the ____________ of the method.

4. An object such as a string is called a ____________ type.

5. The practice of coding a statement within another statement is called ____________.

6. To execute the statements in a loop a specified number of times, you can use a ____________ variable.

7. You can divide the code for an application into logical parts by moving some of the code from the `main` method to other ____________________.

8. The ____________________ for a method determines whether or not the method can be called by other classes.

9. If a method returns a value, the code within the method must include a ____________________.

10. When you call a method, you must include the ____________ required by the method.

## Problem

1. Code an if/else statement that tests the value of a string variable named shippingMethod to determine if it has a value of “UPS,” “FEDEX,” or another value. If the value is “UPS,” code another if/else statement that tests the value of a `double` variable named weight. If the value of weight is less than or equal to 5, set a `double` variable named shippingBase to 4.95. If weight is greater than 5 and less than or equal to 10, set the shippingBase variable to 7.95. And if weight is greater than 10, set shippingBase to 10.95. If the value of shippingMethod is “FEDEX,” set shippingBase to 7.95. And if shippingMethod is another value, set shippingBase to 9.95.

2. Code an if/else statement that tests the value of a string variable named shippingMethod to determine if it has a value of “UPS,” “FEDEX,” or another value. If the value is “UPS,” call a method named getUPSShipping that accepts a `double` value that represents a weight and an integer that represents a zip code and returns a `double` value that represents the shipping cost. Call similar methods named getFedExShipping and getOtherShipping depending on the value of shippingMethod. Assume that the weight and zip code values are stored in variables named weight and zipCode. Store the result in a variable named shippingCost.

3. Code a `private` `static` method named getUPSShipping that accepts a `double` value named weight and an integer named zipCode and returns a `double` value. This method should set the value of a `double` variable named shippingCost based on the weight and zipCode values and then return the shippingCost variable to the calling method. To start, this method should set shippingCost to 4.95 if the weight is less than or equal to 5, to 7.95 if the weight is greater than 5 and less than or equal to 10, and to 10.95 if the cost is greater than 10. Then, it should add 1.50 to shippingCost if zipCode is greater than or equal to 25000 and less than or equal to 50000; 2.50 if shippingCost if zipCode is greater than 50000 and less than or equal to 75000; and 3.50 otherwise.

4. Code a switch statement that tests the value of an `int` variable named weightInt. This variable contains the weight of a shipment rounded up to the nearest multiple of 5. If the value of weightInt is equal to 5, set a `double` variable named shippingBase to 4.95. If weightInt is equal to 10, set the shippingBase variable to 7.95. If weightInt is equal to 15 or 20, set shippingBase to 10.95. If weightInt is equal to any other number, set shippingBase to 14.95.

5. Code a while loop that calculates the sum of the integers that are multiples of 5 starting with 5 and ending with 100. Each time the sum is increased, print it on a line at the console. Be sure to declare and initialize any required variables.

6. Code a do while loop that continues executing until the value of a string variable named code is equal to “X” or “x”. Within the loop, display the prompt “Enter a code or ‘x’ to exit: ”. Then, accept the value of the code variable. Assume that a `Scanner` object named sc has already been declared and that the code variable has been initialized to a value of an empty string.

7. Code a for loop that adds the integers that are multiples of 5 starting with 50 and ending with 5. Each time the sum is increased, print it on a line at the console. Be sure to declare and initialize any required variables.

8. Code nested for loops that calculate the area of a rectangle that can range in size from a length and width of 1 to a length and width of 10. Print the area for each width for a given length on a single line at the console followed by a space. Be sure to declare and initialize any required variables.

9. Code a `private` `static` method named printMessage that accepts a `String` parameter that represents the message. The method should simply print the message followed by a blank line at the console.

10. Write a statement that calls the printMessage method you wrote in problem 9 so that it prints the message “Chapter 4 Test”.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
