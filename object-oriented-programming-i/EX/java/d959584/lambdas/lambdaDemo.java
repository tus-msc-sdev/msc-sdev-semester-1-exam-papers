package lambdas;

@FunctionalInterface
interface Abc {
	void display(); //   () -> void;
	// void start();
}

@FunctionalInterface
interface Call2 {
	int calc2(int a); // int -> int;
	// void start();
}

public class lambdaDemo {

	public static void main(String[] args) {

		Abc obj = () -> System.out.println("This is a functional interface");
		obj.display();

		Abc obj2 = lambdaDemo::display2; // no arg - void // implementina a lambda with a method reference
		obj2.display();

		Abc obj3 = () -> display2();
		obj3.display();

		Call2 call2 = (a) -> a * 2;
		
		
		
		
		
		Call2 call4 = (a) -> returnInt(a);
		Call2 call3 = lambdaDemo::returnInt;
		System.out.println(call2.calc2(2));
		System.out.println(call3.calc2(4));
		System.out.println(call4.calc2(6));

	}

	public static void display2() {
		System.out.println("This is a static method");
	}

	public static int returnInt(int a) {
		return a * 2;
	}

}
