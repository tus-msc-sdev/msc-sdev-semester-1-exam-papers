package k.arrayref;

class ArrayExample {
    private int[] data = {10, 20}; // Private array
    int a = 4;

    // Method to get a copy of the array
    public int[] getDataCopy() {
        return java.util.Arrays.copyOf(data, data.length);
    }

    // Method to get the original array (to show the difference)
    public int[] getOriginalData() {
        return data;
    }
}

public class ArrayRefs {
    public static void main(String[] args) {
        ArrayExample example = new ArrayExample();

        // Accessing a copy of the array
        int[] copy = example.getDataCopy();
        copy[0] = -1; // Modify the copy
        System.out.println("Copy: " + copy[0] + ", " + copy[1]); // Output: -1, 20

        // Accessing the original array again (unchanged)
        int[] copyAgain = example.getDataCopy();
        System.out.println("Original via copy: " + copyAgain[0] + ", " + copyAgain[1]); // Output: 10, 20

        // Accessing the original array directly (if allowed)
        int[] original = example.getOriginalData();
        original[0] = -1; // Modify the original
        System.out.println("Original directly: " + original[0] + ", " + original[1]); // Output: -1, 20

        // Accessing the array copy again (to see the difference)
        int[] copyFinal = example.getDataCopy();
        System.out.println("Final Copy: " + copyFinal[0] + ", " + copyFinal[1]); // Output: -1, 20
    }
}
