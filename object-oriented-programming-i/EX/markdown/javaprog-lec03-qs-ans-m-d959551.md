# javaprog_lec03 qs + ans

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File | [![pdf] javaprog_lec03 qs + ans][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------|------------------------------------------|--------------------|---------------------|
|      | [![rtf] Original][o-link]                |                    |                     |
|      |                                          |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[rtf]: https://the-moodler.github.io/assets/v/latest/file-icons/r/rtf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959551>
[o-link]: ../data/javaprog-lec03-qs-ans-m-d959551.rtf
[p-link]: ../pdf/javaprog-lec03-qs-ans-m-d959551.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/javaprog-lec03-qs-ans-m-d959551.md>

---

Java Programming

Lecture 3: How to work with data

MULTIPLE CHOICE

1. What is the range of values that x can hold after this statement is executed?

   ```java
   double x = Math.random() * 10 + 100;
   double x = Math.random() * 10 + 100;
   ```

   - a. `100 <= x < 101 c. 100 <= x < 200`
   - b. `100 <= x < 110 d. 100 <= x < 1100`

   ANS: B PTS: 1 DIF: 2

2. What does the following statement do if userNumber has an integer value of 14 and userEntry has a string value of “two”?
    userNumber = Integer.parseInt(userEntry);
    a. Converts “two” to “2” and stores it in userEntry
    b. Converts “two” to 2 and stores it in userNumber
    c. Stores a null value in userNumber
    d. Throws an exception
    ANS: D PTS: 1 DIF: 1
3. Which of these data types are used to store numbers with decimal positions?
    a. float
    b. byte
    c. short
    d. long
    e. all of the above
    f. A, C, and D only
    g. none of the above
    ANS: A PTS: 1 DIF: 1
4. Which of these data types are used to store whole numbers (no decimal positions)?
    a. int
    b. long
    c. short
    d. A and B only
    e. all of the above
    ANS: E PTS: 1 DIF: 1
5. Which of these data types are used to store true/false values?
    a. boolean
    b. char
    c. byte
    d. all of the above
    e. A and C only

    f. none of the above

   | ANS: A | PTS: 1 | DIF: 1 |
   |--------|--------|--------|

6. Using the BigDecimal class, you can
    a. store numbers with a maximum of 16 significant digits
    b. avoid rounding errors that may occur otherwise in business applications
    c. both A and B
    d. none of the above

    | ANS: B | PTS: 1 | DIF: 2 |
    |--------|--------|--------|

7. Based on the naming recommendations in the book, which of the following is a good identifier for a
    constant that will be used to hold a base shipping charge?

    | a. baseShippingCharge |        | c. BASE-SHIPPING-CHARGE |
    |-----------------------|--------|-------------------------|
    | b. BaseShippingCharge |        | d. BASE_SHIPPING_CHARGE |
    | ANS: D                | PTS: 1 | DIF: 1                  |

8. Unlike a variable, a constant can’t
    a. change in value as an application runs c. be declared within a method
    b. be initialized when it’s declared d. be declared with block scope

    | ANS: A | PTS: 1 | DIF: 1 |
    |--------|--------|--------|

9. Which of the following is not a binary operator?

    | a. +   |        | c. %   |
    |--------|--------|--------|
    | b. ++  |        | d. /   |
    | ANS: B | PTS: 1 | DIF: 1 |

10. Which of the following statements uses a shortcut assignment operator?

    | a. index = index + 1; |     | d. both b and c     |
    |-----------------------|-----|---------------------|
    | b. index++;           |     | e. all of the above |

    c. index += 1;

    | ANS: C | PTS: 1 | DIF: 2 |
    |--------|--------|--------|

11. Explicit casts must be used to perform

    a. widening conversions c. any conversion between two data types
    b. narrowing conversions

    | ANS: B | PTS: 1 | DIF: 1 |
    |--------|--------|--------|

12. Which of the following formats can you not apply using the NumberFormat class?

    | a. general number |        | c. percent  |
    |-------------------|--------|-------------|
    | b. currency       |        | d. fraction |
    | ANS: D            | PTS: 1 | DIF: 1      |

13. You can use the Double class to

    | a. create an object that holds a double value |     | d. all of the above |
    |-----------------------------------------------|-----|---------------------|
    | b. convert double types to String objects     |     | e. b and c only     |

    c. convert String objects to double types

    | ANS: D | PTS: 1 | DIF: 2 |
    |--------|--------|--------|

14. If the int variables a = 5, b = 2, and c = 10, what is the value of c after the following statement is
executed?
    c = c + a * b – 5;

    | a. -45 |        | c. 25                |
    |--------|--------|----------------------|
    | b. 15  |        | d. None of the above |
    | ANS: B | PTS: 1 | DIF: 1               |

15. If the double variables x = 2.5 and y = 4.0, what is the value of z after this statement is executed?
    int z = (int) x + y;

    | a. 6   |        | c. 6.5 |
    |--------|--------|--------|
    | b. 6.0 |        | d. 7   |
    | ANS: A | PTS: 1 | DIF: 2 |

16. If the variable named percent is 0.0755, what is the value of p after this statement is executed?
String p = NumberFormat.getPercentInstance().format(percent);

    | a. 0.0755 |        | c. 7.55% |
    |-----------|--------|----------|
    | b. 7.55   |        | d. 8%    |
    | ANS: D    | PTS: 1 | DIF: 2   |

17. If the variable named input is 755, what is the value of r after these statements are executed?
    NumberFormat n = NumberFormat.getNumberInstance();
    n.setMinimumFractionDigits(3);
    String r = n.format(input);

    | a. .755 |        | c. 755.000 |
    |---------|--------|------------|
    | b. 755  |        | d. 760.000 |
    | ANS: C  | PTS: 1 | DIF: 2     |

18. If int variable x = 100, float variable y = 1.587F, and double variable z = 4.8, what does the following
    expression return?
    x + Math.round(y) + (int) z

    | a. 105   |        | c. 106 |
    |----------|--------|--------|
    | b. 105.6 |        | d. 107 |
    | ANS: C   | PTS: 1 | DIF: 2 |

19. Assume that before the following code is executed, the value of totalOne is 6.728, the value of
    totalTwo is 116, and both are BigDecimal objects. What is the value of totalFinal after the code is
    executed?
    totalOne = totalOne.setScale(2, RoundingMode.HALF_UP);
    BigDecimal totalFinal = totalTwo.add(totalOne);

    | a. 122.728 |        | c. 122.73 |
    |------------|--------|-----------|
    | b. 122.72  |        | d. 123    |
    | ANS: C     | PTS: 1 | DIF: 2    |

20. If the value of the int variable named quantity is 5, what is the value of total after this statement is
    executed?
    int total = quantity++;

    | a. 4   |        | c. 6   |
    |--------|--------|--------|
    | b. 5   |        | d. 7   |
    | ANS: B | PTS: 1 | DIF: 1 |

    COMPLETION

21. The decrement operator is called a ____________ operator because it operates on a single operand.
    ANS: unary

    | PTS: 1 | DIF: 2 |     |
    |--------|--------|-----|

22. If an integer value is too big for the int data type, you should store it in the ____________ data type.
    ANS: long

    | PTS: 1 | DIF: 1 |     |
    |--------|--------|-----|

23. The values you store in double and float data types are stored as ____________________.
    ANS: floating-point numbers

    | PTS: 1 | DIF: 2 |     |
    |--------|--------|-----|

24. You can store a value that can’t be changed as an application executes in a ____________.
    ANS: constant

    | PTS: 1 | DIF: 1 |     |
    |--------|--------|-----|

25. A cast that converts a less precise data type to a more precise data type is called a ________________
    conversion.
    ANS: widening

    | PTS: 1 | DIF: 2 |     |
    |--------|--------|-----|

26. The number of decimal places for the value in a BigDecimal object is called the value’s
    ____________.
    ANS: scale

    | PTS: 1 | DIF: 2 |     |
    |--------|--------|-----|

    PROBLEM

27. Rewrite the following statement so that the addition and subtraction operations are done before the
    division operation.
    x = x + y / z – 12;
    ANS:
    x = (x + y) / (z - 12);
    PTS: 1 DIF: 1
28. Code a statement that uses the increment operator to increase the value of a variable named i by 1.
    ANS:
    i++;
    ++i;
    PTS: 1 DIF: 1
29. Code a statement that uses a shortcut assignment operator to multiply a double variable named total by
    .075 and store it back in the total variable.
    ANS:
    total *= .075;
    PTS: 1 DIF: 2
30. Given two integers named thisYTDQty and lastYTDQty, code a statement that divides the first value
    by the second value so that any decimal places in the result are retained. Store the result in a double
    variable named percentChange.
    ANS:
    double percentChange = (double) thisYTDQty / (double) lastYTDQty;
    PTS: 1 DIF: 2
31. Code the statements needed to format the double variable named percentChange as a percent that
    always has two decimal places. Store the result in a string named percentString.
    ANS:
    NumberFormat percent = NumberFormat.getPercentInstance();
    percent.setMaximumFractionDigits(2);
    percent.setMinimumFractionDigits(2);
    String percentString = percent.format(percentChange);
    PTS: 1 DIF: 2
32. Code a single statement that formats a double value named total as currency with two decimal places
    and stores it in a string named totalString.
    ANS:
    String totalString = NumberFormat.getCurrencyInstance().format(total);
    PTS: 1 DIF: 2
33. Code a statement that returns a random number as an integer that’s greater than or equal to 0 and less
    than 10. Store the result in an int variable named random.

    ANS:
    int random = (int) (Math.random() * 10);
    PTS: 1 DIF: 2
34. Given two double variables named thisYTDSales and lastYTDSales, code a statement that calculates
    the change in sales, rounds the result to an integer, and stores it in an int variable named salesChange.
    ANS:
    int salesChange = Math.round(thisYTDSales - lastYTDSales);
    PTS: 1 DIF: 2
35. Code a statement that creates an Integer object named countObject from an int variable named count.
    ANS:
    Integer countObject = new Integer(count);
    PTS: 1 DIF: 2
36. Code a statement that converts a double variable named subtotal to a String object named
    subtotalString.
    ANS:
    String subtotalString = Double.toString(subtotal);
    PTS: 1 DIF: 2
37. Code a statement that converts a string named totalString to a double variable named total.
    ANS:
    double total = Double.parseDouble(totalString);
    PTS: 1 DIF: 2
38. Write a statement that creates a BigDecimal variable named decimalSubtotal from a double variable
    named subtotal. Be sure to include code that avoids any conversion problems.
    ANS:
    BigDecimal decimalSubtotal = new BigDecimal(Double.toString(subtotal));
    PTS: 1 DIF: 3
39. Given two BigDecimal objects named thisYTDqty and lastYTDqty, code a statement that divides the
    value in the first object by the value in the second object, stores the result in a BigDecimal variable
    named percentChange with two decimal places, and rounds numbers up when necessary.
    ANS:
    BigDecimal percentChange = thisYTDqty.divide(lastYTDqty, 2, RoundingMode.HALF_UP);
    PTS: 1 DIF: 3


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
