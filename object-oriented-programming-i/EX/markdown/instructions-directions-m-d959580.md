# Instructions (Directions)

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Instructions (Directions)][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|--------------------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]                 |                    |                     |
| **Author**       | skennedy                                   |                    |                     |
| **Created**      | Feb 18, 2013 - 16:51:00                    |                    |                     |
| **Modification** | Nov 17, 2020 - 14:39:00                    |                    |                     |
|                  |                                            |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959580>
[o-link]: ../original/instructions-directions-m-d959580.docx
[p-link]: ../pdf/instructions-directions-m-d959580.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/instructions-directions-m-d959580.md>

---

***Directions/Holiday* UML and Instructions**

**

```mermaid
classDiagram
    namespace enums_complex {
        class Direction {
            <<enumeration>>
            NORTH
            SOUTH
            EAST
            WEST
            -direction: String
            -Direction(direction: String)
            +toString() String
        }
        class Holiday {
            +main(args: String[]) void$
            +goSomewhere(d: Direction) void$
        }
    }
    Direction -- Holiday
```

The enum has 4 directions: `NORTH`, `SOUTH`, `EAST` and `WEST`. The constructor initialises the instances as follows: `NORTH` initialises the `direction` instance variable to "in a Northerly direction"; `SOUTH` to "in a Southerly direction"; `EAST` to "in a Easterly direction" and `WEST` to "in a Westerly direction". `toString()` returns "We are travelling " and then appends the instance variable.

**

* declare a package named enums.complex
* in this package, declare an enumeration named `Direction` that:
  + is used for the four main directions, namely NORTH, SOUTH, EAST and WEST;
  + note, however, that you must pass a String for each when declaring the references e.g. NORTH("in a northerly direction..."); this will necessitate a constructor which takes in a String argument
  + store the direction passed into the constructor in an instance variable named *direction*
  + override `toString()` outputting “We are travelling “ with the *direction* appended at the end
* in the same package declare a file named `Holiday` which has :
  + a method called `goSomewhere()` which takes in a `Direction` reference
    - in the method, call `toString()` without naming `toString()`
  + this class also has *main*() which does the following:
    - invoke `goSomewhere()` passing in the `Direction` NORTH
    - instantiate a `Direction` type based on SOUTH; pass the reference to `goSomewhere()`


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
