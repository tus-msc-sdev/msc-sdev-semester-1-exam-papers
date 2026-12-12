# 1. ArrayListAdd

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 1. ArrayListAdd][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|----------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]       |                    |                     |
| **Author**       | Sean  Kennedy                    |                    |                     |
| **Created**      | Oct 23, 2015 - 14:34:00          |                    |                     |
| **Modification** | May 31, 2019 - 19:35:00          |                    |                     |
|                  |                                  |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959566>
[o-link]: ../original/1-arraylistadd-m-d959566.docx
[p-link]: ../pdf/1-arraylistadd-m-d959566.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/1-arraylistadd-m-d959566.md>

---

Write a program called ArrayListSample that contains a main method.

1. Write a method called arrayListStringLiterals() that creates an ArrayList of type String and adds 4 strings to the ArrayList and outputs it. Call the method from main() as shown.

```java
public static void main(String[] args) {
    arrayListStringLiterals();
}
public static void arrayListStringLiterals(){
    ArrayList<String> names = new ArrayList<String>();
    names.add("Zoe");
    names.add("Paul");
    names.add("Alan");
    names.add("Thomas");
    System.out.println(names);// output in the order they were added
}
```

.

1. Write another method called arrayListStringFromScanner(), that creates an ArrayList of type String and adds 4 strings to the ArrayList and ouputs it. This time the strings as taken as input using Scanner. Call the method from main().

```text
Enter a name to be added --> John
Enter a name to be added --> Tom
Enter a name to be added --> Ellen
Enter a name to be added --> Paul
[John, Tom, Ellen, Paul]
```

1. Write a method called arrayListStringsWithLoops() that creates an ArrayList of type String and adds strings taken as input from the user. The method should loop and continue adding to the ArrayList until the user enters ‘x’ to exit. Use a “for-each” loop to print the output as shown below.

```text
Enter a name to be added ('x' to exit) --> John
Enter a name to be added ('x' to exit) --> Ellen
Enter a name to be added ('x' to exit) --> Jane
Enter a name to be added ('x' to exit) --> Joe
Enter a name to be added ('x' to exit) --> Anthony
Enter a name to be added ('x' to exit) --> x
[Tom, John, Ellen, Jane, Joe, Anthony]
The name is Tom
The name is John
The name is Ellen
The name is Jane
The name is Joe
The name is Anthony
```

1. Write a method called arrayListInteger() that creates an initial ArrayList of size 3. The method should loop and continue adding to the ArrayList until the user enters ‘-1’ to exit. Use a “for-each” loop to print the output as shown below. Note: program does not throw exception when more than 3 values added.

```text
Enter an integer to be added (-1 to exit) --> 3
Enter an integer to be added (-1 to exit) --> 5
Enter an integer to be added (-1 to exit) --> 4
Enter an integer to be added (-1 to exit) --> 6
Enter an integer to be added (-1 to exit) --> 8
Enter an integer to be added (-1 to exit) --> 5
Enter an integer to be added (-1 to exit) --> 1
Enter an integer to be added (-1 to exit) --> 2
Enter an integer to be added (-1 to exit) --> -1
[3, 5, 4, 6, 8, 5, 1, 2]
The number is 3
The number is 5
The number is 4
The number is 6
The number is 8
The number is 5
The number is 1
The number is 2
```

1. Write a Person class with instance variables age (type int) and name and address (both Strings). The Person class should have a constructor and should also override the toString method as shown.

```java
package com.ait.ex6B;

public class Person {
    private int age;
    private String name, address;

    public Person(int age, String name, String address) {
        this.age = age;
        this.name = name;
        this.address = address;
    }

    @Override
    public String toString() {
        return "Person [age=" + age + ", name=" + name + ", address=" + address + "]";
    }

}
```

Write a method called arrayListPerson() in ArrayListSample.java. The method should create a new ArrayList of type Person. Ask the user to enter the name, address and age of a Person. Create an instance of the Person object and add it to the ArrayList. Continue to loop until the user enters ‘n’. Output the details using a for-each loop.

```text
Enter name --> John
Enter address --> Athlone
Enter age --> 24
Do you wish to create more people (y/n) --> y
Enter name --> Anne
Enter address --> Galway
Enter age --> 22
Do you wish to create more people (y/n) --> y
Enter name --> Jane
Enter address --> Dublin
Enter age --> 23
Do you wish to create more people (y/n) --> n
Person [age=24, name=John, address=Athlone]
Person [age=22, name=Anne, address=Galway]
Person [age=23, name=Jane, address=Dublin]
```


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
