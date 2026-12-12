package three.interfaces;



interface Abc{
	void myMethod(); 
	int getNumber(); 
	int m = 3;
}

@FunctionalInterface
interface FInt{
	void fMethod();    //  () -> void
}



public class InterfaceDemo implements Abc{
	

	@Override
	public void myMethod() {
		System.out.println("This is an Interface");		
		System.out.println(m);
		//m++;
	}

	@Override
	public int getNumber() {		
		return 1;
	}
	
	public static void main(String[] args) {
	    
		FInt obfF = () -> System.out.println("My method...");
		obfF.fMethod();
		
		FInt obj = () -> System.out.println("Method");	

		obj.fMethod();
		
		
		//InterfaceDemo obj = new InterfaceDemo();  
	    //obj.myMethod();
	    //System.out.println(obj.getNumber());	   
	  }

}


