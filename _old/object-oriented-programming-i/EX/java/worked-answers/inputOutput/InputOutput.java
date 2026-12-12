package inputOutput;

import java.util.InputMismatchException;
import java.util.Scanner;

// Worked answer for 2_InputOutput (033-2-inputoutput).
public class InputOutput {
    // 7a. Declared at class level so every method can share one Scanner on System.in;
    //     static because the methods are static (a static method has no 'this', so it
    //     can't reach instance fields - point 8).
    static Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        int age = getAge();                           // 1b
        System.out.println("age is " + age);

        age = getAge("Please input your age? ");      // 2d
        System.out.println("age is " + age);

        age = getAge("Please enter your age? ", "Sean"); // 3e
        System.out.println("age is " + age);

        System.out.println("47 eligible for pension: " + checkPension(47)); // 4c
        System.out.println("87 eligible for pension: " + checkPension(87));

        sc.nextLine();                                // clear the rest of the age line
        String name = getName();                      // 5c
        System.out.println("name is " + name);

        String[] names = new String[2];
        getName(names);                               // 6: the array is changed in place
        System.out.println("first: " + names[0] + ", last: " + names[1]);

        blockScope();                                 // 7
    }

    // 1. prompt, store in age, return it
    public static int getAge() {
        System.out.print("Enter your age: ");
        int age = sc.nextInt();
        return age;  // this 'age' disappears when the method ends (out of scope)
    }

    // 2. overloaded: the prompt is passed in; a bad entry is caught
    public static int getAge(String prompt) {
        int age = 0;
        System.out.print(prompt);
        try {
            age = sc.nextInt();
        } catch (InputMismatchException e) {
            e.printStackTrace();
            sc.next();   // throw away the bad token, or it stays in the input
        }
        return age;      // returned regardless
    }

    // 3. overloaded again: hasNextInt() checks before reading
    public static int getAge(String prompt, String name) {
        int age;
        System.out.print("Hi there " + name + ". " + prompt);
        if (sc.hasNextInt()) {
            age = sc.nextInt();
        } else {
            System.out.println("That's not a number.");
            sc.next();
            age = -999;
        }
        return age;
    }

    // 4. if-else version and ternary version give the same answer
    public static boolean checkPension(int age) {
        boolean ifElse;
        if (age >= 65) {
            ifElse = true;
        } else {
            ifElse = false;
        }
        boolean ternary = age >= 65 ? true : false;  // or just: return age >= 65;
        return ifElse && ternary;
    }

    // 5. nextLine() reads the whole line, spaces included
    public static String getName() {
        System.out.print("Enter your full name: ");
        String name = sc.nextLine();
        return name;
    }

    // 6. next() stops at a space, so two calls for "Sean Kennedy"
    public static void getName(String[] names) {
        System.out.print("Enter your first and last name: ");
        names[0] = sc.next();
        names[1] = sc.next();
        // no return needed: main()'s array is the same object (the reference was copied)
    }

    // 7. block scope: a variable exists only inside the { } where it is declared
    public static void blockScope() {
        int x = 1;
        {
            int y = 2;               // y only exists inside this block
            System.out.println("x + y = " + (x + y));
        }
        // System.out.println(y);   // won't compile: y is out of scope here
        for (int i = 0; i < 1; i++) {
            // i only exists inside the loop
        }
        // System.out.println(i);   // won't compile either
    }
}
