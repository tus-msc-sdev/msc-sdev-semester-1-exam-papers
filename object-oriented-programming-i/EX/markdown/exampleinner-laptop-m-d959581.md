# ExampleInner_Laptop

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] ExampleInner_Laptop][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|--------------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]           |                    |                     |
| **Author**       | Sean  Kennedy                        |                    |                     |
| **Created**      | Nov 19, 2020 - 15:27:00              |                    |                     |
| **Modification** | Nov 19, 2020 - 15:34:00              |                    |                     |
|                  |                                      |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959581>
[o-link]: ../original/exampleinner-laptop-m-d959581.docx
[p-link]: ../pdf/exampleinner-laptop-m-d959581.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/exampleinner-laptop-m-d959581.md>

---

**Sample Inner Class**

```mermaid
classDiagram
    namespace example_inner {
        class MemoryI {
            <<interface>>
            +getMemoryCapacity() String
        }
        class MemoryImpl {
            -memoryCapacity: String
            -MemoryImpl(memoryCapacity: String)
        }
        class Laptop {
            +setMemoryCapacity(memoryCapacity: String) MemoryI
        }
        class ExampleInner {
            +main(args: String[]) void$
        }
    }
    MemoryI <|.. MemoryImpl : realize
    Laptop *-- MemoryImpl : inner class
    Laptop "1" -- ExampleInner
    note for MemoryImpl "This class, along with its constructor, are both private."
    note for Laptop "The return type of setMemoryCapacity() is the interface type MemoryI."
```

**Instructions**:

* in `main()`, create a `Laptop` reference, namely *laptop*
* invoke the `setMemoryCapacity()` passing in “4MB”; store the reference returned into an identifier named *memory*
* output, “The memory capacity is: “ and append on the result on invoking the `getMemoryCapacity()` on the `MemoryI` reference initialised above


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
