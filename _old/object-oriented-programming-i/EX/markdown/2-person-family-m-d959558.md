# 2_Person_Family

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 2_Person_Family][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|----------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]       |                    |                     |
| **Author**       | skennedy                         |                    |                     |
| **Created**      | Oct 23, 2015 - 15:04:00          |                    |                     |
| **Modification** | Jul 30, 2018 - 09:39:00          |                    |                     |
|                  |                                  |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959558>
[o-link]: ../original/2-person-family-m-d959558.docx
[p-link]: ../pdf/2-person-family-m-d959558.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2-person-family-m-d959558.md>

---

Code the classes Person and Family according to the UML diagram to give the output shown.

![](images/bca1da4f17-image-001.png)

_Code read from the picture above. It may have mistakes, so check it against the picture._

```text
-count : int                                                  0..*             1  +main() : v oid
+Person(int,String,String)
+getName() : String
+setName(String) : void
+getAge() : int                                                         Create 2 people: John who is 22 and from Dublin
+setAge(int) : void                                                     and Ann, who is 25 from Galway.
+getAddress() : String                                                 Use getters and print out data for John and Ann
+setAddre ss(String) : void                                              Output the count
+getCount0: int                                                      Ensure the count of people created is accurate(static).
```


![](images/2ff532b6d6-image-002.png)


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
