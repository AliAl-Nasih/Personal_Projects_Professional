import java.util.ArrayList;
import java.util.*;

public class Poker{
    
    public static ArrayList <String> UsedCards = new ArrayList();
    public static String [] Board = new String [6];
    public static String [][] Players = new String [5][3];
    public static int [] Bets = new int [5];
    public static int [] PastBets = new int [5];
    public static boolean Checking = true;
    public static boolean [] Folded = new boolean [5];
    public static int pot = 0;
    public static Random r = new Random();
    public static Scanner sc = new Scanner(System.in);
    public static String yourCard = "";
    public static int turn = 1;
    public static int Run = 0;
    
    public static void clearScreen() {  
	System.out.print("\033[H\033[2J");  
    System.out.flush();  
   }
   
    public Poker() {
        for (int count = 1; count < 5; count++) {
            Bets [count] = 500;
        }
        while(Run != 4){
            for (int count = 1; count < 5; count++) {
            Folded [count] = false;
        }
        Hands(turn);
        Betting();
        for (int count = 1; count < 5; count++) {
            if (Folded [count] == true){Run++;}}
            
        turn++;
        Board(turn);
        Betting();
        for (int count = 1; count < 5; count++) {
            if (Folded [count] == true){Run++;}}
            
        turn++;
        Board(turn);
        Betting();
        for (int count = 1; count < 5; count++) {
            if (Folded [count] == true){Run++;}}
        show();
        if (Run == 4){Main c = new Main();}
    }
    }
    public void Raise(int player, int[] Bets){
        clearScreen();
        System.out.println("The other persons bet will be the base line (Your Bet + Last Bet = Amount)");
        int input = sc.nextInt();
        if (Bets[player] < (input + PastBets[player-1])){
            try {Thread.sleep(5000);}
        catch (Exception e){System.out.println(e);}
            System.out.println("You don't have that type of cash");
            input = 0;
            Raise(player, Bets);
        }
        input += PastBets[player-1];
        PastBets[player] = input;
        Bets[player] -= input;
        pot += input;
    }
    
    public void Bet(int player, int[] Bets){
        clearScreen();
        System.out.println("How Many coins do you wish to Bet? ");
        int input = sc.nextInt();
        if (Bets[player] < input){
            try {Thread.sleep(5000);}
        catch (Exception e){System.out.println(e);}
            System.out.println("You don't have that type of cash");
            input = 0;
            Bet(player, Bets);
        }
        PastBets[player] = input;
        Bets[player] -= input;
        pot += input;
    }
    
    public void Betting(){
        int playersave = 0; // This is to stop player x from betting again after raising
        Checking = true;
        
        for (int player = 1; player <= 4; player++){
            for (int count = 1; count < 5; count++) {
            if (Folded[player] == true){player+=1;}
            }
            System.out.println("The pot : "+ pot);
            System.out.println("Player "+ player);
            System.out.println("Coins remaining : "+ Bets[player]);
            
            if (Checking){
        System.out.println("To Bet Press 1");
        System.out.println("To Check Press 2");
        System.out.println("To Fold Press 3");
        int input = sc.nextInt();
        if (input == 1){
            Checking = false;
            Bet(player, Bets);
        } //TO Bet
        if (input == 2){
            clearScreen();
            Checking = true;} //TO Check
            
            if (input == 3){
             Folded[player] = true;}
        }
         
// ---------------------------------------------------------------------------------------------------------------------
        else{
            if (playersave == player){break;}
            System.out.println("To Raise Press 1");
            System.out.println("To Call Press 2");
            System.out.println("To Fold Press 3");
            int input = sc.nextInt();
            
        if (input == 1){
            Raise(player, Bets);
            playersave = player;
        } //TO Raise
        
        if (input == 2){
            if (PastBets[player] != 0){
                clearScreen();
            int count = player; //if the player befor folded this can look deeper without changing player
            if (Folded[player-1]){count-=1;}
        if (Bets[count]+PastBets[player] > PastBets[count-1]){
            System.out.println("You don't have that type of cash");
            input = 0;
        }
        if (count-1 == 0){count = 4;}
        Bets[player] -= (PastBets[count-1]-PastBets[player]);
        int x = (PastBets[count-1]-PastBets[player]);
        PastBets[player] = PastBets[count-1];
        pot += x;
            }
            
            clearScreen();
            int count = player;
            if (Folded[player-1]){count-=1;}
        if (Bets[count] > PastBets[count-1]){
            System.out.println("You don't have that type of cash");
            input = 0;
        }
        PastBets[player] = PastBets[count-1];
        Bets[count] -= PastBets[count-1];
        pot += PastBets[count-1];
        } //TO Call
        
         if (input == 3){
             Folded[player] = true;
         }
         
         if (playersave != 0 && player >= 4){
             player = 0;
         }
            } 
        }
        for (int count = 1; count < 5; count++) {
            PastBets[count] = 0;
        }
    }
    
    public void Hands(int turn){
        Flop(turn);
        for (int player = 1; player <= 4; player++){
            clearScreen();
	
        System.out.println("Player "+ player);
            for (int card = 1; card <= 2; card++){
                if(card == 1){
                try {Thread.sleep(5000);}
        catch (Exception e){System.out.println(e);}
        
        Players[player][1] = Cards();
        yourCard = "";
        Board(turn);
        System.out.println("Your Hand : ");
    System.out.println("---------- //////////");
	System.out.println("|"+(Players[player][1]).substring(1,2)+"       | //////////");
	System.out.println("|        | //////////");
	System.out.println("|    "+(Players[player][1]).substring(0,1)+"   | //////////");
	System.out.println("|        | //////////");
	System.out.println("|       "+(Players[player][1]).substring(1,2)+"| //////////");
	System.out.println("---------- //////////");
    }
        if (card == 2){
        Players[player][2] = Cards();
        yourCard = "";
        System.out.println(Players[player][2]);
        clearScreen();
        Board(turn);
        System.out.println("Your Hand : ");
    System.out.println("---------- ---------- ");
	System.out.println("|"+(Players[player][1]).substring(1,2)+"       | |"+(Players[player][2]).substring(1,2)+"       | ");
	System.out.println("|        | |        | ");
	System.out.println("|    "+(Players[player][1]).substring(0,1)+"   | |    "+(Players[player][2]).substring(0,1)+"   | ");
	System.out.println("|        | |        | ");
	System.out.println("|       "+(Players[player][1]).substring(1,2)+"| |       "+(Players[player][2]).substring(1,2)+"| ");
	System.out.println("---------- ---------- ");
        }
        try {Thread.sleep(2000);}
       catch (Exception e){System.out.println(e);}
            }
            if (player != 4){
            boolean t = true;
            while (t){
                if (player != 4){
            System.out.println("Pass to Player "+(player+1)+" press 1");
                }
                else{System.out.println("Press 1 to move to the Flop");}
            int input = sc.nextInt();
            if (input == 1){t=false;}
            else {
                        t = true;
                    System.out.println("Need a second? Alright.");
                try {Thread.sleep(5000);}
        catch (Exception e){System.out.println(e);}
            }
            }
            }
            clearScreen();
        }
    }
    
    public void show(){
        for (int count = 1; count < 5; count++){
            System.out.println("Player : " + count);
            for (int count1 = 1; count1 <= 2; count1++){
                System.out.println(Players[count][count1]);
            }
        }
        System.out.println("Board : ");
        for (int count = 1; count < 5; count++){
            System.out.println(Board[count]);
        }
        System.out.println(UsedCards);
        System.out.println("Hey who won? player...");
        int input = sc.nextInt();
        Bets[input] += pot;
        pot = 0;
        System.out.println("CONGRAJULATIONS : PLAYER " + input);
        try {Thread.sleep(5000);}
        catch (Exception e){System.out.println(e);}
        System.out.println("\nReturn Home (Any number except 0)");
        input = sc.nextInt();
        if (input < 0 || input > 0){clearScreen();}
    }
    
    public void Flop(int turn){
        if (turn == 1){
    System.out.println("---------- ");
	System.out.println("|        | ");
	System.out.println("|        | ");
	System.out.println("|  Deck  | ");
	System.out.println("|        | ");
	System.out.println("|        | ");
	System.out.println("---------- ");
	System.out.println("Flop :");
        for (int count = 1; count < 4; count++){
            Board[count] = Cards();
            
            try {Thread.sleep(500);}
        catch (Exception e){System.out.println(e);}
        
    System.out.println("---------- ");
	System.out.println("|"+(Board[count]).substring(1,2)+"       | ");
	System.out.println("|        | ");
	System.out.println("|    "+(Board[count]).substring(0,1)+"   | ");
	System.out.println("|        | ");
	System.out.println("|       "+(Board[count]).substring(1,2)+"| ");
	System.out.println("---------- ");
	yourCard = "";
	try {Thread.sleep(500);}
        catch (Exception e){System.out.println(e);}
            }
        }
        if (turn >= 2){
            Board[4] = Cards();
            try {Thread.sleep(2000);}
        catch (Exception e){System.out.println(e);}
    System.out.println("---------- ");
	System.out.println("|"+(Board[4]).substring(1,2)+"       | ");
	System.out.println("|        | ");
	System.out.println("|    "+(Board[4]).substring(0,1)+"   | ");
	System.out.println("|        | ");
	System.out.println("|       "+(Board[4]).substring(1,2)+"| ");
	System.out.println("---------- ");
	yourCard = "";
        }
        if (turn >= 3){
            Board[5] = Cards();
            try {Thread.sleep(2000);}
        catch (Exception e){System.out.println(e);}
    System.out.println("---------- ");
	System.out.println("|"+(Board[5]).substring(1,2)+"       | ");
	System.out.println("|        | ");
	System.out.println("|    "+(Board[5]).substring(0,1)+"   | ");
	System.out.println("|        | ");
	System.out.println("|       "+(Board[5]).substring(1,2)+"| ");
	System.out.println("---------- ");
	try {Thread.sleep(2000);}
        catch (Exception e){System.out.println(e);}
	yourCard = "";
        }
    }
    
    public void Board(int turn){
        if (turn == 1){
            System.out.println("Board :");
    System.out.println("---------- ---------- ---------- ---------- ////////// ////////// ");
	System.out.println("|        | |"+(Board[1]).substring(1,2)+"       | |"+(Board[2]).substring(1,2)+"       | |"+(Board[3]).substring(1,2)+"       | ////////// ////////// ");
	System.out.println("|        | |        | |        | |        | ////////// ////////// ");
	System.out.println("|  Deck  | |    "+(Board[1]).substring(0,1)+"   | |    "+(Board[2]).substring(0,1)+"   | |    "+(Board[3]).substring(0,1)+"   | ////////// ////////// ");
	System.out.println("|        | |        | |        | |        | ////////// ////////// ");
	System.out.println("|        | |       "+(Board[1]).substring(1,2)+"| |       "+(Board[2]).substring(1,2)+"| |       "+(Board[3]).substring(1,2)+"| ////////// ////////// ");
	System.out.println("---------- ---------- ---------- ---------- ////////// ////////// ");
        }
        if (turn >= 2){
            Board[4] = Cards();
            try {Thread.sleep(500);}
        catch (Exception e){System.out.println(e);}
        System.out.println("Board :");
    System.out.println("---------- ---------- ---------- ---------- ---------- ////////// ");
	System.out.println("|        | |"+(Board[1]).substring(1,2)+"       | |"+(Board[2]).substring(1,2)+"       | |"+(Board[3]).substring(1,2)+"       | |"+(Board[4]).substring(1,2)+"       | ////////// ");
	System.out.println("|        | |        | |        | |        | |        | ////////// ");
	System.out.println("|  Deck  | |    "+(Board[1]).substring(0,1)+"   | |    "+(Board[2]).substring(0,1)+"   | |    "+(Board[3]).substring(0,1)+"   | |    "+(Board[4]).substring(0,1)+"   | ////////// ");
	System.out.println("|        | |        | |        | |        | |        | ////////// ");
	System.out.println("|        | |       "+(Board[1]).substring(1,2)+"| |       "+(Board[2]).substring(1,2)+"| |       "+(Board[3]).substring(1,2)+"| |       "+(Board[4]).substring(1,2)+"| ////////// ");
	System.out.println("---------- ---------- ---------- ---------- ---------- ////////// ");
    
	yourCard = "";
        }
        if (turn >= 3){
            Board[5] = Cards();
            try {Thread.sleep(500);}
        catch (Exception e){System.out.println(e);}
        System.out.println("Board :");
    System.out.println("---------- ---------- ---------- ---------- ---------- ---------- ");
	System.out.println("|        | |"+(Board[1]).substring(1,2)+"       | |"+(Board[2]).substring(1,2)+"       | |"+(Board[3]).substring(1,2)+"       | |"+(Board[4]).substring(1,2)+"       | |"+(Board[5]).substring(1,2)+"       | ");
	System.out.println("|        | |        | |        | |        | |        | |        | ");
	System.out.println("|  Deck  | |    "+(Board[1]).substring(0,1)+"   | |    "+(Board[2]).substring(0,1)+"   | |    "+(Board[3]).substring(0,1)+"   | |    "+(Board[4]).substring(0,1)+"   | |    "+(Board[5]).substring(0,1)+"   | ");
	System.out.println("|        | |        | |        | |        | |        | |        | ");
	System.out.println("|        | |       "+(Board[1]).substring(1,2)+"| |       "+(Board[2]).substring(1,2)+"| |       "+(Board[3]).substring(1,2)+"| |       "+(Board[4]).substring(1,2)+"| |       "+(Board[5]).substring(1,2)+"| ");
	System.out.println("---------- ---------- ---------- ---------- ---------- ---------- ");
	yourCard = "";
        }
    }
    
    public String Cards(){
         int num = r.nextInt(13)+1;
         int suit = r.nextInt(4)+1;
         
switch (num){
	    case 1: yourCard += "A";
	    break;
	    case 2: yourCard += "2";
	    break;
	    case 3: yourCard += "3";
	    break;
	    case 4: yourCard += "4";
	    break;
	    case 5: yourCard += "5";
	    break;
	    case 6: yourCard += "6";
	    break;
	    case 7: yourCard += "7";
	    break;
	    case 8: yourCard += "8";
	    break;
	    case 9: yourCard += "9";
	    break;
	    case 10: yourCard += "T";
	    break;
	    case 11: yourCard += "J";
	    break;
	    case 12: yourCard += "Q";
	    break;
	    case 13: yourCard += "K";
	    break;
	}
switch (suit){
	    case 1: yourCard += "♠️";
	    break;
	    case 2: yourCard += "♥️";
	    break;
	    case 3: yourCard += "♣️";
	    break;
	    case 4: yourCard += "♦️";
        }
        if (UsedCards.contains(yourCard)){
            yourCard = "";
            Cards();
        }
        UsedCards.add(yourCard);
        return(yourCard);
        
         }
    }
