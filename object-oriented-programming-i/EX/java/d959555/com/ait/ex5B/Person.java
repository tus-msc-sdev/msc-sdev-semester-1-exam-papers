package com.ait.ex5B;

public class Person {
private int age;
private String name;
private String address;
private static int count;

public Person(int age,String name, String address){
	this.age=age;
	this.name=name;
	this.address=address;
	count++;
}

public int getAge() {
	return age;
}

public void setAge(int age) {
	this.age = age;
}

public String getName() {
	return name;
}

public void setName(String name) {
	this.name = name;
}

public String getAddress() {
	return address;
}

public void setAddress(String address) {
	this.address = address;
}

public static int getCount(){
	return count;
}
}
