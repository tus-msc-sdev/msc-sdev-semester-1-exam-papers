package ie.ait.examples;

public class VariableDeclaration {

	public static void main(String[] args) {
		int counter = 1;
		double price = 14.95;
		float interestRate = 8.125F;
		long numberOfBytes = 200000;
		int population = 1_734_323;
		double distance = 3.65e+9;
		
		String message = "Counter: " + counter + "\n" + "Price: " + price + "\n" + "Interest Rate: " + interestRate 
				+ "\n" + "Bytes: " + numberOfBytes + "\n" + "Population: " + population 
				+ "\n" +  "Distance: " + distance;
		System.out.println(message);
		
	}

}
