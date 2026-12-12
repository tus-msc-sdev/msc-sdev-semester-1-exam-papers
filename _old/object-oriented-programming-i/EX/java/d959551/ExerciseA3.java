import java.util.Scanner;

public class ExerciseA3 {

	/**
	 * @param args
	 */
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		int x=0;

		Scanner sc=new Scanner(System.in);
		// prompt
		System.out.print("Enter integer (0..10) : ");
		x = sc.nextInt();
		if(x<0 || x>10){
			// flag an error
			System.out.println("Input value outside of range 0..10: "+x);
		}else if (x >= 1 && x < 5){
			//System.out.println("Input value between 1..5: "+x);
//			int square = x * x;
			double square = Math.pow(x, 2);
			System.out.println("The square of "+x+" is "+square);
		}else if (x >= 5 && x <= 10){
			System.out.println("The cube of "+x+" is "+Math.pow(x, 3));
		}
	}

}
