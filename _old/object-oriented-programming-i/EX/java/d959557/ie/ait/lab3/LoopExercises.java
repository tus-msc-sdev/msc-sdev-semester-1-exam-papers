package ie.ait.lab3;

import java.util.InputMismatchException;
import java.util.Scanner;

public class LoopExercises {

    static Scanner sc = new Scanner(System.in);

    static public void main(String[] args) {
        //whileLoop1();			// Ex1
        //whileLoop2();			// Ex2
        //whileLoop3();			// Ex3
//        doWhileLoop1();		// Ex4
//        doWhileLoop2();		// Ex5
//        doWhileLoop3();		// Ex6
        //forLoop1();			// Ex7
        //forLoop2();			// Ex8
        //forLoop3();			// Ex9
        histogram();			// Ex10
    }

    static public void whileLoop1() {
        int i = 1, n = 5, total = 0;// must init total to 0
        while (i <= n) {
            System.out.println("Loop1:i == " + i);
            total += i; // <==> total = total + i;
            i++;
        }
        System.out.println("Loop1: Total == " + total);

        // get the user to specify the increment value
        i = 1;		// reset i back to 1 (it is equal to 'n' after previous loop)
        total = 0; 	// reset total back to 0
        System.out.print("Enter increment amount? ");
        try {
            int incrAmount = sc.nextInt();
            while (i <= n) {
                System.out.println("Loop2:i == " + i);
                total += i; // <==> total = total + i;
                i += incrAmount;
            }
            System.out.println("Loop2:Total == " + total);
        } catch (Exception e) {
            System.out.println("Caught exception!");
        }

    }

    static public void whileLoop2() {
        int i = 5, n = 1, total = 0;// must init total to 0
        while (i >= n) {
            total += i; // <==> total = total + i;
            i--;
        }
        System.out.println("Total == " + total);

        // get the user to specify the decrement value
        i = 5;		// reset i back to 5 (it is equal to 'n' after previous loop)
        total = 0; 	// reset total back to 0
        System.out.print("Enter decrement amount? ");
        try {
            int decrAmount = sc.nextInt();
            while (i >= n) {
                System.out.println("i == " + i);
                total += i; // <==> total = total + i;
                i -= decrAmount;
            }
            System.out.println("Total == " + total);
        } catch (InputMismatchException e) {
            System.out.println("Caught exception!");
        }
        System.out.println("here");
    }

    static public void whileLoop3() {
        int sum = 0, number = 0;

        // Version 1
        try {
            System.out.print("Enter a number (-1 to exit) --> ");
            number = sc.nextInt();

            while (number >= 0) {
                sum += number;
                
                
                System.out.print("Enter a number (-1 to exit) --> ");
                number = sc.nextInt();
            }

            System.out.println("Sum is " + sum);
        } catch (InputMismatchException e) {
            System.out.println("Caught exception!");
//			e.printStackTrace();
        }

        // Version 2
        sum = 0;		// reset "sum" 
        try {
            while (true) {
                System.out.print("Enter a number (-1 to exit) --> ");
                number = sc.nextInt();
                if (number < 0) {
                    break;
                } else {
                    sum += number;
                }
            }
            System.out.println("Sum is " + sum);
        } catch (InputMismatchException e) {
            System.out.println("Caught exception!");
//			e.printStackTrace();
        }
    }

    static public void doWhileLoop1() {
        int i = 1, n = 5, total = 0;// must init total to 0
        do {
            total += i; // <==> total = total + i;
            i++;
        } while (i <= n);
        System.out.println("Total == " + total);

        // get the user to specify the increment value
        i = 1;		// reset i back to 1 (it is equal to 'n' after previous loop)
        total = 0; 	// reset total back to 0
        System.out.print("Enter increment amount? ");
        try {
            int incrAmount = sc.nextInt();
            do {
                System.out.println("i == " + i);
                total += i; // <==> total = total + i;
                i += incrAmount;
            } while (i <= n);
            System.out.println("Total == " + total);
        } catch (Exception e) {
            System.out.println("Caught exception!");
        }

    }

    static public void doWhileLoop2() {
        int i = 5, n = 1, total = 0;// must init total to 0
        do {
            total += i; // <==> total = total + i;
            i--;
        } while (i >= n);
        System.out.println("Total == " + total);

        // get the user to specify the decrement value
        i = 5;		// reset i back to 5 (it is equal to 'n' after previous loop)
        total = 0; 	// reset total back to 0
        System.out.print("Enter decrement amount? ");
        try {
            int decrAmount = sc.nextInt();
            do {
                System.out.println("i == " + i);
                total += i; // <==> total = total + i;
                i -= decrAmount;
            } while (i >= n);
            System.out.println("Total == " + total);
        } catch (InputMismatchException e) {
            System.out.println("Caught exception!");
        }

    }

    static public void doWhileLoop3() {
        int sum = 0, number = 0;
        /*
// Version 1 - bug
Enter a number (-1 to exit) --> -1
Enter a number (-1 to exit) --> -1
Sum is -1

// Version 2 - ok
Enter a number (-1 to exit) --> -1
Sum is 0
   		
         */

        // Version 1
        try {
            System.out.print("Enter a number --> ");
            number = sc.nextInt();

            do {
                sum += number;
                System.out.print("Enter a number (negative to exit) --> ");
                number = sc.nextInt();
            } while (number >= 0);

            System.out.println("Sum is " + sum);
        } catch (InputMismatchException e) {
            System.out.println("Caught exception!");
//			e.printStackTrace();
        }

        // Version 2
        sum = 0;		// reset "sum" 
        try {
            do {
                System.out.print("Enter a number (negative to exit) --> ");
                number = sc.nextInt();
                if (number < 0) {
                    break;
                } else {
                    sum += number;
                }
            } while (true);
            System.out.println("Sum is " + sum);
        } catch (InputMismatchException e) {
            System.out.println("Caught exception!");
//			e.printStackTrace();
        }
    }

    static public void forLoop1() {
        int total = 0;
        for (int i = 1; i <= 20; i++) {
            total += i;
        }
        System.out.println("Total is " + total);	// total = 210

        total = 0; 	// reset
        for (int i = 5; i <= 20; i += 5) {
            total += i;
        }
        System.out.println("Total is " + total);	// total = 50

    }

    static public void forLoop2() {
        int total = 0;
        for (int i = 40; i >= 30; i--) {
            total += i;
        }
        System.out.println("Total is " + total);	// total = 385

        total = 0; 	// reset
        for (int i = 40; i >= 30; i -= 5) {
            total += i;
        }
        System.out.println("Total is " + total);	// total = 105

    }

    static public void forLoop3() {
        int total = 0, n;	// no error for 'n' not being initialised
        try {
            for (;;) {
                System.out.print("Enter a number (-1 to exit) --> ");
                n = sc.nextInt();
                if (n == -1) {
                    break;
                } else {
                    total += n;
                }
            }
        } catch (InputMismatchException e) {
            System.out.println("Caught exception!");
        }
        System.out.println("Total is " + total);

    }

    public static void histogram() {
        try {
            System.out.print("Enter number of rows --> ");
            int rows = sc.nextInt();
            System.out.print("Enter number of columns --> ");
            int cols = sc.nextInt();

            // for version
            System.out.println("Using for loops:");
            for (int i = 1; i <= rows; i++) {
                for (int j = 1; j <= cols; j++) {
                    System.out.print("*");
                }
                System.out.println();	// goto next line
            }

            // while version
            int i = 1, j = 1;
            System.out.println("\nUsing while loops:");
            while (i <= rows) {
                //int j=1;						// Error: "Duplicate local variable j"
                j = 1;							// reset so next while loop works
                while (j <= cols) {
                    System.out.print("*");
                    j++;
                }
                System.out.println("");
                i++;
            }
        } catch (InputMismatchException e) {
            System.out.println("Caught exception!");
        }
    }

}
