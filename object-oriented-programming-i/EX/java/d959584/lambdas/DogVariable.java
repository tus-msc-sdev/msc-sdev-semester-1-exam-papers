package lambdas;

@FunctionalInterface
interface DogVar{
	public boolean test2(Dog d); // (Dog d) -> (Something)
}

public class DogVariable {

	public static void main(String[] args) {
		
		Dog spot = new Dog("Spot", 50, 6);
		Dog rover = new Dog("Rover", 60, 10);
		int x=10; // final?
		
		DogVar dv = d -> {
			int y=3;
			//int x=7;
			System.out.println(++y);
			System.out.println(x); // fine
			//System.out.println(x++); // not ok. local referenced from lambda must be final or efectively final
			
			return d.getAge()>9;			
		};
		dv.test2(spot);
	}

}
