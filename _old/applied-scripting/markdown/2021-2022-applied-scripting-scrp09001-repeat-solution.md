# SCRP09001 Applied Scripting Languages: Autumn (Repeat) Practical Exam 2021/2022: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File             | [![pdf] SCRP09001-29426_2021_2022_Repeat_Solutions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-------------------------------------------------------------|--------------------|---------------------|
| **Created**      | Nov 6, 2023 - 10:44:33                                      |                    |                     |
| **Modification** | Nov 6, 2023 - 10:44:33                                      |                    |                     |
|                  |                                                             |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2021-2022-applied-scripting-scrp09001-repeat-solution.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2021-2022-applied-scripting-scrp09001-repeat-solution.md>

---

> [!NOTE]
> The answers are the examiners' official solutions as printed, under each question, with corrections and study notes added where the official code is wrong or doesn't run.
> Tested, corrected versions: [../python/2021-2022-applied-scripting-scrp09001-repeat-solution.py](../python/2021-2022-applied-scripting-scrp09001-repeat-solution.py).
> The paper on its own: [172-scrp09001-29426-2021-2022-repeat-exam](2021-2022-applied-scripting-scrp09001-repeat-paper.md).

> [!TIP]
> The code below is the official solution as printed, indentation restored, with the marks kept as comments. Where it doesn't run, gives the wrong answer or answers a different question, a **Correction** follows it. Corrected, tested versions of every answer are in [../python/2021-2022-applied-scripting-scrp09001-repeat-solution.py](../python/2021-2022-applied-scripting-scrp09001-repeat-solution.py). Moodle has no `primary_schools.txt` and only a 4-column `air_pollution.csv`, so Questions 3 and 4 are tested on files built from the paper's own excerpt and example line.

## Exam Paper Details

**Technological University of the Shannon: Midlands Midwest**
**Semester 1 (Repeat 100% Continuous Assessment), Autumn Session 2021/2022 - Practical Exam** - Faculty of Engineering & Informatics

|                  |                                                           |
|------------------|-----------------------------------------------------------|
| **Module**       | Applied Scripting Languages (SCRP09001-29426)             |
| **Examiners**    | Dr Kevin Curran (External), Mr Cormac McClean (Internal)  |
| **Time allowed** | 2 hours                                                   |
| **Instructions** | Attempt any 3 questions. All questions carry equal marks. |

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

### Answer 1.b

```python
# Part (a)(i) - 1 mark
from math import sqrt, pi, log

# Part (a)(ii) - 4 marks
def calc_ellipticity(a,c):
    """
    Calculate the ellipticity of an oblate spheroid

    Parameters
    ----------
    a : float
        The horizontal radius.
    c : float
        The vertical radius.

    Returns
    -------
    float
        The ellipticity.
    """
    return sqrt(1 - c**2 / a**2)

# Part (a)(iii) - 5 marks
def calc_surface_area(a,c,e):
    """
    Calculate the surface area of an oblate spheroid

    Parameters
    ----------
    a : float
        The horizontal radius.
    c : float
        The vertical radius.
    e : float
        The ellipticity.

    Returns
    -------
    float
        The surface area.
    """
    return 2 * pi * a**2 + pi * c**2 / e * log((1+e)/(1-e))

# Part (a)(iv) - 5 marks
if __name__ == "__main__":
    while True:
        h_radius = float(input("Enter the horizontal radius: "))
        v_radius = float(input("Enter the vertical radius: "))
        ellipticity = calc_ellipticity(h_radius,v_radius)
        surface_area = calc_surface_area(h_radius,v_radius,ellipticity)
        print(f"The ellipticity is: {ellipticity:.3f}")
        print(f"The surface area is: {surface_area:.3f}")
        choice = input("\nDo another calculation (y/n)? ")
        if choice == "n":
            break
```

> [!NOTE]
> Reproduces Figure 1-2 (0.995 / 232.999 and 0.943 / 68.296).

The official solutions leave this blank. Run pydoc on the module, which writes `q1_oblate_spheroid.html` (Figure 1-3):

```powershell
python -m pydoc -w q1_oblate_spheroid
```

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

### Answer 1.c

```python
from q1_oblate_spheroid import calc_ellipticity, calc_surface_area
from pytest import approx

def test_calc_ellipticity():
    assert calc_ellipticity(6,0.6) == approx(0.995,0.001)

def test_calc_surface_area():
    assert calc_surface_area(6,0.6,0.995) == approx(232.999,0.001)
```

> [!NOTE]
> Both pass, but loosely: the second argument to `approx` is a *relative* tolerance of 0.1%, and with `e` rounded to 0.995 the area is really 233.002. `approx(232.999, abs=0.0005)` with `calc_ellipticity(6, 0.6)` passed in checks all three decimal places.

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

## Answer 2

```python
# Part (a)(i) - 1 mark
from string import ascii_lowercase

# Part (a)(ii) - 3 marks
# input the keyword
keyword = input("Enter the keyword: ")
# create a list of the unique letters in the keyword, in the order they appear in the keyword.
unique_letters = []
for letter in keyword:
    if letter not in unique_letters:
        unique_letters.append(letter)

# Part (a)(iii) - 6 marks
cipher_alphabet = {}
# insert the unique letters from the keyword
for i in range(len(unique_letters)):
    cipher_alphabet[ascii_lowercase[i]] = unique_letters[i]
# insert the remaining letters of the alphabet
for i in range(len(unique_letters),len(ascii_lowercase)):
    for letter in ascii_lowercase:
        if letter not in cipher_alphabet.values():
            cipher_alphabet[ascii_lowercase[i]] = letter
            break
# print the cipher alphabet
print(" ".join(cipher_alphabet.keys()))
print(" ".join(cipher_alphabet.values()))

# Part (b)(i) - 1 mark
# Prompt the user
choice = input("[E]ncipher or [D]ecipher? ")

# Part (b)(ii) - 4 marks
if choice.lower()[0] == "e":
    plaintext = input("Enter the message to encipher: ")
    ciphertext = ""
    for character in plaintext:
        if character.isalpha():
            ciphertext += cipher_alphabet[character.lower()]
        else:
            ciphertext += character
    print("The ciphertext is:", ciphertext)

# Part (b)(iii) - 5 marks
elif choice.lower()[0] == "d":
    ciphertext = input("Enter the ciphertext to decipher: ")
    plaintext = ""
    for character in ciphertext:
        if character.isalpha():
            character = character.lower()
            for letter in cipher_alphabet.keys():
                if cipher_alphabet[letter] == character:
                    plaintext += letter
                    break
        else:
            plaintext += character
    print("The plaintext message is:", plaintext)
```

> [!NOTE]
> Reproduces Figures 2-3 to 2-5 exactly. Things that would break it:
>
> - A keyword with a capital letter or a space ("Zealously", "zeal ously") puts that character into the cipher alphabet. Lowercase the keyword and keep only `ascii_lowercase` letters.
> - `isalpha()` is also true for letters like `é`, which aren't in the dictionary, so enciphering crashes with `KeyError`.
> - Deciphering searches the whole dictionary for every letter. Building the reverse dictionary once (`{cipher: plain for plain, cipher in cipher_alphabet.items()}`) is simpler.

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

## Answer 3

```python
# Part (i) 1 mark
import matplotlib.pyplot as plt

# Part (ii) 2 marks
# try to open the file
try:
    with open("air_pollution.csv") as my_data:
        # Part (iii) 2 marks
        # creating empty lists
        pm10_list = []
        pm25_list = []
        color_pm25_list = []
        color_pm10_list = []

        # Part (iv) 5 marks
        # read in the headers from first line
        headings = my_data.readline()
        # for each line in the csv file
        for line in my_data:
            try:
                # read in each line and split it into 6 component variables
                _, pm10, pm25, _, color_pm25, color_pm10 = line.strip().split(",")
            except ValueError:
                print("Line in invalid format:", line)
                continue
            # add to each list
            color_pm25_list.append(color_pm25)
            color_pm10_list.append(color_pm10)
            # convert and add to each list
            try:
                pm10_list.append(float(pm10))
            except ValueError:
                print("Unable to convert to float:", pm10)
            try:
                pm25_list.append(float(pm25))
            except ValueError:
                print("Unable to convert to float:", pm25)

    # visualisations
    # Part (v) 1 mark
    # create a figure and an axis object
    fig, ax = plt.subplots(3,1)
    fig.set_size_inches(6,18)

    # Part (vi) - 9 marks
    # Scatter plot - 2 marks
    ax[0].set_title("Scatter plot of pm25 vs pm10")
    ax[0].set_xlabel("pm10")
    ax[0].set_ylabel("pm25")
    ax[0].scatter(pm10_list, pm25_list, marker=".")

    # Pie chart - 3 marks
    ax[1].set_title("Pie Chart of pm10 Color Ratings")
    pm10_colors = list(set(color_pm10_list))
    pm10_color_freqs_dict = { color:color_pm10_list.count(color) for color in pm10_colors }
    pie_chart_colors = pm10_color_freqs_dict.keys()
    ax[1].pie(pm10_color_freqs_dict.values(),colors=pie_chart_colors, autopct="%.0f%%")

    # Bar chart - 4 marks
    ax[2].set_title("Bar Chart of pm25 Color Ratings")
    pm25_colors = sorted(list(set(color_pm25_list)))
    pm25_color_freqs_dict = { color:color_pm25_list.count(color) for color in pm25_colors }
    # Set the y position for the bars
    ypos = list(range(len(pm25_colors)))
    # set the y ticks
    ax[2].set_yticks(ypos)
    # Set the y-labels
    ax[2].set_yticklabels(pm25_color_freqs_dict.keys())
    # Draw the bar chart
    ax[2].barh(ypos, pm25_color_freqs_dict.values())
    plt.show()
except FileNotFoundError:
    print("Unable to open the file")
```

> [!NOTE]
> This follows Figure 3-2 (pie of pm10 ratings, bar of pm25 ratings), not the paper's wording, which has them the other way round.
>
> - With Moodle's 4-column `air_pollution.csv`, every line fails to split into 6, so all the lists stay empty and there is nothing to plot.
> - The pie chart has no `labels=`, so it only shows percentages. Pass `labels=` too.
> - If a reading doesn't convert, the scatter plot's two lists end up different lengths and `scatter()` fails. Convert both values first, then append all four.
> - `pie_chart_colors` is a `dict_keys` view; Matplotlib wants a list (`list(...)`).

## Question 4

**[Total Marks: 20]**

For the programs in this question you may import Python's `re` (regular expression) module. You may not import any other libraries, modules or features.

### Question 4.a

**[6 Marks]**

Primary Schools are identified using Roll Numbers. A Roll Number consists of 5 digits followed by an uppercase letter. For Primary Schools the first digit is 0, 1 or 2.

Write a Python program which repeatedly inputs values and uses a regular expression to determine and display whether or not it is a valid Primary School Roll Number.

### Answer 4.a

```python
import re                                                       # 0.5
while True:                                                     # 0.5
    # input the School Roll Number
    roll_number = input("Enter the School Roll Number or q to quit: ")  # 0.5
    if roll_number == "q":                                      # 0.5
        break
    match = re.fullmatch(r"[012]\d{4}[A-Z]", roll_number)       # 2 marks
    # check if there's a match
    if match:  # match object not None                          # 0.5
        print("Valid School Roll Number")                       # 0.5
    else:                                                       # 0.5
        print("Not a valid School Roll Number")                 # 0.5
```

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

### Answer 4.b

```python
import re                                                       # 0.5
# Create an empty dictionary to store the school roll numbers and number of pupils
schools_dict = {}
# Open the primary_schools.txt file
with open('primary-schools.txt') as data_file:
    # For each line of the file
    for line in data_file:
        # Use a single regular expression to find every School Roll Number and the number of pupils,
        # and capture both of these values separately.
        result = re.search(r"([012]\d{4}[A-Z]).*(\s\d+)", line)  # 2
        # Insert the school roll number and the number of pupils into the dictionary.
        schools_dict[result.group(1)] = int(result.group(2))    # 1
    # Determine and display the Roll Number with the highest number of pupils.
    print("School with Most Pupils:", max(schools_dict, key=schools_dict.get))  # 1
```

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

### Answer 4.c

```python
import re                                                       # 0.5
# Open the file
with open("primary-schools.txt") as data_file:                  # 0.5
    # read in the entire contents of the file
    contents = data_file.read()                                 # 0.5
    # Use a regular expression to find every Local Authority and capture it
    local_authorities = re.findall(r"[012]\d{4}[A-Z]\s(.*)\s\d+", contents)  # 2
    unique_local_authorities = list(set(local_authorities))
    frequencies = { local_authority : local_authorities.count(local_authority) for local_authority in unique_local_authorities }
    # display the county with the most properties
    print("Local Authority with most schools:", max(frequencies, key=frequencies.get))  # 1.5
```

> [!NOTE]
> - The file is `primary_schools.txt` in the paper but `primary-schools.txt` here, and neither is on Moodle.
> - 4(b) has no `if result:`. `(\s\d+)` captures the space too; `int()` forgives that, but `\s(\d+)` captures just the number. Anchor it to the end of the line (`(\d+)$`), so a number inside a school's name can't be picked up.
> - The paper asks for a **dictionary** of frequencies built in a loop; 4(c) builds a list and counts it with `list.count()` per value. The comment "county with the most properties" is copied from the 2021-22 winter paper.
