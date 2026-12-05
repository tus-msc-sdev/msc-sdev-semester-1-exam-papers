package com.ait.ex5B;

public class Bus {
	private int numberOfSeats;
	private Driver driver;
	private String make;
	private static int busCount;
	
	public Bus(){
		
	}
	
	public Bus(String make, int numberOfSeats, Driver driver){
		this.make=make;
		this.numberOfSeats=numberOfSeats;
		this.driver=driver;
	}

	public int getNumberOfSeats() {
		return numberOfSeats;
	}

	public void setNumberOfSeats(int numberOfSeats) {
		this.numberOfSeats = numberOfSeats;
	}

	public Driver getDriver() {
		return driver;
	}

	public void setDriver(Driver driver) {
		this.driver = driver;
	}

	public String getMake() {
		return make;
	}

	public void setMake(String make) {
		this.make = make;
	}

	public static int getBusCount() {
		return busCount;
	}
	@Override
	public String toString() {
		String driverName;
		if (driver==null){
			driverName=" no driver assigned";
		}
		else{
		driverName=" Driver "+driver.getName()+" ";}
		return "Bus [Make=" + make + ", number of seats=" + numberOfSeats + driverName+"]";
	}
}
