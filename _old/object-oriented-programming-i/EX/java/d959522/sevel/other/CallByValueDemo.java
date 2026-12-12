package sevel.other;

class Box { // This is a class 
    int value;

    Box(int value) {
        this.value = value;
    }
}

public class CallByValueDemo {

    // ----- PRIMITIVE -----
    static void changePrimitive(int x) {
        System.out.println("Inside changePrimitive, received x = " + x);
        x = 99;  // modify copy
        System.out.println("Inside changePrimitive, x changed to = " + x);
    }

    // ----- MODIFY OBJECT THROUGH REFERENCE -----
    static void changeObject(Box b) {
        System.out.println("Inside changeObject, received b.value = " + b.value);
        b.value = 99;  // modify object via reference
        System.out.println("Inside changeObject, changed b.value to = " + b.value);
    }

    // ----- REASSIGN REFERENCE -----
    static void reassignReference(Box b) {
        System.out.println("Inside reassignReference, received b.value = " + b.value);
        b = new Box(123);   // reassign the copy
        System.out.println("Inside reassignReference, b.value changed to = " + b.value);
    }

    public static void main(String[] args) {

        // ---------- 1. PRIMITIVE ----------
        System.out.println("=== PRIMITIVE EXAMPLE ===");
        int a = 10;
        System.out.println("Before changePrimitive, a = " + a);
        changePrimitive(a);
        System.out.println("After changePrimitive, a = " + a);
        System.out.println();

        // ---------- 2. REFERENCE TYPE (OBJECT) ----------
        System.out.println("=== REFERENCE TYPE (OBJECT) EXAMPLE ===");
        Box box1 = new Box(10);
        System.out.println("Before changeObject, box1.value = " + box1.value);
        changeObject(box1);
        System.out.println("After changeObject, box1.value = " + box1.value);
        System.out.println();

        // ---------- 3. REASSIGNING A REFERENCE ----------
        System.out.println("=== REASSIGN REFERENCE EXAMPLE ===");
        Box box2 = new Box(10);
        System.out.println("Before reassignReference, box2.value = " + box2.value);
        reassignReference(box2);
        System.out.println("After reassignReference, box2.value = " + box2.value);
        System.out.println();

    }
}
