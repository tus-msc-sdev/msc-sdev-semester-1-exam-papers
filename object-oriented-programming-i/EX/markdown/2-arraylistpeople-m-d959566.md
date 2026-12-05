# 2. ArrayListPeople

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 2. ArrayListPeople][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-------------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]          |                    |                     |
| **Author**       | Sean  Kennedy                       |                    |                     |
| **Created**      | Oct 23, 2015 - 14:34:00             |                    |                     |
| **Modification** | May 31, 2019 - 21:05:00             |                    |                     |
|                  |                                     |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959566>
[o-link]: ../original/2-arraylistpeople-m-d959566.docx
[p-link]: ../pdf/2-arraylistpeople-m-d959566.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2-arraylistpeople-m-d959566.md>

---

Create a new empty package called com.ait.ex6B2.

Write a program called ArrayListPeople that contains a main method. Add a person class as follows:

```java
package com.ait.ex6B2;

public class Person {
    private int age;
    private String name;

    public Person(int age, String name) {
        this.age = age;
        this.name = name;
    }

    @Override
    public String toString() {
        return "Person [age=" + age + ", name=" + name + "]";
    }

    public void setAge(int age) {
        this.age = age;
    }

    public void setName(String name) {
        this.name = name;
    }
}
```

The following UML diagram will be implemented. (Note: method findPersonByIndex not needed).

```mermaid
classDiagram
    class Person {
        -name: String
        -age: Integer
        +Person(name: String, age: Integer)
    }
    class ArrayListPeople {
        -sc: Scanner$
        +main(args: String[]) void$
        +userChoice() Integer$
        +add(people: ArrayList~Person~) void$
        +personThereAlready(name: String, people: ArrayList~Person~) Integer$
        +update(people: ArrayList~Person~) void$
        +deletePerson(people: ArrayList~Person~) void$
        +deleteEveryone(people: ArrayList~Person~) void$
        +findPersonByIndex(people: ArrayList~Person~) void$
        +findPersonByName(people: ArrayList~Person~) void$
        +display(people: ArrayList~Person~) void$
    }
    Person "1..*" -- "1" ArrayListPeople
    note for Person "Insert accessor/mutator methods.\nInsert toString()."
```

1. Write a method called userChoice() that creates outputs a menu and returns an int entered by the user.

```text
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```

.

1. If the user has entered 1, write a method called add, that takes the ArrayList as an argument and takes in the persons name and age from the user, creates a Person object and adds it to the ArrayList.

```text
People Register
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
1
Enter the persons name --> Tom
Enter the persons age --> 32
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```

Assume that the Persons name must be unique, so add a method called personThereAlready that takes the ArrayList and the name as arguments and returns the index to that Person object if it exists. If it doesn’t exist return -1; See output below for Person already in list.

```text
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
1
Enter the persons name --> Tom
Enter the persons age --> 22
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
1
Enter the persons name --> Tom
Tom is already in the list...
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```

1. Write a method called display that takes the ArrayList as an argument and prints it out using a for-each loop.

```text
6
Person [age=22, name=Tom]
Person [age=24, name=John]
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```

1. Write the method called update that takes the ArrayList as an argument. Ask the user to enter the name of the Person that they want to change details for. Use the personAlreadyThere method from before to check that a Person with that name has been created. If the Person exists, ask for the new name and age. Update the Person object and display the updated list.

```text
Enter the persons name you wich to change --> Tom
Enter the new name --> Thomas
Enter the new age --> 28
The updated persons list : [Person [age=28, name=Thomas], Person [age=24, name=John]]
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```

```text
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
2
Enter the persons name you wich to change --> Elisa
Elisa is not in the list...
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```

1. Write the method deletePerson, that prints out the list of people. Then ask for the name of the Person you want to delete. Again use the method personAlreadyThere to check that a person with that name exists. If they exist, remove the Person object from the ArrayList, otherwise print an error message.

```text
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
3
The persons list before : [Person [age=28, name=Thomas], Person [age=24, name=John]]
Enter the persons name you wish to delete --> John
The persons list after : [Person [age=28, name=Thomas]]
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```

```text
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
3
The persons list before : [Person [age=28, name=Thomas]]
Enter the persons name you wish to delete --> Elisa
Could not find that person!
The persons list after : [Person [age=28, name=Thomas]]
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```

1. Write the method findPersonByName that takes the ArrayList as an argument. The method should ask the user the name of the person they want to find and give response as follows:

```text
6
Person [age=23, name=Tom]
Person [age=24, name=John]
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
5
Enter the persons name --> John
Person [age=24, name=John]
Found person...
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```

```text
5
Enter the persons name --> Shona
Did NOT find person!
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```

1. Write the method deleteEveryone that use the clear() method on the ArrayList to remove all objects from it.

```text
6
Person [age=23, name=John]
Person [age=24, name=Tom]
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
4
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
6
What do you want to do ?
1. Add
2. Update
3. Delete a person
4. Delete everyone
5. Find a person
6. Display
7. Exit
```


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
