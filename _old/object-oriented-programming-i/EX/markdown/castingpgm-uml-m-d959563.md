# CastingPgm UML

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] CastingPgm UML][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|---------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]      |                    |                     |
| **Author**       | Sean  Kennedy                   |                    |                     |
| **Created**      | Feb 13, 2013 - 16:01:00         |                    |                     |
| **Modification** | Oct 20, 2020 - 09:53:00         |                    |                     |
|                  |                                 |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959563>
[o-link]: ../original/castingpgm-uml-m-d959563.docx
[p-link]: ../pdf/castingpgm-uml-m-d959563.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/castingpgm-uml-m-d959563.md>

---

```mermaid
classDiagram
    class Shape {
        <<interface>>
        +draw()
    }
    class Triangle {
        +draw()
    }
    class RightAngledTriangle {
        +draw()
        +area()
    }
    class CastingPgm {
        +upcasting()$
        +downcasting()$
        +main(String[])$
        +progToTheInterface(Shape)$
    }
    Shape <|.. Triangle : realize
    Triangle <|-- RightAngledTriangle
    CastingPgm -- Shape
```

> [!NOTE]
> Official solution: [CastingPgm.java](../java/d959564/oop1/casting/CastingPgm.java) · [RightAngledTriangle.java](../java/d959564/oop1/casting/RightAngledTriangle.java) · [Shape.java](../java/d959564/oop1/casting/Shape.java) · [Triangle.java](../java/d959564/oop1/casting/Triangle.java).

**Instructions:**

* the package name is “oop1.casting”.
* the `progToTheInterface()` method simply takes the `Shape` reference passed in and calls the `draw()` method.
* the other methods (in the `Shape` hierarchy) are simply tracer methods i.e. they just output the class and method name being executed.

In `main()` invoke the `upcasting()` method:

`upcasting()` method:

1. Create an object of type `RightAngledTriangle` and store the reference in a `Triangle` reference. This is *upcasting* and it happens implicitly.
   * call all the methods available to you? How many are available and why?
2. Upcasting to the parent class:
   * create a `Triangle` object storing the reference in a `Triangle` reference named `t1`
   * create a `RightAngledTriangle` object and store in a `RightAngledTriangle` reference named `r1`
   * call the `draw()` method using the `Triangle` reference
   * call the `draw()` method using the `RightAngledTriangle` reference
   * make the `Triangle` reference point at the `RightAngledTriangle` object; this is possible and does not require a cast.
   * call the `draw()` method using the `Triangle` reference – has the output changed from the line above? If so, why?
3. Upcasting to the interface:
   * create a `Triangle` object storing the reference in a `Shape` reference named `s`
   * call the `draw()` method using the `Shape` reference; what is the output and why?
   * assign the `RightAngledTriangle` reference to s and call the draw() method again (using the s reference); what is the output and why?
   * Invoke the `progToTheInterface()` method passing down a `Triangle` reference (without storing a reference). What is the output and why?
   * Invoke the `progToTheInterface()` method passing down a `RightAngledTriangle` reference (without storing a reference). What is the output and why?

In `main()` invoke the `downcasting()` method:

*downcasting ()* method:

1. Create an object of type `Triangle` using a reference `t`.
2. Create an object of type `RightAngledTriangle` using a reference `r`.
3. Make t refer to the `RightAngledTriangle` object (upcasting).
4. Invoke `t.draw()`.What is the output and why?
5. Invoke `t.area()`. Why won’t this compile – t is after all referring to a `RightAngledTriangle` object and `RightAngledTriangle` objects (as per the UML) have an `area()` method?
6. Create an object of type `Triangle` using a reference `t1`.
7. Create an object of type `RightAngledTriangle` using a reference `r1`.
8. Make r1 refer to the `Triangle` object (without casting). This will not compile – why?
   * Use a cast to get the program to compile
   * When compiled, run the program. What happens and why?
9. Create an object of type `RightAngledTriangle` and store in a reference named `t2` which is of type `Triangle` (OK – a `RightAngledTriangle` is a `Triangle`)
10. Try the opposite i.e. create an object of type `Triangle` and store in a reference named `r2` which is of type `RightAngledTriangle` (compiler error – a `Triangle` is not necessarily a `RightAngledTriangle`)
    * Use a cast to get your program to compile.
    * When compiled, run the program. What happens and why?
11. Create a `RightAngledTriangle` object and store in a Triangle reference `t5`.
    * Invoke `t5.draw();`. What is the output and why?
    * Assign the t5 reference to a `RightAngledTriangle` reference `r5` (a cast will be required). Will this work at runtime or will it cause a `ClassCastException`? Why?
    * Invoke `r5.area()` and observe the output. Can we invoke `t5.area()`? Why or why not?
12. Create a `Triangle` object and store in a Triangle reference `t6`.
    * Invoke `t6.draw();`. What is the output and why?
    * Assign the t6 reference to a `RightAngledTriangle` reference `r6` (a cast will be required). Will this work at runtime or will it cause a `ClassCastException`? Why?
    * Invoke `r6.area()` and observe the output


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
