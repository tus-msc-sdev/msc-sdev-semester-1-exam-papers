package com.ait.ex6B;

import java.util.ArrayList;
import java.util.Scanner;

public class ArrayListSample {
	private static Scanner sc = new Scanner(System.in);

	public static void main(String[] args) {
		//arrayListStringLiterals();
		//arrayListStringFromScanner();
		//arrayListStringsWithLoops();
		//arrayListInteger();
		arrayListPerson();
	}
	public static void arrayListStringLiterals(){
		ArrayList<String> names = new ArrayList<String>();
		names.add("Zoe");
		names.add("Paul");
		names.add("Alan");
		names.add("Thomas");
		System.out.println(names);// output in the order they were added
	}
	public static void arrayListStringFromScanner(){
		ArrayList<String> names = new ArrayList<String>();
		System.out.print("Enter a name to be added --> ");
		String name=sc.next();
		names.add(name);
		System.out.print("Enter a name to be added --> ");
		name=sc.next();
		names.add(name);
		System.out.print("Enter a name to be added --> ");
		name=sc.next();
		names.add(name);
		System.out.print("Enter a name to be added --> ");
		name=sc.next();
		names.add(name);
		
		System.out.println(names);// output in the order they were added
	}
	public static void arrayListStringsWithLoops(){
		ArrayList<String> names = new ArrayList<String>();
		System.out.print("Enter a name to be added ('x' to exit) --> ");
		String name=sc.next();
		while(!name.equalsIgnoreCase("x")){
			names.add(name);
			System.out.print("Enter a name to be added ('x' to exit) --> ");
			name=sc.next();			
		}
		
		System.out.println(names);// output in the order they were added
		
		// Output using  a for-each loop
		for(String somename:names)
			System.out.println("The name is "+somename);
	}
	
public static void arrayListInteger(){
		// create an initial list of 3
		ArrayList<Integer> numbers = new ArrayList<Integer>(3);
		System.out.print("Enter an integer to be added (-1 to exit) --> ");
		int number=sc.nextInt();
		// the program does not crash if I go beyond the bounds of the ArrayList
		while(number != -1){
			numbers.add(number);
			System.out.print("Enter an integer to be added (-1 to exit) --> ");
			number=sc.nextInt();			
		}
		
		System.out.println(numbers);// output in the order they were added
		
		// Output using  a for-each loop
		for(Integer num:numbers)
			System.out.println("The number is "+num);	// leave number here and you get -1
	}
	public static void arrayListPerson(){
		ArrayList<Person> people = new ArrayList<Person>();
		String userChoice="y";
		while(userChoice.equalsIgnoreCase("y")){
			System.out.print("Enter name --> ");
			String name = sc.next();
			System.out.print("Enter address --> ");
			String address = sc.next();
			System.out.print("Enter age --> ");
			int age = sc.nextInt();
			Person p = new Person(age, name, address);
			people.add(p);
			System.out.print("Do you wish to create more people (y/n) --> ");
			userChoice=sc.next();
		}
		
		// Output using  a for-each loop
		for(Person person:people)
			System.out.println(person);	
	}

}
