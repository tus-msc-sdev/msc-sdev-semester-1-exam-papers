package abstracts;

public abstract class Product {
	private String code;
	private String description;
	private double price;

	// regular constructors and methods for instance
	// variables
	
	public Product(String code, String description, double price) {
		this.code = code;
		this.description = description;
		this.price = price;
	}
	
	@Override
	public String toString() {
		return "Code: " + code + "\n" + "Description: " + description + "\n" + "Price: " + price + "\n";
	}

	// an abstract method
	abstract String getDisplayText();
	//default void getProduct1() {} // only in interfaces
	static void getProduct2() {System.out.println("getProduct2");};
}