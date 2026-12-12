# PIE UML

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] PIE UML][p-link]   | [![png]][png-link] | [![moodle]][m-link] |
|------------------|----------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link] |                    |                     |
| **Author**       | Sean  Kennedy              |                    |                     |
| **Created**      | Feb 12, 2019 - 13:23:00    |                    |                     |
| **Modification** | Oct 24, 2019 - 12:39:00    |                    |                     |
|                  |                            |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959560>
[o-link]: ../original/pie-uml-m-d959560.docx
[p-link]: ../pdf/pie-uml-m-d959560.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/pie-uml-m-d959560.md>

---

**PIE UML plus Instructions**

```mermaid
classDiagram
    namespace cysec_oop1_inheritance {
        class PIE {
            +main(String[]) void$
            +doSomething(h: Human) void$
        }
        class Human {
            +toString() String
            +whoAmI() String
        }
        class Male {
            +toString() String
            +whoAmI() String
            +show() String
        }
        class Female {
            +toString() String
            +whoAmI() String
        }
        class Boy
        class Man {
            +toString() String
        }
        class Girl {
            +toString() String
        }
        class Woman {
            +toString() String
        }
    }
    PIE "1" -- "1..*" Human
    Human <|-- Male
    Human <|-- Female
    Male <|-- Boy
    Male <|-- Man
    Female <|-- Girl
    Female <|-- Woman
```

> [!NOTE]
> Official solution: [PIE.java](../java/d959564/inheritance/PIE.java).

* toString() and whoAmI() is all classes just return the name of the class e.g. toString() in Male returns “Male”
* show() in Male returns “I am a man”
* in main():
  1. create a Human reference namely h, which refers to a Human object; output this reference i.e. System.out.println(h);
  2. assign h to refer to a Male object – is this possible? If so, why does it work?
  3. output h again – do you get the same output as in 1? Why or why not?
  4. assign h to refer to a Female object – is this possible? If so, why does it work?
  5. output h again – do you get the same output as in 1 or 3? Why or why not?
  6. assign h to refer to a Boy object – is this possible? If so, why does it work?
  7. output h again – do you get the same output as in 1, 3 or 5? Why or why not?
  8. Create a Male reference m that refers to a Human object (note: you will need a cast to get this to compile). When you run this, you should get a ClassCastException. Why?
  9. Now, create a Boy reference b referring to a Boy object. Output the show() method. Why is the output “I am a man” instead of “I am a boy”?
  10. invoke doSomething passing down a Human reference i.e. doSomething(new Human());
  11. invoke doSomething passing down in sequence: a Male reference, a Female reference, a Boy reference, a Girl reference, a Man reference and a Woman reference i.e. 6 method calls
  12. doSomeThing(Human) method – output whoAmI() using the reference parameter h.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
