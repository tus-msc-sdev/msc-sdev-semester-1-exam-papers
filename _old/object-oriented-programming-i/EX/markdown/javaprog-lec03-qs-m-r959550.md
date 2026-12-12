# javaprog_lec03 qs

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File | [![pdf] javaprog_lec03 qs][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------|------------------------------------|--------------------|---------------------|
|      | [![rtf] Original][o-link]          |                    |                     |
|      |                                    |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[rtf]: https://the-moodler.github.io/assets/v/latest/file-icons/r/rtf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=959550>
[o-link]: ../data/javaprog-lec03-qs-m-r959550.rtf
[p-link]: ../pdf/javaprog-lec03-qs-m-r959550.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/javaprog-lec03-qs-m-r959550.md>

---

**Java Programming - Chapter 3: How to work with data**

> [!NOTE]
> The answers, with the same numbering: [javaprog_lec03 qs + ans](javaprog-lec03-qs-ans-m-d959551.md).

## Multiple Choice

1. What is the range of values that x can hold after this statement is executed?

   ```java
   double x = Math.random() * 10 + 100;
   ```

   - [ ] (a) 100 <= x < 101
   - [ ] (b) 100 <= x < 110
   - [ ] (c) 100 <= x < 200
   - [ ] (d) 100 <= x < 1100

2. What does the following statement do if userNumber has an integer value of 14 and userEntry has a string value of “two”?

   ```java
   userNumber = Integer.parseInt(userEntry);
   ```

   - [ ] (a) Converts “two” to “2” and stores it in userEntry
   - [ ] (b) Converts “two” to 2 and stores it in userNumber
   - [ ] (c) Stores a `null` value in userNumber
   - [ ] (d) Throws an exception

3. Which of these data types are used to store numbers with decimal positions?

   - [ ] (a) `float`
   - [ ] (b) `byte`
   - [ ] (c) `short`
   - [ ] (d) `long`
   - [ ] (e) all of the above
   - f. A, C, and D only
   - g. none of the above

4. Which of these data types are used to store whole numbers (no decimal positions)?

   - [ ] (a) `int`
   - [ ] (b) `long`
   - [ ] (c) `short`
   - [ ] (d) A and B only
   - [ ] (e) all of the above

5. Which of these data types are used to store true/false values?

   - [ ] (a) `boolean`
   - [ ] (b) `char`
   - [ ] (c) `byte`
   - [ ] (d) all of the above
   - [ ] (e) A and C only
   - f. none of the above

6. Using the `BigDecimal` class, you can

   - [ ] (a) store numbers with a maximum of 16 significant digits
   - [ ] (b) avoid rounding errors that may occur otherwise in business applications
   - [ ] (c) both A and B
   - [ ] (d) none of the above

7. Based on the naming recommendations in the book, which of the following is a good identifier for a constant that will be used to hold a base shipping charge?

   - [ ] (a) baseShippingCharge
   - [ ] (b) BaseShippingCharge
   - [ ] (c) BASE-SHIPPING-CHARGE
   - [ ] (d) BASE_SHIPPING_CHARGE

8. Unlike a variable, a constant can’t

   - [ ] (a) change in value as an application runs
   - [ ] (b) be initialized when it’s declared
   - [ ] (c) be declared within a method
   - [ ] (d) be declared with block scope

9. Which of the following is *not* a binary operator?

   - [ ] (a) +
   - [ ] (b) ++
   - [ ] (c) %
   - [ ] (d) /

10. Which of the following statements uses a shortcut assignment operator?

    - [ ] (a) **`index = index + 1;`**
    - [ ] (b) **`index++;`**
    - [ ] (c) **`index += 1;`**
    - [ ] (d) both b and c
    - [ ] (e) all of the above

11. Explicit casts must be used to perform

    - [ ] (a) widening conversions
    - [ ] (b) narrowing conversions
    - [ ] (c) any conversion between two data types

12. Which of the following formats can you *not* apply using the `NumberFormat` class?

    - [ ] (a) general number
    - [ ] (b) currency
    - [ ] (c) percent
    - [ ] (d) fraction

13. You can use the `Double` class to

    - [ ] (a) create an object that holds a `double` value
    - [ ] (b) convert `double` types to `String` objects
    - [ ] (c) convert `String` objects to `double` types
    - [ ] (d) all of the above
    - [ ] (e) b and c only

14. If the `int` variables a = 5, b = 2, and c = 10, what is the value of c after the following statement is executed?

    ```java
    c = c + a * b – 5;
    ```

    - [ ] (a) -45
    - [ ] (b) 15
    - [ ] (c) 25
    - [ ] (d) None of the above

15. If the `double` variables x = 2.5 and y = 4.0, what is the value of z after this statement is executed?

    ```java
    int z = (int) x + y;
    ```

    - [ ] (a) 6
    - [ ] (b) 6.0
    - [ ] (c) 6.5
    - [ ] (d) 7

16. If the variable named percent is 0.0755, what is the value of p after this statement is executed?

    ```java
    String p = NumberFormat.getPercentInstance().format(percent);
    ```

    - [ ] (a) 0.0755
    - [ ] (b) 7.55
    - [ ] (c) 7.55%
    - [ ] (d) 8%

17. If the variable named input is 755, what is the value of r after these statements are executed?

    ```java
    NumberFormat n = NumberFormat.getNumberInstance();
    n.setMinimumFractionDigits(3);
    String r = n.format(input);
    ```

    - [ ] (a) .755
    - [ ] (b) 755
    - [ ] (c) 755.000
    - [ ] (d) 760.000

18. If `int` variable x = 100, `float` variable y = 1.587F, and `double` variable z = 4.8, what does the following expression return?

    ```java
    x + Math.round(y) + (int) z
    ```

    - [ ] (a) 105
    - [ ] (b) 105.6
    - [ ] (c) 106
    - [ ] (d) 107

19. Assume that before the following code is executed, the value of totalOne is 6.728, the value of totalTwo is 116, and both are `BigDecimal` objects. What is the value of totalFinal after the code is executed?

    ```java
    totalOne = totalOne.setScale(2, RoundingMode.HALF_UP);
    BigDecimal totalFinal = totalTwo.add(totalOne);
    ```

    - [ ] (a) 122.728
    - [ ] (b) 122.72
    - [ ] (c) 122.73
    - [ ] (d) 123

20. If the value of the `int` variable named quantity is 5, what is the value of total after this statement is executed?

    ```java
    int total = quantity++;
    ```

    - [ ] (a) 4
    - [ ] (b) 5
    - [ ] (c) 6
    - [ ] (d) 7

## Completion

1. The decrement operator is called a ____________ operator because it operates on a single operand.

2. If an integer value is too big for the `int` data type, you should store it in the ____________ data type.

3. The values you store in `double` and `float` data types are stored as ____________________.

4. You can store a value that can’t be changed as an application executes in a ____________.

5. A cast that converts a less precise data type to a more precise data type is called a ________________ conversion.

6. The number of decimal places for the value in a `BigDecimal` object is called the value’s ____________.

## Problem

1. Rewrite the following statement so that the addition and subtraction operations are done before the division operation.

   ```java
   x = x + y / z – 12;
   ```

2. Code a statement that uses the increment operator to increase the value of a variable named i by 1.

3. Code a statement that uses a shortcut assignment operator to multiply a `double` variable named total by .075 and store it back in the total variable.

4. Given two integers named thisYTDQty and lastYTDQty, code a statement that divides the first value by the second value so that any decimal places in the result are retained. Store the result in a `double` variable named percentChange.

5. Code the statements needed to format the `double` variable named percentChange as a percent that always has two decimal places. Store the result in a string named percentString.

6. Code a single statement that formats a `double` value named total as currency with two decimal places and stores it in a string named totalString.

7. Code a statement that returns a random number as an integer that’s greater than or equal to 0 and less than 10. Store the result in an `int` variable named random.

8. Given two `double` variables named thisYTDSales and lastYTDSales, code a statement that calculates the change in sales, rounds the result to an integer, and stores it in an `int` variable named salesChange.

9. Code a statement that creates an `Integer` object named countObject from an `int` variable named count.

10. Code a statement that converts a `double` variable named subtotal to a `String` object named subtotalString.

11. Code a statement that converts a string named totalString to a `double` variable named total.

12. Write a statement that creates a `BigDecimal` variable named decimalSubtotal from a `double` variable named subtotal. Be sure to include code that avoids any conversion problems.

13. Given two `BigDecimal` objects named thisYTDqty and lastYTDqty, code a statement that divides the value in the first object by the value in the second object, stores the result in a `BigDecimal` variable named percentChange with two decimal places, and rounds numbers up when necessary.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
