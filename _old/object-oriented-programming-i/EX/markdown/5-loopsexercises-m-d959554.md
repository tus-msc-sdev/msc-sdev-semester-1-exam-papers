# 5_LoopsExercises

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 5_LoopsExercises][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-----------------------------------|--------------------|---------------------|
| **Author**       | skennedy                          |                    |                     |
| **Created**      | Sep 29, 2019 - 09:25:52           |                    |                     |
| **Modification** | Sep 29, 2019 - 09:25:52           |                    |                     |
|                  |                                   |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959554>
[o-link]: ../pdf/5-loopsexercises-m-d959554.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/5-loopsexercises-m-d959554.md>

---

1.  whileLoop1()

a.  write a while loop that loops from 1 to 5 (use i and n variables respectively). Total the value

of the loop control variable – use an appropriately named variable for the total.

b.  code a second while loop whose loop condition is exactly the same as the previous loop; the

difference this time is that instead of incrementing by 1, the user specifies the increment

value that you will use. Cater for exceptions in the input (in the second loop).

Sample run:

Loop1:i == 1

Loop1:i == 2

Loop1:i == 3

Loop1:i == 4

Loop1:i == 5

Loop1: Total == 15

Enter increment amount? 2

Loop2:i == 1

Loop2:i == 3

Loop2:i == 5

Loop2:Total == 9

2.  whileLoop2()

a.  this method is very similar to the first method except that here, the loops go from 5 down to 1

Sample run:

Loop1:i == 5

Loop1:i == 4

Loop1:i == 3

Loop1:i == 2

Loop1:i == 1

Loop1: Total == 15

Enter increment amount? 2

Loop2:i == 5

Loop2:i == 3

Loop2:i == 1

Loop2:Total == 9

3.  whileloop3()

a.  Write a while loop that totals user-inputted numbers. The loop terminates when the user

enters a negative number. The loop should not execute if the first number is negative. Cater

for the InputMismatchException exception only.

b.  Write a second while loop that totals user-inputted numbers. This second version loops

indefinitely until a negative number is entered. Cater for InputMismatchException’s.

Sample run:

Enter a number (-1 to exit) --> 1

Enter a number (-1 to exit) --> 2

Enter a number (-1 to exit) --> -1

Sum is 3

Enter a number (-1 to exit) --> 3

Enter a number (-1 to exit) --> 2

Enter a number (-1 to exit) --> -1

Sum is 5

4.  doWhileLoop1() – this is a do-while version of whileLoop1()

5.  doWhileLoop2() – this is a do-while version of whileLoop2()

6.  doWhileLoop3() – this is a do-while version of whileLoop3()

7.  forLoop1()

a.  Write a for loop that ranges between 1..20 in steps of 1; total the loop control variable.

b.  Code a second for loop that totals the loop control variable ranging from 5 to 20 (inclusive) in

steps of 5. Output the totals.

Sample run:

Total is 210

Total is 50

8.  forLoop2()

a.  Write a for loop that loops between 40..30 in steps of -1; total the loop control variable.

b.  Code a second for loop that totals the loop control variable ranging from 40 to 30 (inclusive)

in steps of -5. Output the totals.

Sample run:

Total is 385

Total is 105

9.  forLoop3()

a.  Write an infinite for loop. The loop asks the user to input a number. Total the user inputted

numbers and exit the loop when –1 is entered. Cater for the InputMismatchException in the

input.

Sample run:

Enter a number (-1 to exit) --> 2

Enter a number (-1 to exit) --> 3

Enter a number (-1 to exit) --> -1

Total is 5

Sample run:

Enter a number (-1 to exit) --> -1

Total is 0

10. histogram()

a.  Based on two user inputted values x and y; using for loops, output a histogram consisting of x

rows, each row with y stars.

b.  Implement a second version of the histogram; this time using while loops.

c.  Cater for InputMismatchException in the input (in both versions).

Sample run:

Enter number of rows --> 2

Enter number of columns --> 4

Using for loops:

****

****

Using while loops:

****

****


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
