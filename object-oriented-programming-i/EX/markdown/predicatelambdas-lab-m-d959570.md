# PredicateLambdas Lab

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] PredicateLambdas Lab][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|---------------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]            |                    |                     |
| **Author**       | Sean  Kennedy                         |                    |                     |
| **Created**      | Nov 6, 2019 - 14:38:00                |                    |                     |
| **Modification** | Nov 6, 2019 - 16:50:00                |                    |                     |
|                  |                                       |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959570>
[o-link]: ../original/predicatelambdas-lab-m-d959570.docx
[p-link]: ../pdf/predicatelambdas-lab-m-d959570.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/predicatelambdas-lab-m-d959570.md>

---

**Predicate Lambdas Lab**

```mermaid
classDiagram
    namespace j8_lambdas {
        class BasicLambdas {
            +main(String[]) void$
            +check(T, Predicate~T~) boolean$
            +predicate() void
        }
        class Evaluate~T~ {
            <<interface>>
            +checkIfNegative(T) boolean
        }
    }
    BasicLambdas -- Evaluate
```

1. In the `predicate()` method do the following:
   1. using the anonymous inner class syntax, implement the *Evaluate<T>* interface typed to Integer i.e. *Evaluate<Integer>*.
   2. using a lambda expression, implement the *Evaluate<Integer>*.
   3. using a lambda expression, implement the *Predicate<Integer>*.
2. The `check()` method:
   1. code the `check()` method itself:
      1. return the result of the *Predicate* `test()` method, passing in the first argument which was passed in to `check()`
   2. invoke the `check()` method:
      1. using lambda expressions, check if 4 and 7 are even numbers (should return true and false respectively)
      2. using lambda expressions, check if “Mr. Joe Bloggs” and “Ms. Joe Bloggs” start with “Mr.” (should return true and false respectively)


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
