package e_methodref;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;
import java.util.function.BiFunction;
import java.util.function.Consumer;
import java.util.function.Function;
import java.util.function.Supplier;

public class MethodRefTypes {

	public static void main(String[] args) {
		//boundMethodReferences();
		unboundMethodReferences();
		//constructorMethodReferences();
		//staticMethodReferences();
	}

	private static void boundMethodReferences() {
		String name = "THIAGO";
		// Supplier<T>
		// T get() - never takes an argument and always returns something 		
		Supplier<Integer> lower = name::length; // () -> name.toLowerCase()
		Supplier<String> upper = name::toUpperCase; // () -> name.toLowerCase()
		
		System.out.println(lower.get());
		
	}
	private static void unboundMethodReferences() {
		// Function<T, R>
		// R apply(T) takes an argument T and returns a value R
		// String apply(String)
		Function<Integer, Integer> upper = a -> a.intValue(); // s -> s.toUpperCase()
		System.out.println(upper.apply(4));
		
		 BiFunction<String, Integer, Character> charAt = (a,b) -> a.charAt(b);

	        System.out.println(charAt.apply("Hello", 1)); // Output: e
	        System.out.println(charAt.apply("World", 2)); // Output: r
		
	}
	private static void constructorMethodReferences() {
		// Function<T, R>
		// R apply(T) takes an argument T and returns a value R
		// 	List<String> apply(Integer)
		// ArrayList(int initialCapacity)
		Function<Integer, List<String>> newAL = ArrayList::new; // x -> new ArrayList(x)
		List<String> ls1 = newAL.apply(10); //capacity
		ls1.add("21");
		System.out.println(ls1);
		
	}
	private static void staticMethodReferences() {
		// Static method ref are UNBOUND also. 
		List<Integer> listOfNumbers = Arrays.asList(5,4,1,3,2);
		
		Consumer<List<Integer>> sortMR = Collections::sort; // list -> Collections.sort(list)
		sortMR.accept(listOfNumbers);
		System.out.println(listOfNumbers);
		
	}

	

}
