# 5_GradeConverter

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 5_GradeConverter][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-----------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]        |                    |                     |
| **Author**       | skennedy                          |                    |                     |
| **Created**      | Feb 28, 2018 - 17:46:00           |                    |                     |
| **Modification** | Feb 28, 2018 - 18:00:00           |                    |                     |
|                  |                                   |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959539>
[o-link]: ../original/5-gradeconverter-m-d959539.docx
[p-link]: ../pdf/5-gradeconverter-m-d959539.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/5-gradeconverter-m-d959539.md>

---

GradeConverter Application

1. Create a class and call it GradeConverter

```text
CSEProject
└── src
    └── (default package)
        ├── AreaAndPerimeterApp.java
        ├── GradeConverter.java
        ├── InvoiceApplication.java
        └── InvoiceApplicationV1.java
```

1. The user is asked to enter a grade (numerical value). If the value entered is not between 0 and 100, and error message is output.
2. Otherwise the grade is converted to a String (>=85 is A, >=70 is B, >=55 is C, >=40 is D, <40 is “Failed”)
3. The result is printed.
4. The user is asked to enter y or n to continue to enter another grade or to quit.

```text
Welcome to the Letter Grade Converter

Enter numerical grade: -1
Error in grade input: -1
Continue? (y/n):
```

Less than 0 entered

```text
Continue? (y/n): y

Enter numerical grade: 102
Error in grade input: 102
Continue? (y/n):
```

Greater than 100 entered.

```text
Continue? (y/n): y

Enter numerical grade: 90
Letter grade: A

Continue? (y/n):
```

Grade A

```text
Enter numerical grade: 50
Letter grade: D

Continue? (y/n):
```

Grade D

```text
Continue? (y/n): y

Enter numerical grade: 20
Letter grade: Failed

Continue? (y/n):
```

Grade “Failed”

```text
Continue? (y/n): n
```

Enter “n”


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
