package abstracts;

public class Book extends Product {
	
	private String author;
	
	public Book(String code, String description, double price, String author) {
		super(code, description, price);
		this.author = author;
	}

	// implement the abstract method
	@Override
	public String getDisplayText() {
		return super.toString() + "Author: " + author + "\n";
	}
	
	public static void main(String[] args) {
		Product book = new Book("java", "Murach's Beginning Java", 49.50, "Author");
		System.out.println(book.getDisplayText());		
		//Product.getProduct2();
	}	
}