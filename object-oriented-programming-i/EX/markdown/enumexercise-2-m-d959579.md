# EnumExercise (2)

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] EnumExercise (2)][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-----------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]        |                    |                     |
| **Author**       | skennedy                          |                    |                     |
| **Created**      | Feb 18, 2013 - 16:51:00           |                    |                     |
| **Modification** | Feb 18, 2013 - 17:03:00           |                    |                     |
|                  |                                   |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959579>
[o-link]: ../original/enumexercise-2-m-d959579.docx
[p-link]: ../pdf/enumexercise-2-m-d959579.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/enumexercise-2-m-d959579.md>

---

***EnumTest* instructions**

- declare a package named com.example.enums.simple
- in this package, declare an enumeration named *Day* for the days of the week, starting at SUNDAY
- in the same package declare a file named *EnumTest* which has :
  - an instance variable of type *Day* named *day* (package access)
  - a *public* constructor that enables an external class to initialise the instance variable
  - a method named *tellItLikeItIs* that takes no parameters and returns nothing (it has *public* access but is not *static*); in this method *switch* on the instance enumeration variable outputting that “Mondays are bad”, “Fridays are better”, “Weekends are best” and “midweek days are ok”.
  - this class also has main() which does the following:
    - declare an object of type *EnumTest* passing in Monday; then invoke the method *tellItLikeItIs().*
    - same as above except change the day to Wednesday
    - same as above except change the day to Friday
    - same as above except change the day to Saturday
    - same as above except change the day to Sunday


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
