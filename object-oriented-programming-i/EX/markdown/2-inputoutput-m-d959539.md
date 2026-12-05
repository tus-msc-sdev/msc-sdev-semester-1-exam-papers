# 2_InputOutput

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 2_InputOutput][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|--------------------------------|--------------------|---------------------|
| **Author**       | Sean                           |                    |                     |
| **Created**      | Sep 14, 2019 - 09:33:31        |                    |                     |
| **Modification** | Sep 14, 2019 - 09:33:31        |                    |                     |
|                  |                                |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959539>
[o-link]: ../pdf/2-inputoutput-m-d959539.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2-inputoutput-m-d959539.md>

---

**Input Output**

```mermaid
classDiagram
    class InputOutput {
        ~sc: Scanner$
        +main(args: String[]) void$
        +getName() String$
        +getName(String[]) void$
        +getAge() int$
        +getAge(String) int$
        +getAge(String, String) int$
        +checkPension(int) boolean$
    }
```

All members are `static` (underlined in the original UML).

## 1. getAge()

1. Code a method named `getAge()` that:
   1. prompts the user for their age
   2. stores the user's input in an `int` variable named `age`
   3. returns `age` back to the calling method (`main()` in this case)
2. Invoke `getAge()` from `main()`, storing the return value in an `int` variable named `age`. Output `age` in `main()`.
   - Note: the `age` variable in `main()`, apart from having the same value as the `age` variable in `getAge()`, is a completely separate variable (in fact, the `age` variable in `getAge()` is gone at this point, as it is out of scope).

## 2. getAge(String)

1. This overloaded version takes in a `String` that represents the prompt for the user, e.g. "Please input your age?"
2. Prompt the user for their age using the argument passed in.
3. In this version we handle exceptions, i.e. errors. If the user types "abc" for their age, the `Scanner` method `nextInt()` cannot convert that to a number and throws an `InputMismatchException`. We can catch it with a `try`-`catch` block: you `try` a block of code and `catch` any errors that arise from it, so the normal code and the error-handling code are kept apart.
   1. In the exception handler for `InputMismatchException`, print the stack trace, i.e. `printStackTrace()`. This shows the method calls that led to the error.
   2. Return the age regardless (initialise the `age` variable to 0 at the top of the method).
4. Invoke this version of `getAge()` from `main()`, passing down the prompt and storing the return value in an `int` variable named `age`. Output `age` in `main()`.

## 3. getAge(String, String)

1. This overloaded version takes in two `String` parameters: the prompt, e.g. "Please input your age?", and the user's name, e.g. "Sean".
2. Prompt the user for their age using both arguments, e.g. "Hi there Sean. Please enter your age? ".
3. Use `Scanner`'s `hasNextInt()`. It looks at the user input (without retrieving it) and returns `true` if it can be converted to a number ("21") or `false` if not ("abc"). If the input is a valid number, use `nextInt()` to read it; otherwise output an error message and set the age to -999.
4. Return the age regardless.
5. Invoke this version from `main()`, passing down the prompt and the user's name, storing the return value in an `int` variable named `age`. Output `age` in `main()`.

## 4. checkPension(int)

1. This method takes in an `int` representing a person's age and returns `true` if the person is eligible for the pension (`>= 65`), `false` otherwise.
2. Code it in the normal `if`-`else` style and also with the ternary operator `?:`.
3. In `main()`, invoke `checkPension()` passing down 47 and output whether the person is eligible, based on the `boolean` returned. Pass down 87 to test the other branch.

## 5. getName()

1. This method prompts the user to enter their full name, e.g. "Sean Kennedy".
2. Use `Scanner`'s `nextLine()` to read the input and store it in a local `String` variable `name`.
3. Invoke `getName()` from `main()`, storing the return value in a `String` variable `name`. Output `name` in `main()`.

## 6. getName(String[])

1. This version uses `Scanner`'s `next()`. While `nextLine()` reads the whole line, `next()` stops at a space (delimiter), so "Sean Kennedy" needs two calls: one for "Sean", one for "Kennedy".
2. Array indices start at 0: store the first `next()` in `[0]` and the second in `[1]`.
   - Note: Java passes arguments by value, and arrays are objects, so when `getName()` changes the array, the change is visible in the array passed down from `main()`. There's no need to return it as we did with the `int`.

## 7. Block scope

Java uses block scope: demonstrate with examples.

- Why is the `Scanner` reference declared where it is? Why is it `static`?

## 8. static versus non-static

You cannot access instance methods or variables from `static` methods (there is no `this` reference).

> [!NOTE]
> No official solution was given. A worked answer: [solutions/week-one/inputOutput/InputOutput.java](../java/worked-answers/inputOutput/InputOutput.java). Run with the inputs 21, abc, xyz, Sean Kennedy, Sean Kennedy:

```text
Enter your age: 21
age is 21
Please input your age? abc
java.util.InputMismatchException
	at ...
age is 0
Hi there Sean. Please enter your age? xyz
That's not a number.
age is -999
47 eligible for pension: false
87 eligible for pension: true
Enter your full name: Sean Kennedy
name is Sean Kennedy
Enter your first and last name: Sean Kennedy
first: Sean, last: Kennedy
x + y = 3
```

> [!TIP]
> After catching `InputMismatchException`, throw the bad token away with `sc.next()`. Otherwise "abc" stays in the input and the next `nextInt()` fails too.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
