# 1_WeekOneExercises

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 1_WeekOneExercises][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-------------------------------------|--------------------|---------------------|
| **Author**       | skennedy                            |                    |                     |
| **Created**      | Sep 14, 2019 - 09:29:42             |                    |                     |
| **Modification** | Sep 14, 2019 - 09:29:42             |                    |                     |
|                  |                                     |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959539>
[o-link]: ../pdf/1-weekoneexercises-m-d959539.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/1-weekoneexercises-m-d959539.md>

---

**WeekOneExercises**

In package `weekOne`, write a program called `WeekOneExercises`. The exercises are:

1. Method `didOswaldActAlone()`: call from `main()`. Input `true`/`false` as to whether you think Oswald acted alone; do not store it in a variable but return the user input back to `main()`. In `main()` use the response as part of an `if` statement that states whether he did/did not act alone.
2. Method `wasOjGuilty()`. Same as 1 EXCEPT it is not `static`.
3. Method `favouriteFilm()`: call from `main()`. Input your favourite film. Return the film entered back to `main()`. Output the film in `main()`.
4. Method `filmRating(String)`: invoke from `main()`, passing down the film which was the return value from `favouriteFilm()`. In `filmRating()`, ask the user for the film rating and return this value back to `main()` where it is echoed to the screen.

> [!NOTE]
> No official solution was given. A worked answer: [solutions/week-one/weekOne/WeekOneExercises.java](../java/worked-answers/weekOne/WeekOneExercises.java). It compiles and gives this run:

```text
Did Oswald act alone (true/false)? true
Oswald acted alone.
Was OJ guilty (true/false)? false
OJ was not guilty.
Enter your favourite film: The Godfather
Your favourite film is The Godfather
Rate The Godfather out of 10: 9
You rated The Godfather 9/10
```

> [!TIP]
> - `main()` is `static`, so it can call `didOswaldActAlone()` directly, but `wasOjGuilty()` needs an object first: `new WeekOneExercises().wasOjGuilty()`.
> - After `nextBoolean()` or `nextInt()`, call `nextLine()` once to clear the end of the line before reading a whole line like a film title.


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
