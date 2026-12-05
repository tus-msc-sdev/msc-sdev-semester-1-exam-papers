# SCRP09001 Applied Scripting Languages: Sample Exam 2022/2023

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] ASL_Sample_Exam_2022_2023][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|--------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                   |                    |                     |
| **Created** | Dec 1, 2022 - 11:07:33                     |                    |                     |
|             |                                            |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2022-2023-applied-scripting-asl-sample-paper.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2022-2023-applied-scripting-asl-sample-paper.md>

---

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Sample Exam 2022/2023**

|                  |                                                      |
|------------------|------------------------------------------------------|
| **Module**       | SCRP09001-29426 - Applied Scripting Languages        |
| **Examiner**     | Mr. Cormac Mac Giolla Éain (Internal)                |
| **Time allowed** | 2 Hours                                              |
| **Instructions** | Answer 3 questions. All questions carry equal marks. |

> [!NOTE]
> Worked answers: [the official solutions](2022-2023-applied-scripting-asl-sample-solution.md), with corrections, and tested code in [../python/2022-2023-applied-scripting-asl-sample-solution.py](../python/2022-2023-applied-scripting-asl-sample-solution.py).

---

## Question 1

**[Total Marks: 20]**

> [!IMPORTANT]
> You may not import any libraries, modules or features for this question.

### Question 1.a

**[12 Marks]**

ASCII codes are integers that are used to represent text in computers. For example `A` is 65, `B` is 66, `a` is 97, `b` is 98 and the exclamation point `!` is 33. The ASCII Cipher is a Simple Substitution Cipher which involves replacing each text character with its numeric ASCII code.

**1.** Write a Python function which takes a single string parameter representing a message and returns a string representing the enciphered message, using the `ord(ch)` function to return the ASCII code for a character `ch`. The ASCII codes in the enciphered string should be separated by spaces. Include a suitable documentation string for this function.

**2.** Write a Python function which takes a single string parameter representing an enciphered message and returns a string representing the deciphered message, using the `chr(i)` function to return the character corresponding to the ASCII code `i`. Include a suitable documentation string for this function.

> [!NOTE]
> The paper says `char(i)`; Python's function is `chr(i)`.

### Question 1.b

**[5 Marks]**

Write a Python program which repeatedly provides a menu allowing the user to encipher or decipher messages using the functions from part (a), until the user chooses to quit.

### Question 1.c

**[3 Marks]**

**1.** Write PyTest unit tests for the functions in part (a), as follows:

|          | Input                 | Output                |
|----------|-----------------------|-----------------------|
| Encipher | Hello!                | 72 101 108 108 111 33 |
| Decipher | 72 101 108 108 111 33 | Hello!                |

**2.** Include code which will run the PyTest unit tests from part (c)(i).

## Question 2

**[Total Marks: 20]**

A country's National Lottery draw involves six numbered balls drawn without replacement from a set of 52 balls numbered from 1 to 52.

> [!IMPORTANT]
> You may only import the `random` module for this question. You may not import any other libraries, modules or features.

### Question 2.a

**[3 Marks]**

Write a Python function which simulates the above lottery draw. The function should return a list of numbers representing the 6 balls drawn, sorted in increasing order.

### Question 2.b

**[3 Marks]**

Write a Python function which takes a single list parameter and returns a boolean value indicating whether or not the values in the list are distinct, that is, the list contains no duplicates.

### Question 2.c

**[14 Marks]**

Write a Python program which:

- uses the function in part (a) to simulate the Lottery and displays the winning numbers
- uses the function from part (b) to verify the winning numbers are distinct
- inputs a single string representing the player's 6 numbers, separated by spaces
- uses the function from part (b) to verify the player's numbers are distinct
- counts and displays how many winning numbers the player has matched

## Question 3

**[Total Marks: 20]**

The file `air_pollution.csv` is available to download from Moodle. It is a comma-separated values file representing air pollution readings for various cities. The following is an excerpt:

Figure 3-1: Excerpt from air_pollution.csv

| city        | pm10        | pm25        | population |
|-------------|-------------|-------------|------------|
| Andacollo   | 36.5466     | 17.82104027 | 9444       |
| Antofagasta | 34.7365     | 9.15407     | 450979     |
| Arica       | 23.22050177 | 11.3229     | 223600     |
| Cerrillos   | 66.2702     | 31.2806     | 80832      |
| Cerro Navia | 61.7561     | 33.4068     | 132622     |
| Chiguayante | 30.2886     | 11.3906     | 85938      |

(The figure in the paper also shows two colour columns, from the 2021/22 repeat paper; the file has only these four.)

It contains 4 columns, as follows:

| Column     | Meaning                                                        |
|------------|----------------------------------------------------------------|
| city       | The name of the city associated with the readings on this line |
| pm10       | Particles of diameter less than 10 microns                     |
| pm25       | Particles of diameter less than 2.5 microns                    |
| population | The population of the city                                     |

Write a Python program to visualise the data, as follows:

### Question 3.a

**[1 Mark]**

Import `matplotlib.pyplot` as `plt`. You may not import any other libraries, modules or features.

### Question 3.b

**[2 Marks]**

Open the file for reading; use exception handling to deal with the situation where the file cannot be found.

### Question 3.c

**[2 Marks]**

Create one or more data structures (lists and/or dictionaries) to store the data from the file. The program will need to create visualisations based on the pm10 values, the pm25 values and the population values.

### Question 3.d

**[5 Marks]**

Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 4 components and assign to 4 variables; use exception handling to deal with the situation where the line is not in the correct format to split.
- Update the corresponding data structures, converting as required; use exception handling to deal with the situation where a value is not in the correct format to convert.

### Question 3.e

**[2 Marks]**

Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 2 plots in a single column, with dimensions 10" x 12", and set a suitable title for the figure.

### Question 3.f

**[8 Marks]**

Create the following visualisations, with appropriate titles and labels and display them in the same figure:

- A histogram of the populations using appropriate bins (intervals);
- A scatter plot of the pm25 values against the pm10 values.

Figure 3-2: Output from Question 3

![Figure 3-2: Output from Question 3](images/asl-sample-exam-2022-2023-m-d928527/p05-1.png)

> [!NOTE]
> The histogram in Figure 3-2 stops at 600,000, so it leaves out the three biggest cities in the file (Santiago and Talagante at 6,507,400, Valparaíso at 906,967): it shows 38 of the 41.

## Question 4

**[Total Marks: 20]**

### Question 4.a

**[6 Marks]**

An Eircode consists of 3 characters followed by a space, followed by four characters. The first 3 characters start with an uppercase letter and then have two digits; the other four characters are a combination of uppercase letters and digits, e.g. `D12␣AF30` (`␣` indicates a space).

Write a program which repeatedly inputs values and uses Python's `re` (regular expression) module to determine and display whether or not it is a valid Eircode.

### Question 4.b

**[6 Marks]**

The file `property_prices.txt` contains information on property prices. Each line of the file contains the following:

```text
County␣Address␣Eircode␣Price
e.g.  Westmeath␣94 Greenpark Meadows, Mullingar␣N91 Y7D6␣167000
```

Write a Python program which uses a regular expression and a dictionary to determine the property with the highest price and display its Eircode as follows:

- Create an empty dictionary to store each Eircode and its associated Price
- Open the `property_prices.txt` file
- For each line of the file:
  - Use a single regular expression to find the Eircode and its associated Price in the line, and capture both of these values separately.
  - Insert the Eircode and the Price into the dictionary.
- Determine and display the Eircode with the highest price.

### Question 4.c

**[8 Marks]**

Write a Python program which uses a regular expression and a dictionary to determine and display the County with the highest number of properties in the file:

- Open the `property_prices.txt` file
- Read in the entire contents of the file
- Use a regular expression to find every County in the contents and capture them; this returns a list of the Counties.
- Determine the frequency of each County in the list and assign the County and its frequency to a dictionary.
- Display the County associated with the highest frequency.

> [!TIP]
> With the module's `property_prices.txt` (29 properties), the answers are `D04 Y5N5` (700,000) and Dublin (13).

## Appendices

Pages 7-12 of the paper are the module's reference appendices "for Python version 3.8": string methods and functions, the `string` module, `random`, list/dict methods, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
