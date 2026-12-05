package example.anon;

abstract class Person{  
	abstract void eat();  
}  

class TestAnonymousInner{  
	public static void main(String args[]){  
		Person p=new Person(){  
			public void eat(){System.out.println("nice fruits");}  
		};  
		p.eat();  
	}  
}  