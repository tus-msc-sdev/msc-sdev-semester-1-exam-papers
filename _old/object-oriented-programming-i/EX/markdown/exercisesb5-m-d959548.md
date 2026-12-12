# ExercisesB5

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] ExercisesB5][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]   |                    |                     |
| **Author**       | Sean  Kennedy                |                    |                     |
| **Created**      | Mar 1, 2018 - 17:20:00       |                    |                     |
| **Modification** | Oct 12, 2020 - 10:30:00      |                    |                     |
|                  |                              |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959548>
[o-link]: ../original/exercisesb5-m-d959548.docx
[p-link]: ../pdf/exercisesb5-m-d959548.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/exercisesb5-m-d959548.md>

---

**Java Fundamentals exercises**

**Wk2 – Ex B5**

Examine the following Java code:

```java
int x=0, w=0, y=0, z=0;

x=4;
System.out.println(++x);
System.out.println(x++);
System.out.println(x);
System.out.println(--x);
System.out.println(x--);
System.out.println(x);

w=20;x=10;y=-5;z=0;
System.out.println(w == x && y != z);
System.out.println(w == x || y != z);
System.out.println(!(w == (x+z)));
```

What is the output of the program - write it down? Now, code the program; call it Operators. Do you understand why the output is the way it is – explain it on paper?

//Print statements:

5

5 //The value of x was updated to 6

6

5

5 // The value of x was updated to 4

4

False

True

True


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
