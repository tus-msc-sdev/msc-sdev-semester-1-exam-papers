package com.ait.cars;

/**
 * A car, from the Lab 4 "Car Factory" UML diagram.
 * The UML shows Car(String, String, String, int), but the given CarDB calls
 * new Car(registration, make, model, color), and the brief says kilometers
 * starts at 0, so the constructor takes four Strings.
 */
public class Car {
    private static int numberOfCars = 0;

    private final String registration;
    private final String make;
    private final String model;
    private String color;
    private int kilometers;

    public Car(String registration, String make, String model, String color) {
        this.registration = registration;
        this.make = make;
        this.model = model;
        this.color = color;
        this.kilometers = 0;
        numberOfCars++;
    }

    public String getRegistration() { return registration; }
    public int getKilometers() { return kilometers; }
    public String getColor() { return color; }
    public void setColor(String color) { this.color = color; }
    public void setKilometers(int kilometers) { this.kilometers = kilometers; }
    public static int getNumberOfCars() { return numberOfCars; }

    @Override
    public String toString() {
        return "Car Details [Reg=" + registration + ", make=" + make + ", model=" + model
                + ", color= " + color + ", kilometers=" + kilometers + "]";
    }
}
