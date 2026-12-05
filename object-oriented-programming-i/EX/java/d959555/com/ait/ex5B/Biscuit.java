package com.ait.ex5B;

import java.util.Date;

public class Biscuit {
private int weight;
private String brand;
private String maker;
private static int numberOfBiscuits;

public Biscuit(){
	numberOfBiscuits++;
}

public Biscuit(String brand, String maker, int weight){
	this.brand=brand;
	this.maker=maker;
	this.weight=weight;
	numberOfBiscuits++;
}

public int getWeight() {
	return weight;
}

public void setWeight(int weight) {
	this.weight = weight;
}

public String getBrand() {
	return brand;
}

public void setBrand(String brand) {
	this.brand = brand;
}

public String getMaker() {
	return maker;
}

public void setMaker(String maker) {
	this.maker = maker;
}

public static int getNumberOfBiscuits() {
	return numberOfBiscuits;
}

@Override
public String toString() {
	return "Biscuit [Maker=" + maker + ", brand=" + brand + ", weight=" + weight + "]";
}

}
