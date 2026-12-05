# SFTW07011-17640 Software Development for Cloud 3: Winter Examinations 2023/2024: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md)

| File             | [![pdf] Exam paper][p-link]    | [![png]][png-link] | [![url] Exam papers site][e-link] |
|------------------|--------------------------------|--------------------|-----------------------------------|
|                  | [![md] Questions only][q-link] |                    |                                   |
| **Modification** | Jul 10, 2024 - 12:08           |                    |                                   |
|                  |                                |                    |                                   |

<!-- Reusable icon and file link references -->

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

[e-link]: <https://exat-tus-ie.ezproxy.tus.ie/exam_papers/Exam%20Papers/Engineering/BSc%20Software%20Design%20Cloud%20Comp%20Year%203/BSc%20(H)%20in%20Software%20Design%20with%20Cloud%20Computing%20Year%203%202023-2024%20Sem%201/Winter/SFTW07011-17640%20-%20Software%20Development%20for%20Cloud%203.pdf>
[p-link]: <../pdf/2023-2024-software-development-for-cloud-3-sftw07011-paper.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2023-2024-software-development-for-cloud-3-sftw07011-paper.md>
[q-link]: <2023-2024-software-development-for-cloud-3-sftw07011-paper.md>

---

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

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

### Answer 1.a

Run `print()` and `step()` in two threads, started together, and wait for both:

```python
import sys
import threading
import time

x=0

def main():
    global x
    t1 = threading.Thread(target=print)         # the paper's print() method, not the built-in
    t2 = threading.Thread(target=step)
    t1.start()                                  # both threads now run at the same time
    t2.start()
    t1.join()                                   # wait for both to finish
    t2.join()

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

A real run:

```text
x=:     0
x=:     1
x=:     2
x=:     4
x=:     5
x=:     6
x=:     7
x=:     8
x=:     9
```

- In the original, `main()` calls `print()` and then `step()` one after the other, so `print()` finishes all its output while `x` is still 0 (Figure 1).
- `threading.Thread(target=...)` passes the function itself (no brackets); `start()` runs it in a new thread, so the two loops now interleave and `print()` sees `x` rising (Figure 2). The exact numbers vary from run to run: both threads sleep 1 second, and which wakes first decides whether a value is shown twice or skipped (2 then 4 above).
- `join()` makes `main()` wait until both threads finish.
- The paper's method named `print` hides Python's built-in `print` for the whole module (it uses `sys.stdout.write` itself, so it still works); renaming it, e.g. `printX`, would be safer. The program also needs `import sys`, `threading` and `time`.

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

#### Answer 1.b.1

The test `if (index<len(list))`, the use of `list[index]` and the update `index +=1` are separate steps on shared global data, with a `time.sleep(delay)` in between. This **check-then-act** sequence is a critical section with no protection, so it is a race condition:

1. Thread A checks `index` (1) < 2: true, and sleeps.
2. Thread B checks `index` (still 1) < 2: true, and sleeps.
3. A prints element 1 and sets `index` to 2.
4. B wakes and uses `list[2]`: **IndexError**, or the same element is printed twice and an element is skipped, and `index +=1` itself (read, add, write) can lose updates.

Running it with three threads:

```text
Element 0=2
Element 1=3
IndexError: list index out of range
```

#### Question 1.b.2

Show how the lock construct can be used to solve this problem and <ins>briefly</ins> explain how it works in this case

#### Answer 1.b.2

```python
import threading
import time

list=[2,3]
index=0
lock = threading.Lock()                         # one lock shared by every thread

def printNext():
    global list, index
    delay=0.1

    with lock:                                  # acquire; released automatically at the end
        if (index<len(list)):
            time.sleep(delay)
            print('Element {0}={1}'.format(index, list[index]))
            delay=0.01
        else:
            print('Index Out of Bounds')
        index +=1

threads = [threading.Thread(target=printNext) for _ in range(3)]
for t in threads:
    t.start()
for t in threads:
    t.join()
```

```text
Element 0=2
Element 1=3
Index Out of Bounds
```

- One `threading.Lock` is shared by all the threads. `with lock:` acquires it before the check and releases it after `index +=1`, even if an exception is raised.
- Only one thread can hold the lock: the others block at `with lock:` until it is released. So the check, the print and the increment happen as one indivisible (atomic) step, and each thread sees the `index` left by the previous one: elements 0 and 1 once each, then `Index Out of Bounds`.
- Keep the locked region as short as possible, since it serialises the threads.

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

### Answer 2.a

```python
def main():
    value = int(input('Enter a number: '))
    fn=pDoubleDigit
    print("Is it Double Digit Number : {0}".format(fn(value)))
    fn = pIsOdd
    print("Is it an Odd Number : {0}".format(fn(value)))

pDoubleDigit = lambda x: 10 <= x <= 99          # True for 10 to 99 inclusive

pIsOdd = lambda x: x % 2 == 1                   # True when the remainder after dividing by 2 is 1

main()
```

```text
Enter a number: 89
Is it Double Digit Number : True
Is it an Odd Number : True

Enter a number: 8
Is it Double Digit Number : False
Is it an Odd Number : False
```

- A `lambda` is an anonymous one-expression function: `lambda x: expression` takes `x` and returns the expression's value, here a boolean. Assigning it to a name makes it callable like a normal function, so `fn = pDoubleDigit` then `fn(value)` works.
- `10 <= x <= 99` is a chained comparison (inclusive); `x % 2 == 1` is True for odd numbers (also for negative odd numbers in Python, since `%` takes the sign of the divisor).
- The lambdas must be assigned before `main()` is called.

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

### Answer 2.b

```python
pDoubleDigit = lambda x: 10 <= x <= 99
pIsOdd = lambda x: x % 2 == 1

def hCount2(fn, listp):
    if len(listp) == 0:                         # base case: empty list, nothing to count
        return 0
    first = listp.pop(0)                        # take the first element off the list
    if fn(first):                               # does it satisfy the lambda?
        return 1 + hCount2(fn, listp)
    return hCount2(fn, listp)                   # recurse on the rest of the list

def main():
    list1 = [10,1,11,2,3,13,4,5]
    print("The original list is : " + str(list1))
    result1 = hCount2( pDoubleDigit ,list1.copy())
    print('Count Double Digit Items =', result1)
    result2 = hCount2( pIsOdd ,list1.copy())
    print('Count Odd Items =', result2)

main()
```

```text
The original list is : [10, 1, 11, 2, 3, 13, 4, 5]
Count Double Digit Items = 3
Count Odd Items = 5
```

- `hCount2` is a **higher-order function** because it takes a function (`fn`) as a parameter.
- It is **recursive**: the base case is the empty list (count 0); otherwise it removes the first element, adds 1 if `fn` accepts it, and calls itself on the rest.
- `pop(0)` changes the list it is given, which is why `main()` passes `list1.copy()`: the original list is used again for the second count. (`hCount2(fn, listp[1:])` with slicing avoids changing the list at all.)
- The paper says "the sum of elements", but its expected output (3 and 5) is the **count** of elements that satisfy each lambda, so the function counts.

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

### Answer 3.a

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

    def getValue(self):                         # added: lets decorators read the private value
        return self.__value


class Decorator:                                # wraps any counter and forwards every call
    def __init__(self, counter):
        self._counter = counter                 # the wrapped Counter, or another Decorator

    def printValue(self):
        self._counter.printValue()

    def increment(self):
        self._counter.increment()

    def decrement(self):
        self._counter.decrement()

    def getValue(self):
        return self._counter.getValue()


class UpperLimit(Decorator):
    def increment(self):                        # decorates increment only
        if self.getValue() >= 20:
            print('UpperLimit Reached')
        else:
            super().increment()


class LowerLimit(Decorator):
    def decrement(self):                        # decorates decrement only
        if self.getValue() <= 0:
            print('LowerLimit Reached')
        else:
            super().decrement()


def main():
    c1=UpperLimit(Counter(19))
    c1.increment()
    c1.printValue();
    c1.increment()
    c2=LowerLimit(Counter(0))
    c2.decrement()

main()

d1 = LowerLimit(UpperLimit(Counter(10)))       # (iii) wrapped: both limits apply
for _ in range(11):
    d1.increment()
for _ in range(21):
    d1.decrement()
d1.printValue()
```

```text
Value = 20
UpperLimit Reached
LowerLimit Reached
UpperLimit Reached
LowerLimit Reached
Value = 0
```

```mermaid
classDiagram
    Decorator <|-- UpperLimit
    Decorator <|-- LowerLimit
    Decorator o-- Counter : wraps
    class Counter {
        -__value
        +printValue()
        +increment()
        +decrement()
        +getValue()
    }
    class Decorator {
        #_counter
        +printValue()
        +increment()
        +decrement()
        +getValue()
    }
    class UpperLimit {
        +increment()
    }
    class LowerLimit {
        +decrement()
    }
```

- **`Decorator`** holds a reference to the object it wraps and forwards every method to it, so a decorator can be used anywhere a `Counter` can.
- **`UpperLimit`** and **`LowerLimit`** override only the method they change, adding the limit check before calling the wrapped object's method (`super().increment()` forwards it). Behaviour is added by wrapping, at run time, without changing or subclassing `Counter`.
- **Wrapped (iii):** because a decorator wraps anything with the same methods, decorators stack: `LowerLimit(UpperLimit(Counter(10)))` applies both limits, so the last lines of the run above stop at 20 going up and at 0 going down.
- `Counter`'s `__value` is private and the given class has no way to read it, so a `getValue()` method is added to `Counter` (and forwarded by `Decorator`) for the limit checks.
- The paper's expected output starts `Value = 19`, but with the limit "not allowed to exceed 20" the first `increment()` takes 19 to 20 legitimately, so `printValue()` shows `Value = 20` before the second `increment()` hits the limit. Showing `Value = 19` would need the limit to stop at 19.

### Question 3.b [8 Marks]

By means of a coding example demonstrate how python supports dynamic typing and also demonstrate the dangers associated with dynamic typing.

### Answer 3.b

```python
# Dynamic typing: a variable is just a name; the type belongs to the value
x = 10
print(type(x))          # <class 'int'>
x = "ten"
print(type(x))          # <class 'str'>: the same name now holds a string
x = [1, 2, 3]
print(type(x))          # <class 'list'>

def add(a, b):          # no declared types: works for anything that supports +
    return a + b

print(add(2, 3))        # 5
print(add("2", "3"))    # 23: string concatenation, not arithmetic
print(add([1], [2]))    # [1, 2]

# The dangers: errors appear only at run time, and only on the path that runs
price = input("Price: ")                # input() always returns a str, e.g. "5"
print(price * 2)                        # 55: no error, just a silently wrong result
try:
    print(price + 1)                    # TypeError only when this line runs
except TypeError as e:
    print("TypeError:", e)

total = 0
totl = total + 5                        # a typo creates a new variable; nothing complains
print(total)                            # still 0

# Type hints + a checker (mypy) catch these before the program runs
def safe_add(a: int, b: int) -> int:
    return a + b
```

```text
<class 'int'>
<class 'str'>
<class 'list'>
5
23
[1, 2]
Price: 5
55
TypeError: can only concatenate str (not "int") to str
0
```

**How Python supports dynamic typing:** types belong to **values (objects)**, not to variables. A name can be bound to an `int`, then a `str`, then a `list`; functions take any object that supports the operations they use ("duck typing"), so `add()` works for numbers, strings and lists. Type checks happen at **run time**, when an operation is applied.

**The dangers:**

- **Errors only appear at run time**, and only on the code path that runs: `price + 1` fails with a `TypeError` that no compiler warned about; an untested branch can hide one for months.
- **Silently wrong results:** `"5" * 2` is `"55"`, not 10, and `add("2", "3")` is `"23"`: no error at all.
- **Typos create new variables** (`totl`) instead of being rejected.
- Harder tooling and refactoring in large code bases. Mitigations: type hints checked by `mypy`, unit tests, and converting input explicitly (`int(input(...))`).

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

### Answer 4.a

```python
def repeat_decorator(func):                     # receives the function being decorated
    def wrapper(arg):                           # replaces it; takes the one argument
        func(arg)                               # call the original...
        func(arg)                               # ...twice
    return wrapper                              # printValue now refers to wrapper

def main():
    value=int(input('Enter Value:' ))
    printValue(value)

@repeat_decorator
def printValue(value):
    print("Value = ", value)

main()
```

```text
Enter Value:6

Value =  6
Value =  6
```

- A decorator is a function that takes a function and returns a replacement. `@repeat_decorator` above `printValue` means `printValue = repeat_decorator(printValue)`.
- `wrapper(arg)` keeps a reference to the original `func` (a closure) and calls it twice with the same argument, so any one-argument function can be decorated.
- `repeat_decorator` must be defined before the `@repeat_decorator` line runs. (For any number of arguments the general form is `def wrapper(*args, **kwargs)`, adding `functools.wraps(func)` to keep the original's name.)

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

### Answer 4.b

```python
class Unary():

    @staticmethod
    def increment(x):                           # no self: called on the class itself
        return x + 1

    @staticmethod
    def decrement(x):
        return x - 1


def main():
    value=0
    print('Initial Value = {0}'.format(value))

    value = Unary.increment(value)
    value = Unary.increment(value)
    print('After Increment Twice= {0}'.format(value))

    value=Unary.decrement(value)
    print('After Decrement = {0}'.format(value))

main()
```

```text
Initial Value = 0
After Increment Twice= 2
After Decrement = 1
```

- `@staticmethod` makes a method that belongs to the class but receives neither the instance (`self`) nor the class, so it is called as `Unary.increment(value)` without creating an object: a utility function grouped inside the class.
- The methods return a new value (integers are immutable), and the client assigns it back to `value`.
- The paper's expected output says `Initial Values = 0`, but the client prints `Initial Value = 0`; the output above is what the client really prints.

## Exam Notices

**MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.**

The use of programmable or text storing calculators is expressly forbidden.

Please note that where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones.
