import random

def create_rand():
    num = random.randint(1, 3)
    return num
def createBlock(rand, Grid_height, Grid_length, empty_grid_placeholder):
    block = create_Grid(3, Grid_length, empty_grid_placeholder)
    
    if rand == 1: # T block
        block[0][2] = "a"
        block[0][3] = "a"
        block[0][4] = "a"
        block[1][3] = "a"

    if rand == 2: # | block
        block[0][3] = "a"
        block[1][3] = "a"
        block[2][3] = "a"

    if rand == 3: # stair block
        block[0][3] = "a"
        block[1][3] = "a"
        block[1][4] = "a"
    return block
def create_Grid(height, width, empty_grid_placeholder):
    block = []
    col = []
    for i in range(height):
        for j in range(width):
            col.append(empty_grid_placeholder)
        block.append(col)
        col = []
    return block
def create_temp_grid(height, width, Grid):
    block = []
    col = []
    for i in range(height):
        for j in range(width):
            col.append(Grid[i][j])
        block.append(col)
        col = []
    return block
def stop_condition(Grid_height,Grid_length,Grid): 
    # This returns a True if block needs to stop or False if not
    # it checks for last row or s below the value
    Static_bool = False
    for i in range(Grid_height):
        for j in range(Grid_length):
            if Grid[Grid_height-i-1][j] == "a":
                if i == 0:
                    Static_bool = True
                else:
                    if Grid[Grid_height-i][j] == "s": # no -1 to check under the block
                        Static_bool = True

    return Static_bool

def lose_condition(Grid_height,Grid_length,Grid): # Checks if any static blocks are in the spawn area
    lose_bool = False
    for i in range(3): # 3 is the size of the spawn area *Make it a variable*
        for j in range(Grid_length):
            if Grid[i][j] == "s":
                lose_bool = True
    return lose_bool

def UserInput(): # takes user input and returns WASD
    Valid = False
    while not Valid:
        user = str(input())
        user = user.strip()
        if user == "W" or user == "A" or user == "S" or user == "D":
            return user
        elif user == "w" or user == "a" or user == "s" or user == "d":
            user = user.upper()
            return user
        else:
            print("non valid input. Please type W , A , S , or D")

def Downward_Mouvement_Active(Grid_height, Grid_length, empty_grid_placeholder, Grid): # checks stop condition and moves down
    if stop_condition(Grid_height, Grid_length, Grid):
        return Grid
    else:
        for i in range(Grid_height):
            for j in range(Grid_length):
                if Grid[Grid_height-i-1][j] == "a":
                    Grid[Grid_height-i-1][j] = empty_grid_placeholder
                    Grid[Grid_height-i][j] = "a"
    return Grid

def PlayerInput_stop_condition(Grid_height,Grid_length, Grid, user): # checks stop condition left and right
    # True means dont move, False means you can
    Static_bool = False
    for i in range(Grid_height):
        for j in range(Grid_length):

            if user == "A": # Moving Left
                if Grid[Grid_height-i-1][j] == "a":
                    if j == 0: # checks to the left of j f
                        Static_bool = True   
                    elif Grid[Grid_height-i-1][j-1]  =="s":
                        Static_bool = True

            if user == "D": # Moving Right
                if Grid[Grid_height-i-1][j] == "a":
                    if j+1 == Grid_length:
                        Static_bool = True
                    elif Grid[Grid_height-i-1][j+1] == "s":
                        Static_bool = True

    return Static_bool

def Player_input_Mouvement(Grid_height,Grid_length, Grid, empty_grid_placeholder, user): # 2 if statements checking for user input specific input stop condidtion
    if PlayerInput_stop_condition(Grid_height, Grid_length, Grid, user):
        return Grid
    else:
        for j in range(Grid_length):    
            for i in range(Grid_height):
                if user == "A":
                    if Grid[Grid_height-i-1][j] == "a":

                        Grid[Grid_height-i-1][j] = empty_grid_placeholder
                        Grid[Grid_height-i-1][j-1] = "a"
                if user == "D":
                    if Grid[Grid_height-i-1][Grid_length-j-1] == "a":

                        Grid[Grid_height-i-1][Grid_length-j-1] = empty_grid_placeholder
                        Grid[Grid_height-i-1][Grid_length-j] = "a"
    return Grid
    
def Static_Grid(Grid_height, Grid_length, Grid):
    for i in range(Grid_height):
        for j in range(Grid_length):
            if Grid[Grid_height-i-1][j] == "a":
                Grid[Grid_height-i-1][j] = "s"
    return Grid

def Change_Score(Score, Grid_height,Grid_length, Grid):
    
    for i in range(Grid_height):
        num_static_blocks = 0            
        for j in range(Grid_length):
            if Grid[Grid_height-i-1][j] == "s":
                num_static_blocks+=1
        if num_static_blocks == Grid_length:
            Score+=100
        num_static_blocks = 0
            
    return Score

def Break_Static(Grid_height,Grid_length, Grid, empty_grid_placeholder):
        
    for full_row_height in range(Grid_height):
        num_static_blocks = 0            
        for j in range(Grid_length):
            if Grid[Grid_height-full_row_height-1][j] == "s":
                num_static_blocks+=1

        if num_static_blocks == Grid_length: # not -1 since it will increment including the 0
            for r in range(Grid_length):
                Grid[Grid_height-full_row_height-1][r] = empty_grid_placeholder # Replace all static blocks in row
    return Grid    
                        
def Move_Static(Grid, Grid_height, Grid_length, empty_grid_placeholder):

    for a in range(Grid_height): # This works like Original tetris and removes the row entirely
                                # Then it adds it back to the top with insert
        num_empty_blocks = 0            
        for b in range(Grid_length):
            if Grid[a][b] == empty_grid_placeholder:
                num_empty_blocks+=1
        if num_empty_blocks == Grid_length:
            Grid.pop(a)
            Grid.insert(0, [empty_grid_placeholder] * Grid_length)

    return Grid

def Record_Scores(Score, Player_Name):
    with open("Scores.txt" , "a") as l:
        l.write(Player_Name + " : " + Score + "\n")

def Read_Scores():
    with open("Scores.txt" , "r") as r:
        all_scores = r.readlines()
        for i in range(len(all_scores)):
            all_scores[i] = all_scores[i].strip()
            print(all_scores[i])

def main():
    Grid_length = 7 # Needs to be 5 or more
    Grid_height = 5 # needs to be 3 or more
    empty_grid_placeholder = "-"
    Score = 0

    Grid = create_Grid(Grid_height,Grid_length,empty_grid_placeholder)

    win = True

    while win: # This is where the game loops each round aka per block
        rand = create_rand()  
        activeblock = createBlock(rand, Grid_height, Grid_length, empty_grid_placeholder)
        for i in range(3): # This is adding the block to the spawn area
            Grid[i] = activeblock[i]
            
        temp_Grid = [] # this code is for each player mouvement and screen update
        while temp_Grid != Grid: # while loop tracks if the Grid stops changing aka active block stops moving
            temp_Grid = create_temp_grid(Grid_height, Grid_length, Grid)
            
            user = UserInput()
            Grid = Player_input_Mouvement(Grid_height,Grid_length, Grid, empty_grid_placeholder, user)
            Grid = Downward_Mouvement_Active(Grid_height, Grid_length, empty_grid_placeholder, Grid)
            
            for i in range(Grid_height):
                print(Grid[i])

        Grid = Static_Grid(Grid_height, Grid_length, Grid)
        Score = Change_Score(Score, Grid_height,Grid_length, Grid)

        temp_Grid = create_temp_grid(Grid_height, Grid_length, Grid) # we dont want to move pieces unless we won some points
        Grid = Break_Static(Grid_height,Grid_length, Grid, empty_grid_placeholder)

        if temp_Grid != Grid:
            Grid = Move_Static(Grid, Grid_height, Grid_length, empty_grid_placeholder)

        if lose_condition(Grid_height,Grid_length,Grid):
            win = False

        for i in range(Grid_height):
                print(Grid[i])
    
    print("You Lose!")      
    Score = str(Score)
    Player_Name = str(input("Your Name: "))
    Record_Scores(Score, Player_Name)
    Read_Scores()
    print("\n\nYour Final Score: "+Score)




if __name__ == "__main__":
    main()