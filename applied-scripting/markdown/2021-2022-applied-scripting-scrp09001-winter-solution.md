# SCRP09001 Applied Scripting Languages: Semester 1 Examinations 2021/2022: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09001-29426_2021_2022_Exam_Solutions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|-----------------------------------------------------------|--------------------|---------------------|
| **Created** | Dec 15, 2021 - 10:09:49                                   |                    |                     |
|             |                                                           |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2021-2022-applied-scripting-scrp09001-winter-solution.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2021-2022-applied-scripting-scrp09001-winter-solution.md>

---

> [!NOTE]
> The answers are the examiners' official solutions as printed, under each question, with corrections and study notes added where the official code is wrong or doesn't run.
> Tested, corrected versions: [../python/2021-2022-applied-scripting-scrp09001-winter-solution.py](../python/2021-2022-applied-scripting-scrp09001-winter-solution.py).
> The paper on its own: [171-scrp09001-29426-2021-2022-exam](2021-2022-applied-scripting-scrp09001-winter-paper.md).

> [!TIP]
> The code below is the official solution as printed, indentation restored, with the marks kept as comments. Where it doesn't run, gives the wrong answer or answers a different question, a **Correction** follows it. Corrected, tested versions of every answer are in [../python/2021-2022-applied-scripting-scrp09001-winter-solution.py](../python/2021-2022-applied-scripting-scrp09001-winter-solution.py), run against the module's own `top500_2021.csv` and `property_prices.txt`.

## Exam Paper Details

**Technological University of the Shannon: Midlands Midwest**
**Semester 1 Examinations, December Session 2021/2022** - Faculty of Engineering & Informatics

|                  |                                                                            |
|------------------|----------------------------------------------------------------------------|
| **Module**       | Applied Scripting Languages (SCRP09001-29426)                              |
| **Examiners**    | Dr Kevin Curran (External), Mr Cormac Mac Giolla Éain (McClean) (Internal) |
| **Time allowed** | 2 hours                                                                    |
| **Instructions** | Attempt any 3 questions. All questions carry equal marks.                  |

This was a practical exam: each question ends with the files to upload to Moodle.

---

## Question 1

**[Total Marks: 20]**

Platonic Solids are special polyhedrons (multi-sided 3D shapes). What distinguishes them is that all of their faces are regular polygons (all angles are equal in measure and all sides have the same length) with the same number of faces meeting at every vertex ("corner" point).

Figure 1-1: Platonic Solids

![Figure 1-1: Platonic Solids](images/scrp09001-29426-2021-2022-exam-m-d928527/p02-1.png)

### Question 1.a

Write a Python program which calculates the Surface Area and Volume of Platonic Solids as follows:

**1.** Import the required features from the `math` module. `[1 mark]`

**2.** The Surface Area of a Platonic Solid is given by:

$$A = \frac{f n s^2}{4 \tan\left(\frac{\pi}{n}\right)}$$

where *f* is the number of faces, *n* is the number of sides on each face and *s* is the side length. Write a function which takes parameters representing *f*, *n* and *s* and calculates and returns the surface area. Include a suitable documentation string for this function. `[4 marks]`

**3.** The Volume of a Platonic Solid is given by:

$$V = \frac{A s}{6 \tan\left(\frac{\pi}{n}\right)} \sqrt{\frac{1 - \cos\theta}{1 + \cos\theta}}$$

where *A* is the surface area, *n* is the number of sides on each face, *s* is the side length and *θ* is the angle (in radians) at each vertex. Write a function which takes parameters representing *A*, *n*, *s* and *θ*, and then calculates and returns the volume. Include a suitable documentation string for this function. `[5 marks]`

**4.** Write code which repeatedly calculates the Surface Area and Volume of Platonic Solids using the functions from parts (ii) and (iii) and the necessary inputs from the user, until the user chooses to quit. `[5 marks]`

### Question 1.b

**[2 Marks]**

Generate the Python documentation for the functions in HTML format.

### Answer 1.b

```python
# Part (a)(i) 1 mark
from math import pi, sqrt, tan, cos

# Part (a)(ii) 4 marks
def calc_surface_area(f, n, s):
    """
    Calculate the Surface Area of a Platonic Solid

    f - the number of faces
    n - the number of sides on each face
    s - the side length

    Returns the surface area
    """
    return f * n * s ** 2 / (4 * tan(pi / n))

# Part (a)(iii) 5 marks
def calc_volume(A, n, s, t):
    """
    Calculate the Volume of a Platonic Solid

    A - the surface area
    n - the number of sides
    s - the side length
    t - the angle in radians at each vertex
    """
    # convert the angle to radians
    return (A * s) / (6 * tan(pi/n)) * sqrt((1 - cos(t))/(1 + cos(t)))

# Part (a)(iv) 5 marks
if __name__ == "__main__":
    while True:
        # Input the number of faces f
        number_faces = int(input("Enter the number of faces: "))
        # Input number of sides n
        number_sides = int(input("Enter the number of sides: "))
        # Input side length s
        side_length = float(input("Enter the side length: "))
        # Input the angle between each vertex
        angle = float(input("Enter the angle in radians between each vertex: "))
        # calculate and store the surface area
        surface_area = calc_surface_area(number_faces, number_sides, side_length)
        # display the surface area
        print(f"Surface Area: {surface_area:.1f}")
        # calculate and display the volume
        print(f"Volume: {calc_volume(surface_area, number_sides, side_length, angle):.1f}")
        # ask if the user wants to do another calculation
        choice = input("\nDo another calculation (y/n)? ")
        if choice.lower() == "n":
            break  # terminate the loop
```

> [!NOTE]
> Reproduces Figure 1-2 (150.0 / 51.7 and 173.2 / 44.7). The comment "convert the angle to radians" is left over: nothing is converted, because the input is already in radians. The loop also carries on for any answer except `n`.

The official solutions leave this blank. Run pydoc on the module, which writes `q1_platonic_solids.html` (Figure 1-3):

```powershell
python -m pydoc -w q1_platonic_solids
```

### Question 1.c

**[3 Marks]**

In a separate file, write PyTest unit tests for the function in part (a)(ii), as follows:

| Shape       | Number of Faces *f* | Number of Sides per Face *n* | Side Length *s* | Surface Area *A* |
|-------------|---------------------|------------------------------|-----------------|------------------|
| Cube        | 6                   | 4                            | 5               | 150.00           |
| Tetrahedron | 4                   | 3                            | 10              | 173.21           |

As well as importing the function from part (a)(ii), you'll also need to import the `approx` function from pytest.

**Upload to Moodle:**

- The Python file containing the program from part (a), including the functions from parts (a)(ii) and (a)(iii) and the code from parts (a)(i) and (a)(iv)
- The html file containing the documentation from part (b)
- The Python file containing the PyTest unit tests from part (c)

**Sample Output**

Figure 1-2: Sample Output from Part (a)(iv)

```text
Enter the number of faces: 6
Enter the number of sides: 4
Enter the side length: 5
Enter the angle in radians between each vertex: 0.785
Surface Area: 150.0
Volume: 51.7

Do another calculation (y/n)? y
Enter the number of faces: 4
Enter the number of sides: 3
Enter the side length: 10
Enter the angle in radians between each vertex: 0.524
Surface Area: 173.2
Volume: 44.7

Do another calculation (y/n)? n
```

> [!NOTE]
> The formula is right if *θ* is the **dihedral angle**, the angle between two faces that meet at an edge. Then a cube (θ = π/2 ≈ 1.571) gives 125, which is 5³, and the tetrahedron (θ ≈ 1.231) gives 117.85. The sample inputs 0.785 and 0.524 aren't those angles, so 51.7 and 44.7 aren't the true volumes, but they are what the formula gives for those inputs, which is all the question checks.

**Sample Documentation**

Figure 1-3: Sample Documentation from Part (b)

**`calc_surface_area(f, n, s)`**

Calculate the Surface Area of a Platonic Solid

| Parameter | Description                  |
|-----------|------------------------------|
| `f`       | number of faces              |
| `n`       | number of sides on each face |
| `s`       | side length                  |

Returns the surface area

**`calc_volume(A, n, s, t)`**

Calculate the Volume of a Platonic Solid

| Parameter | Description                     |
|-----------|---------------------------------|
| `A`       | surface area                    |
| `n`       | number of sides                 |
| `s`       | side length                     |
| `t`       | angle in radians at each vertex |

### Answer 1.c

```python
from pytest import approx
from q1_platonic_solids import calc_surface_area, calc_inradius

def test_calc_surface_area():
    assert calc_surface_area(6,4,5) == approx(150, 0.01)
    assert calc_surface_area(4,3,10) == approx(173.21, 0.01)
```

> [!NOTE]
> **Correction:** there's no `calc_inradius` function, so this import fails and no test runs. Import `calc_surface_area` only. Also, `approx(150, 0.01)` is a *relative* tolerance of 1%, so 148.6 would pass; `approx(150.00, abs=0.005)` checks the two decimal places in the table.

## Question 2

**[Total Marks: 20]**

For this question, you may import any feature from Python's `random` module, but you may not import any other libraries, modules or features.

### Question 2.a

The Birthday Paradox concerns the probability that, in a set of *n* randomly chosen people, some pair of them will have the same birthday. 50% probability is reached with as few as 23 people.

Write a Python program which simulates the Birthday Paradox, as follows:

**1.** Import the `randint` method from the `random` module. Initialise to zero a variable to count the number of simulations with a duplicate birthday. `[1 mark]`

**2.** Input the number of simulations required, and the number of people in the simulation. `[1 mark]`

**3.** For each simulation: `[8 marks]`

- Generate a list of random birthdays (one for each person in the simulation) by randomly generating numbers between 1 and 366 and inserting them into the list; each number represents a day in the year.
- Create a set containing the unique elements of the list.
- If the length of the set is less than the number of people, then there is a duplicate birthday, so increase the variable from part (a)(i).

**4.** Calculate and display the percentage of simulations with a duplicate birthday, to 1 decimal place. `[2 marks]`

### Answer 2.a

```python
# Part (i) 1 mark
from random import randint
num_duplicates = 0

# Part (ii) 1 mark
num_simulations = int(input("How many simulations? "))
num_people = int(input("How many people? "))

# Part (iii) 8 marks
# start the simulations
for i in range(num_simulations):
    # Randomly generate birthdays as numbers between 1 and 366
    # Start with an empty list
    birthdays = []
    # randomly generate 23 birthdays and add them to the list
    for j in range(num_people):
        birthdays.append(randint(1,366))
    # create a set of the unique elements of the list
    unique_values = set(birthdays)
    # check if the two data structures have different lengths
    if len(unique_values) < num_people:
        num_duplicates += 1

# Part (iv) 2 marks
# print the results
print(f"Percentage of simulations with a duplicate: {num_duplicates/num_simulations:.1%}")
```

> [!NOTE]
> Correct. Over 20,000 runs with 23 people it gives about 50.6%, the expected figure with 366 possible days. The comment says "23 birthdays" but the loop rightly uses `num_people`.

### Question 2.b

A lottery draw involves randomly selecting five distinct numbers in the range 1-50. Write a Python program which:

**1.** Simulates drawing five distinct numbers from 1-50 and stores them in a list `numbers`. `[2 marks]`

**2.** Inputs five numbers from the user as a single input, and then displays `[6 marks]`

- The list of numbers from part (b)(i), sorted in increasing order.
- How many numbers the user matched from the `numbers` list.

**Upload to Moodle:**

- The Python file containing the program for part (a)
- The Python file containing the program for part (b)

**Sample Outputs**

Figure 2-1: Sample Output from Part (a)

```text
How many simulations? 1000

How many people? 23
Percentage of simulations with a duplicate birthday: 51.8%
```

Figure 2-2: Sample Output from Part (b)

```text
Enter 5 numbers, separated by spaces: 7 23 28 36 49
Lottery Numbers: [13, 28, 42, 45, 49]
You matched: 2 numbers
```

### Answer 2.b

```python
# Part (i) 2 marks
from random import sample
# Simulate drawing five distinct numbers from 1-50
numbers = sample(range(1,51),5)

# Part (ii) 6 marks
# Input five numbers from the user as a single input
user_input = input("Enter 5 numbers, separated by spaces: ")
# convert to a list of numbers
users_numbers = [ int(value) for value in user_input.split() ]
# determine how many numbers the user matched
matches = 0
for number in users_numbers:
    if number in numbers:
        matches += 1
# display the lottery numbers, sorted in order
print("Lottery Numbers:", sorted(numbers))
# display how many numbers the user matched
print("You matched:", matches, "numbers")
```

> [!NOTE]
> Correct. If the user types the same number twice, it's counted twice; `len(set(numbers) & set(users_numbers))` counts each once.

## Question 3

**[Total Marks: 20]**

The file `TOP500_2021.csv` is available to download from Moodle. It is a comma-separated-values file containing information on Supercomputers. Here is an excerpt:

Figure 3-1: Excerpt of the TOP500_2021.csv file

| Name         | Year | Area     | Total Cores | Rmax [TFlop/s] |
|--------------|------|----------|-------------|----------------|
| Endeavor     | 2011 | Industry | 31524       | 1653.92        |
|              | 2013 | Vendor   | 62944       | 1587           |
| HPC2         | 2014 | Industry | 72000       | 3188           |
| Mistral      | 2015 | Research | 99072       | 3010.68        |
| DGX Saturn V | 2016 | Vendor   | 60512       | 3307           |

It contains 5 columns, as follows:

| Column      | Meaning                                                                      |
|-------------|------------------------------------------------------------------------------|
| Name        | The name of the Supercomputer (blank in some cases)                          |
| Year        | The year the Supercomputer was installed                                     |
| Area        | The application area for the Supercomputer (e.g. Industry, Vendor, Research) |
| Total Cores | The number of processors contained in the Supercomputer                      |
| Rmax        | The maximum performance achieved, in Tflops per second                       |

Write a Python program to visualise the data, as follows:

**1.** Import `matplotlib.pyplot` as `plt`. You may not import any other libraries, modules or features. `[1 mark]`

**2.** Open the file for reading; use exception handling to deal with the situation where the file cannot be found. `[2 marks]`

**3.** Create one or more data structures (lists and/or dictionaries) to store the data from the file. The program will need to create visualisations based on: `[2 marks]`

- The frequencies of the Year values, i.e. how many in each Year (dictionary)
- The frequencies of the Area values, i.e. how many in each Area (dictionary)
- The Total Cores values and the Rmax values (lists)

**4.** Read in the first line of the file containing the column headings. For the other lines in the file: `[5 marks]`

- Split the line into 5 components and assign to 5 variables; use exception handling to deal with the situation where the line is not in the correct format to split.
- Update the corresponding data structures, converting as required; use exception handling to deal with the situation where a value is not in the correct format to convert.

**5.** Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 3 plots in a vertical column, with dimensions 6" x 20". `[1 mark]`

**6.** Create the following visualisations, with appropriate titles and labels and display them in the same figure: `[9 marks]`

- A bar chart of the number of Supercomputers installed each Year (frequencies).
- A pie chart of the percentage frequency of each Area.
- A scatter plot of the Rmax values versus the Total Cores values.

Upload to Moodle the Python Program file for this question, containing all parts from (i) to (vi).

**Sample Output**

Figure 3-2: Sample Output from Part (vi). Don't be concerned if the Year labels on the y-axis are not in order.

![Figure 3-2: Sample output from Part (vi)](images/scrp09001-29426-2021-2022-exam-m-d928527/p07-1.png)

> [!NOTE]
> The module's copy of the file is `top500_2021.csv` (385 supercomputers, all lines convert).

## Answer 3

```python
# Part (i) - 1 mark
import matplotlib.pyplot as plt

# Part (ii) - 2 marks
try:
    # open the data file
    with open("TOP500_202106.csv") as datafile:
        # Part (iii) - 2 marks
        # create empty lists
        years_list = []
        segments_list = []
        total_cores_list = []
        rmax_list = []

        # Part (iv) - 5 marks
        # read in the first line containing the headings
        headings = datafile.readline()
        # for each other line of the file
        for line in datafile:
            # try to split the line into the components
            try:
                name, year, segment, total_cores, rmax = line.strip().split(",")
                years_list.append(year)
                segments_list.append(segment)
                try:
                    total_cores_list.append(int(total_cores))
                except ValueError:
                    print(line)
                    print("Unable to convert Total Cores value:", total_cores)
                try:
                    rmax_list.append(float(rmax))
                except ValueError:
                    print("Unable to convert Rmax value:", rmax)
            except ValueError:
                print("Incorrect format for line:", line)

    # visualisations
    # Part (v) 1 mark
    # create a figure and an axis object
    fig, ax = plt.subplots(3,1)
    fig.set_size_inches(5,15)

    # Part (vi) - 9 marks
    # Scatter plot - 2 marks
    ax[0].set_title("Scatter plot of Rmax vs Total Cores")
    ax[0].set_xlabel("Total Cores")
    ax[0].set_ylabel("Rmax")
    ax[0].scatter(total_cores_list, rmax_list, marker=".")

    # Pie chart - 3 marks
    ax[1].set_title("Pie Chart of Segments")
    unique_segments = list(set(segments_list))
    segment_freqs_dict = { segment:segments_list.count(segment) for segment in unique_segments }
    ax[1].pie(segment_freqs_dict.values(),labels=segment_freqs_dict.keys(),autopct="%.0f%%")

    # Bar chart - 4 marks
    ax[2].set_title("Bar Chart of Installation by Year")
    unique_years = sorted(list(set(years_list)))
    year_freqs_dict = { year:years_list.count(year) for year in unique_years }
    ax[2].set_xlabel("Number of Supercomputers")
    ax[2].set_ylabel("Year")
    # Set the y position for the bars
    ypos = list(range(len(unique_years)))
    # set the y ticks
    ax[2].set_yticks(ypos)
    # Set the y-labels
    ax[2].set_yticklabels(year_freqs_dict.keys())
    # Draw the bar chart
    ax[2].barh(ypos, year_freqs_dict.values())
    plt.show()
except FileNotFoundError:
    print("Unable to open the file Top500_202106.csv")
```

> [!NOTE]
> **Corrections:**
>
> - The file on Moodle is `top500_2021.csv`, not `TOP500_202106.csv`.
> - The paper asks for 6" x 20": `fig.set_size_inches(6, 20)`, or `plt.subplots(3, 1, figsize=(6, 20))`.
> - The paper asks for **dictionaries** of Year and Area frequencies, built as each line is read (`years[year] = years.get(year, 0) + 1`). This builds lists and counts them afterwards with `list.count()`, which goes through the whole list once per distinct value.
> - If only one of Total Cores and Rmax converts, the two lists end up different lengths and `scatter()` fails. Convert both, then append both. And `print(line)` is a debugging leftover.
>
> With the module's file, every line converts: Industry 234, Research 55, Academic 53, Government 24, Others 12, Vendor 7; most installed in 2019 (119) and 2018 (117).

## Question 4

**[Total Marks: 20]**

For the programs in this question you may only import Python's `re` (regular expression) module. You may not import any other libraries, modules or features.

### Question 4.a

**[6 Marks]**

An Eircode consists of 3 characters followed by a space, followed by four characters. The first 3 characters start with an uppercase letter and then have two digits; the other four characters are a combination of uppercase letters and digits, e.g. `D12␣AF30` (`␣` indicates a space).

Write a Python program which repeatedly inputs values and uses a regular expression to determine and display whether or not it is a valid Eircode.

### Answer 4.a

```python
import re                                                       # 0.5
while True:                                                     # 0.5
    # input the Eircode
    eircode = input("Enter the Eircode or q to quit: ")         # 0.5
    if eircode == "q":                                          # 0.5
        break
    # compare the regex to the string
    match = re.fullmatch("[A-Z][0-9]{2} [A-Z0-9]{4}", eircode)  # 2 marks
    # check if there's a match
    if match:  # match object not None                          # 0.5
        print("Valid Eircode")                                  # 0.5
    else:                                                       # 0.5
        print("Not a valid Eircode")                            # 0.5
```

### Question 4.b

**[6 Marks]**

The file `property_prices.txt` is available to download from Moodle. It contains information on property prices. Each line of the file contains the following:

```text
County␣Eircode␣Price␣Address
e.g.  Westmeath␣N91 Y7D6␣167000␣94 Greenpark Meadows, Mullingar
```

Write a Python program which uses a regular expression and a dictionary to determine the property with the highest price and display its Eircode as follows:

- Create an empty dictionary to store each Eircode and the associated Price
- Open the `property_prices.txt` file
- For each line of the file:
  - Use a single regular expression to find the Eircode and its associated Price in the line, and capture both of these values separately.
  - Insert the Eircode and the Price into the dictionary.
- Determine and display the Eircode with the highest price.

### Answer 4.b

```python
import re                                                       # 0.5
properties = {}                                                 # 0.5
# Open the file
with open("property_prices.txt") as prices_file:                # 0.5
    # for each line of the file
    for line in prices_file:                                    # 0.5
        # Use a regular expression to search for the Eircode and the Price,
        # and capture each of them separately.
        result = re.search(r"([A-Z][0-9]{2} [A-Z0-9]{4}) (\d+)", line)   # 2
        properties[result.group(1)] = float(result.group(2))    # 1
    # Determine and display the eircode with the highest price.
    print("Eircode with Highest Price:", max(properties, key=properties.get))  # 1
```

### Question 4.c

**[8 Marks]**

Write a Python program which uses a regular expression and a dictionary to determine and display the County with the highest number of properties in the file:

- Open the `property_prices.txt` file
- Read in the entire contents of the file
- Use a regular expression to find every County in the contents and capture them; this returns a list of the Counties.
- Determine the frequency of each County in the list and assign the County and its frequency to a dictionary
- Display the County associated with the highest frequency.

> [!WARNING]
> The module's `property_prices.txt` puts the address *before* the Eircode, not after the price: `Dublin 5 Braemor Drive Churchtown Co.Dublin D14 NX40 343000`. Write the pattern for the file you have.

**Upload to Moodle:**

- The Python file containing the program for part (a)
- The Python file containing the program for part (b)
- The Python file containing the program for part (c)

**Sample Outputs**

Figure 4-1: Sample Output from Part (a)

```text
Enter the Eircode or q to quit: D02 AF30
Valid Eircode
Enter the Eircode or q to quit: A65 4E2F
Valid Eircode
Enter the Eircode or q to quit: DN2 F854
Not a valid Eircode
Enter the Eircode or q to quit: NHY1 D08
Not a valid Eircode
Enter the Eircode or q to quit: L19 9HE
Not a valid Eircode
Enter the Eircode or q to quit: q
```

Figure 4-2: Sample Output from Part (b)

```text
Eircode with Highest Price: D04 Y5N5
```

Figure 4-3: Sample Output from Part (c)

```text
County with most properties:  Dublin
```

### Answer 4.c

```python
import re                                                       # 0.5
# Create an empty dictionary to store the counties and their frequencies
frequencies = {}                                                # 0.5
# Open the file
with open("property_prices.txt") as prices_file:                # 0.5
    # read in the entire contents of the file
    contents = prices_file.read()                               # 0.5
    # Use a regular expression to find every County and capture it
    counties = re.findall(r"([A-Z][a-z]+) .* [A-Z][0-9]{2} [A-Z0-9]{4} \d+", contents)  # 2
# for each county in the list
for county in counties:                                         # 0.5
    # if the county is not in the dictionary
    if county not in frequencies:                               # 0.5
        # insert it into the dictionary with a count of 1
        frequencies[county] = 1                                 # 0.5
    # otherwise it's already in the dictionary
    else:                                                       # 0.5
        # add 1 to its count
        frequencies[county] += 1                                # 0.5
# display the county with the most properties
print("County with most properties: ", max(frequencies, key=frequencies.get))  # 1.5
```

> [!NOTE]
> All three give the paper's answers with the module's file: `D04 Y5N5` (700,000) and Dublin (13 of 29 properties).
>
> - These patterns fit the file (address before the Eircode), not the paper's own example line.
> - In 4(b) there's no `if result:`, so a line without a match crashes; prices are whole numbers, so `int()`.
> - In 4(c), `.*` only works because `.` doesn't match a newline, so it can't run on into the next line. `^([A-Z][a-z]+) ` with `re.MULTILINE` says what's meant: the first word of each line.
