# ExercisesA2

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] ExercisesA2][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]   |                    |                     |
| **Author**       | Sean  Kennedy                |                    |                     |
| **Created**      | Mar 1, 2018 - 12:31:00       |                    |                     |
| **Modification** | Apr 17, 2018 - 11:35:00      |                    |                     |
|                  |                              |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959548>
[o-link]: ../original/exercisesa2-m-d959548.docx
[p-link]: ../pdf/exercisesa2-m-d959548.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/exercisesa2-m-d959548.md>

---

**Java Fundamentals exercises**

**Wk2 – ExA2**

1. Write a program called `AlgebraicExpression`. This program is based on the

expression y=ax3 + 7. Initialise x to 2 and a to 3. Using parentheses where needed ensure y evaluates to the following: 31 (the normal evaluation). Show also that by changing the position of the brackets a result of 108 and 66 can be achieved.

1. Look up the Math.pow function and use it to evaluate the above expression.

```text
Evaluating "y = ax3 + 7" where x == 2 and a == 3

y = a * x * x * x + 7" sets y to        : 31
y = a * x * x * (x + 7) sets y to       : 108
y = (a * x) * x * (x + 7) sets y to     : 108
y = (a * x) * x * x + 7 sets y to       : 31
y = a * (x * x * x) + 7 sets y to       : 31
y = a * x * (x * x + 7) sets y to       : 66
y = a * x^3 +7 using Math.pow) sets y to        : 31
```


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
