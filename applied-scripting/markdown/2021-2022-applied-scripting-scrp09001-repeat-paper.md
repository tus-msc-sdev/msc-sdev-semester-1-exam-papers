# SCRP09001 Applied Scripting Languages: Autumn (Repeat) Practical Exam 2021/2022

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File             | [![pdf] SCRP09001-29426_2021_2022_Repeat_Exam][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|--------------------------------------------------------|--------------------|---------------------|
| **Created**      | Oct 9, 2023 - 14:48:56                                 |                    |                     |
| **Modification** | Oct 9, 2023 - 14:48:56                                 |                    |                     |
|                  |                                                        |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2021-2022-applied-scripting-scrp09001-repeat-paper.pdf>
[png-link]: <../png/2021-2022-applied-scripting-scrp09001-repeat-paper.md>

---

## Exam Paper Details

**Technological University of the Shannon: Midlands Midwest**
**Semester 1 (Repeat 100% Continuous Assessment), Autumn Session 2021/2022 - Practical Exam** - Faculty of Engineering & Informatics

|                  |                                                           |
|------------------|-----------------------------------------------------------|
| **Module**       | Applied Scripting Languages (SCRP09001-29426)             |
| **Examiners**    | Dr Kevin Curran (External), Mr Cormac McClean (Internal)  |
| **Time allowed** | 2 hours                                                   |
| **Instructions** | Attempt any 3 questions. All questions carry equal marks. |

> [!NOTE]
> Worked answers: [the official solutions](2021-2022-applied-scripting-scrp09001-repeat-solution.md), with corrections, and tested code in [../python/2021-2022-applied-scripting-scrp09001-repeat-solution.py](../python/2021-2022-applied-scripting-scrp09001-repeat-solution.py).

---

## Question 1

**[Total Marks: 20]**

An oblate spheroid is an almost spherical shape with its horizontal radius *a* greater than its vertical radius *c*.

Figure 1-1: Oblate Spheroid

![Figure 1-1: Oblate spheroid](images/scrp09001-29426-2021-2022-repeat-exam-m-d928527/p02-1.png)

### Question 1.a

Write a Python program which calculates the Ellipticity and Surface Area of Oblate Spheroids as follows:

**1.** Import the required features from the `math` module. `[1 mark]`

**2.** Ellipticity is a measure of the deviation from spherical and is given by the formula:

$$e = \sqrt{1 - \frac{c^2}{a^2}}$$

Write a function which takes parameters representing *a* and *c* and calculates and returns the ellipticity. Include a suitable documentation string for this function. `[4 marks]`

**3.** The Surface Area of an oblate spheroid is given by the formula:

$$A = 2\pi a^2 + \frac{\pi c^2}{e} \log\left(\frac{1+e}{1-e}\right)$$

where *e* is the ellipticity. Write a function which takes parameters representing *a*, *c* and *e* and calculates and returns the Surface Area. Include a suitable documentation string for this function. `[5 marks]`

**4.** Write a program which repeatedly inputs the horizontal and vertical radius values for an oblate spheroid and calculates and displays the Ellipticity and Surface Area using the functions from parts (ii) and (iii), until the user chooses to quit. `[5 marks]`

### Question 1.b

**[2 Marks]**

Generate the Python documentation for the functions in HTML format.

### Question 1.c

**[3 Marks]**

In a separate file, write a unit test for each of the two functions in part (a), as follows:

| Horizontal Radius *a* | Vertical Radius *c* | Ellipticity *e* | Surface Area *A* |
|-----------------------|---------------------|-----------------|------------------|
| 6                     | 0.6                 | 0.995           | 232.999          |

As well as importing the functions from part (a), you'll also need to import the `approx` function from pytest.

**Upload to Moodle:**

- The Python file containing the program from part (a), including the functions from parts (a)(ii) and (a)(iii) and the code from part (a)(iv)
- The html file containing the documentation from part (b)
- The Python file containing the unit tests from part (c)

**Sample Output**

Figure 1-2: Sample Output from Part (a)(iv)

```text
Enter the horizontal radius: 6
Enter the vertical radius: 0.6
The ellipticity is: 0.995
The surface area is: 232.999

Do another calculation (y/n)? y
Enter the horizontal radius: 3
Enter the vertical radius: 1
The ellipticity is: 0.943
The surface area is: 68.296

Do another calculation (y/n)? n
```

**Sample Documentation**

Figure 1-3: Sample Documentation from Part (b)

**`calc_ellipticity(a, c)`**

Calculate the ellipticity of an oblate spheroid

| Parameter | Type    | Description            |
|-----------|---------|------------------------|
| `a`       | `float` | The horizontal radius. |
| `c`       | `float` | The vertical radius.   |

**Returns:** `float` — The ellipticity.

**`calc_surface_area(a, c, e)`**

Calculate the surface area of an oblate spheroid

| Parameter | Type    | Description            |
|-----------|---------|------------------------|
| `a`       | `float` | The horizontal radius. |
| `c`       | `float` | The vertical radius.   |
| `e`       | `float` | The ellipticity.       |

**Returns:** `float` — The surface area.

## Question 2

**[Total Marks: 20]**

A keyword cipher is a substitution cipher where the cipher alphabet is created by using a keyword to shift the letters by a predictable amount. Only unique letters in the keyword are used. For example, using the keyword "zealously":

Figure 2-1: Cipher Alphabet using keyword "zealously"

| alphabet            | a   | b   | c   | d   | e   | f   | g   | h   | i   | j   | k   | l   | m   | n   | o   | p   | q   | r   | s   | t   | u   | v   | w   | x   | y   | z   |
|---------------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| **cipher alphabet** | z   | e   | a   | l   | o   | u   | s   | y   | b   | c   | d   | f   | g   | h   | i   | j   | k   | m   | n   | p   | q   | r   | t   | v   | w   | x   |

Write a Python program which implements the keyword cipher, as follows:

### Question 2.a

**1.** Import the variable `ascii_lowercase` from the module `string`. You may not import any other libraries, modules or features. `[1 mark]`

**2.** Input the keyword and create a list of the unique letters in the keyword, in the order they appear in the keyword. `[3 marks]`

**3.** Create the cipher alphabet using a dictionary, as follows: `[6 marks]`

- Use a counting loop to insert the letters of the alphabet as keys with each unique letter in the keyword as its value;

  Figure 2-2: Creating the Cipher Alphabet

  | index      | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   |
  |------------|-----|-----|-----|-----|-----|-----|-----|-----|
  | **letter** | a   | b   | c   | d   | e   | f   | g   | h   |
  | **cipher** | z   | e   | a   | l   | o   | u   | s   | y   |

- Use a second counting loop to insert the remaining letters of the alphabet with the corresponding letter cipher, checking that the cipher letter isn't already in use;
- Display the alphabet and the cipher alphabet.

### Question 2.b

**1.** Prompt the user to encipher or decipher. `[1 mark]`

**2.** If the user wishes to encipher, then `[4 marks]`

- Input the message to be enciphered
- Create an empty string to store the ciphertext
- For each character in the message:
  - If the character is a letter, then convert it to lowercase and add on the corresponding letter in the cipher alphabet to the ciphertext
  - Otherwise add on the character, as it is, to the ciphertext
- Display the ciphertext

**3.** If the user wishes to decipher, then `[5 marks]`

- Input the ciphertext to be deciphered
- Create an empty string to store the plaintext message
- For each character in the ciphertext:
  - If the character is a letter, then convert it to lowercase and add on the corresponding letter in the alphabet to the plaintext
  - Otherwise add on the character, as it is, to the plaintext
- Display the plaintext message

Upload to Moodle the Python Program file for this question, containing parts (a) and (b).

**Sample Outputs**

Figure 2-3: Sample Output from Part (a)(iii)

```text
Enter the keyword: zealously
a b c d e f g h i j k l m n o p q r s t u v w x y z
z e a l o u s y b c d f g h i j k m n p q r t v w x
```

Figure 2-4: Sample Output from Part (b)(ii)

```text
[E]ncipher or [D]ecipher? e
Enter the message to encipher: Our demands most moderate are: we only want the earth.
The ciphertext is: iqm logzhln ginp gilomzpo zmo: to ihfw tzhp pyo ozmpy.
```

Figure 2-5: Sample Output from Part (b)(iii)

```text
[E]ncipher or [D]ecipher? d
Enter the ciphertext to decipher: iqm logzhln ginp gilomzpo zmo: to ihfw tzhp pyo ozmpy.
The plaintext message is: our demands most moderate are: we only want the earth.
```

## Question 3

**[Total Marks: 20]**

The file `air_pollution.csv` is available to download from Moodle. It is a comma-separated values file representing air pollution readings for various cities. The following is an excerpt:

Figure 3-1: Excerpt from air_pollution.csv

| city        | pm10        | pm25        | population | color_pm25 | color_pm10 |
|-------------|-------------|-------------|------------|------------|------------|
| Andacollo   | 36.5466     | 17.82104027 | 9444       | orange     | darkred    |
| Antofagasta | 34.7365     | 9.15407     | 450979     | green      | darkred    |
| Arica       | 23.22050177 | 11.3229     | 223600     | yellow     | yellow     |
| Cerrillos   | 66.2702     | 31.2806     | 80832      | darkorange | orange     |
| Cerro Navia | 61.7561     | 33.4068     | 132622     | darkorange | orange     |
| Chiguayante | 30.2886     | 11.3906     | 85938      | yellow     | darkred    |

It contains 6 columns, as follows:

| Column     | Meaning                                                        |
|------------|----------------------------------------------------------------|
| city       | The name of the city associated with the readings on this line |
| pm10       | Particles of diameter less than 10 microns                     |
| pm25       | Particles of diameter less than 2.5 microns                    |
| population | The population of the city                                     |
| color_pm25 | The colour rating of the pm25 air pollution reading            |
| color_pm10 | The colour rating of the pm10 air pollution reading            |

Write a Python program to visualise the data, as follows:

**1.** Import `matplotlib.pyplot` as `plt`. You may not import any other libraries, modules or features. `[1 mark]`

**2.** Open the file for reading; use exception handling to deal with the situation where the file cannot be found. `[2 marks]`

**3.** Create empty lists to store the values associated with the columns pm10, pm25, color_pm25 and color_pm10. `[2 marks]`

**4.** Read in the first line of the file (the column headings). For the other lines in the file: `[5 marks]`

- Split the line into 6 components and assign to 6 variables; use exception handling to deal with the situation where the line is not in the correct format.
- Add the values to the corresponding lists, converting as required; use exception handling to deal with the situation where a value is not in the correct format to convert.

**5.** Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 3 plots in a vertical column, with dimensions 6" x 18". `[1 mark]`

**6.** Create the following visualisations, with appropriate titles and labels and display them in the same figure: `[9 marks]`

- A scatter plot of the pm25 values versus the pm10 values
- A pie chart of the percentage frequency of each colour associated with the pm25 colour ratings; use the color_pm10 colours as the colour of the corresponding segment.
- A bar chart of the frequency of each colour associated with the pm10 colour ratings.

Upload to Moodle the Python Program file for this question, containing all parts from (i) to (vi).

**Sample Output**

Figure 3-2: Sample Output from Part (vi)

![Figure 3-2: Sample output from Part (vi)](images/scrp09001-29426-2021-2022-repeat-exam-m-d928527/p07-1.png)

> [!WARNING]
> - The text and the figure disagree: Figure 3-2 (and the official answer) has a pie chart of the **pm10** ratings, each segment drawn in the colour it's named after, and a bar chart of the **pm25** ratings.
> - The `air_pollution.csv` on Moodle has only the first 4 columns (`city,pm10,pm25,population`, 41 cities), so the two colour charts can't be drawn from it. The tested answer uses the excerpt above.

## Question 4

**[Total Marks: 20]**

For the programs in this question you may import Python's `re` (regular expression) module. You may not import any other libraries, modules or features.

### Question 4.a

**[6 Marks]**

Primary Schools are identified using Roll Numbers. A Roll Number consists of 5 digits followed by an uppercase letter. For Primary Schools the first digit is 0, 1 or 2.

Write a Python program which repeatedly inputs values and uses a regular expression to determine and display whether or not it is a valid Primary School Roll Number.

### Question 4.b

**[6 Marks]**

The file `primary_schools.txt` contains information on primary schools. Each line of the file contains the following:

```text
Name of School␣Roll Number␣Local Authority␣Number of Pupils
e.g.  S N COR NA FOLA␣01607T␣Roscommon County Council␣243
```

Write a Python program which uses a regular expression and a dictionary to determine the school with the highest number of pupils and display its Roll Number:

- Create an empty dictionary to store the school roll numbers and number of pupils
- Open the `primary_schools.txt` file
- For each line of the file:
  - Use a single regular expression to find every School Roll Number and the number of pupils, and capture both of these values separately.
  - Insert the school roll number and the number of pupils into the dictionary.
- Determine and display the Roll Number with the highest number of pupils.

### Question 4.c

**[7 Marks]**

Write a Python program which uses a regular expression and a dictionary to determine and display the Local Authority with the highest number of schools in the file:

- Open the `primary_schools.txt` file
- Read in the entire contents of the file as a string
- Use a regular expression to find every Local Authority and capture it; this returns a list of the local authorities
- Determine the frequency of each Local Authority in the list and assign the Local Authority and its frequency to a dictionary
- Display the Local Authority associated with the highest frequency.

> [!NOTE]
> There's no `primary_schools.txt` in the module's data files on Moodle.

**Upload to Moodle:**

- The Python file containing the program for part (a)
- The Python file containing the program for part (b)
- The Python file containing the program for part (c)

**Sample Outputs**

Figure 4-1: Sample Output from Part (a)

```text
Enter the School Roll Number or q to quit: 00359V
Valid School Roll Number
Enter the School Roll Number or q to quit: 11013N
Valid School Roll Number
Enter the School Roll Number or q to quit: 68072G
Not a valid School Roll Number
Enter the School Roll Number or q to quit: N10843
Not a valid School Roll Number
Enter the School Roll Number or q to quit: 1994L
Not a valid School Roll Number
Enter the School Roll Number or q to quit: 199456B
Not a valid School Roll Number
Enter the School Roll Number or q to quit: q
```

Figure 4-2: Sample Output from Part (b)

```text
School with Most Pupils: 00697S
```

Figure 4-3: Sample Output from Part (c)

```text
Local Authority with most schools: Cork County Council
```
