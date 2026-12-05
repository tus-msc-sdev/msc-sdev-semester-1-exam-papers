# 2. CounterStatic

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 2. CounterStatic][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-----------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]        |                    |                     |
| **Author**       | Sean  Kennedy                     |                    |                     |
| **Created**      | Oct 23, 2015 - 14:34:00           |                    |                     |
| **Modification** | Jun 14, 2018 - 18:03:00           |                    |                     |
|                  |                                   |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959558>
[o-link]: ../original/2-counterstatic-m-d959558.docx
[p-link]: ../pdf/2-counterstatic-m-d959558.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2-counterstatic-m-d959558.md>

---

Learning Outcome. A static variable is shared across many instances.

1. Write classes call CounterStatic.java and CounterStaticTest.java. Run and observe the outcome.

![](images/4baf192f36-image-001.png)

_Code read from the picture above. It may have mistakes, so check it against the picture._

```java
    package com.ait.ex5A;

    public class CounterStatic {
       private static int count;

        public CounterStatic() {
            count++;
        J

      public int getCount() f
          return count;
       1

      public static int getCounter() {
          return count;
      一
17)
```


![](images/e3d7ef62b2-image-002.png)

_Code read from the picture above. It may have mistakes, so check it against the picture._

```java
    package com.ait.ex5A;

    public class CounterStaticTest

       public static void main(String[] args) {
           CounterStatic counterl = new CounterStatic();
           CounterStatic counter2 = new CounterStatic ();
            CounterStatic counter3 = new CounterStatic ();
            System.out.println(counterl.getCount());
          System.out.println(counter2.getCount());
          System.out.println(counter3.getCount());

          System.out.println(CounterStatic.getCounter());

       1

17)
```


![](images/981e36316b-image-003.png)


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
