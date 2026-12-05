package interfaces;

@FunctionalInterface
public interface Printable{
	 //public abstract void print();
	 int x = 3;
	 void print();
	 static void print2(){
		 System.out.println("Printable::Print2()");
	 };
	 default void print3(){
		 System.out.println("Printable::Print3()");
	 };
}