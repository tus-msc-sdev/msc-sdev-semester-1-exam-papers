# 4_Overloading

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File | [![pdf] 4_Overloading][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------|--------------------------------|--------------------|---------------------|
|      | [![doc] Original][o-link]      |                    |                     |
|      |                                |                    |                     |

<!-- Reusable icon and file link references -->

[doc]: https://the-moodler.github.io/assets/v/latest/file-icons/d/doc-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959558>
[o-link]: ../data/4-overloading-m-d959558.doc
[p-link]: ../pdf/4-overloading-m-d959558.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/4-overloading-m-d959558.md>

---

```
// Learning Outcomes // 1. Method overloading // - constructors and ordinary methods
```

1. Add a new class called Tree.java
2. Write class called Overloading.java and run it.

```
1 package com.ait.wk5; 2 3 public class Tree { 4 private String type; 5 6e public Tree() { 7 type = "Beech"; 8 1 9 10e public Tree(String type) { 11 this.type = type; 12 1 13 14e public String getType() { 15 return type; 16 1 17 18e public String getType(String prefix) { 19 return prefix + " " + type; 20 1 211
```

```
1 package com.ait.wk5; 2 3 public class OverLoading { 4e public static void main(String[] args) { 5 Tree beech = new Tree();// default constructor 6 System.out.println(beech.getType()); 87 Tree oak = new Tree("Oak"); System.out.println(oak.getType()); 9 System.out.println(beech.getType("The tree type is ")); 10 } 111
```

```
MarkersPropertiesServersData Source Explo <terminated> OverLoading [Java Application] C:\Java\jdk Beech Oak The tree type is Beech
```


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
