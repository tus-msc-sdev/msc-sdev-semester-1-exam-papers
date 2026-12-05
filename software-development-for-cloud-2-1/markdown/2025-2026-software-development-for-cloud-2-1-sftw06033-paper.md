# SFTW06033-32811 Software Development for Cloud 2.1: Winter Examinations 2025/2026

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Apr 20, 2026 - 10:33        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/HC%20Science%20in%20Software%20Design%20Year%202/HC%20in%20Science%20in%20Software%20Design%20Year%202%202025-2026%20Sem%201/Winter/SFTW06033-32811%20-%20Software%20Development%20for%20Cloud%202.1-d8ydGsn.pdf>
[p-link]: <../pdf/2025-2026-software-development-for-cloud-2-1-sftw06033-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-software-development-for-cloud-2-1-sftw06033-paper.md>
[s-link]: <2025-2026-software-development-for-cloud-2-1-sftw06033-solution.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

Write a python program that loops 5 times and requests the user to enter an integer each time. The sum of these numbers is then printed out as shown below.

```text
Enter Value 1: 2
Enter Value 2: 5
Enter Value 3: 1
Enter Value 4: 2
Enter Value 5: 2
Sum of 5 values=12
```

### Question 1.b [10 Marks]

```python
def main():
    val1 =  int(input('Enter Value: '))
    result = factorial(val1)
    print('Factorial {0} = {0}'.format(val1,result))

def factorial(x)

main()
```

Complete the method factorial in the example above using an iterative loop.

Note: `factorial(4)= 1 * 2 * 3 * 4 = 24`

`4! = 24`

## Question 2 [20 Marks]

### Question 2.a [10 Marks]

```text
            Welcome
  Value  [1               ]
  [ Increment ] [ Decrement ]
```

The python code needed to generate this GUI application is included in **appendix 1**.

Outline the additional code needed to add a reset button that will reset the value to a given value as shown below.

```text
            Welcome                               Welcome
  Value  [3               ]          Value  [7               ]
  [ Increment ] [ Decrement ]        [ Increment ] [ Decrement ]
  [ Reset ]  [7          ]  ---->    [ Reset ]  [7          ]
```

Notes on the pictures:

- They are screenshots of the tkinter window. In the second one, an arrow runs from the Reset button on the left to the Value box on the right: typing 7 in the box beside Reset and pressing Reset sets Value to 7.

### Question 2.b [10 Marks]

```python
def main():
    list1 = [2, 5, 2, 8, 7, 3, 2, 5]
    target = int(input('Enter Target: '))
    result = countTarget(list1, target)
    print('{0} Occurs in List {1} Times'.format(target, result))

def countTarget(listp, tar):
    return 0

main()
```

Complete the method **`countTarget(listp, tar)`** that counts how many times tar occurs in listp

`countTarget([2, 5, 2, 8, 7, 3, 2, 5], 2) = 3`

## Question 3 [20 Marks]

### Question 3.a [10 Marks]

```mermaid
classDiagram
    class Counter {
        value(int)
        Counter(int)
        int getValue()
        void setValue(int )
        void decrement()
    }
```

Notes on the diagram:

- Each method has a comment on the paper: `Counter(int)    # Constructor`, `int getValue()  # read value`, `void setValue(int )  # set value`, `void decrement() # step value down by 1`.

Write a python class Counter which has one integer attribute as shown in the UML Diagram above.

The constructor receives one integer parameter.

There are also methods to allow the client to:

- decrement the value (step down by 1)
- read the value,
- reset the value using a received parameter

### Question 3.b [10 Marks]

```python
def main():
    word = 'ballinasloe'
    target = str(input('Enter Target Letter: '))
    result = countLetter(word, target)
    print('{0} Occurs in Word: {1} '.format(target, result))

def countLetter(wordp, tar):
    return 0

main()
```

Complete the method **`countLetter(wordp, tar)`** that returns the number of times tar occurs in wordp

`countLetter("Ballinasloe", 'a') = 2`

`countLetter("Ballinasloe", 'e') = 1`

## Question 4 [20 Marks]

### Question 4.a [10 Marks]

```python
def calculate(value1, value2):
    result = value1/value2
    return result

def main():
    val1= int(input("Enter  First:"))
    val2= int(input("Enter Second:"))
    result= calculate(val1,val2)
    print('{0} divided by {1} = {2}'.format(val1,val2,result))

main()
```

The method **`calculate`** above can cause a runtime error if the second value entered is equal to zero.

Show how exception handling can be used to handle the error and print a message: **`Cannot Divide By Zero`**

### Question 4.b [10 Marks]

Complete the ***recursive*** method **`countDigits`**:

```python
def countDigits(number):
```

It takes a number a number as parameter and uses a recursive solution to count the digits as shown below:

```text
countDigits(3452)    = 4
countDigits(345298)  = 6
```

## Appendix 1

```python
from tkinter import *

window = Tk()
window.geometry("300x300")
window.title("Welcome")

def incr():
    value = int(entry2.get())
    value = value + 1
    entry2.delete(0, END)
    entry2.insert(END, value)

def decr():
    value = int(entry2.get())
    value = value - 1
    entry2.delete(0, END)
    entry2.insert(END, value)

label1 = Label(window, text="Welcome", fg="blue",bg="yellow", font=("arial", 16, "bold")) #
label1.place(x=90, y=30) # place on screen

label2 = Label(window, text="Value", fg="blue", width=10, font=("arial", 12, "bold")) #
label2.place(x=10, y=80)

entry2 = Entry(window)
entry2.insert(END, '1')
entry2.place(x=100, y=80)

button1 = Button(window, text="Increment", fg="black", font=("arial", 12, "bold"), command=incr)
button1.place(x=40, y=110)

button2 = Button(window, text="Decrement", fg="black", font=("arial", 12, "bold"), command=decr)
button2.place(x=140, y=110)

mainloop()
```

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.

1. Print in Colour
