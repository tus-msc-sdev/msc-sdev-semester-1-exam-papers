# StringProcessing Lab - incl If and Hamlet

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] StringProcessing Lab - incl If and Hamlet][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|------------------------------------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]                                 |                    |                     |
| **Author**       | skennedy                                                   |                    |                     |
| **Created**      | Mar 5, 2013 - 09:36:00                                     |                    |                     |
| **Modification** | Dec 2, 2020 - 16:44:00                                     |                    |                     |
|                  |                                                            |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959571>
[o-link]: ../original/stringprocessing-lab-incl-if-and-hamlet-m-d959571.docx
[p-link]: ../pdf/stringprocessing-lab-incl-if-and-hamlet-m-d959571.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/stringprocessing-lab-incl-if-and-hamlet-m-d959571.md>

---

***StringProcessing Lab***

1. Declare a method called *hamlet*(). Call it from *main*(). In `hamlet()` declare a `StringBuilder` *sb*. Using the append method for each line, insert the first 8 lines from the monologue in Hamlet (use “Hamlet.txt” as it has a deliberate typo). Output *sb* afterwards.
   1. Replace the “.” AT THE END with an “!”.
   2. The word “*heir*” has been mis-spelt as “*air*”. Correct it.
   3. Extract out the 3rd line: "*The slings and arrows of outrageous fortune*".
2. Declare a method called `ifPoem()`. Call it from *main*(). In `ifPoem()` declare a `StringBuilder` *sb*. Using the append method for each line, insert the first 8 lines from the poem “*If*” by Rudyard Kipling (use “If.txt”). Output *sb* afterwards.
   1. Insert line numbers at the beginning of each line. The only index that can be hardcoded is the index for the first line i.e. 0. For the next three lines, your index is based upon the text in that line. For the last 4 lines, start your search for where to insert the line number based on the last number inserted. For example, to insert “*6.*”, rather that search from the very beginning (the default) for the text of that line “*Or, being lied about*”; start your search from where you just inserted “*5.*”.
   2. Output the 10th character in the `StringBuilder` (it should be “`a`”).
   3. Capitalise “trust” i.e. “TRUST”. Output *sb* afterwards.
   4. Replace all occurrences of “don’t” with “do not”. Output *sb* afterwards.
3. Declare a method called `compareStrings()`. Call it from *main*(). In `compareStrings` (), declare a string *name* and initialise it to “*alan*”. Using a string literal “*sean*”, compare “*sean*” to name (in that order). Output the result (should be 18). Why 18?
   Compare “*jack*” to “*paul*” and output the result; should be -6. Why -6?
   Compare “*tom*” to “*tim*” and output the result; should be 6. Why 6?
4. Declare a method called `usingStrings()`. Call it from *main*(). In `usingStrings()`, declare a string `s` and initialise it to “*The numbers are:* ”. Using a `for` loop to loop from 0 to 5 inclusive, convert the loop counter to a string and append it to `s`. When the loop is finished, return `s` and output the final string in *main* (it should be “*The numbers are: 012345*”). How many objects were created?
5. Declare a method called *interning*(). Call it from *main*(). In *interning* (), declare two string literals namely `a` and `b`, both initialised to “*abc*”. Output the result of comparing `a` and `b` using *“==”* (should be true, why?).
   Now, declare two String’s namely `c` and `d` which are initialised to “*abc*” using the `new` operator and overloaded `String` constructor. Output the result of comparing `c` and `d` using “==” (should be `false`, why?).
   Lastly, declare two *String’s* namely `e` and `f` which are initialised to “*abc*” using the `new` operator and overloaded `String` constructor. In this instance, invoke the *intern* method on both *Strings* as part of their instantiation (chain the method calls). Output the result of comparing `e` and `f` using “==” (should be `true`, why?).


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
