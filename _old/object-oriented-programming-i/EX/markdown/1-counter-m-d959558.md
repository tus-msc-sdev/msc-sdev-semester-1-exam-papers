# 1. Counter

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 1. Counter][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-----------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]  |                    |                     |
| **Author**       | Sean  Kennedy               |                    |                     |
| **Created**      | Oct 23, 2015 - 14:34:00     |                    |                     |
| **Modification** | Jun 14, 2018 - 17:54:00     |                    |                     |
|                  |                             |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959558>
[o-link]: ../original/1-counter-m-d959558.docx
[p-link]: ../pdf/1-counter-m-d959558.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/1-counter-m-d959558.md>

---

Learning Outcome. Each instance of a class has its own instance variables

1. Write classes call Counter.java and counterTest.java. run and observe the outcome.

![](images/5cc2165f9b-image-001.png)

_Code read from the picture above. It may have mistakes, so check it against the picture._

```java
 package com.ait.ex5A;

 public class Counter {
    private int count;

    public Counter() {
        count++;
     一

    public int getCount() {
       return count;
    1
)
```


![](images/7fd3e41d5a-image-002.png)

_Code read from the picture above. It may have mistakes, so check it against the picture._

```java
    package com.ait.ex5A;

    public class CounterTest {

       public static void main(String[] args) {
           Counter counterl = new Counter();
           Counter counter2 = new Counter();
            Counter counter3 = new Counter();
            System.out.println(counterl.getCount());
          System.out.println(counter2.getCount());
           System.out.println(counter3.getCount());



15)
```


![](images/e94763b27d-image-003.png)


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
