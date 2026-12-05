# Loops · CodeRunner: Solution

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File     | [![md] Questions][q-link] | [![md] Solution][s-link] | [![moodle]][m-link] |
|----------|---------------------------|--------------------------|---------------------|
| **Copy** | Solution / saved review   |                          |                     |

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[py]: https://the-moodler.github.io/assets/v/latest/file-icons/p/py-16.png
[java]: https://the-moodler.github.io/assets/v/latest/file-icons/j/java-16.png
[ipynb]: https://the-moodler.github.io/assets/v/latest/file-icons/i/ipynb-16.png
[csv]: https://the-moodler.github.io/assets/v/latest/file-icons/c/csv-16.png
[txt]: https://the-moodler.github.io/assets/v/latest/file-icons/t/txt-16.png
[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[zip]: https://the-moodler.github.io/assets/v/latest/file-icons/z/zip-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png

[q-link]: <week-03-loops-coderunner-paper.md>
[s-link]: <week-03-loops-coderunner-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928426>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

### Question 1

The simplified (old) form of the Personal Public Services Number has the format 8765432A where A represents a check character (letter), used to check for an incorrect PPSN, based on a calculation involving the digits

Write a Python program which inputs a PPSN and determines whether or not it is valid, based on the check character calculation. 

A suggested approach is as follows:

_Set the alphabet  
Input ppsn  
Set total to 0  
For each digit in the ppsn  
    Multiply the digit by its weighting and add total  
Calculate the remainder after dividing by 23  
Determine the check letter in the “alphabet”  
If the check letter is equal to the actual letter in the ppsn  
    Display “PPSN x is Valid” (where x represents the input PPSN  
Otherwise  
Display “PPSN x is not valid”_

For example:

| Test                                   | Input    | Result                                                 |
|----------------------------------------|----------|--------------------------------------------------------|
| \# Valid (from Slides)                 | 2546736P | Enter the PPSN: 2546736P<br>PPSN 2546736P is valid     |
| \# Valid, leading 0                    | 0396049T | Enter the PPSN: 0396049T<br>PPSN 0396049T is valid     |
| \# Valid, W check character            | 1721617W | Enter the PPSN: 1721617W<br>PPSN 1721617W is valid     |
| \# Valid, leading 0, W check character | 0557087W | Enter the PPSN: 0557087W<br>PPSN 0557087W is valid     |
| \# Invalid                             | 8765432A | Enter the PPSN: 8765432A<br>PPSN 8765432A is not valid |
| \# Invalid                             | 9903182L | Enter the PPSN: 9903182L<br>PPSN 9903182L is not valid |

Answer:(penalty regime: 10, 20, ... %)

Ace editor not ready. Perhaps reload page?  
Falling back to raw text area.

```py
import string

PPSN_DIVISOR = 23
FIRST_WEIGHT = 8
DIGIT_COUNT = 7
PPSN_LENGTH = DIGIT_COUNT + 1


def is_well_formed_ppsn(ppsn):
    return (
        len(ppsn) == PPSN_LENGTH
        and ppsn[:DIGIT_COUNT].isdigit()
        and ppsn[DIGIT_COUNT].isalpha()
    )


def is_valid_ppsn(ppsn):
    total = 0
    weight = FIRST_WEIGHT
    for digit in ppsn[:DIGIT_COUNT]:
        total += int(digit) * weight
        weight -= 1
    remainder = total % PPSN_DIVISOR

     # Python quirk: -1 % 23 is 22, so remainder 0 wraps round to W
    position = (remainder - 1) % PPSN_DIVISOR
    check_letter = string.ascii_uppercase[position]
    return check_letter == ppsn[DIGIT_COUNT]

def main()
    ppsn = input("Enter the PPSN: ")

    if is_well_formed_ppsn(ppsn) and is_valid_ppsn(ppsn):
        print("PPSN", ppsn, "is valid")
    else:
        print("PPSN", ppsn, "is not valid")

if __name__ == "__main__":
    main()
```

### Question 2

Guess the Number is a simple guessing game. The computer “thinks” of a number, and the player has ten attempts to guess it. If the player guesses the number, s/he wins. Otherwise, the computer tells the player if the guess was too high or too low, and s/he can guess again.

Write a program to implement the game.

Important: You **_must_** use `randint()` to generate the random number for the game.

A suggested approach is as follows:  
Generate a random number between 1 and 100  
Repeat 10 times  
    Input the player’s guess  
    Increase number of guesses  
    If the guess is correct   
        Display "You win, you got it in X guesses"  
        Break from the loop  
    Otherwise if the guess is too high  
        Display "Too high"  
    Otherwise  
        Display "Too low"  
If the user fails to guess in 10 attempts  
        Display "You lose, the number was X"  

For example:

| Test                                                         | Input                                                    | Result                                                                                                                                                                                                                                                                                                                                                                                           |
|--------------------------------------------------------------|----------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| \# Player Loses<br>from random import randint, seed; seed(1) | 75<br>70<br>60<br>50<br>40<br>30<br>20<br>10<br>11<br>12 | Enter your guess: 75<br>Too high<br>Enter your guess: 70<br>Too high<br>Enter your guess: 60<br>Too high<br>Enter your guess: 50<br>Too high<br>Enter your guess: 40<br>Too high<br>Enter your guess: 30<br>Too high<br>Enter your guess: 20<br>Too high<br>Enter your guess: 10<br>Too low<br>Enter your guess: 11<br>Too low<br>Enter your guess: 12<br>Too low<br>You lose, the number was 18 |
| \# Player Wins<br>from random import randint, seed; seed(1)  | 50<br>25<br>12<br>18                                     | Enter your guess: 50<br>Too high<br>Enter your guess: 25<br>Too high<br>Enter your guess: 12<br>Too low<br>Enter your guess: 18<br>You win, you got it in 4 guesses                                                                                                                                                                                                                              |

Answer:(penalty regime: 10, 20, ... %)

### Answer 2

```py
from random import randint

MAX_GUESSES = 10

number = randint(1, 100)
guesses = 0

for _ in range(MAX_GUESSES):
    guess = int(input("Enter your guess: "))
    guesses += 1

    if guess == number:
        print("You win, you got it in", guesses, "guesses")
        break
    elif guess > number:
        print("Too high")
    else:
        print("Too low")
else:
    print("You lose, the number was", number)
```

### Question 3

A variable name can only consist of letters, numbers (digits) and the underscore character \_.

Write and test a program which inputs a variable and displays a message indicating whether or not it is valid.

One possible approach is as follows:  

```sudo
Input the variable name  
For each character in the variable name  
    If the character is not valid  
        Display "Variable name has invalid character" and display the character  
        Break from the loop  
If the loop completed (i.e. all characters were processed)  
    Display "Valid variable name"
```

For example:

| Test                                                     | Input                  | Result                                                                 |
|----------------------------------------------------------|------------------------|------------------------------------------------------------------------|
| \# Valid variable name, letter only                      | mark                   | Enter the variable name: mark<br>Valid variable name                   |
| \# Valid variable name, letters and underscores          | number\_of\_students   | Enter the variable name: number\_of\_students<br>Valid variable name   |
| \# Valid variable name, letters and numbers              | score2                 | Enter the variable name: score2<br>Valid variable name                 |
| \# Valid variable name, letters, numbers and underscores | free\_space\_3rd\_disk | Enter the variable name: free\_space\_3rd\_disk<br>Valid variable name |
| \# Invalid variable name, uses a hyphen -                | num-students           | Enter the variable name: num-students<br>Invalid character -           |
| \# Invalid variable name, uses a space                   | number of students     | Enter the variable name: number of students<br>Invalid character       |
| \# Invalid variable name, uses an ampersand &            | ways&means             | Enter the variable name: ways&means<br>Invalid character &             |

Answer:(penalty regime: 10, 20, ... %)

### Answer 3

```py
import string

VALID_CHARACTERS = string.ascii_letters + string.digits + "_"


def main():
    name = input("Enter the variable name: ")

    for character in name:
        if character not in VALID_CHARACTERS:
            print("Invalid character", character)
            break
    else:
        print("Valid variable name")

if __name__ == "__main__":
    main()
```

### Question 4

A substitution cipher is a simple encryption method which replaces each letter in the original message, called the plaintext, with another character in the enciphered (encrypted) message, called the ciphertext.

Julius Caesar is credited with a basic substitution cipher in which he shifted each letter of the alphabet along by 3 places. So **a** is enciphered as **d**, **b** is enciphered as **e**, … The letters at the end of the alphabet (**x**, **y** and **z**) wrap-around to be substituted by the first three (**a**, **b** and **c**).

| index      | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  | 11  | 12  | 13  | 14  | 15  | 16  | 17  | 18  | 19  | 20  | 21  | 22  | 23  | 24  | 25  |
|------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| plaintext  | a   | b   | c   | d   | e   | f   | g   | h   | i   | j   | k   | l   | m   | n   | o   | p   | q   | r   | s   | t   | u   | v   | w   | x   | y   | z   |
| ciphertext | d   | e   | f   | g   | h   | i   | j   | k   | l   | m   | n   | o   | p   | q   | r   | s   | t   | u   | v   | w   | x   | y   | z   | a   | b   | c   |

Write and test a Python program which implements the Atbash cipher, as follows:

- Input the plaintext from the user and convert it to lowercase
- Create a variable to store the ciphertext, which should be initialised to an empty string ""
- For each letter in the plaintext,
  - Determine its _index_ in the lowercase alphabet **ascii\_lowercase** (see below)
  - Add 3 to this index, using modulo arithmetic to deal with letters in the second half of the alphabet:  
    - new\_index = (index + 3) % 26
  - Determine the letter corresponding to the new index (use **ascii\_lowercase**)  and add this letter to the ciphertext;   
  - Any character that is not a letter should be added on to the ciphertext as it is.
- Display the ciphertext

Hint: Import the variable **ascii\_lowercase** from the module **string**. It contains the letters of the alphabet "abcdef...xyz". To identify the index of a lowercase letter, use **ascii\_lowercase.index(character)**, assuming character is a lowercase letter.  

Only use the Python features that have been included at this point in the course.

For example:

| Test                                                | Input                                                       | Result                                                                                                                                                                             |
|-----------------------------------------------------|-------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| \# Joe Bloggs                                       | Joe Bloggs                                                  | Enter a message to encipher: Joe Bloggs<br>The enciphered message is: mrh eorjjv                                                                                                   |
| \# Hello World                                      | Hello World                                                 | Enter a message to encipher: Hello World<br>The enciphered message is: khoor zruog                                                                                                 |
| \# Pangram 1: quick brown fox                       | The quick brown fox jumps over the lazy dog.                | Enter a message to encipher: The quick brown fox jumps over the lazy dog.<br>The enciphered message is: wkh txlfn eurzq ira mxpsv ryhu wkh odcb grj.                               |
| \# Pangram 2: Sphinx of black quartz, judge my vow. | Sphinx of black quartz, judge my vow.                       | Enter a message to encipher: Sphinx of black quartz, judge my vow.<br>The enciphered message is: vsklqa ri eodfn txduwc, mxgjh pb yrz.                                             |
| \# Groucho Marx 1                                   | I refuse to join any club that would have me as a member.   | Enter a message to encipher: I refuse to join any club that would have me as a member.<br>The enciphered message is: l uhixvh wr mrlq dqb foxe wkdw zrxog kdyh ph dv d phpehu.     |
| \# Groucho Marx 2                                   | I've had a perfectly wonderful evening. But this wasn't it. | Enter a message to encipher: I've had a perfectly wonderful evening. But this wasn't it.<br>The enciphered message is: l'yh kdg d shuihfwob zrqghuixo hyhqlqj. exw wklv zdvq'w lw. |

Answer:(penalty regime: 10, 20, ... %)

### Answer 4

```py
from string import ascii_lowercase

SHIFT = 3


def caesar_encipher(plain_text):
    cypher_text = ""

    for character in plain_text.lower():
        if character in ascii_lowercase:
            index = ascii_lowercase.index(character)
            cypher_index = (index + SHIFT) % len(ascii_lowercase)
            cypher_text += ascii_lowercase[cypher_index]
        else:
            cypher_text += character

    return cypher_text


def main():
    plain_text = input("Enter a message to encipher: ")
    print("The enciphered message is:", caesar_encipher(plain_text))


if __name__ == "__main__":
    main()
```

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
