# SFTW07011-17640 Software Development for Cloud 3: Winter Examinations 2023/2024

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|-----------------------------|--------------------|-----------------------------------|
|                  | [![md] Solution][s-link]    |                    |                                   |
| **Modification** | Jul 10, 2024 - 12:08        |                    |                                   |
|                  |                             |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/BSc%20Software%20Design%20Cloud%20Comp%20Year%203/BSc%20(H)%20in%20Software%20Design%20with%20Cloud%20Computing%20Year%203%202023-2024%20Sem%201/Winter/SFTW07011-17640%20-%20Software%20Development%20for%20Cloud%203.pdf>
[p-link]: <../pdf/2023-2024-software-development-for-cloud-3-sftw07011-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2023-2024-software-development-for-cloud-3-sftw07011-paper.md>
[s-link]: <2023-2024-software-development-for-cloud-3-sftw07011-solution.md>

---

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks.

## Question 1 [20 Marks]

### Question 1.a [10 Marks]

The python application detailed below is single threaded and results in the output as shown in Figure 1 below.

Rewrite the application using Threads to ensure that the 2 methods run concurrently and that the resulting output is similar to that shown in Figure 2.

```python
x=0

def main():
    global x
    print()
    step()

def step():
    global x
    for i in range (1,10):
        x += 1
        time.sleep(1)

def print():
    global x
    for i in range (1,10):
        sys.stdout.write('x=:     ' + str(x) + "\n")
        time.sleep(1)

main()
```

| Figure 1                                                       | Figure 2                                                       |
|----------------------------------------------------------------|----------------------------------------------------------------|
| `x=: 0`<br>`x=: 0`<br>`x=: 0`<br>`x=: 0`<br>`x=: 0`<br>`x=: 0` | `x=: 0`<br>`x=: 1`<br>`x=: 2`<br>`x=: 4`<br>`x=: 5`<br>`x=: 6` |

### Question 1.b [10 Marks]

```python
list=[2,3]
index=0

def printNext():
    global list, index
    delay=0.1

    if (index<len(list)):
        time.sleep(delay)
        print('Element {0}={1}'.format(index, list[index]))
        delay=0.01
    else:
        print('Index Out of Bounds')
    index +=1
```

The printNext method above is not thread-safe:

#### Question 1.b.1

Explain why it is not thread-safe

#### Question 1.b.2

Show how the lock construct can be used to solve this problem and <ins>briefly</ins> explain how it works in this case

## Question 2 [20 Marks]

### Question 2.a [10 Marks]

```python
def main():
    value = int(input('Enter a number: '))
    fn=pDoubleDigit
    print("Is it Double Digit Number : {0}".format(fn(value)))
    fn = pIsOdd
    print("Is it an Odd Number : {0}".format(fn(value)))

pDoubleDigit   = ….

pIsOdd  = ……
```

Complete the lambda functions that take an integer parameter and return a boolean

- `pDoubleDigit` returns true if the parameter is between 10 and 99 inclusive
- `pIsOdd` returns true if the parameter is odd

```text
Enter a number: 89
Is it Double Digit Number: True
Is it an Odd Number : True
```

```text
Enter a number: 8
Is it Double Digit Number : False
Is it an Odd Number : False
```

### Question 2.b [10 Marks]

```python
def main():
    list1 = [10,1,11,2,3,13,4,5]
    print("The original list is : " + str(list1))
    result1 = hCount2( pDoubleDigit ,list1.copy())
    print('Count Double Digit Items =', result1)
    result2 = hCount2( pIsOdd ,list1.copy())
    print('Count Odd Items =', result2)
```

Complete a recursive Higher Order Function `hCount2` that takes 2 input parameters

1. A Lambda function like `pDoubleDigit` or `pIsOdd` which take an integer as parameter and return a boolean
2. A list of integers

The output is the sum of elements in the list that satisfy the lambda functions

```text
The original list is : [10, 1, 11, 2, 3, 13, 4, 5]
Count Double Digit Items = 3
Count Odd Items = 5
```

## Question 3 [20 Marks]

### Question 3.a [12 Marks]

You are given the following class definition:

```python
class Counter:
    def __init__(self, val):
        self.__value = val
    def  printValue(self):
        print('Value = {0}'.format( self.__value))
    def increment(self):
        self.__value += 1

    def decrement(self):
        self.__value -= 1
```

This class allows the user to freely increment and decrement an integer value without restrictions. Now we want to use the <ins>Decorator Pattern</ins> to create other types of Counters by decorating the `increment` and `decrement` methods

1. class `UpperLimit` (value not allowed to exceed 20)

   ```python
   d1=UpperLimit(Counter(20))

   d1.increment() # if attempt to exceed 20 : print a message to Console
   ```

   ```text
   UpperLimit Reached
   ```

2. class `LowerLimit` (value not allowed to go below 0)

   ```python
   d1=LowerLimit(Counter(0))

   d1.decrement()   # if attempt to decrease to -1: print a message to Console
   ```

   ```text
   LowerLimit Reached
   ```

3. Wrapped

   ```python
   d1=LowerLimit(UpperLimit(Counter(10)))
   ```

Complete the Decorator, UpperLimit and LowerLimit classes to implement the decorator pattern. A simple main method and expected output is included below.

```python
def main():
    c1=UpperLimit(Counter(19))
    c1.increment()
    c1.printValue();
    c1.increment()
    c2=LowerLimit(Counter(0))
    c2.decrement()
```

```text
Value = 19

UpperLimit Reached

LowerLimit Reached
```

**Expected Output**

### Question 3.b [8 Marks]

By means of a coding example demonstrate how python supports dynamic typing and also demonstrate the dangers associated with dynamic typing.

## Question 4 [20 Marks]

### Question 4.a [10 Marks]

```python
def main():
    value=int(input('Enter Value:' ))
    printValue(value)

@repeat_decorator
def printValue(value):
    print("Value = ", value)
```

Complete the missing python decorator that will work on any one argument function like '`printValue`'. As a result of the decorator the function will be executed twice, as demonstrated in the sample output below.

```text
Enter Value:6

Value =  6
Value =  6
```

### Question 4.b [10 Marks]

```python
class Unary():
```

Complete the class Unary by using the built-in `@staticmethod` feature to add the missing static methods `increment(x)` and `decrement(x)`

A sample client and expected output are shown below:

```python
def main():
    value=0
    print('Initial Value = {0}'.format(value))

    value = Unary.increment(value)
    value = Unary.increment(value)
    print('After Increment Twice= {0}'.format(value))

    value=Unary.decrement(value)
    print('After Decrement = {0}'.format(value))
```

```text
Initial Values = 0
After Increment Twice = 2
After Decrement = 1
```

**Expected Output**

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
