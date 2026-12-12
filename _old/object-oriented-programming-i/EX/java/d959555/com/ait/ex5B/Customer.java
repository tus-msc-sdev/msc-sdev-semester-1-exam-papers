package com.ait.ex5B;

public class Customer {
private int accountNo;
private String name;
private double balance;
 private static int count;
 
 public Customer(){
	 count++;
 }
 
 public Customer(String name, int accountNo,double balance){
	 this.name=name;
	 this.accountNo=accountNo;
	 this.balance=balance;
	 count++;
 }

public int getAccountNo() {
	return accountNo;
}

public void setAccountNo(int accountNo) {
	this.accountNo = accountNo;
}

public String getName() {
	return name;
}

public void setName(String name) {
	this.name = name;
}

public double getBalance() {
	return balance;
}

public void setBalance(double balance) {
	this.balance = balance;
}

public static int getCount() {
	return count;
}

@Override
public String toString() {
	return "Customer [accountNo=" + accountNo + ", name=" + name + ", balance=" + balance + "]";
}




 
}
