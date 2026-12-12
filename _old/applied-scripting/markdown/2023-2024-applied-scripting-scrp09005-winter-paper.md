# SCRP09005 Applied Scripting: Winter Examinations 2023/2024

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09005-37758_2023_2024_Exam][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|-------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                        |                    |                     |
| **Created** | Nov 16, 2023 - 17:57:32                         |                    |                     |
|             |                                                 |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2023-2024-applied-scripting-scrp09005-winter-paper.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2023-2024-applied-scripting-scrp09005-winter-paper.md>

---

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Winter Examinations 2023/2024**

|                  |                                                      |
|------------------|------------------------------------------------------|
| **Module**       | SCRP09005-37758 - Applied Scripting                  |
| **Time allowed** | 2 Hours                                              |
| **Instructions** | Answer 3 questions. All questions carry equal marks. |

> [!NOTE]
> Worked answers: [the official solutions](2023-2024-applied-scripting-scrp09005-winter-solution.md), with corrections, and tested code in [../python/2023-2024-applied-scripting-scrp09005-winter-solution.py](../python/2023-2024-applied-scripting-scrp09005-winter-solution.py). There are also worked-example videos for this paper on Moodle (items 215-218 in this folder).

---

## Question 1

**[Total Marks: 20]**

### Question 1.a

**[10 Marks]**

**1.** A pangram is a phrase which uses every letter of the alphabet at least once, for example:

> The quick brown fox jumps over the lazy dog

Write a Python function which checks whether or not a phrase is a pangram. The function should take a single string parameter representing a phrase and should return a boolean value indicating whether or not the phrase is a pangram. Include a suitable documentation string for this function. For this part, you may only import `ascii_lowercase` from the `string` module.

**2.** A palindrome is a word or phrase that reads the same backwards as forwards, ignoring case, punctuation and spaces, for example: *A man, a plan, a canal - Panama!*

A perfect palindrome is a word or phrase that reads the same backwards as forwards, ignoring case, but including spaces and punctuation, for example: *Rats live on no evil star*

Write a Python function which checks if a word/phrase is a palindrome. The function should take two parameters:

- A string representing the word or phrase to be checked
- An optional boolean parameter indicating whether or not it should check for a perfect palindrome; this should default to `False`.

The function should return a boolean value indicating whether or not the phrase is a palindrome. Include a suitable documentation string for this function.

### Question 1.b

**[4 Marks]**

Write a Python program which repeatedly prompts for a word/phrase, and uses the functions from part (a) to check whether or not the input is a pangram or a palindrome, until the user chooses to quit.

### Question 1.c

**[6 Marks]**

For Part (c) you may only import the pytest module and the functions from Part (a).

**1.** Write PyTest unit tests for the function in Part (a)(i), with the following inputs:

| Phrase                                    |
|-------------------------------------------|
| The quick brown fox jumps over a lazy dog |
| The quick brown fox jumps over a dog      |

**2.** Write PyTest unit tests for the function in Part (a)(ii), with the following inputs:

| Phrase                           | Check if Perfect?        |
|----------------------------------|--------------------------|
| Rats live on no evil star        | True                     |
| A man, a plan, a canal - Panama! | True                     |
| A man, a plan, a canal - Panama! | False                    |
| A man, a plan, a canal - Panama! | (parameter not provided) |

**3.** Include code which runs the unit tests from parts (c)(i) and (c)(ii) with verbosity enabled.

**Sample Output**

Fig 1: Sample Output from Question 1(b)

```text
Enter a word or phrase, or q to quit: Rats live on no evil star
This is a perfect palindrome
This is not a pangram

Enter a word or phrase, or q to quit: A man, a plan, a canal - Panama!
This is a palindrome
This is not a pangram

Enter a word or phrase, or q to quit: Was it a cat or a cat I saw?
This is not a palindrome
This is not a pangram

Enter a word or phrase, or q to quit: The quick brown fox jumps over a lazy dog
This is not a palindrome
This is a pangram

Enter a word or phrase, or q to quit: q
```

## Question 2

**[Total Marks: 20]**

Write a Python program which manages people's birthdays using the `datetime` and `shelve` modules, as follows:

### Question 2.a

**[3 Marks]**

**1.** Import the `datetime` and `shelve` modules. You may not import anything else.

**2.** Use a context manager to open a shelve file. The shelve file will use a person's name as the key and a date object corresponding the person's date of birth as the value.

**3.** Use a repeating menu to provide the following choices: Add, Remove, Display, Clear and Quit.

### Question 2.b

**[4 Marks]**

Provide code to process the Add choice:

- Input the person's name
- If the person already exists in the shelve file, then display a suitable message;
- Otherwise input the person's date of birth in the format dd/mm/yyyy, convert it to a date object and insert the name and date into the shelve file, and display a suitable message.

### Question 2.c

**[2 Marks]**

Provide code to process the Remove choice:

- Input the person's name
- If the person does not exist in the shelve file, then display a suitable message;
- Otherwise remove the person from the shelve file, and display a suitable message.

### Question 2.d

**[9 Marks]**

Provide code to process the Display choice:

- If there are no entries in the shelve file, then display a suitable message;
- Otherwise display the details of the people in the shelve file, in alphabetical order by name:
  - The person's name
  - The person's next birthday
  - The number of days until the person's next birthday
  - The person's age at their next birthday

### Question 2.e

**[1 Mark]**

Provide code to process the Clear choice, which involves deleting the contents of the shelve file, and display a suitable message.

### Question 2.f

**[1 Mark]**

Provide code to process the Quit choice, which involves exiting the repeating menu loop, and display a suitable message.

**Sample Output**

Fig 2-1: Sample Output from Question 2

```text
[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the person's name: Mam
Enter the date of birth in the form dd/mm/YYYY: 10/9/1963
Added Mam with Date of Birth 10/9/1963

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the person's name: Mam
The name already exists in the system

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the person's name: Maria
Enter the date of birth in the form dd/mm/YYYY: 7/12/2000
Added Maria with Date of Birth 7/12/2000

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the person's name: Tadhg
Enter the date of birth in the form dd/mm/YYYY: 15/3/1993
Added Tadhg with Date of Birth 15/3/1993

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the person's name: Sari
Enter the date of birth in the form dd/mm/YYYY: 8/5/1998
Added Sari with Date of Birth 8/5/1998

[A]dd [R]emove [D]isplay [C]lear [Q]uit: d
Name      Next birthday    Days until birthday     Age next birthday
Mam         10/09/2023            122                     60
Maria       07/12/2023            210                     23
Sari        08/05/2024            363                     26
Tadhg       15/03/2024            309                     31

[A]dd [R]emove [D]isplay [C]lear [Q]uit: r
Enter the person's name: Marie
The name does not exist in the system

[A]dd [R]emove [D]isplay [C]lear [Q]uit: r
Enter the person's name: Maria
Removed Maria

[A]dd [R]emove [D]isplay [C]lear [Q]uit: d
Name      Next birthday    Days until birthday     Age next birthday
Mam         10/09/2023            122                     60
Sari        08/05/2024            363                     26
Tadhg       15/03/2024            309                     31

[A]dd [R]emove [D]isplay [C]lear [Q]uit: c
Deleted all entries

[A]dd [R]emove [D]isplay [C]lear [Q]uit: q
Goodbye
```

## Question 3

**[Total Marks: 20]**

The file `happiness.csv` is a comma-separated-values file containing data for each country based on the World Happiness Report. Here is an excerpt:

Figure 3-1: Excerpt of the happiness.csv file

| Country     | Region                          | Happiness | Economy |
|-------------|---------------------------------|-----------|---------|
| Afghanistan | Southern Asia                   | 3.575     | 0.31982 |
| Albania     | Central and Eastern Europe      | 4.959     | 0.87867 |
| Algeria     | Middle East and Northern Africa | 5.605     | 0.93929 |
| Angola      | Sub-Saharan Africa              | 4.033     | 0.75778 |
| Argentina   | Latin America and Caribbean     | 6.574     | 1.05351 |

It contains 4 columns, as follows:

| Column    | Meaning                                                        |
|-----------|----------------------------------------------------------------|
| Country   | The name of the country                                        |
| Region    | The region to which the country belongs                        |
| Happiness | The happiness score for the country                            |
| Economy   | The economy score for the country, based on the GDP per capita |

Write a Python program to visualise the data, as follows:

### Question 3.a

**[2 Marks]**

**1.** Import `matplotlib.pyplot` as `plt`. You may not import any other modules or features.

**2.** Open the file for reading; use exception handling to deal with the situation where the file cannot be found.

### Question 3.b

**[2 Marks]**

Create the following data structures to store the data from the file:

- A dictionary associating each Region with the number of countries in the region.
- A dictionary associating each Region with the total Happiness for each country in the region.
- A list for the Happiness values and a list for the Economy values.

### Question 3.c

**[7 Marks]**

**1.** Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 4 components and assign to 4 variables; use exception handling to display a suitable message if the line is not in the correct format to split.
- Update the corresponding data structures, converting as required; (you may assume that all values are in the correct format for converting).

**2.** Use a dictionary to store the average Happiness per country in each region.

### Question 3.d

**[2 Marks]**

**1.** Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 3 plots in 3 rows and 1 columns, with dimensions 10" x 30".

**2.** Display a suitable title for the overall figure.

### Question 3.e

**[7 Marks]**

Create the following visualisations, with appropriate titles and labels, and display them in the same figure:

- A histogram of the Happiness values, using appropriate bins (intervals)
- A scatter plot of the Happiness values versus the Economy values.
- A bar chart of the average Happiness in each Region.

Fig 3-2: Sample Output from Part 3(e)

![Fig 3-2: Sample output from Part 3(e)](images/scrp09005-37758-2023-2024-exam-m-d928527/p07-1.png)

## Question 4

**[Total Marks: 20]**

For the programs in this question you may import Python's `re` (regular expression) module. You may not import any other libraries, modules or features.

### Question 4.a

**[6 Marks]**

Recorded Earthquakes are associated with an unique ID, which consists of two lower-case letters, followed by 4 digits, followed by any number of digits and/or lowercase letters, e.g. `ak0234jv9gdh`

Write a Python program which repeatedly inputs values and uses a regular expression to determine and display whether or not it is a valid Earthquake ID.

### Question 4.b

**[7 Marks]**

The file `earthquakes.log` contains information on earthquakes recorded over a 30-day period in 2023. Each line of the file contains the following:

```text
Time-stamp␣Magnitude␣Earthquake ID␣Location
e.g.  2023-05-09T05:50:48.940Z␣1.759␣hv73393612␣Hawaii
```

The magnitude is a decimal number, with one or more digits to the right of the decimal point. The character ␣ indicates a space separating the components on the line.

Write a Python program which uses a regular expression and a dictionary to determine and display the Earthquake ID with the highest magnitude, and the corresponding magnitude, as follows:

- Create an empty dictionary to store each Earthquake ID and the associated magnitude
- Open the `earthquakes.log` file
- For each line of the file:
  - Use a single regular expression to find the Magnitude and the Earthquake ID in the line, and capture both of these values separately.
  - Insert the Earthquake ID and the Magnitude into the dictionary.
- Determine and display the Earthquake ID with the highest Magnitude, and the associated Magnitude.

> [!NOTE]
> In the module's `earthquakes.log` that example line is `2023-05-09T05:50:48.940Z 1.75999999 hv73393612 Hawaii`.

### Question 4.c

**[7 Marks]**

The Locations in the `earthquakes.log` file can contain letters (uppercase and lowercase), spaces and hyphens, e.g. Xinjiang-Xizang border region

Write a Python program which uses a regular expression and a dictionary to determine and display the Location associated with the highest number of earthquakes in the file, and the corresponding number:

- Open the `earthquakes.log` file
- Read in the entire contents of the file
- Use a regular expression to find every Location in the contents and capture them; this returns a list of the Locations.
- Determine the frequency of each Location in the list and assign the Location and its frequency to a dictionary.
- Display the Location associated with the highest frequency, and the corresponding frequency.

**Sample Outputs**

Fig 4-1: Sample Output from Part (a)

```text
Enter the Earthquake ID or q to quit: ak0235spcjeq
Valid Earthquake ID
Enter the Earthquake ID or q to quit: ci40220079
Valid Earthquake ID
Enter the Earthquake ID or q to quit: usd000jl9q
Not a valid Earthquake ID
Enter the Earthquake ID or q to quit: k0235so11nd
Not a valid Earthquake ID
Enter the Earthquake ID or q to quit: ci402
Not a valid Earthquake ID
Enter the Earthquake ID or q to quit: q
```

Fig 4-2: Sample Output from Part (b)

```text
Earthquake ID with the highest magnitude: us7000jvl3 with Magnitude 7.1
```

Fig 4-3: Sample Output from Part (c)

```text
Location with most earthquakes: Alaska with 3272 earthquakes
```

## Appendices

Pages 9-16 of the paper are the module's standard reference appendices: string methods and functions, the `string` module, `random`, list/dict methods and `shelve`, `datetime`, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
