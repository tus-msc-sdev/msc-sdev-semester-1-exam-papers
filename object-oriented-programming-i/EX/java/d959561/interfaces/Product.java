package interfaces;

public class Product implements Printable {
	private String code;
	private String description;
	private double price;

	public Product(String code, String description, double price) {
		this.code = code;
		this.description = description;
		this.price = price;
	}

	@Override
	public void print() {
		System.out.println("Code: " + code);
		System.out.println("Description: " + description);
		System.out.println("Price: " + price);
	}

	public static void main(String[] args) {
		Printable product = new Product("java", "Murach's Beginning Java", 49.50);
		product.print();
		Printable.print2();
		product.print3();
		//product.x = 4; // final
		
	}

}