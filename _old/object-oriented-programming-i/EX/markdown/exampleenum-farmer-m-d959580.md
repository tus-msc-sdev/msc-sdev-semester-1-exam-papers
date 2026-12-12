# ExampleEnum_Farmer

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] ExampleEnum_Farmer][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-------------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]          |                    |                     |
| **Author**       | Sean  Kennedy                       |                    |                     |
| **Created**      | Nov 19, 2020 - 15:27:00             |                    |                     |
| **Modification** | Nov 20, 2020 - 11:59:00             |                    |                     |
|                  |                                     |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959580>
[o-link]: ../original/exampleenum-farmer-m-d959580.docx
[p-link]: ../pdf/exampleenum-farmer-m-d959580.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/exampleenum-farmer-m-d959580.md>

---

**Sample Enum**

```mermaid
classDiagram
    namespace enums {
        class Farmer {
            <<enumeration>>
            DAIRY
            BEEF
            SHEEP
            -numAcres: int
            +toString() String
            +getNumAcres() int
            +setNumAcres(numAcres: int) void
            -Farmer(numAcres: int)
        }
        class TestEnum {
            +main(args: String[]) void$
            +enums()$
            +calculateGrant(farmer: Farmer) double$
        }
    }
    Farmer "1" -- TestEnum
    note for Farmer "No need to specify an access modifier on the constructor:\nenum constructors are private by default."
```

**Instructions**:

* 1. Create an enumeration named `Farmer`. This enumeration should contain constants that represent three types of farmers: DAIRY, BEEF and SHEEP (in that order). Farmers have the following default number of acres: Dairy farmers have 200 acres; Beef farmers have 150 acres and Sheep farmers have 160 acres. Obviously this can change i.e. provide for this situation. The enumeration also has a `toString()` method that returns the farmer type and the number of acres owned (see Sample Output).
  2. The method `calculateGrant(FarmerType)` calculates and returns the overall grant payment for the farmer according to the following logic:
     + If a beef farmer:
       1. If a small farmer (number of acres owned is < 200) then the grant is 200.0 \* the number of acres owned; otherwise, you are considered a big farmer and the grant is 50.0 \* the number of acres owned
     + If a dairy farmer:
       1. If a small farmer (number of acres owned is < 200) then the grant is 300.0 \* the number of acres owned; otherwise, you are considered a big farmer and the grant is 80.0 \* the number of acres owned
     + If a sheep farmer:
       1. If a small farmer (number of acres owned is < 200) then the grant is 150.0 \* the number of acres owned; otherwise, you are considered a big farmer and the grant is 40.0 \* the number of acres owned
  3. In `enums()`, declare a beef farmer variable/reference named *john*. John has bought some land and now owns 500 acres.
     Using *calculateGrant(),* calculate and output *john*’s grant payment. Also, invoke the `toString()` method for *john*.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
