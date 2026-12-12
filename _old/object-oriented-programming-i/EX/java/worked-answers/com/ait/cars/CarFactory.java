package com.ait.cars;

import java.util.Scanner;

/** The Lab 4 "Car Factory" menu program. */
public class CarFactory {
    private static Scanner sc;

    public static String getCarRegistration() {
        System.out.println("Enter car registration");
        return sc.nextLine().trim();
    }

    public static void main(String[] args) {
        CarDB carDB = new CarDB();
        sc = new Scanner(System.in);
        System.out.println("Welcome to the Car Application");
        while (true) {
            System.out.println("---------------------------------------------------------");
            System.out.println("What do you want to do?");
            System.out.println("Enter 'a' to add a new car");
            System.out.println("Enter 'f' to fetch a cars details by its registration");
            System.out.println("Enter 'c' to change car color");
            System.out.println("Enter 'k' to update no. of kilometers");
            System.out.println("Enter 'q' to quit");
            if (!sc.hasNextLine()) {
                break;
            }
            String choice = sc.nextLine().trim().toLowerCase();
            if (choice.equals("q")) {
                System.out.println(Car.getNumberOfCars() + " cars have been created");
                System.out.println("Good bye!!");
                break;
            }
            switch (choice) {
                case "a" -> {
                    String registration = getCarRegistration();
                    System.out.println("Enter car make");
                    String make = sc.nextLine().trim();
                    System.out.println("Enter car model");
                    String model = sc.nextLine().trim();
                    System.out.println("Enter car color");
                    String color = sc.nextLine().trim();
                    carDB.addCar(new Car(registration, make, model, color));
                    System.out.println("Car has been added");
                }
                case "f" -> {
                    Car car = carDB.findCarByReg(getCarRegistration());
                    System.out.println(car == null ? "Car not found" : car.toString());
                }
                case "c" -> {
                    Car car = carDB.findCarByReg(getCarRegistration());
                    if (car == null) {
                        System.out.println("Car not found");
                    } else {
                        System.out.println("The car is currently " + car.getColor());
                        System.out.println("Enter new color");
                        String newColor = sc.nextLine().trim();
                        System.out.println("Color for " + car.getRegistration() + " changed from "
                                + car.getColor() + " to " + newColor);
                        car.setColor(newColor);
                    }
                }
                case "k" -> {
                    Car car = carDB.findCarByReg(getCarRegistration());
                    if (car == null) {
                        System.out.println("Car not found");
                    } else {
                        System.out.println("Enter no. of kilometers");
                        int kilometers = Integer.parseInt(sc.nextLine().trim());
                        if (kilometers < car.getKilometers()) {
                            System.out.println("Sorry you put back the odometer");
                        } else {
                            car.setKilometers(kilometers);
                            System.out.println("Kilometers is now " + kilometers);
                        }
                    }
                }
                default -> System.out.println("Invalid option");
            }
        }
    }
}
