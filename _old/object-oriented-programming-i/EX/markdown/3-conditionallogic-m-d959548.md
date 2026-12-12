# 3_ConditionalLogic

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 3_ConditionalLogic][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-------------------------------------|--------------------|---------------------|
| **Author**       | Sean                                |                    |                     |
| **Created**      | Sep 14, 2019 - 09:34:29             |                    |                     |
| **Modification** | Sep 14, 2019 - 09:34:29             |                    |                     |
|                  |                                     |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959548>
[o-link]: ../pdf/3-conditionallogic-m-d959548.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/3-conditionallogic-m-d959548.md>

---

1.  preAndPostDifference()

a.  declare two local variables x and y initialised to 5 and 10 respectively
b.  output the value of x preceded by “The value of x is “
c.  output the value of ++x preceded by “The value of ++x is “

i.  System.out.println(“The value of ++x is “ + ++x );

d.  output the value of x++ preceded by “The value of x++ is “

i.  System.out.println(“The value of x++ is “ + x++ );

the values output for x should be 5, 6, 6 and 7

e.  output the value of x preceded by “The value of x is “
f.
g.  do the exact same for y, except use the prefix/postfix decrement operator i.e. --
h.  the values output for y should be 10, 9, 9 and 8.

2.  booleanLogicShortCircuitOps()

a.  ask the user to enter 2 numbers, store in int variables num1 and num2 respectively
b.  code an if statement as follows:

i.  if(num1 < 0 && num2++ < 0){ /* output num2 */ }

else if(num1 > 0 && num2++ > 0)   { /* output num2 */ }
else if (num1 == 0 || num2++ == 0) { /* output num2 */ }
else if (num1 < 0 || num2++ < 0) { /* output num2 */ }

ii.  output num2
iii.  test the logic with various values and understand why num2 has the value it has

3.  booleanBitwiseOps()

a.  the logic is identical to the booleanLogicShortCircuitOps() except that the operators are NOT

the short-circuit ones i.e. use & instead of && and | instead of ||

b.  test with the same values as in booleanLogicShortCircuitOps(). Note the difference in the

value for num2 and understand why this is the case.

Page 1 of 4

4.  compareStrings()

a.  using Scanner, get in two strings from the user, namely s1 and s2. Input “Mary” for both.
b.  code the following System.out.println(“Using == returns “ + s1 == s2);

i.  the output should be “Using == returns false”

1.  what is output? why? can you fix it?

c.  code the following System.out.println(“Using equals() returns “ + s1.equals(s2));
d.  now we will use string literals and observer the difference:

i.  declare a String variable name1 and initialise it to “Sean”
ii.  declare another String variable name2 and initialise it also to “Sean”
iii.  compare them using ==

1.  what is the output? why?

e.  now we will use a String literal and a new string

i.  declare a String variable name3 and initialise it to “John”
ii.  declare a String variable name4 using new and initialise it to “John”

1.  String name4 = new String(“John”);

iii.  compare them using ==

1.  what is the output? why?

5.  admitToFilm()

a.  in main() ask the user for the certification for a film (an int) and the age of the person seeking

admittance (also an int)

b.  pass these two values down to admitToFilm() and output the boolean returned
c.  in admitToFilm() do the following:

i.  using a ternary operator check if the customer is old enough to see the film. Return

6.  ternaryOperator()

true or false depending on the result.

a.  declare a local boolean variable named isHappy and initialise it to true.
b.  using a ternary operator, initialise a String variable namely mood based on isHappy :

i.  if isHappy is true set mood to “ I am happy!” otherwise set it to “I am not happy!”

c.   ask the user for two int variables namely x and y
d.  using a ternary operator, initialise an int variable minVal to the minimum of x and y (assume

that they are not equal).

e.  output minVal.
7.  switchVowelOrConsonant()

a.  ask the user to enter a character (use sc.next().charAt(0); to retrieve the char from the

keyboard. Store the char in a variable named letter.

b.  switch on letter

i.  if it’s a vowel (uppercase or lowercase) then output the letter entered followed by the

text “ is a vowel”.

ii.  otherwise output the letter entered followed by the text “ is a consonant”.

c.  change the uppercase letter case labels to use their Unicode/ASCII values i.e. instead of case

‘A’: use case 65:

d.  move the default section to the top of the switch statement. Does it still work properly?

Page 2 of 4

8.  ifMonth()

a.  prompt the user to enter a month in the range 1..12
b.  initialise month with the users input
c.  using an if-else if-else structure, output the text for the month entered i.e. if the user entered 1
output “January”; if the value is out of range, output the erroneous value followed by the text
“ is out of range”.

d.  instead of using integer literals e.g. 1, 2, 3 etc.. use constants e.g. JAN, FEB, MAR. To do

this, declare constants: final int JAN=1, FEB=2, MAR=3;

e.  wrap the whole if statement in a try-catch block; thus, if the user enters “abc” for the month,
you will be able to cater for that. In the catch block, output “Exception caught!” and print the
stack trace.

9.  ifGrade()

a.  ask the user to enter a mark in the range 0..100
b.  using an if-else if-else structure do the following:

i.  if the grade is out of range, flag an error with the erroneous value in the message
ii.  otherwise:

1.  if the mark is 70..100 output “A”
2.  if the mark is 60..69 output “B”
3.  if the mark is 50..59 output “C”
4.  if the mark is 40..49 output “D”
5.  otherwise output “Fail”

c.  wrap the whole if statement in a try-catch block; thus, if the user enters “abc” for the month,
you will be able to cater for that. In the catch block, output “Exception caught!” and print the
stack trace.

10. switchMathOperation()

a.  initialise two local variables: answer is a double (0.0) and charOK is a boolean (true).
b.  ask the user to input two double numbers, num1 and num2 (sc.nextDouble()).
c.  ask the user to input a character; store in a variable named operation.
d.  switch on operation:

i.  if it’s a ‘+’ add num1 and num2 together and store the sum in answer
ii.  if it’s a ‘-’ subtract num2 from num1 and store the result in answer
iii.  if it’s a ‘*’ multiply num1 and num2 together and store the product in answer
iv.  if it’s a ‘/’ divide num1 by num2 and store the result in answer
v.  any other character: output “Unknown mathematical operator “ and append the char in

question to the error message and set charOK to false

e.  after the switch, if charOK is true, output the answer. Therefore, if we input an invalid

mathematical operation, no answer will be output.

Page 3 of 4

11. switchEnumType()

a.  firstly, just above the public class declare the following enum:

enum Direction{
       NORTH, SOUTH, EAST, WEST
}

b.  once that is done, do the following in the method switchEnumType():

i.  declare a Direction reference theWay and initialise it to null
ii.  prompt the user to enter a string to represent the direction (N, S, E or W)
iii.  convert the string entered to uppercase e.g. “n” goes to “N”
iv.  switch on the string variable

1.  if its “N” set theWay to Direction.NORTH and then break
2.  if its “S” set theWay to Direction.SOUTH and then break
3.  if its “E” set theWay to Direction.EAST and then break
4.  if its “W” set theWay to Direction.WEST and then break
5.  otherwise, output the string entered following by “ is not recognised”

v.  now, switch on theWay

1.  if its NORTH output “Santy…” and then break
2.  if its SOUTH output “Penguins…” and then break
3.  if its EAST output “The land of the rising sun…” and then break
4.  if its WEST output “Hollywood…” and then break

12. ifTemperature()

a.  declare a local variable temperature and initialise it to 0
b.  declare the following constants (final int): COLD is 0; MILD is 15; WARM is 20;

VERY_WARM is 25 and HOT is 30.
c.  ask the user to enter a temperature (an int)
d.  using an if-else if-else structure and the constants declared, code the following:

i.  if the temperature is <=0 output “cold”
ii.  if the temperature is between 1..14 output “a little cold but ok”
iii.  if the temperature is between 15..19 output “mild”
iv.  if the temperature is between 20..24 output “warm”
v.  if the temperature is between 25..29 output “very warm”
vi.  any temperature >30 output “hot”

e.  wrap the sc.nextInt() and the if statement in a try-catch block. In the exception handler (the

catch block) output “Exception caught” and print the stack trace.

13. switchDaysInMonth()

a.  ask the user to enter a year and store in a local variable namely year
b.  ask the user to enter a month (1..12) and store in a local variable namely month
c.  declare a local variable numDays and initialise it to 0
d.  declare constants for the months of the year e.g. final int JAN=1, FEB=2, MAR=3;
e.  switch on month:

i.  if it’s January, March, May, July, August, October or December then set numDays to

31 and then break

ii.  if its April, June, September or November then set numDays to 30 and then break
iii.  if its February we need to figure out if the year is a leap year:

1.  if year is a multiple of 400 (use % operator) OR
2.  if year is a multiple of 4 AND not a multiple of 100
3.  then it’s a leap year i.e. set numDays to 29
4.  otherwise set numDays to 28

Page 4 of 4


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
