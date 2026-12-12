# 2_SimpleConstructor

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File | [![pdf] 2_SimpleConstructor][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------|--------------------------------------|--------------------|---------------------|
|      | [![doc] Original][o-link]            |                    |                     |
|      |                                      |                    |                     |

<!-- Reusable icon and file link references -->

[doc]: https://the-moodler.github.io/assets/v/latest/file-icons/d/doc-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959558>
[o-link]: ../data/2-simpleconstructor-m-d959558.doc
[p-link]: ../pdf/2-simpleconstructor-m-d959558.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2-simpleconstructor-m-d959558.md>

---

```
// Learning Outcomes // 1. File name is the same as the public class (not Rock.java) // 2. Constructor has : // - same name as class name // - no return type at all (not even void) // 3. Constructor is called when object instantiated/created i.e. when "new" executed // 4. Methods which happen to have the same name as the constructor // are not called when an object of the class is instantiated // 5. How to call an ordinary (non-static) method in the class
```

1. Modify the class Rock as shown to add a constructor and a method that has the same name as the constructor.
2. Create the class SimpleConstructor. Run it and observe the output.

```
1 package com.ait.wk5; 2 3 public class Rock { 4 public Rock() { 5 System.out.println("Creating Rock..."); 6 } 7 8 public int Rock() { // warning 9 System.out.println("Just a method"); 10 return 9; 11 一 12
```

```
1 package com.ait.wk5; 2 3 public class SimpleConstructor { 4 5e public static void main(String[] args) { 6 for (int i = 1; i <= 5; i++) { 78 System.out.println("Creating instance e" + i + " of Rock"); Rock rock = new Rock(); 9 } 10 Rock rock = new Rock(); 11 rock.Rock(); // method names should start with lowercase 12 13 } 14 15
```

```
<terminated> SimpleConstructor [Java Application] C:VJava\j
```

```
Creating instance 1 of Rock Creating Rock... Creating instance 2 of Rock Creating Rock... Creating instance 3 of Rock Creating Rock... Creating instance 4 of Rock Creating Rock... Creating instance 5 of Rock Creating Rock... Creating Rock... Just a method
```


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
