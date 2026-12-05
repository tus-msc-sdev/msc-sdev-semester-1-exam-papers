package intDemo;

interface Abc{
	void myMethod();
	int getNumber();
}


public class InterfaceDemo implements Abc{

	@Override
	public void myMethod() {
		System.out.println("This is an Interface");		
	}

	@Override
	public int getNumber() {		
		return 1;
	}
	
	public static void main(String[] args) {
	    InterfaceDemo obj = new InterfaceDemo();  
	    obj.myMethod();
	    System.out.println(obj.getNumber());	   
	  }

}


