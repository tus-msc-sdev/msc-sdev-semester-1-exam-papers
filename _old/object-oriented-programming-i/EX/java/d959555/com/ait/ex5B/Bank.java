package com.ait.ex5B;

public class Bank {

	public static void main(String[] args) {
		Customer customerOne=new Customer();
		customerOne.setAccountNo(123);
		customerOne.setName("James");
		customerOne.setBalance(1000.00);
		System.out.println(customerOne.toString());
		Customer customerTwo=new Customer("Kate",345,2000.00);
		System.out.println(customerTwo.toString());
		customerTwo.setName("Katy");
		customerTwo.setAccountNo(567);
		customerTwo.setBalance(2500);
		System.out.println(customerTwo.toString());
		System.out.println(Customer.getCount());

	}

}
