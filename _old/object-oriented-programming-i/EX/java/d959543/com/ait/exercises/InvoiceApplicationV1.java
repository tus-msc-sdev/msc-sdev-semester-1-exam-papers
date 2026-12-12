package com.ait.exercises;
import java.util.Scanner;

public class InvoiceApplicationV1 {
	public static void main(String[] args) {
		
		// welcome the user to the program
		System.out.println("Welcome to the Invoice Total Calculator");
		System.out.println(); // print a blank line
		double subtotal = 0;
		double discountTotal = 0;
		double invoiceTotal = 0;
		int invoiceCount = 0;
		int discountCount = 0;

		
		Scanner sc = new Scanner(System.in);
		
		// perform invoice calculations until choice is not "y" or "Y"
		String choice = "y";
		int option = 0; // The program will run untill user enters 1
			
						
		while(choice.equalsIgnoreCase("y")) {
			
			System.out.print("Enter subtotal:   ");
			subtotal = sc.nextDouble();
			
			double discountPercent = 0.0;
			
			if(subtotal >= 500) {
				discountPercent = 0.25;
				discountCount= discountCount +1;
			} else if (subtotal >= 200) {
				discountPercent = 0.2;	
				discountCount= discountCount +1;
			} else if (subtotal >=100) {
				discountPercent = 0.10;	
				discountCount= discountCount +1;
			}
			
			double discountAmount = subtotal * discountPercent;
			double total = subtotal - discountAmount;
			
			//For the average
			invoiceCount = invoiceCount + 1;
			discountTotal = discountTotal + discountAmount;
			invoiceTotal = invoiceTotal + total;
			
			//Solution of Weijie liu for discount amount
			//if(total!=subtotal) {
			//	discountCount++;
			//}
			// if(discountAnount>0){....}
			
			// display the discount amount and total
			System.out.println("Subtotal:           " + subtotal);
			System.out.println("Discount percent:   " + discountPercent);
			System.out.println("Discount amount:    " + discountAmount);
			System.out.println("Total:              " + total);
			
			System.out.println("Continue? (y/n): ");
			choice = sc.next();		
		}
		
		//Print the final message
		System.out.println("Final invoice:           " + invoiceTotal);
		System.out.println("Agerage invoice:   " + invoiceTotal/invoiceCount);
		System.out.println("Average discount:    " + discountTotal/discountCount);				
		
	}
}
