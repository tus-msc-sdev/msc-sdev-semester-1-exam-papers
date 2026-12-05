# 4_MethodsExercises

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 4_MethodsExercises][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-------------------------------------|--------------------|---------------------|
| **Author**       | skennedy                            |                    |                     |
| **Created**      | Sep 29, 2019 - 09:23:56             |                    |                     |
| **Modification** | Sep 29, 2019 - 09:23:56             |                    |                     |
|                  |                                     |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959554>
[o-link]: ../pdf/4-methodsexercises-m-d959554.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/4-methodsexercises-m-d959554.md>

---

1.  calculateSum(), calculateProduct(), calculateDifference(), calculateQuotient()

a.  in main(), get in two int values from the user, namely x and y.

b.  pass x and y down to calculateSum()

c.  in calculateSum() add x and y together and return the total back to main().

d.  in main(), output the sum. Include the values of x and y in the output (see output).

e.  in main(), invoke calculateProduct(), passing down x and y and receiving back the product of the

two; output the product in main() including the values of x and y.

f.

in main(), invoke calculateProduct(), passing down x and y and receiving back the product of the

two; output the product in main() including the values of x and y.

g.  in main(), invoke calculateDifference(), passing down x and y and receiving back the difference

of the two i.e. x-y; output the difference in main() including the values of x and y.

h.  in main(), invoke calculateQuotient(), passing down x and y and receiving back the quotient of

the two i.e. x/y; output the quotient in main() including the values of x and y.

Sample Output

Enter x : 10

Enter y : 2

The sum of 10 and 2 is 12

The product of 10 and 2 is 20

The difference of 10 and 2 is 8

The quotient of 10 and 2 is 5

2.  In main(), get in the length, width and height of a cylinder from the user (3 int values). Pass these values

to a method named calcVolume(), which calculate the volume of the cylinder (length*width*height).

Output the volume calculated back in main(). The screen display is:

Sample Output

Enter length : 2

Enter width : 3

Enter height : 4

The volume is 24

3.  Given a car parks charges, calculate how much drivers have to pay when exiting:

a.  invoke carPark() from main().

b.  in carPark(), ask the user for the number of cars involved. Iterate for the number of cars entered

by the user. Within each iteration, ask for the time the car was parked for (a double namely,

parkTime). Invoke a method called calculateCharges passing down parkTime.

c.  calculateCharges returns the charge for that car.

d.  after calculateCharges returns, output the car number, the time it was parked for and the charge

incurred (see sample output). Note: In s/w engineering, this is known as abstraction : the carPark

method does not know (or care) how the calculations are performed; all it cares about is that once

it has a length of time for which the car is parked, that it can call a method (calculateCharges)

that simply returns the charge i.e. carPark is abstracted from the details.

e.  the calculateCharges method calculates the charges according to the following rules:

i.  the first hour is free

ii.  anything > 8 hours costs 21 euros

iii.  each hour in between is charged at 3 euros/hour; if over the hour then you are charged for

the full hour (use the Math.ceil() method for this)

iv.  use constants where appropriate.

Sample Output

How many cars --> 3

How many hours was the car parked for? --> 0.5

Car # 1 was parked for 0.5 hour(s), and charged 0.0 Euro

// first hour is free

How many hours was the car parked for? --> 12

Car # 2 was parked for 12.0 hour(s), and charged 21.0 Euro

// max charge

How many hours was the car parked for? --> 4.5

extraTime == 4.0

Car # 3 was parked for 4.5 hour(s), and charged 12.0 Euro  // 5 hours, first hour free, 4 hours * 3 euros/hr

4.  coordGeometry()

a.  code a method called coordGeometry(). Call it from main(). In coordGeometry(), ask the user for

the coordinates of two points: x1, y1 and x2, y2 (use double’s) and invoke the following methods:

b.  calcDistance() - calculate the distance between the two points (see

http://www.purplemath.com/modules/distform.htm). Output the distance calculated in

coordGeometry().

c.  calcMidpoint() – calculate the respective midpoints between x1 and x2; and y1 and y2. Output

the distance calculated in coordGeometry().

d.  calcSlope() - the slope of the line between the points (only calculate this if the x coordinates are

different). See http://www.purplemath.com/modules/slope.htm.

Sample Output

Please enter x1 --> 1

Please enter y1 --> 1

Please enter x2 --> 2

Please enter y2 --> 2

Distance between the two points is : 1.4142135623730951

Coordinates of the midpoint are (1.5,1.5)

The slope is : 1.0

5.  calcHypotenuse()

a.  in main(), ask the user for the length of the opposite and adjacent sides in a right angled triangle

(use double’s). Pass the lengths to a method called calcHypotenuse() which returns the length of

the hypotenuse. Output the length of the hypotenuse in main().

See http://www.mathsisfun.com/definitions/hypotenuse.html

Sample Output

Enter opposite side --> 6

Enter adjacent side --> 8

The length of the hypotenuse is : 10.0

6.  intPower()

a.  in main(), ask the user to enter the base and the exponent (use int’s).

b.  pass these values down to intPower() which calculates baseexp e.g. 23 = 2*2*2 = 8 (test with both

a ‘for’ loop and Math.pow()).

c.  output the result back in main()– without storing the result in a variable in main()

Sample Output

Enter the base     --> 2

Enter the exponent --> 3

2 to the power of 3 is 8

7.  sumTheValues()

a.  in main(), ask the user for the number of numbers to add; store in a variable named n.

b.  pass n down to a method called sumTheValues()

c.  in sumTheValues(), iterate/loop n times.

i.  each iteration asks the user for an int

ii.  keep a total of the numbers entered.

iii.  return the total back to main()

d.  in main(), output the total returned from sumTheValues()

Sample Output

Enter the number of values to be processed: 3

Enter a value: 1

Enter a value: 2

Enter a value: 3

The sum of the 3 values entered is 6

8.  Use method overloading to calculate the square of 7 and 7.5 i.e. there are two methods called square but

they have different signatures. Both methods square the argument passed. Output the results in main().

Note that the return type is not part of the method signature.

PLEASE TURN OVER

9.  A non-static method cannot be invoked from a static method because a static method has no “this”

reference (and a non-static method need a “this” reference).

a.  code a non-static (instance) method namely addNumbers, which takes in 2 integers and returns

their sum.

b.  invoke addNumbers() from main(). To do this you will need to instantiate/create an object

(reference). For example:

a.  MethodExercises me = new MethodExercises(); // create the object

b.  int sum = me.addNumbers(2,3); // invoke the instance method using the object reference

c.  Invoke calcVolume() (a static method) from main() also. Use the normal static style to do this

where the class name is used, followed by the dot operator, followed by the static method name

i.e. MethodExercises.calcVolume().


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
