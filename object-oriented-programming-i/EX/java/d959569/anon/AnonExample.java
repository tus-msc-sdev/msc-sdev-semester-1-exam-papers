package anon;

@FunctionalInterface
interface Abc {
	void myMethod();
	//int getNumber();
}

public class AnonExample {

	public static void main(String[] args) {
		// need to implement an anonymous class
		Abc obj = new Abc() {
			public void myMethod() {
				System.out.println("This is a functional interface");
			}

//			public int getNumber() {
//
//				return 1;
//			}

		};

		obj.myMethod();
		//System.out.println(obj.getNumber());

	}

}
