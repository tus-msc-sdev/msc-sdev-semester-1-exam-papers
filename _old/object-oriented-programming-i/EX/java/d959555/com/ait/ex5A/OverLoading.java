package com.ait.ex5A;

public class OverLoading {
	public static void main(String[] args) {
		Tree beech = new Tree();// default constructor
		System.out.println(beech.getType());
		Tree oak = new Tree("Oak");
		System.out.println(oak.getType());
		System.out.println(beech.getType("The tree type is "));
	}
}
