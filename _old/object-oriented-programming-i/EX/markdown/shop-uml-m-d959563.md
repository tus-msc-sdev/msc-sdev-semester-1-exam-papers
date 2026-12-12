# Shop UML

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] Shop UML][p-link]  | [![png]][png-link] | [![moodle]][m-link] |
|------------------|----------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link] |                    |                     |
| **Author**       | Sean  Kennedy              |                    |                     |
| **Created**      | Feb 19, 2015 - 16:13:00    |                    |                     |
| **Modification** | Oct 19, 2020 - 15:41:00    |                    |                     |
|                  |                            |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959563>
[o-link]: ../original/shop-uml-m-d959563.docx
[p-link]: ../pdf/shop-uml-m-d959563.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/shop-uml-m-d959563.md>

---

```mermaid
classDiagram
    class Shop {
        +main(args: String[]) void$
        +processDevices(devices: ArrayList~ElectronicDevice~) void$
    }
    class ElectronicDevice {
        <<interface>>
        +turnOn() void
        +turnOff() void
        +getTheMake() String
        +getTheModel() String
    }
    class HighlyDesirable {
        <<interface>>
    }
    class Television {
        <<abstract>>
        -theMake: String
        -theModel: String
        +Television(aMake: String, aModel: String)
        +getTheMake() String
        +getTheModel() String
        +toString() String
    }
    class Plasma {
        ~Plasma(aMake: String, aModel: String)
        +turnOn() void
        +turnOff() void
    }
    class LED {
        ~LED(aMake: String, aModel: String)
        +turnOn() void
        +turnOff() void
    }
    class Computer {
        <<abstract>>
        -theMake: String
        -theModel: String
        +Computer(aMake: String, aModel: String)
        +getTheMake() String
        +getTheModel() String
        +toString() String
        +login(user: String, pass: String)* boolean
        +logout()* boolean
    }
    class Laptop {
        ~Laptop(aMake: String, aModel: String)
        +turnOn() void
        +turnOff() void
        +login(user: String, pass: String) boolean
        +logout() boolean
    }
    class Ipad {
        ~Ipad(aMake: String, aModel: String)
        +turnOn() void
        +turnOff() void
        +login(user: String, pass: String) boolean
        +logout() boolean
    }
    Shop "1" *-- "1..*" ElectronicDevice
    ElectronicDevice <|.. Television : realize
    ElectronicDevice <|.. Computer : realize
    Television <|-- Plasma
    Television <|-- LED
    Computer <|-- Laptop
    Computer <|-- Ipad
    HighlyDesirable <|.. Plasma : realize
    HighlyDesirable <|.. Ipad : realize
```

Package `oop1.shop`. `Television` and `Computer` are abstract (italic in the original diagram); `login` and `logout` are abstract in `Computer`. A note on `Shop` says: see the instructions for what to do in these two methods.

> [!NOTE]
> Official solution: [Shop.java](../java/d959564/oop1/shop/Shop.java) · [Computer.java](../java/d959564/oop1/shop/Computer.java) · [ElectronicDevice.java](../java/d959564/oop1/shop/ElectronicDevice.java) · [HighlyDesirable.java](../java/d959564/oop1/shop/HighlyDesirable.java) · [Television.java](../java/d959564/oop1/shop/Television.java).

**Shop**

*main*() method:

* declare an array list named “devices” which can contain `ElectronicDevice` objects only.
* declare and initialise an electronic device reference that refers to a `Plasma` television object; the maker is “Sony” and the model is “P300”; add it to the array list.
* declare and initialise an electronic device reference that refers to a `Laptop` computer; the maker is “Dell” and the model is “Inspiron”; add it to the array list.
* invoke *the processDevices*() method, passing it the array list.

`processDevices()` method:

* for each electronic device in the array list do the following:
  + output the electronic devices’ details to the screen with a `System.out.print` command (see sample output).
  + if the electronic device is considered `HighlyDesirable` then output this fact (again, see sample output).

**ElectronicDevice** - As per the UML diagram.

**HighlyDesirable** - This is a tagging interface that is used for its type information only.

**Television** - As per the UML diagram.

**Plasma/LED** - The `turnOn()` and `turnOff()` methods are simple tracer methods e.g. for Plasma, just

`System.out.println("Plasma::turnOn()");` and `System.out.println("Plasma::turnOff()");` respectively.

**Computer** - As per the UML diagram.

**Laptop/Ipad** - The `turnOn()` and `turnOff()` methods are simple tracer methods e.g. for Laptop, just

`System.out.println("Laptop::turnOn()");` and `System.out.println("Laptop::turnOff()");` respectively.

- The `login(String,String)` and `logout()` methods are simple tracer methods e.g. for Laptop, just

`System.out.println("Laptop::login()");` and `System.out.println("Laptop::logout()");` respectively. Both of these methods

return `true.` Note that the arguments to `login(String,String)` are not used by the method.

**Sample Output**

```text
Sony P300 - Highly Desirable Item
Dell Inspiron
```

**Notes:**

There are **5 java files** to be zipped when you are finished:

* ElectronicDevice.java
* HighlyDesirable.java
* The Television hierarchy goes into Television.java (`Television`, `Plasma` and `LED` classes)
* The Computer hierarchy goes into Computer.java (`Computer`, `Laptop` and `Ipad` classes)
* Shop.java

```text
oop1.shop
├── Computer.java
├── ElectronicDevice.java
├── HighlyDesirable.java
├── Shop.java
└── Television.java
```


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
