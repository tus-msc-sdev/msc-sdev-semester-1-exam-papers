package functionalDemo;

import java.util.function.Predicate;  


interface A{
	//void getA();
}
@FunctionalInterface
interface AA extends A{
	void m2();
}
//@FunctionalInterface
//interface AAA extends AA{
//	void m3();
//}

public class PredicateInterfaceExample {  
    public static void main(String[] args) {  
        Predicate<Integer> pr = a -> (a > 18); // Creating predicate  
        System.out.println(pr.test(10));    // Calling Predicate method    
    }  
}  