package com.ait.ex6B2;

import java.util.ArrayList;
import java.util.Scanner;

public class ArrayListPeople {
	private static Scanner sc = new Scanner(System.in);

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		final int ADD = 1, UPDATE = 2, DELETE_ONE = 3, DELETE_ALL = 4, FIND_PERSON_BY_NAME = 5, DISPLAY = 6, EXIT = 7;
		String userContinue = "y";
		ArrayList<Person> people = new ArrayList<Person>();
		// The AL must not have class scope or scope of all the methods i.e. declare it
		// locally to main().
		// ArrayList<Person> people = new ArrayList<Person>();

		System.out.println("People Register");
		while (userContinue.equalsIgnoreCase("y")) {
			switch (userChoice()) {
			case ADD:
				add(people);
				break;
			case UPDATE:
				update(people);
				break;
			case DELETE_ONE:
				deletePerson(people);
				break;
			case DELETE_ALL:
				deleteEveryone(people);
				break;
			case FIND_PERSON_BY_NAME:
				findPersonByName(people);
				break; // method is coded below
			// case FIND_PERSON_BY_INDEX: findPersonByIndex(people);break;
			case DISPLAY:
				display(people);
				break;
			case EXIT:
				userContinue = "n";
				break;
			default:
				System.out.println("Unknown entry : ");
				break;
			}
		}
	}

	public static int userChoice() {
		System.out.println("What do you want to do ?");
		System.out.println("1. Add");
		System.out.println("2. Update");
		System.out.println("3. Delete a person");
		System.out.println("4. Delete everyone");
		System.out.println("5. Find a person");
		System.out.println("6. Display");
		System.out.println("7. Exit");
		return sc.nextInt();
	}

	public static void add(ArrayList<Person> people) {
		// Get the persons name
		System.out.print("Enter the persons name --> ");
		String name = sc.next();

		// If the person name is not in AL then add person
		if (personThereAlready(name, people) >= 0) { // found
			System.out.println(name + " is already in the list...");
		} else {
			System.out.print("Enter the persons age --> ");
			int age = sc.nextInt();
			Person person = new Person(age, name);
			people.add(person);
		}
	}

	public static int personThereAlready(String name, ArrayList<Person> people) {
		int index = -1;
		for (int i = 0; i < people.size(); i++) {
			Person person = people.get(i);
			if (person.getName().equalsIgnoreCase(name)) {
				index = i;
				break;
			}
		}
		return index;
	}

	public static void update(ArrayList<Person> people) {
		System.out.print("Enter the persons name you wich to change --> ");
		String name = sc.next();

		// If the person name is not in AL then add person
		int index = personThereAlready(name, people);
		if (index == -1) { // not found
			System.out.println(name + " is not in the list...");
		} else {
			Person person = people.get(index);
			System.out.print("Enter the new name --> ");
			person.setName(sc.next());
			System.out.print("Enter the new age --> ");
			person.setAge(sc.nextInt());
			System.out.println("The updated persons list : " + people);
		}

	}

	public static void deletePerson(ArrayList<Person> people) {
		System.out.println("The persons list before : " + people);

		System.out.print("Enter the persons name you wish to delete --> ");
		String name = sc.next();
		int index = personThereAlready(name, people);
		if (index == -1) { // not found
			System.out.println("Could not find that person!");
		} else {
			people.remove(index);
		}
		System.out.println("The persons list after : " + people);
	}

	public static void deleteEveryone(ArrayList<Person> people) {
		people.clear();
	}

	public static void findPersonByName(ArrayList<Person> people) {
		// Get the reg number
		System.out.print("Enter the persons name --> ");
		String name = sc.next();
		boolean personFound = false;
		for (Person person : people) {
			if (person.getName().equalsIgnoreCase(name)) {
				personFound = true;
				System.out.println(person);
				break;
			}
		}
		if (personFound) {
			System.out.println("Found person...");

		} else {
			System.out.println("Did NOT find person!");
		}
	}

	public static void display(ArrayList<Person> people) {
		for (Person person : people)
			System.out.println(person);

	}
}
