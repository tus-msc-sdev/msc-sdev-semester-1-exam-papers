# SFTW06034-32854 Software Development for Cloud 2.2: Summer Examinations 2025/2026: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Sep 22, 2026 - 12:11           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/HC%20Science%20in%20Software%20Design%20Year%202/HC%20in%20Science%20in%20Software%20Design%20Year%202%202025-2026%20Sem%202/Summer/SFTW06034-32854%20-%20Software%20Development%20for%20Cloud%202.2-HIzPeHQ.pdf>
[p-link]: <../pdf/2025-2026-software-development-for-cloud-2-2-sftw06034-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-software-development-for-cloud-2-2-sftw06034-paper.md>
[q-link]: <2025-2026-software-development-for-cloud-2-2-sftw06034-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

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

### Answer 1.a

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


class MyStepper(Stepper):                       # MyStepper extends Stepper

    def __init__(self, val, limit):
        super().__init__(val)                   # Stepper sets the protected _value
        self.__limit = limit                    # private: name-mangled to _MyStepper__limit

    def stepUp(self, amount):
        if self._value + amount <= self.__limit:
            self._value += amount               # allowed: stays within the limit
            return True
        return False                            # would exceed __limit: no change

    def getLimit(self):
        return self.__limit

    def resetLimit(self, limit):
        self.__limit = limit


s = MyStepper(5, 10)
print(s.stepUp(4), s.getValue())    # True 9
print(s.stepUp(2), s.getValue())    # False 9
s.resetLimit(20)
print(s.stepUp(2), s.getValue(), s.getLimit())    # True 11 20
print(s.stepDown(11), s.getValue())               # True 0 (inherited method)
```

- `MyStepper(Stepper)` inherits `stepDown()` and `getValue()`; `super().__init__(val)` lets `Stepper` set `_value`.
- `_value` (one underscore) is protected by convention, so the subclass may use it; `__limit` (two underscores) is private: Python renames it `_MyStepper__limit`, so code outside the class can't reach it by accident.
- `stepUp()` checks the new value first and only changes `_value` if it stays within the limit, so a failed step leaves the value unchanged.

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

### Answer 1.b

```python
import numpy as np

def main():
    original = np.array([[3, 1, 4, 8, 6],
                         [1, 5, 9, 7, 4],
                         [8, 1, 3, 2, 3],
                         [5, 1, 8, 6, 2],
                         [2, 2, 1, 4, 3]])
    print('Original List  :')
    print(original)

    bottomRight = original[1:, 1:]              # rows from 1 on, columns from 1 on
    print('\nBottomRight =')
    print(bottomRight)

    print('\nVertical Sum=')
    print(bottomRight.sum(axis=0))              # axis=0 adds down each column

main()
```

```text
Original List  :
[[3 1 4 8 6]
 [1 5 9 7 4]
 [8 1 3 2 3]
 [5 1 8 6 2]
 [2 2 1 4 3]]

BottomRight =
[[5 9 7 4]
 [1 3 2 3]
 [1 8 6 2]
 [2 1 4 3]]

Vertical Sum=
[ 9 21 19 12]
```

- `original[1:, 1:]` is a 2-D slice: rows 1 to the end (skipping the top row) and columns 1 to the end (skipping the leftmost column). It is a **view** of the original data, not a copy.
- `sum(axis=0)` collapses the rows, giving one total per column: 5 + 1 + 1 + 2 = 9, 9 + 3 + 8 + 1 = 21, 7 + 2 + 6 + 4 = 19, 4 + 3 + 2 + 3 = 12. (`axis=1` would sum each row; no axis sums everything.)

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

### Answer 2.a

```python
class Student:

    def __init__(self, course, year):
        self._course = course
        self._yearOfStudy = year

    def incrementYear(self):
        self._yearOfStudy += 1

    def getCourse(self):
        return self._course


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


class PostGraduate(Student, Lecturer):          # multiple inheritance

    def __init__(self, course, year, topic, teachingHours, office):
        Student.__init__(self, course, year)                # _course, _yearOfStudy
        Lecturer.__init__(self, topic, teachingHours)       # _topic, _teachingHours
        self.__office = office                              # the new private attribute

    def setTeachingHours(self, hours):
        self._teachingHours = hours

    def getOffice(self):
        return self.__office

    def getYearOfStudy(self):
        return self._yearOfStudy


pg = PostGraduate('MSc Software Design', 1, 'Python', 4, 'M314')
pg.setTeachingHours(6)
pg.incrementYear()                              # inherited from Student
print(pg.getCourse(), pg.getYearOfStudy(), pg.getTopic(), pg.getHours(), pg.getOffice())
```

```text
MSc Software Design 2 Python 6 M314
```

```mermaid
classDiagram
    Student <|-- PostGraduate
    Lecturer <|-- PostGraduate
    class Student {
        #_course
        #_yearOfStudy
        +incrementYear()
        +getCourse()
    }
    class Lecturer {
        #_topic
        #_teachingHours
        +getHours()
        +getTopic()
        +setTopic(topic)
    }
    class PostGraduate {
        -__office
        +setTeachingHours(hours)
        +getOffice()
        +getYearOfStudy()
    }
```

- `class PostGraduate(Student, Lecturer)` inherits from both; the method resolution order (MRO) is PostGraduate → Student → Lecturer → object.
- The two parents' constructors take different parameters, so each is called explicitly by class name (`Student.__init__(self, ...)`, `Lecturer.__init__(self, ...)`) rather than through one `super()` call. That gives the 4 inherited attributes; `__office` is the fifth.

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

### Answer 2.b

```python
def main():
    peopleList= {'Smith':58, 'Jones':86, 'peters':78, 'Adams':44, 'Cross':25}
    lower = int(input('Enter Lower Age: '))
    upper = int(input('Enter Upper Age: '))
    printInRange(peopleList, lower,upper)       # the paper passes studentList here

def printInRange(studentL, low,high):
    print('\nList of Names')
    print('=============')
    for name, age in studentL.items():          # each name and its age
        if low <= age <= high:                  # inclusive range
            print(name)

main()
```

```text
Enter Lower Age: 28
Enter Upper Age: 80

List of Names
=============
Smith
peters
Adams
```

- `items()` gives each (name, age) pair; `low <= age <= high` is Python's chained comparison and includes both ends of the range.
- The paper's `main()` passes `studentList`, which doesn't exist (a `NameError`): the dictionary is called `peopleList`.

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

### Answer 3.a

Add `__iadd__` (for `+=`) and `__eq__` (for `==`) to the class:

```python
class Height:
    def __init__(self, f, i):
        self.feet = f
        self.inches = i

    def printHeight(self):                      # the paper's stray '€' left out
        print('{0}\'-{1}\"'.format(self.feet,self.inches))

    def __iadd__(self, other):                  # h3 += h2
        total = (self.feet + other.feet) * 12 + self.inches + other.inches
        self.feet = total // 12                 # 12 inches = 1 foot
        self.inches = total % 12
        return self                             # += must return the result

    def __eq__(self, other):                    # h1 == h2
        return self.feet * 12 + self.inches == other.feet * 12 + other.inches
```

- `__iadd__` adds the two heights in inches, then converts back: 8 ft 5 ins + 5 ft 9 ins = 101 + 69 = 170 inches = **14 ft 2 ins**, as in Figure 1. It must `return self`, because `h3 += h2` assigns the returned object back to `h3`.
- `__eq__` compares the total inches, so 5 ft 10 ins equals 4 ft 22 ins as well as another 5 ft 10 ins; it returns `True`/`False` for the `if` tests.
- The printed paper doesn't quite agree with itself: the client creates `h2 = Height(5,10)` and labels the line `8 ft 1 ins -= 5 ft 9 ins`, while Figure 1 shows 5 ft 9 ins. With the paper's client unchanged the answer prints `14'-3"` (8 ft 5 ins + 5 ft 10 ins) (the paper's own `printHeight()` would also put a `€` in front; it's left out above). Changing `h2` to `Height(5,9)`, the label to match, and the first test to compare `h1` with a 5 ft 10 ins height gives exactly Figure 1:

```python
def main():
    h1 = Height(5,10)
    h2 = Height(5,9)                            # 5 ft 9 ins, as in Figure 1
    h3 = Height(8,5)

    h3+= h2
    print('\n8 ft 5 ins += 5 ft 9 ins = ',end='')
    h3.printHeight()

    if (h1==Height(5,10)):
        print('\nBoth 5 ft 10 ins')

    if (h1==h3):
        print('\nBoth are not 5 ft 10 ins')

main()
```

```text
8 ft 5 ins += 5 ft 9 ins = 14'-2"

Both 5 ft 10 ins
```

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

### Answer 3.b

```python
def main():

    infile= open('input3.txt', "r")
    outfile = open('output3.txt', "w")
    line = infile.readline()                    # skips the heading line
    line = infile.readline()                    # skips the dashed line
    mostGoals = 0
    print(' Most Goals Scored (Home and Away) by One Player is ', file=outfile, end='')
    for line in infile:

            # A
            fields = line.split()               # any run of spaces separates fields
            if len(fields) == 3:                # ignore blank or badly formed lines
                total = int(fields[1]) + int(fields[2])     # home + away
                if total > mostGoals:
                    mostGoals = total

    print(mostGoals, file=outfile)              # finishes the line started above
    infile.close()
    outfile.close()

main()
```

```text
 Most Goals Scored (Home and Away) by One Player is 22
```

- The two `readline()` calls have already skipped the heading and dashed lines, so the `for` loop sees only player lines.
- `split()` with no argument splits on any run of whitespace, which handles the multiple spaces between the fields; `fields[1]` and `fields[2]` are the home and away goals.
- The running maximum starts at 0 (the file has at least one player). L.Jones has 10 + 12 = 22, the largest total.
- The final `print` completes the line the program started with `end=''`, and closing the files flushes `output3.txt` to disk.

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

### Answer 4.a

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


class Module:

    def __init__(self, title, topic, lecturer_name, lecturer_office):
        self._title = title
        self._topic = topic
        self._lecturer = Lecturer(lecturer_name, lecturer_office)   # has-a Lecturer

    def readTitle(self):
        return self._title

    def updateTitle(self, title):
        self._title = title

    def readTopic(self):
        return self._topic

    def readLecturerName(self):
        return self._lecturer.getName()         # delegate to the Lecturer object

    def readLecturerOffice(self):
        return self._lecturer.getOffice()

    def updateLecturerOffice(self, office):
        self._lecturer.updateOffice(office)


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

main()
```

```text
Title  = Databases2
New Title  = Advanced Databases

Topic  = Relational Databases
Lecturer Name = J.Smith

Office  = M314
New Office  = L311
```

```mermaid
classDiagram
    Module o-- Lecturer : taught by
    class Module {
        #_title
        #_topic
        #_lecturer : Lecturer
        +readTitle()
        +updateTitle(title)
        +readTopic()
        +readLecturerName()
        +readLecturerOffice()
        +updateLecturerOffice(office)
    }
    class Lecturer {
        #_lect_name
        #_office
        +getName()
        +getOffice()
        +updateOffice(office)
    }
```

- `Module` **has a** `Lecturer` (an attribute holding a `Lecturer` object) rather than **being** one, so it uses the lecturer's own methods (delegation) instead of inheriting them.
- Because the constructor receives the lecturer's name and office, `Module` creates the `Lecturer` itself. Strictly that is composition; a looser aggregation would pass an existing `Lecturer` object in (`Module(title, topic, lecturer)`), so the lecturer could exist without the module and be shared by several modules.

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

### Answer 4.b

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
        current = self.head                     # start at the first node
        while current is not None:              # walk until the end of the list
            if current.name == name:
                return current.age              # found: return its age
            current = current.next              # move to the next node
        return 0                                # not in the list
```

A test that builds the example list and calls `readAge`:

```python
# (Node and MyList as above)
lst = MyList(None)
prev = None
for n, a in [('B',33),('C',35),('D',21),('E',35),('F',44),('C',27)]:
    node = Node(n, a)
    if prev is None: lst.head = node
    else: prev.next = node
    prev = node
print(lst.readAge('B'), lst.readAge('D'), lst.readAge('X'))
```

```text
33 21 0
```

```mermaid
flowchart LR
    H(["head"]) --> B["B:33"] --> C1["C:35"] --> D["D:21"] --> E["E:35"] --> F["F:44"] --> C2["C:27"] --> N(["None"])
```

- The loop follows `next` references from `head` until it finds the name or reaches `None`, so `readAge('X')` falls through and returns 0. It is O(n): a linked list has no index to jump to.
- The example list has `C` twice (35 and 27) even though the question says names are unique; this method returns the first match, 35.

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
