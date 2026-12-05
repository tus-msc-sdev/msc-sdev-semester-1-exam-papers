# Functions

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File     | [![md] Questions][q-link] | [![md] Solution][s-link] | [![moodle]][m-link] |
|----------|---------------------------|--------------------------|---------------------|
| **Copy** | Questions                 |                          |                     |

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[py]: https://the-moodler.github.io/assets/v/latest/file-icons/p/py-16.png
[java]: https://the-moodler.github.io/assets/v/latest/file-icons/j/java-16.png
[ipynb]: https://the-moodler.github.io/assets/v/latest/file-icons/i/ipynb-16.png
[csv]: https://the-moodler.github.io/assets/v/latest/file-icons/c/csv-16.png
[txt]: https://the-moodler.github.io/assets/v/latest/file-icons/t/txt-16.png
[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[zip]: https://the-moodler.github.io/assets/v/latest/file-icons/z/zip-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png

[q-link]: <week-04-functions-quiz-paper.md>
[s-link]: <week-04-functions-quiz-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928428>

---

1. **Section 1: Defining and Calling Functions**  
   A function `**initialise**` takes no parameters.  

   Which of the following is the correct function header?  

   - [ ] (a) `def initialise():`
   - [ ] (b) `def initialise:`
   - [ ] (c) `def void initialise()`
   - [ ] (d) `void initialise()`

2. Which of the following is the correct way to call the `**initialise**` function from Question 1?

   - [ ] (a) `initialise()`
   - [ ] (b) `initialise(number)`
   - [ ] (c) `initialise(10)`
   - [ ] (d) `initialise`

3. A function `**snake_to_camel**` is required to convert identifiers from snake_case to camelCase. It takes a single parameter **`name`** representing a string.  

   Which of the following is the correct function header?

   - [ ] (a) `def snake_to_camel(str, name):`
   - [ ] (b) `def snake_to_camel(str name):`
   - [ ] (c) `def snake_to_camel(name):`
   - [ ] (d) `def snake_to_camel():`

4. Which of the following is the correct way to call the `**snake_to_camel**` function from Question 3?

   - [ ] (a) `snake_to_camel("my_variable")`
   - [ ] (b) `snake_to_camel()`
   - [ ] (c) `snake_to_camel(10)`
   - [ ] (d) `snake_to_camel`

5. The function `**snake_to_camel**` from Question 3 needs to be modified so that, in addition to the **`name`** parameter, it also takes a boolean parameter representing whether or not the resulting identifier should be in UpperCamel format.  
  
   Which of the following is the correct function header?

   - [ ] (a) `def snake_to_camel():`
   - [ ] (b) `def snake_to_camel(str name, bool name):`
   - [ ] (c) `def snake_to_camel(name, upper):`
   - [ ] (d) `def snake_to_camel(name upper):`

6. Which of the following is the correct way to call the `**snake_to_camel**` function from Question 5?

   - [ ] (a) `snake_to_camel(True, "my_variable")`
   - [ ] (b) `snake_to_camel("my_variable")`
   - [ ] (c) `snake_to_camel(True)`
   - [ ] (d) `snake_to_camel("my_variable", True)`

7. The function `**snake_to_camel**` from Question 5 needs to be further modified so that the **`upper`** parameter has a default value of False.  

   Which of the following is the correct function header?

   - [ ] (a) `def snake_to_camel(name, upper):`
   - [ ] (b) `def snake_to_camel(name, False):`
   - [ ] (c) `def snake_to_camel(name, upper=False):`
   - [ ] (d) `def snake_to_camel(upper=False, name):`

8. Which of the following is _**not**_ a valid way to call the `**snake_to_camel**` function from Question 7?

   - [ ] (a) `snake_to_camel("my_variable", False)`
   - [ ] (b) `snake_to_camel("my_variable")`
   - [ ] (c) `snake_to_camel("my_variable", True)`
   - [ ] (d) `snake_to_camel()`

9. In Python, keyword arguments can be used when calling a function. Which of the following is _**not**_ a valid way to call the `**snake_to_camel**` function from Question 7?

   - [ ] (a) `snake_to_camel(name="my_variable", upper=True)`
   - [ ] (b) `snake_to_camel(upper=False, name="my_variable")`
   - [ ] (c) `snake_to_camel("my_variable", upper=True)`
   - [ ] (d) `snake_to_camel(variable="my_variable", upper=False)`

10. The function `snake_to_camel` is stored in the file `naming_conventions.py`  

    What is the value of the special built-in variable `__name__` when the file `naming_conventions.py` is executed directly (as a program)?

    - [ ] (a) `"__main__"`
    - [ ] (b) `"naming_conventions"`
    - [ ] (c) `"naming_conventions.py"`
    - [ ] (d) an empty string `""`

11. The function `snake_to_camel` is stored in the file `naming_conventions.py`  
  
What is the value of the special built-in variable `__name__` when `naming_conventions` is imported as a module in another Python program?

    - [ ] (a) `"naming_conventions"`
    - [ ] (b) an empty string `""`
    - [ ] (c) `"__main__"`
    - [ ] (d) `"naming_conventions.py"`

12. The function `**calc_area**` needs to return the area of a shape, stored in a local variable `**area**`.  

    Which of the following is the correct **`return`** statement in the function?

    - [ ] (a) `return calc_area()`
    - [ ] (b) `return`
    - [ ] (c) `return area()`
    - [ ] (d) `return area`

13. The function **`calc_dimensions`** needs to return the length and width of a shape, stored in the local variables **`length`** and **`width`**, respectively.  

    Which of the following is the correct `**return**` statement?  

    - [ ] (a) `return length,width`
    - [ ] (b) `return length+width`
    - [ ] (c) `return length*width`
    - [ ] (d) `return`

14. Which of the following is **_not_** a valid way to call the `**calc_dimensions**` function?

    - [ ] (a) `results = calc_dimensions()`
    - [ ] (b) `length, width, height = calc_dimensions()`
    - [ ] (c) `calc_dimensions()`
    - [ ] (d) `length, width = calc_dimensions()`

15. A function `**increment()**` is defined as follows:  

    ```py
    def increment(number):
        number += 1
    ```

    What is the output of the following code:  

    ```py
    number = 0
    increment(number)  
    print(number)
    ```
    - [ ] (a) Error
    - [ ] (b) 1
    - [ ] (c) 2
    - [ ] (d) 0

16. A function `**increment()**` is defined as follows:  
    ```py
    def increment():
        global number
        number += 1
    ```

    What is the output of the following code:  

    ```py
    number = 0
    increment()
    print(number)
    ```

    - [ ] (a) Error
    - [ ] (b) 2
    - [ ] (c) 1
    - [ ] (d) 0

17. How many of the following represent a syntactically correct (although incomplete) docstring for the function `calc_area()`?  

    ```py
    'Calculate the area of a shape'
    '''Calculate the area of a shape'''
    "Calculate the area of a shape"
    ""Calculate the area of a shape""
    """Calculate the area of a shape"""
    """Calculate the area of a shape'''
    ```

    - [ ] (a) 3
    - [ ] (b) 2
    - [ ] (c) 4
    - [ ] (d) 1

18. The function `**calc_area**` calculates and returns the area of a rectangle. It takes two parameters, **`length`** and **`width`**, and returns the area (by multiplying the length and width).  

    Which of the following is the correct PyTest test code?

    - [ ] (a) `assert calc_area(4, 5) == 20`
    - [ ] (b) `assert calc_area == length*width`
    - [ ] (c) `assert calc_area(4, 5) = 20`
    - [ ] (d) `assert calc_area() = 20`

19. The function `**calc_area**` calculates and returns the area of a rectangle. It takes two parameters, **`length`** and **`width`**, and returns the area (by multiplying the length and width).  

    Which of the following is the correct PyTest test code? (Assume `pytest` has been imported).

    - [ ] (a) `assert calc_area() == 0.02`
    - [ ] (b) `assert calc_area(0.1, 0.2) == 0.02`
    - [ ] (c) `assert calc_area == length*width`
    - [ ] (d) `assert calc_area(0.1, 0.2) == pytest.approx(0.02, rel=1e-4)`

20. A function `**is_server_up()**` takes a single string parameter representing a server's id and returns `True` if the server is "up", `False` otherwise.  

    With the server "localhost", the function should return `True`.  

    Which of the following is the correct, Pythonic, PyTest test code for this?

    - [ ] (a) `assert not is_server_up("localhost") == False`
    - [ ] (b) `assert is_server_up("localhost") == True`
    - [ ] (c) `assert is_server_up("localhost")`
    - [ ] (d) `assert not is_server_up("localhost")`

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
