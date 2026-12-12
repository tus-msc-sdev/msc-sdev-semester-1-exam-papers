package lambdas;


@FunctionalInterface
interface DogQuerier{
	public boolean test(Dog d); // (Dog d) -> (Something)
}

public class DogQuery {

	public static void main(String[] args) {
		Dog spot = new Dog("Spot", 50, 6);
		Dog rover = new Dog("Rover", 60, 10);
		
		//A - Implementing an anonymous inner class
//		DogQuerier dq = new DogQuerier() {
//
//			@Override
//			public boolean test(Dog d) {
//				return d.getAge() > 9; // (Dog d) -> (Something)
//			}
//			
//		};
//		System.out.println(dq.test(rover));
		
		// 1. "type" of lambda is DogQuerier (interface)
		// 2. no curly braces needed for simple expressions d.getAge() > 9; 
		// or a void method invocation sout(d)
		// 3. Argument and return types can be inferred from interface because it is a FI
		
		//B - Implementing lambdas
		//DogQuerier dq2 = (d) -> d.getAge() > 9;
		//DogQuerier dq2 = d -> d.getAge() > 9; // parentheses can be omitted if only one argument
		DogQuerier dq2 = (d) -> {return d.getAge() > 9; }; // return is statement, braces required
		
		System.out.println(dq2.test(rover));
		System.out.println(dq2.test(spot));

	}

}
