package two.strings;

public class StringVsSB {

    public static void main(String[] args) {

        // -------- CASE 1: String literals --------
        String a1 = "hello";
        String a2 = "hello"; // same literal

        System.out.println("CASE 1");
        System.out.println("a1 == a2 ? " + (a1 == a2));

        /*
         * Objects created:
         *  - Only 1 String object in the String pool: "hello"
         *  - a1 and a2 are just two references to the SAME object.
         */


        // -------- CASE 2: new String(...) --------
        String b1 = new String("world");
        String b2 = new String("world");

        System.out.println("\nCASE 2");
        System.out.println("b1 == b2 ? " + (b1 == b2));

        /*
         * Objects created:
         *  - 1 String literal "world" in the String pool (created the first
         *    time the class is loaded).
         *  - new String("world") creates a NEW String object on the heap.
         *
         * So, in this case:
         *  - Literal "world"  -> 1 pooled object
         *  - b1               -> 1 new heap String
         *  - b2               -> 1 new heap String
         *  Total: 3 String objects exist that represent "world".
         */


        // -------- CASE 3: StringBuilder with literal --------
        StringBuilder sb1 = new StringBuilder("abc");
        sb1.append("def");

        System.out.println("\nCASE 3");
        System.out.println("sb1 = " + sb1);

        /*
         * Objects created when this line runs:
         *
         *  StringBuilder sb1 = new StringBuilder("abc");
         *
         *  - 1 String literal "abc" in the String pool (if not already there)
         *  - 1 StringBuilder object on the heap
         *
         * When we do sb1.append("def"):
         *  - Uses the same StringBuilder object, it just *modifies* its internal
         *    char[] buffer (no new String object is created for the result).
         *
         * So for this case:
         *  - String:  "abc"  -> 1 pooled object
         *  - Builder: sb1    -> 1 StringBuilder object
         *  Total created for this example line: 2 objects.
         */


    }
}
