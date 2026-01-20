import java.util.*;
import java.io.*;
import java.lang.Thread;
public class Main
{
    public static Scanner sc = new Scanner(System.in);
    
	public static void main(String[] args) {
	    Home();
	}
	
    public static void SlowText(String line) {
	    try {
	        for (int count = 0;count < line.length(); count++){
                System.out.print(line.substring(count,count+1));
                Thread.sleep(50);
	        }
            }
        catch (Exception e) {
           
            System.out.println(e);
        }
    }

	public static void clearScreen() {  
	System.out.print("\033[H\033[2J");  
    System.out.flush();  
   }
   
	public static void Home() {
	        clearScreen();
	System.out.println("----------");
	System.out.println("|        |");
	System.out.println("|        |");
	System.out.println("|  Deck  |");
	System.out.println("|        |");
	System.out.println("|        |");
	System.out.println("----------️");
	System.out.println("Hello and welcome to poker (Chicago style).");
	
	System.out.println("to Start\t press 1");
	System.out.println("For Settings\t press 2");
	System.out.println("For Credits\t press 3");
	System.out.println("For the Rules\t press 4");
	int input = sc.nextInt();
	clearScreen();
	switch (input){
	   
	    case 1: Game();
	    break;
	    case 2: Settings();
	    break;
	    case 3: Credits();
	    break;
	    case 4: Rules();
	    break;
	}
	}
	public static void Rules() {
    clearScreen();
	System.out.println("Chicago style Poker, played with at least 4 players");
	System.out.println("Your Given 2 cards that you dont show to anyone");
	System.out.println("Three Cards are set to the Middle that Everyone can see.");
	System.out.println("You take turns looking at your cards (The screen clears so dont worry)");
	System.out.println("This is your only chance to look at your cards (so right them down or something)");
	System.out.println("After checking your cards well go through the turns a second time");
	System.out.println("Your choice is either to |BET| or |CHECK|");
	System.out.println("Only After someone BET's are you allowed to |FOLD| or |RAISE|");
	System.out.println("You start with 500 points so BET wisely.");
	System.out.println("T ---> 10 So don't be confused.");
	System.out.println("Game ends when all players decide to |FOLD|\n\n");
	
	System.out.println("For Hand Types\t press 1");
	System.out.println("To Leave\t press 2");
	int input = sc.nextInt();
	if (input == 1){HandTypes();}
	else {Home();}
}
    public static void HandTypes() {
        clearScreen();
        System.out.println("10.\t High card - Weakest");
        System.out.println("9.\t Pair");
        System.out.println("8.\t Two pair");
        System.out.println("7.\t Three of a kind");
        System.out.println("6.\t Straight");
        System.out.println("5.\t Flush");
        System.out.println("4.\t Full house");
        System.out.println("3.\t Four of a Kind");
        System.out.println("2.\t Straight flush");
        System.out.println("1.\t Royal flush - Strongest\n");
        System.out.println("Return Home (Any number except 0)");
        int input = sc.nextInt();
        if (input < 0 || input > 0){Home();}
    }
    public static void Credits() {
        String line = "";
        line = "By Ali, For Ali, Because Ali.";
        SlowText(line);
        System.out.print("\n");
        line = "Special Thanks to Mr. Brunetti for a Wonderfull Year.";
        SlowText(line);
        System.out.print("\n");
        System.out.println("Return Home (Any number except 0)");
        int input = sc.nextInt();
        if (input < 0 || input > 0){Home();}
    }
    public static void Settings() {
        String line = "Nothing To Change When its perfect.";
        SlowText(line);
        System.out.println("\nReturn Home (Any number except 0)");
        int input = sc.nextInt();
        if (input < 0 || input > 0){Home();}
    }
    
    public static void Game() {
        Poker c = new Poker();
    }
}
