package weekOne;

import java.util.Scanner;

// Worked answer for 1_WeekOneExercises (032-1-weekoneexercises).
public class WeekOneExercises {
    static Scanner sc = new Scanner(System.in); // static: main() and the static methods can use it

    public static void main(String[] args) {
        // 1. static method: call it straight from main()
        if (didOswaldActAlone()) {
            System.out.println("Oswald acted alone.");
        } else {
            System.out.println("Oswald did not act alone.");
        }

        // 2. instance (non-static) method: main() is static, so it needs an object first
        WeekOneExercises w = new WeekOneExercises();
        if (w.wasOjGuilty()) {
            System.out.println("OJ was guilty.");
        } else {
            System.out.println("OJ was not guilty.");
        }

        // 3. return the film to main() and output it there
        String film = favouriteFilm();
        System.out.println("Your favourite film is " + film);

        // 4. pass the film down, get the rating back, echo it
        int rating = filmRating(film);
        System.out.println("You rated " + film + " " + rating + "/10");
    }

    static boolean didOswaldActAlone() {
        System.out.print("Did Oswald act alone (true/false)? ");
        return sc.nextBoolean(); // not stored: returned straight back to main()
    }

    boolean wasOjGuilty() {
        System.out.print("Was OJ guilty (true/false)? ");
        return sc.nextBoolean();
    }

    static String favouriteFilm() {
        System.out.print("Enter your favourite film: ");
        sc.nextLine();          // clear the end of the line left by nextBoolean()
        return sc.nextLine();   // nextLine() keeps the spaces in "The Godfather"
    }

    static int filmRating(String film) {
        System.out.print("Rate " + film + " out of 10: ");
        return sc.nextInt();
    }
}
