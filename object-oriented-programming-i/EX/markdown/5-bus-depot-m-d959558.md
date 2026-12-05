# 5_Bus_Depot

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 5_Bus_Depot][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]   |                    |                     |
| **Author**       | skennedy                     |                    |                     |
| **Created**      | Nov 3, 2015 - 13:48:00       |                    |                     |
| **Modification** | Jul 28, 2018 - 15:40:00      |                    |                     |
|                  |                              |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959558>
[o-link]: ../original/5-bus-depot-m-d959558.docx
[p-link]: ../pdf/5-bus-depot-m-d959558.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/5-bus-depot-m-d959558.md>

---

![](images/7fbbd79290-image-001.png)

_Code read from the picture above. It may have mistakes, so check it against the picture._

```yaml
-make : String                                              1.*             1  +main() : void
+Bus(0
+Bus(String,int, : Driver)
+getDriver() : Driv er
+setDriver(: Driver) : void
+getNumberOfSe ats() : int
+setNumberOfSeats(int) : v oid
+getMake(): String
+setMake (String) : v oid
+getBusCount(): int
+toString(): String
                                                                                            + Driver
                                                                                  -name: String
                                                                                  -phoneNumber : Integer
                                                                                  +Driv er()
                                                                                  +Driver(: String, : int)
                                                                                  +getName():String
                                                                                  +setName(: String) : void
                                                                                  +getPhoneNumber() : int
                                                                                  +setPhoneNumber(: int) : void
```


A Bus Depot contains buses and drivers. A bus holds the object reference to its driver

1. Create a driver (with object ref stored in driverOne) using the default constructor.
2. Use the set methods to set the drivers name to John and phone number to 110.
3. Create a bus (with objectRef stored in busOne) using the default constructor.
4. Use the set methods to set the bus make to Volvo, the number of seats to 45 and the driver to the object with reference stored in driverOne.
5. Use the toString to output the details for busOne (output as shown below). Note: Bus.java should check if a driver has been assigned and if so fetch the name of the driver in the toString method.
6. Create another bus (busTwo) using the default constructor. Use the set methods to set the make to Mercedes and the number of seats to 50. Don’t assign a driver.
7. Use the toString method to output the details for busTwo.
8. Create a second driver (driverTwo) called Tom with phone number 999 using the overloaded constructor.
9. Create another bus (busThree) of make Ford, 20 seats and driverTwo.
10. Output details for busThree using toString().

![](images/e89a2a59f7-image-002.png)

_Code read from the picture above. It may have mistakes, so check it against the picture._

```text
Bus[ [Make=Volvo, number of seats=45 Driver John ]
Bus [Make=Mercedes, number of seats=50 no driver assigned]
Bus [Make=Ford, number of seats=20 Driver Tom ]
```


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
