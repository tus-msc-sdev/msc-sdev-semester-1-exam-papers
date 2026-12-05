package oop1.shop;

public class NullTest {
	
	public String checkIt(String s) {
		if(s.length() == 0 || s ==null) {
			return "EMPTY";
		}
		else return "NOT EMPTY";
	}

	public static void main(String[] args) {
		NullTest a = new NullTest();
		System.out.println(a.checkIt(""));

	}

}
