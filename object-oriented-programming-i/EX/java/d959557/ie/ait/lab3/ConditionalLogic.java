package ie.ait.lab3;

import java.util.Scanner;

public class ConditionalLogic {

    static Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        //preAndPostDifference(); // method call
       // booleanLogicShortCircuitOps();
        //booleanBitwiseOps();
        compareStrings();
//        System.out.print("Enter cert. of film --> ");
//        int cert = sc.nextInt();
//        System.out.print("Enter age of the customer --> ");
//        int age = sc.nextInt();
//        
//        boolean okToWatchFilm = admitToFilm(cert,age);
//        System.out.println(okToWatchFilm);

//            ternaryOperator();
//        switchVowelOrConsonant();
//        ifMonth();
//        ifGrade();
//        switchOperation();
//        ifTemperature();
       // switchDaysInMonth();
    }// end of main()

    public static void switchDaysInMonth(){
        int numDays=0;
                
        System.out.print("Enter month --> ");
        int month = sc.nextInt();
        
        final int JAN=1;final int FEB=2;final int MAR=3;
        final int APR=4;final int MAY=5;final int JUN=6;
        final int JUL=7;final int AUG=8;final int SEP=9;
        final int OCT=10;final int NOV=11;final int DEC=12;
        
        switch(month){
            case JAN:case MAR:case MAY:case JUL:
            case AUG:case OCT:case DEC:
                numDays=31;
                break;
            case APR:case JUN:case SEP:case NOV:
                numDays=30;
                break;
            case FEB:
                System.out.print("Enter year --> ");
                int year = sc.nextInt();
//                if( (A) || (B && C)    ){
                if( (year % 400 == 0) || 
                    (year % 4 == 0 && !(year % 100 == 0)) ){
                    numDays = 29; // leap year
                }else{
                    numDays = 28;
                }
            default:
                System.out.println("Invalid month: "+month);
                break;
                
        }
        System.out.println("Number of days is: "+numDays);
    }
    public static void ifTemperature() {
        int temperature = 0;
        final int COLD = 0;
        final int MILD = 15;
        final int WARM = 20;
        final int VERY_WARM = 25;
        final int HOT = 30;

        try {
            System.out.print("Enter temperature (0..30) --> ");
            temperature = sc.nextInt();
            if (temperature <= COLD) {
                System.out.println("Cold");
            } else if (temperature > COLD && temperature < MILD) {
                System.out.println("A little cold but ok...");
            } else if (temperature >= MILD && temperature < WARM) {
                System.out.println("Mild");
            } else if (temperature >= WARM && temperature < VERY_WARM) {
                System.out.println("Warm");
            } else if (temperature >= VERY_WARM && temperature < HOT) {
                System.out.println("Very warm");
            } else if (temperature >= HOT) {
                System.out.println("Hot");
            }

        }catch (Exception ex) {
            System.out.println("Exception caught!");
            ex.printStackTrace();
        }

    }

    public static void switchOperation() {
        double answer = 0.0;
        boolean charOK = true;

        System.out.print("Enter a number --> ");
        double num1 = sc.nextDouble();
        System.out.print("Enter a number --> ");
        double num2 = sc.nextDouble();

        System.out.print("Enter an operation --> ");
        char operation = sc.next().charAt(0);

        switch (operation) {
            case '+':
                answer = num1 + num2;
                break;
            case '-':
                answer = num1 - num2;
                break;
            case '*':
                answer = num1 * num2;
                break;
            case '/':
                answer = num1 / num2;
                break;
            default:
                System.out.println("Unknown math. operator : " + operation);
                charOK = false;
                break;
        }

        if (charOK) {
            System.out.println("Answer is " + answer);
        }
    }

    public static void ifGrade() {

        try {
            System.out.print("Enter a mark (0..100) --> ");
            int mark = sc.nextInt();
            if (mark < 0 || mark > 100) {
                System.out.println("Mark is out of range: " + mark);
            } else {
                //valid mark
                if (mark >= 70 && mark <= 100) {
                    System.out.println("A");
                } else if (mark >= 60 && mark <= 69) {
                    System.out.println("B");
                } else if (mark >= 50 && mark <= 59) {
                    System.out.println("C");
                } else if (mark >= 40 && mark <= 49) {
                    System.out.println("D");
                } else {
                    System.out.println("Fail");
                }
            }
        } catch (Exception ex) {
            System.out.println("Exception caught!");
            ex.printStackTrace();
        }

    }

    public static void ifMonth() {
        final int JAN = 1, FEB = 2, MAR = 3;
        final int APR = 4, MAY = 5, JUN = 6;

        try {
            System.out.print("Enter a month (1..6) --> ");
            int month = sc.nextInt();

            if (month == JAN) {
                System.out.println("January");
            } else if (month == FEB) {
                System.out.println("February");
            } else if (month == MAR) {
                System.out.println("March");
            } else if (month == APR) {
                System.out.println("April");
            } else if (month == MAY) {
                System.out.println("May");
            } else if (month == JUN) {
                System.out.println("June");
            } else {
                System.out.println("Month is out of range: " + month);
            }
        } catch (Exception ex) {
            System.out.println("Exception caught!");
            ex.printStackTrace();
        }

    }

    public static void switchVowelOrConsonant() {
        System.out.print("Enter a char --> ");
        char letter = sc.next().charAt(0);

        if ((letter >= 'a' && letter <= 'z')
                || (letter >= 'A' && letter <= 'Z')) { // letter is OK
            switch (letter) {
                case 'a':
                case 65:
                case 'e':
                case 69:
                case 'i':
                case 'I':
                case 'o':
                case 'O':
                case 'u':
                case 'U':
                    System.out.println(letter + " is a vowel");
                    break;
                default:
                    System.out.println(letter + " is a consonant");
                    break;
            }
        } else {
            System.err.println("Invalid letter : " + letter);
        }

//        byte b = 12; // -128..+127
//        switch(b){
//            case 12:
//            case -8:
//            case 500:
//            case -200:
//        }
//        
//        float dbl = 4.3f;
    }

    public static boolean admitToFilm(int cert, int age) {
//        if(age >= cert){
//            return true;
//        }else {
//            return false;
//        }

        // ternary operator
        boolean isOK
                = age >= cert ? true : false;
        return isOK;
    }

    public static void ternaryOperator() {
        boolean isHappy = false;
        String mood
                = isHappy ? "I am happy" : "I am sad";
        System.out.println(mood);

        System.out.print("Enter x --> ");
        int x = sc.nextInt();
        System.out.print("Enter y --> ");
        int y = sc.nextInt();

        int minVal
                = x < y ? x : y;
        System.out.println(minVal);

    }

    public static void preAndPostDifference() { // method definition
        int x = 5, y = 10;

        System.out.println("x is " + x);
        System.out.println("++x is " + ++x);
        System.out.println("x++ is " + x++);
        System.out.println("x is " + x);

        System.out.println("y is " + y);
        System.out.println("--y is " + --y);
        System.out.println("y-- is " + y--);
        System.out.println("y is " + y);
    }

    public static void booleanLogicShortCircuitOps() {
        System.out.print("Enter num1 --> ");
        int num1 = sc.nextInt();
        System.out.print("Enter num2 --> ");
        int num2 = sc.nextInt();

        // F &&     short circuit (cant become true)
        // T ||     short circuit (cant become false)
        if (num1 < 0 && num2++ < 0) { // && means "AND"
            // both are negative
            System.out.println("Both are negative");
        } else if (num1 > 0 && num2++ > 0) {
            // both are positive
            System.out.println("Both are positive");
        } else if (num1 == 0 || num2++ == 0) {  // || means "OR"
            System.out.println("One of the numbers is 0");
        } else if (num1 < 0 || num2++ < 0) {
            System.out.println("One of the numbers is negative");
        }

        System.out.println("num2 == " + num2);
    }

    public static void booleanBitwiseOps() { // non short-circuit
        System.out.print("Enter num1 --> ");
        int num1 = sc.nextInt();
        System.out.print("Enter num2 --> ");
        int num2 = sc.nextInt();

        if (num1 < 0 & num2++ < 0) { // & means "AND"
            // both are negative
            System.out.println("Both are negative");
        } else if (num1 > 0 & num2++ > 0) {
            // both are positive
            System.out.println("Both are positive");
        } else if (num1 == 0 | num2++ == 0) {  // | means "OR"
            System.out.println("One of the numbers is 0");
        } else if (num1 < 0 | num2++ < 0) {
            System.out.println("One of the numbers is negative");
        }

        System.out.println("num2 == " + num2);
    }

    public static void compareStrings() {
        System.out.print("Enter s1: ");
        String s1 = sc.next();
        System.out.print("Enter s2: ");
        String s2 = sc.next();

        //    "Using == returns abc" == "abc"
        System.out.println("Using == returns " + s1 == s2); // false

        // == means *here* are the references s1 and s2, referring to 
        // the same object? No.
        System.out.println("Using == returns " + (s1 == s2));

        String s3 = "sean"; // String literal, into SCP
        String s4 = "sean"; // String literal, into SCP
        System.out.println("Using == on String literals returns " + (s3 == s4)); // true

        String s = "abc"; // goes into the String Constant Pool for sharing
        String s5 = new String("abc");// object goes into the heap

        s = "";
        int i = 1;
        for (i = 1; i <= 5; i++) {
            s = s + i;  // "1", "2"
        }
        System.out.println("i == " + i);
    }
}// end of class
