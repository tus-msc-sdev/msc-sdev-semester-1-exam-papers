# Python basics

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

[q-link]: <week-01-python-basics-quiz-paper.md>
[s-link]: <week-01-python-basics-quiz-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928394>

---

1. What's the code for the Python version of the "Hello World" program?
   - [ ] (a) `"Hello World"`
   - [ ] (b) `input("Hello World")`
   - [ ] (c) `print("Hello World")`
   - [ ] (d) `print "Hello World"`
2. If the variable **`name`** contains a person's name, which of the following lines of code will display a greeting to that person, using their name?
   - [ ] (a) `print(f"Hello name")`
   - [ ] (b) `print("Hello {name}")`
   - [ ] (c) `print("Hello, name")`
   - [ ] (d) `print(f"Hello {name}")`
3. Which of Python’s data types is most appropriate to store a phone number?
   - [ ] (a) `float`
   - [ ] (b) `int`
   - [ ] (c) `String`
   - [ ] (d) `bool`
4. What is value of the variable **`age`** after the following statement is executed and the user enters 32?  
   `age = input("Enter your age: ")`
   - [ ] (a) The text string "32.0"
   - [ ] (b) The text string "32"
   - [ ] (c) The decimal value 32.0
   - [ ] (d) The integer value 32
5. The variable **`fullname`** contains a person’s firstname and lastname, e.g. "Joe Bloggs"  
   What does the variable **`lastname`** contain after the following statement is executed:  
   `firstname, lastname = fullname.split()`
   - [ ] (a) "Joe"
   - [ ] (b) An empty string
   - [ ] (c) "Bloggs"
   - [ ] (d) "Joe Bloggs"
6. If **`firstname`** contains "Joe" and **`lastname`** contains "Bloggs", what is the value of `firstname + lastname`
   - [ ] (a) joe bloggs
   - [ ] (b) JoeBloggs
   - [ ] (c) joebloggs
   - [ ] (d) Joe Bloggs
7. If the variable **`message`** contains the string "Hello World", what is the value of **`message[6]`**
   - [ ] (a) The letter "W"
   - [ ] (b) The letter "w"
   - [ ] (c) A space
   - [ ] (d) The letter "o"
8. If the variable **`username`** contains the string "JoeB", what is the value of **`username`** after the following statement is executed?  
   `username.lower()`  
   - [ ] (a) "joeB"
   - [ ] (b) "joeb"
   - [ ] (c) "JoeB"
   - [ ] (d) "Joeb"
9. If firstname contains "Colin", what does the slice **`firstname[:3]`**  contain?
   - [ ] (a) "Coli"
   - [ ] (b) "Co"
   - [ ] (c) "lin"
   - [ ] (d) "Col"
10. If **`fullname`** contains "ObiWan KenObi", what does `fullname.title()` return?
    - [ ] (a) "Obiwan Kenobi"
    - [ ] (b) "Obiwan kenobi"
    - [ ] (c) "OBIWAN KENOBI"
    - [ ] (d) "obiwan kenobi"
11. What is is value of the variable **`age`** after the following statement is executed and the user enters 32?  
   `age = float(input("Enter your age: "))`
    - [ ] (a) The text string "32"
    - [ ] (b) The decimal value 32.0
    - [ ] (c) The integer value 32
    - [ ] (d) The text string "32.0"
12. Which of the following is the correct code to input and store an integer representing someone's age?
    - [ ] (a) `age = float(input("Enter your age: "))`
    - [ ] (b) `age = input("Enter your age: ")`
    - [ ] (c) `age = input(int("Enter your age: ")`
    - [ ] (d) `age = int(input("Enter your age: "))`
13. A hog's head is a measurement of volume in the Imperial system. Which of the following is a valid variable name to represent the number of hog's heads?
    - [ ] (a) `hogs heads`
    - [ ] (b) `hog's_heads`
    - [ ] (c) `hog's heads`
    - [ ] (d) `hogsheads`
14. Which of the following is the correct code to input and store a decimal number representing the number of hogsheads?
    - [ ] (a) `hogsheads = input(float('Enter number of hogsheads '))`
    - [ ] (b) `hogsheads = input(int('Enter number of hogsheads '))`
    - [ ] (c) `hogsheads = float(input('Enter number of hogsheads '))`
    - [ ] (d) `hogsheads = int(input('Enter number of hogsheads '))`
15. Each hogshead fills two barrels.  

    ```mermaid
    flowchart TB
        H@{ shape: das, label: "&nbsp;&nbsp;&nbsp;Hogshead&nbsp;&nbsp;&nbsp;" }
        H --> B1@{ shape: cyl, label: "Barrel" }
        H --> B2@{ shape: cyl, label: "Barrel" }

        classDef hogshead fill:#7f3f00,stroke:#315f9e,stroke-width:1px,color:white,font-size:36px;
        classDef barrel fill:#f07800,stroke:#315f9e,stroke-width:1px,color:white,font-size:20px;

        class H hogshead;
        class B1,B2 barrel;
    ```

    How many barrels will 4 hogsheads fill?  
    - [ ] (a) 8
    - [ ] (b) 2
    - [ ] (c) 4
    - [ ] (d) 16
16. If each hogshead fills two barrels, which of the following is the correct code to calculate the number of barrels filled, given the number of hogsheads?
    - [ ] (a) `barrels = hogsheads * 2`
    - [ ] (b) `hogsheads = barrels * 2`
    - [ ] (c) `barrels = hogsheads / 2`
    - [ ] (d) `hogsheads = barrels / 2`
17. The variable **`litres`** contains the value 654.63696. What is the output of the following line of code?  
    `print(f"Equivalent metric volume is {litres:.2f} litres")`
    - [ ] (a) Equivalent metric volume is 654.6 litres
    - [ ] (b) Equivalent metric volume is 654.637 litres
    - [ ] (c) Equivalent metric volume is 654.64 litres
    - [ ] (d) Equivalent metric volume is 654.63 litres
18. A program needs to perform calculations using π and the square-root function. Which of the following lines of code correctly imports them?
    - [ ] (a) `import math.*`
    - [ ] (b) `import math.pi,math.sqrt`
    - [ ] (c) `from math import pi, sqrt`
    - [ ] (d) `from math import pie, square_rt`
19. The _period_ of a pendulum, which is the time taken to swing over and back, is given by the formula
    $$\boxed{T=2\pi\sqrt{\frac{l}{g}}}$$  
    Which of the following lines of code is the correct implementation of this formula?
    - [ ] (a) `period = 2 * pi * sqrt(length / gravity)`
    - [ ] (b) `period = 2 * pi * sqrt(length * gravity)`
    - [ ] (c) `period = 2pi * sqrt(length / gravity)`
    - [ ] (d) `period = 2 * pi * sqrt(length) / gravity`
20. The variable **`period`** stores a decimal number.  
    Which of the following lines of code will display the value of **`period`** formatted to three decimal places?
    - [ ] (a) `print(f"The period is {period:.3f} seconds")`
    - [ ] (b) `print("The period is {period:.3f} seconds")`
    - [ ] (c) `print("The period is {period:.3} seconds")`
    - [ ] (d) `print(f"The period is {period:.3} seconds")`

---

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
