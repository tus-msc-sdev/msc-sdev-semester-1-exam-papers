# 6_Car_Factory

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 6_Car_Factory][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|--------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]     |                    |                     |
| **Author**       | skennedy                       |                    |                     |
| **Created**      | Nov 3, 2015 - 13:48:00         |                    |                     |
| **Modification** | Jul 29, 2018 - 19:28:00        |                    |                     |
|                  |                                |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959558>
[o-link]: ../original/6-car-factory-m-d959558.docx
[p-link]: ../pdf/6-car-factory-m-d959558.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/6-car-factory-m-d959558.md>

---

![](images/b2b54098cd-image-001.png)

_Code read from the picture above. It may have mistakes, so check it against the picture._

```text
-make : String                                                 1.. *              1  +main() : void
-color : String                                                                        +getCarRegistration()
-kilometers : int
                                                                                                  1
+Car(String,String,String,int)
+getRegistration() : String
+getKilometers() : int
                                                                                                  1
+getColor0 : String
+setColor0 : String                                                                         + CarDB
+setKilometers(int) : void
+getNumberOfCarsQ) : int
+toString(): String
                                                                                  +CarDB0
                                                                                  +addCar(Car)
                                                                                  +findCarByReg(String) : Car
```


Implement the UML diagram including the functionality as described.

You are given a file called Cardb.java that contains a constructor and 2 methods that is used to store Car objects. Two cars are already stored in CarDB with registrations 12MO1234 and 131WH3485.

Method getCarRegistration in CarFactory, takes in the car registration from the user using scanner.

In the main method in CarFactory, first create an instance of CarDB.

![](images/ba6e150502-image-002.png)

_Code read from the picture above. It may have mistakes, so check it against the picture._

```java
public static void main(String[] args) {
    CarDB carDB = new CarDB();
          new Scanner(System. in) :
```


Using a while loop output the following:

![](images/dcdd7c5358-image-003.png)

If the user inputs the character ‘a’

![](images/eaf3889db6-image-004.png)

Values for registration, make,model and color are specified in the constructor for Car. Kilometers defaults to 0.

If the user enters ‘f’

![](images/8117d6af3e-image-005.png)

Use an overridden toString method in Car.java to output the details.

If a car with the registration is not in the list, a null pointer is returned from CarDB. Check for this.

![](images/75669a1dde-image-006.png)

If the user enters ‘c’

![](images/e78177080e-image-007.png)

If the user enters ‘k’,

![](images/0d2231bdb1-image-008.png)

![](images/29fc551b62-image-009.png)

![](images/334c863d62-image-010.png)

When the users enters ‘q’ , the number of car objects created is output using the static variable ‘numberOfCars’

![](images/8ce77aa3b8-image-011.png)


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
