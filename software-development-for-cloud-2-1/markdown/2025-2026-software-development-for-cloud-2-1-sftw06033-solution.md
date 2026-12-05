# SFTW06033-32811 Software Development for Cloud 2.1: Winter Examinations 2025/2026: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Apr 20, 2026 - 10:33           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/HC%20Science%20in%20Software%20Design%20Year%202/HC%20in%20Science%20in%20Software%20Design%20Year%202%202025-2026%20Sem%201/Winter/SFTW06033-32811%20-%20Software%20Development%20for%20Cloud%202.1-d8ydGsn.pdf>
[p-link]: <../pdf/2025-2026-software-development-for-cloud-2-1-sftw06033-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2025-2026-software-development-for-cloud-2-1-sftw06033-paper.md>
[q-link]: <2025-2026-software-development-for-cloud-2-1-sftw06033-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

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

### Answer 1.a

```python
def main():
    total = 0                                   # running sum
    for i in range(1, 6):                       # i = 1, 2, 3, 4, 5
        value = int(input('Enter Value {0}: '.format(i)))
        total += value
    print('Sum of 5 values={0}'.format(total))

main()
```

Sample run:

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

### Answer 1.b

```python
def main():
    val1 = int(input('Enter Value: '))
    result = factorial(val1)
    print('Factorial {0} = {1}'.format(val1, result))   # {1}, not {0}, for the result

def factorial(x):
    result = 1
    for i in range(1, x + 1):                   # multiply 1 * 2 * ... * x
        result *= i
    return result                               # factorial(0) is 1 too

main()
```

- The loop multiplies `result` by every number from 1 to `x`, so `factorial(4)` = 1 × 2 × 3 × 4 = 24.
- The paper's `print` uses `{0}` twice, which would print `Factorial 4 = 4`; the second placeholder should be `{1}` to show the result.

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

### Answer 2.a

Add a `reset()` function, a Reset button that calls it, and a second Entry box holding the value to reset to. The new lines are marked `NEW`:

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

def reset():                                    # NEW: copy the reset value into Value
    value = int(entry3.get())                   # read the number typed beside Reset
    entry2.delete(0, END)                       # clear the Value box
    entry2.insert(END, value)                   # and show the new value

label1 = Label(window, text="Welcome", fg="blue",bg="yellow", font=("arial", 16, "bold"))
label1.place(x=90, y=30)

label2 = Label(window, text="Value", fg="blue", width=10, font=("arial", 12, "bold"))
label2.place(x=10, y=80)

entry2 = Entry(window)
entry2.insert(END, '1')
entry2.place(x=100, y=80)

button1 = Button(window, text="Increment", fg="black", font=("arial", 12, "bold"), command=incr)
button1.place(x=40, y=110)

button2 = Button(window, text="Decrement", fg="black", font=("arial", 12, "bold"), command=decr)
button2.place(x=140, y=110)

# NEW: a Reset button and the box that holds the value to reset to
button3 = Button(window, text="Reset", fg="black", font=("arial", 12, "bold"), command=reset)
button3.place(x=40, y=150)

entry3 = Entry(window)
entry3.insert(END, '7')
entry3.place(x=120, y=155)

mainloop()
```

- `entry3` holds the reset value (7 in the screenshots). Pressing Reset runs `reset()`, which reads `entry3`, clears `entry2` and inserts the new value, so Value changes from 3 to 7.
- `command=reset` passes the function itself (no brackets), so it runs on each click, not once when the button is made.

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

### Answer 2.b

```python
def main():
    list1 = [2, 5, 2, 8, 7, 3, 2, 5]
    target = int(input('Enter Target: '))
    result = countTarget(list1, target)
    print('{0} Occurs in List {1} Times'.format(target, result))

def countTarget(listp, tar):
    count = 0
    for item in listp:                          # look at every element
        if item == tar:
            count += 1
    return count                                # same as listp.count(tar)

main()
```

```text
Enter Target: 2
2 Occurs in List 3 Times
```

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

### Answer 3.a

```python
class Counter:
    def __init__(self, value):                  # Counter(int): the constructor
        self.__value = value                    # the one integer attribute (private)

    def getValue(self):                         # read the value
        return self.__value

    def setValue(self, value):                  # reset the value to the parameter
        self.__value = value

    def decrement(self):                        # step the value down by 1
        self.__value -= 1


c = Counter(5)
c.decrement()
print(c.getValue())     # 4
c.setValue(10)
print(c.getValue())     # 10
```

- Python has no `int`/`void` declarations: the UML types become a plain parameter and a method with or without `return`.
- The double underscore makes `__value` private (name-mangled), matching the UML's single attribute.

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

### Answer 3.b

```python
def main():
    word = 'ballinasloe'
    target = str(input('Enter Target Letter: '))
    result = countLetter(word, target)
    print('{0} Occurs in Word: {1} '.format(target, result))

def countLetter(wordp, tar):
    count = 0
    for letter in wordp.lower():                # lower() so 'B' and 'b' both count
        if letter == tar.lower():
            count += 1
    return count

main()
```

`countLetter("Ballinasloe", 'a')` returns 2 and `countLetter("Ballinasloe", 'e')` returns 1. Using `lower()` means the capital B in "Ballinasloe" is still counted if the target is `b`. (`wordp.lower().count(tar.lower())` does the same in one line.)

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

### Answer 4.a

```python
def calculate(value1, value2):
    result = value1/value2
    return result

def main():
    val1 = int(input("Enter  First:"))
    val2 = int(input("Enter Second:"))
    try:
        result = calculate(val1, val2)          # may raise ZeroDivisionError
        print('{0} divided by {1} = {2}'.format(val1, val2, result))
    except ZeroDivisionError:
        print('Cannot Divide By Zero')

main()
```

```text
Enter  First:7
Enter Second:0
Cannot Divide By Zero
```

The call that can fail goes in the `try` block; if `value1/value2` raises `ZeroDivisionError`, Python jumps to the matching `except` block, prints the message, and the program ends normally instead of crashing with a traceback.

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

### Answer 4.b

```python
def countDigits(number):
    number = abs(number)                        # ignore a minus sign
    if number < 10:                             # base case: a single digit
        return 1
    return 1 + countDigits(number // 10)        # drop the last digit and recurse

print(countDigits(3452), countDigits(345298), countDigits(0), countDigits(-77))   # 4 6 1 2
```

- **Base case:** a number below 10 has one digit.
- **Recursive case:** `number // 10` removes the last digit (3452 → 345), so `countDigits(3452)` = 1 + `countDigits(345)` = 1 + 1 + `countDigits(34)` = 1 + 1 + 1 + `countDigits(3)` = 4.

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
