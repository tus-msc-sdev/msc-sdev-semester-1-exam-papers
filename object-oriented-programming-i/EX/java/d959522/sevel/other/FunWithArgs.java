package sevel.other;

public class FunWithArgs{ // java FunWithArgs A B C

	public static void main(String args[][]) {
		System.out.println(args[0][1]); // B
	}

	public static void main(String args[]) { // {A B C} -> args
		FunWithArgs fwa = new FunWithArgs();
		String[][] newargs = {args}; // { {A} , {B} , {C} }
		fwa.main(newargs);
	}


}
