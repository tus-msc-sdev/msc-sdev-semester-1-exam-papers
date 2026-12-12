package com.ait.exercises;
import java.util.Scanner;

public class AreaAndPerimeterApp {

	public static void main(String[] args) {
		
		//Display the welcome message to users
		System.out.println("Welcome to the Area and Perimeter Calculator");
		System.out.println(); // print a blank line
		
		// Create a Scanner object
		Scanner sc = new Scanner(System.in);
		
		// perform invoice calculations until choice is not "y" or "Y"
		String choice = "y";
				
		while(choice.equalsIgnoreCase("y")) {
			
		}
		
		
		
		//Get the input from the user		
		System.out.print("Enter length: ");
		double length = sc.nextDouble();
		System.out.print("Enter width: ");
		double width = sc.nextDouble();
		
		// Calculate the area and perimeter
		// area = length * width / perimeter = 2 * length + 2 * width
		double area = length * width ;
		double perimeter = 2 * length + 2 * width;
		
		//Display the results
		System.out.println("Area:		" + area);
		System.out.println("Perimeter: 	" + perimeter);
	}

}
