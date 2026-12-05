# 1_NoConstructor

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File | [![pdf] 1_NoConstructor][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------|----------------------------------|--------------------|---------------------|
|      | [![doc] Original][o-link]        |                    |                     |
|      |                                  |                    |                     |

<!-- Reusable icon and file link references -->

[doc]: https://the-moodler.github.io/assets/v/latest/file-icons/d/doc-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959558>
[o-link]: ../data/1-noconstructor-m-d959558.doc
[p-link]: ../pdf/1-noconstructor-m-d959558.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/1-noconstructor-m-d959558.md>

---

- // Learning Outcomes
- // If you provide no constructor then Java provides a default one
- // for you with no args. You can create instances of "Rock" even though it // has not explicit constructor.
1. Create a class called Rock.java
2. Add the class SimpleConstructor.java and run it.

```
1 package com.ait.wk5; 2 3 public class Rock { 4 51 6
```

```
2 3 public class SimpleConstructor { 4 5e public static void main(String[] args) { 6 for (int i=1;i<=5;i++){ 7 System.out.println("Creating instance "+i+" of Rock"); 8 Rock rock=new Rock(); 9 一 10 11 1 12 13} 14
```

```
1 package com.ait.wk5; MarkersPropertiesServersDati <terminated> SimpleConstructor [Java App
```

```
Creating instance 1 of Rock Creating instance 2 of Rock Creating instance 3 of Rock Creating instance 4 of Rock Creating instance 5 of Rock
```


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
