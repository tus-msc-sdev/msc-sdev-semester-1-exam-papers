package enums.complex;

public enum Direction {

	NORTH("in a northerly direction..."),
	SOUTH("in a southerly direction..."),
	EAST("in a easterly direction..."),
	WEST("in a westerly direction...");

	String direction;

	Direction(String direction){
		this.direction = direction;
	}

	@Override
	public String toString() {
		return "We are traveling " + direction;
	}

}
