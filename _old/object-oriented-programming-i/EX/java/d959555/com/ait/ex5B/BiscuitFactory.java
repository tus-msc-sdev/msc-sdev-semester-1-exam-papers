package com.ait.ex5B;


public class BiscuitFactory {
  
public static void main(String[] args){
	Biscuit biscuitOne=new Biscuit();
	biscuitOne.setBrand("Kimberly");
	biscuitOne.setMaker("Jacobs");
	biscuitOne.setWeight(15);
	System.out.println(biscuitOne.toString());
	Biscuit biscuitTwo=new Biscuit("Digestive","McVities", 20);
	System.out.println(biscuitTwo.toString());
	biscuitTwo.setMaker("Cadburys");
	biscuitTwo.setBrand("Wholewheat");
	biscuitTwo.setWeight(25);
	System.out.println(biscuitTwo.toString());
	System.out.println(Biscuit.getNumberOfBiscuits());

	
}
}

