# SFTW06034-32854 Software Development for Cloud 2.2: Summer Examinations 2025/2026

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Sep 22, 2026 - 12:11        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/HC%20Science%20in%20Software%20Design%20Year%202/HC%20in%20Science%20in%20Software%20Design%20Year%202%202025-2026%20Sem%202/Summer/SFTW06034-32854%20-%20Software%20Development%20for%20Cloud%202.2-HIzPeHQ.pdf>
[p-link]: <../pdf/2025-2026-software-development-for-cloud-2-2-sftw06034-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-software-development-for-cloud-2-2-sftw06034-paper.md>
[s-link]: <2025-2026-software-development-for-cloud-2-2-sftw06034-solution.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

Given the following class Stepper which allows a client to read an integer attribute '**`_value`**' and to step it down by a given amount, as long as the protected '**`_value`**' attribute does not become negative.

```python
class Stepper:

    def __init__(self,val):
        self._value = val

    def stepDown(self, amount):
        if (amount <= self._value):
            self._value -= amount
            return True
        else:
            return False

    def getValue(self):
        return self._value
```

Write a python class MyStepper which extends Stepper by:

- Adding a private attribute '**`__limit`**' which represents the upper limit the '**`_value`**' attribute is allowed to reach
- A constructor that receives two integers to initialize the 2 attributes
- A method '**`stepUp(int)`**' that will step up the **`_value`** by the specified amount and return True (as long as the value does not exceed **`__limit`**).

  However, if as a result of the **`stepUp`** the **`_value`** would exceed **`__limit`** then False will be returned
- A method **`getLimit()`** that returns the **`__limit`**
- A method **`resetLimit(int)`** that resets the **`__limit`** attribute

### Question 1.b [10 Marks]

Write a python program that creates a 2D numpy array with the following data

|     |     |     |     |     |
|-----|-----|-----|-----|-----|
| 3   | 1   | 4   | 8   | 6   |
| 1   | 5   | 9   | 7   | 4   |
| 8   | 1   | 3   | 2   | 3   |
| 5   | 1   | 8   | 6   | 2   |
| 2   | 2   | 1   | 4   | 3   |

The program should then create a new numpy array by taking a 2-D slice that excludes the top row and Leftmost column as shown below.

|     |       |       |       |       |
|-----|-------|-------|-------|-------|
| 3   | 1     | 4     | 8     | 6     |
| 1   | **5** | **9** | **7** | **4** |
| 8   | **1** | **3** | **2** | **3** |
| 5   | **1** | **8** | **6** | **2** |
| 2   | **2** | **1** | **4** | **3** |

Notes on the table:

- On the paper, a red box marks the slice; it's shown here in bold.

Your program should print the original array and the 2-D slice.
Finally, use the statistically method **`sum`** on this new sliced numpy array to get the sum of each column. The expected output is shown below.

```text
 Original List  :
 [[3 1 4 8 6]
 [1 5 9 7 4]
 [8 1 3 2 3]
 [5 1 8 6 2]
 [2 2 1 4 3]]

 BottomRight =
 [[5   9   7   4]
  [1   3   2   3]
  [1   8   6   2]
  [2   1   4   3]]

Vertical Sum=
 [ 9  21  19  12]
```

**Expected Output**

## Question 2 [20 Marks]

### Question 2.a [10 Marks]

```python
class Student:

    def __init__(self, course, year):
        self._course = course
        self._yearOfStudy = year

    def incrementYear(self):
        self._yearOfStudy += 1

    def getCourse(self):
        return self._course
```

```python
class Lecturer:

    def __init__(self, topic, teachingHours):
        self._topic = topic
        self._teachingHours = teachingHours

    def getHours(self):
        return self._teachingHours

    def getTopic(self):
        return self._topic

    def setTopic(self, topic):
        self._topic = topic
```

Write a python class **`PostGraduate`** which uses **Multiple Inheritance** to extend both Student and Lecturer classes to create a new class that consist of 4 inherited attributes and adds a new private attribute **`__office`** (the allocated office number).

It should also contain the following additional methods:

- A constructor that receives five parameters to initialize the 5 attributes
- A method **`setTeachingHours(int)`** that sets `_teachingHours` to a new value
- A method **`getOffice()`** that will return the value of the '`__office`'
- A method **`getYearOfStudy()`** that will return the value of the '`_yearOfStudy`'

**Note:** All attributes in the Student and Lecturer classes are protected.

### Question 2.b [10 Marks]

```python
def main():
    peopleList= {'Smith':58, 'Jones':86, 'peters':78, 'Adams':44, 'Cross':25}
    lower = int(input('Enter Lower Age: '))
    upper = int(input('Enter Upper Age: '))
    printInRange(studentList, lower,upper)

def printInRange(studentL, low,high):
    print('\nList of Names')
    print('=============')

main()
```

Complete the method **`printInRange`** which takes a dictionary (set of Names and associated ages) and two integers as parameters, as shown below. It then prints a list of the names of everyone whose age lies within the given range (inclusive).

```text
Enter Lower Age: 28
Enter Upper Age: 80

List of Names
=============
Smith
peters
Adams
```

```text
Enter Lower Age: 44
Enter Upper Age: 60

List of Names
=============
Smith
Adams
```

## Question 3 [20 Marks]

### Question 3.a [10 Marks]

```python
class Height:
    def __init__(self, f, i):
        self.feet = f
        self.inches = i

    def printHeight(self):
        print('€{0}\'-{1}\"'.format(self.feet,self.inches))
```

Given the Height class which describes a person's height in terms of feet and inches (12 inches = 1 foot).

Write operator overload methods for the operators **`+=`** and **`==`** as used in the client below. The expected output is shown in Figure 1,

```python
def main():
    h1 = Height(5,10)
    h2 = Height(5,10)
    h3 = Height(8,5)

    h3+= h2
    print('\n 8 ft 1 ins -= 5 ft 9 ins= ',end='')
    h3.printHeight()

    if (h1==h2):
        print('\nBoth 5 ft 10 ins')

    if (h1==h3):
        print('\nBoth are not 5 ft 10 ins')
```

```text
8 ft 5 ins +=     5 ft 9 ins = 14 ft  2 ins

Both 5 ft 10 ins
```

**Figure 1**

Notes on the listings:

- They are printed as they appear on the paper. The `€` in `printHeight()`, the `8 ft 1 ins -= 5 ft 9 ins` label in `main()` and the `5 ft 9 ins` in Figure 1 (`h2` is 5 ft 10 ins) don't agree with each other; Figure 1 is the output the question asks for.

### Question 3.b [10 Marks]

Complete the following python program **(from point A)** that will read in an input file **'`input3.txt`'** which records the number of goals scored by each player on a team (home and away) in the format shown.

It then writes out to a file **'`output3.txt`'** with the results shown (The Largest number of total goals scored by a single player).

Note: Can assume the input file contains at least one player's details. Also note that multiple spaces separate the player name, home_goals and away_goals data.

```python
def main():

    infile= open('input3.txt', "r")
    outfile = open('output3.txt', "w")
    line = infile.readline()
    line = infile.readline()
    mostGoals = 0
    print(' Most Goals Scored (Home and Away) by One Player is ', file=outfile, end='')
    for line in infile:

            # A

main()
```

```text
Player    Home_Goals   Away_Goals
------------------------------------------------
J.Smith      5             3
T.Shine      9             7
L.Jones      10            12
M.Marsh      7             5
L.Lennon     9             8
```

***`Input3.txt`***

```text
Most Goals Scored (Home and Away) by One Player is 22
```

***`Output3.txt`***

## Question 4 [20 Marks]

### Question 4.a [10 Marks]

Given the class Lecturer below create a new class Module that contains an Object of type Lecturer (Aggregation)

```python
class Lecturer:
    def __init__(self, name, office):
        self._lect_name = name
        self._office = office

    def getName(self):
        return self._lect_name

    def getOffice(self):
        return self._office

    def updateOffice(self, office):
        self._office = office
```

The Module class should have the following features:

- 3 attributes:
  - title of the module;
  - the topic being taught;
  - the lecturer teaching the module (**an Object of type Lecturer**)
- A constructor that takes 4 attributes: title, topic, lecturer_name, lecturer_office
- The following methods:
  - `readTitle(self):`
  - `updateTitle(self,title):`
  - `readTopic(self):`
  - `readLecturerName(self):`
  - `readLecturerOffice(self):`
  - `updateLecturerOffice(self, office):`

A sample client and associated expected output are included in **appendix 1**.

### Question 4.b [10 Marks]

Given the following **Linked List** data structure, complete the method **`readAge`** which returns the age associated with a given name in the list (assume each name occurs only once in the list).

```python
class Node:
    def __init__(self,name, age):
        self.name = name
        self.age = age
        self.next = None

    def printNode(self):
        return '[' + self.name + ':' + str(self.age) + ']-->'


class MyList:

    def __init__(self,list):
        self.head = None


    def readAge(self,name):
        :
```

Example

Head → [ B:33 ] → [C:35] → [ D:21 ] → [E:35] → [ F:44 ] → [C:27] → None

```text
readAge('B') = 33
readAge('D') = 21
readAge('X') = 0      # return 0 if not in the list
```

## Appendix 1

```python
def main():

    module1 = Module('Databases2', 'Relational Databases', 'J.Smith', 'M314')
    print("Title  = {0}".format(module1.readTitle()))
    module1.updateTitle('Advanced Databases')
    print("New Title  = {0}".format(module1.readTitle()))
    print("\nTopic  = {0}".format(module1.readTopic()))
    print("Lecturer Name = {0}".format(module1.readLecturerName()))
    print("\nOffice  = {0}".format(module1.readLecturerOffice()))
    module1.updateLecturerOffice('L311')
    print("New Office  = {0}".format(module1.readLecturerOffice()))
```

Client

```text
Title  = Databases2
New Title  = Advanced Databases

Topic  = Relational Databases
Lecturer Name = J.Smith

Office  = M314
New Office  = L311
```

Expected Output

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

Requirements for this paper:

1. Print in Colour
