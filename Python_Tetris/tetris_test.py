import pytest

from tetris import (
    create_rand,
    createBlock,
    create_Grid,
    create_temp_grid,
    stop_condition,
    lose_condition,
    UserInput, # Test coverage
    Downward_Mouvement_Active,
    PlayerInput_stop_condition,
    Player_input_Mouvement,
    Static_Grid,
    Change_Score,
    Break_Static,
    Move_Static,
    Record_Scores, # Test coverage
    Read_Scores 
)

def test_create_rand():
    num = create_rand()
    assert 1 <= num <= 3

def test_create_Grid():

    Grid_length = 5 # Needs to be 5 or more
    Grid_height = 7 # needs to be 3 or more
    empty_grid_placeholder = "-"

    test_grid_empty = [
    ["-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-"]]

    assert create_Grid(Grid_height, Grid_length, empty_grid_placeholder) == test_grid_empty

    Grid_length = 10 # Needs to be 5 or more
    Grid_height = 4 # needs to be 3 or more
    empty_grid_placeholder = "/"

    test_grid_4x10 = [
    ["/", "/", "/", "/", "/", "/", "/", "/", "/", "/"],
    ["/", "/", "/", "/", "/", "/", "/", "/", "/", "/"],
    ["/", "/", "/", "/", "/", "/", "/", "/", "/", "/"],
    ["/", "/", "/", "/", "/", "/", "/", "/", "/", "/"]]

    assert create_Grid(Grid_height, Grid_length, empty_grid_placeholder) == test_grid_4x10

    Grid_length = 2 # Needs to be 5 or more
    Grid_height = 2 # needs to be 3 or more
    empty_grid_placeholder = "0"

    test_grid_2x2 = [
    ["0", "0"],
    ["0", "0"]]

    assert create_Grid(Grid_height, Grid_length, empty_grid_placeholder) == test_grid_2x2

    Grid_length = 1 # Needs to be 5 or more
    Grid_height = 1 # needs to be 3 or more
    empty_grid_placeholder = "."

    Empty_grid = [["."]]

    assert create_Grid(Grid_height, Grid_length, empty_grid_placeholder) == Empty_grid

def test_createBlock():
    Grid_length = 5 # Needs to be 5 or more
    empty_grid_placeholder = "-"

    T_block = [
    ["-", "-", "a", "a", "a"], 
    ["-", "-", "-", "a", "-"],  
    ["-", "-", "-", "-", "-"]]
    
    assert createBlock(1, 7, Grid_length, empty_grid_placeholder) == T_block

    l_block = [
    ["-", "-", "-", "a", "-"],
    ["-", "-", "-", "a", "-"],  
    ["-", "-", "-", "a", "-"]]

    assert createBlock(2, 7, Grid_length, empty_grid_placeholder) == l_block

    stair_block = [
    ["-", "-", "-", "a", "-"],  
    ["-", "-", "-", "a", "a"],  
    ["-", "-", "-", "-", "-"]]

    assert createBlock(3, 7, Grid_length, empty_grid_placeholder) == stair_block

def test_create_temp_grid():
    Grid_length = 7 # Needs to be 5 or more
    Grid_height = 5 # needs to be 3 or more


    original_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "a", "a", "a", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"], 
    ["-", "-", "-", "-", "-", "-", "-"], 
    ["s", "s", "s", "s", "s", "s", "s"]]

    assert create_temp_grid(Grid_height, Grid_length, original_grid) == original_grid

    Grid_length = 6 # Needs to be 5 or more
    Grid_height = 4 # needs to be 3 or more

    original_MT_grid = [
    ["-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-"], 
    ["-", "-", "-", "-", "-", "-"] ]

    assert create_temp_grid(Grid_height, Grid_length, original_MT_grid) == original_MT_grid

    Grid_length = 1 # Needs to be 5 or more
    Grid_height = 1 # needs to be 3 or more
    Null_grid = [["-"]]
    assert create_temp_grid(Grid_height, Grid_length, Null_grid) == Null_grid

    Grid_length = 0 # Needs to be 5 or more
    Grid_height = 0 # needs to be 3 or more
    MT_grid = []

    assert create_temp_grid(Grid_height, Grid_length, MT_grid) == MT_grid

def test_stop_condition():

    Grid_length = 7 # Needs to be 5 or more
    Grid_height = 5 # needs to be 3 or more

    stop_grid_true = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "a", "-", "-", "-", "-"],
    ["-", "-", "s", "s", "s", "-", "-"],
    ["-", "-", "-", "s", "-", "-", "-"]]

    assert stop_condition(Grid_height,Grid_length,stop_grid_true) == True

    stop_grid_bottom = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "a", "-", "-", "-", "-"]]

    assert stop_condition(Grid_height,Grid_length,stop_grid_bottom) == True

    stop_grid_false = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "a", "-", "-", "-", "-"],
    ["-", "-", "a", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"], 
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert stop_condition(Grid_height,Grid_length,stop_grid_false) == False

    stop_grid_no_active = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert stop_condition(Grid_height,Grid_length,stop_grid_no_active) == False

def test_lose_condition():
    Grid_length = 5 # Needs to be 5 or more
    Grid_height = 7 # needs to be 3 or more

    lose_grid_true = [
    ["-", "-", "s", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert lose_condition(Grid_height,Grid_length,lose_grid_true) == True

    lose_grid_false = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "a", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "s", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert lose_condition(Grid_height,Grid_length,lose_grid_false) == False

    lose_grid_none = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert lose_condition(Grid_height,Grid_length,lose_grid_none) == False
    
def test_Downward_Mouvement_Active():

    Grid_length = 7 # Needs to be 5 or more
    Grid_height = 5 # needs to be 3 or more
    empty_grid_placeholder = "-"

    given_grid1 = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    output_grid1 = [ # check if blocks will move down
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"], 
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Downward_Mouvement_Active(Grid_height, Grid_length, empty_grid_placeholder, given_grid1) == output_grid1

    given_grid2 = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"],
    ["-", "-", "-", "s", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    output_grid2 = [ # check if active will move past static blocks
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"],
    ["-", "-", "-", "s", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Downward_Mouvement_Active(Grid_height, Grid_length, empty_grid_placeholder, given_grid2) == output_grid2

    given_grid3 = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"]]

    output_grid3 = [ # checks if active block will move on the 7th rank
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"]
]

    assert Downward_Mouvement_Active(Grid_height, Grid_length, empty_grid_placeholder, given_grid3) == output_grid3

def test_PlayerInput_stop_condition():
    Grid_length = 7 # Needs to be 5 or more
    Grid_height = 5 # needs to be 3 or more
    user = "A" # Left

    left_allowed_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "a", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    
    assert PlayerInput_stop_condition(Grid_height,Grid_length, left_allowed_grid, user) == False

    left_blocked_wall_grid = [
    ["a", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert PlayerInput_stop_condition(Grid_height,Grid_length, left_blocked_wall_grid, user) == True

    left_blocked_static_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["s", "a", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert PlayerInput_stop_condition(Grid_height,Grid_length, left_blocked_static_grid, user) == True

    user = "D" #Right

    right_allowed_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "a", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert PlayerInput_stop_condition(Grid_height,Grid_length, right_allowed_grid, user) == False

    right_blocked_wall_grid = [
    ["-", "-", "-", "-", "-", "-", "a"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert PlayerInput_stop_condition(Grid_height,Grid_length, right_blocked_wall_grid, user) == True

    right_blocked_static_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "a", "s"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert PlayerInput_stop_condition(Grid_height,Grid_length, right_blocked_static_grid, user) == True

def test_Player_input_Mouvement():
    Grid_length = 7 # Needs to be 5 or more
    Grid_height = 5 # needs to be 3 or more
    empty_grid_placeholder = "-"
    user = "A" # Left

    move_left_single_before = [
    ["-", "-", "a", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    move_left_single_after = [
    ["-", "a", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]
    
    assert Player_input_Mouvement(Grid_height,Grid_length, move_left_single_before, empty_grid_placeholder, user) == move_left_single_after

    move_left_multi_before = [
    ["-", "-", "a", "a", "a", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    move_left_multi_after = [
    ["-", "a", "a", "a", "-", "-", "-"],
    ["-", "-", "a", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Player_input_Mouvement(Grid_height,Grid_length, move_left_multi_before, empty_grid_placeholder, user) == move_left_multi_after


    user = "D" #Right
    move_right_single_before = [
    ["-", "-", "a", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    move_left_single_after = [
    ["-", "-", "-", "a", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]
    
    assert Player_input_Mouvement(Grid_height,Grid_length, move_right_single_before, empty_grid_placeholder, user) == move_left_single_after


    move_right_multi_before = [
    ["-", "-", "a", "a", "a", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    move_right_multi_after = [
    ["-", "-", "-", "a", "a", "a", "-"],
    ["-", "-", "-", "-", "a", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Player_input_Mouvement(Grid_height,Grid_length, move_right_multi_before, empty_grid_placeholder, user) == move_right_multi_after

def test_Static_Grid():
    Grid_length = 7 # Needs to be 5 or more
    Grid_height = 5 # needs to be 3 or more

    empty_grid_active = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Static_Grid(Grid_height, Grid_length, empty_grid_active) == empty_grid_active

    single_grid_active = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    single_grid_static = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "s", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Static_Grid(Grid_height, Grid_length, single_grid_active) == single_grid_static

    multi_grid_active = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"],
    ["-", "-", "a", "a", "a", "-", "-"],
    ["-", "-", "a", "-", "a", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    multi_grid_static = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "s", "-", "-", "-"],
    ["-", "-", "s", "s", "s", "-", "-"],
    ["-", "-", "s", "-", "s", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Static_Grid(Grid_height, Grid_length, multi_grid_active) == multi_grid_static

    mixed_grid_before = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "a", "-", "-", "-"],
    ["-", "-", "s", "s", "a", "-", "-"],
    ["-", "-", "s", "-", "s", "a", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    mixed_grid_after = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "s", "-", "-", "-"],
    ["-", "-", "s", "s", "s", "-", "-"],
    ["-", "-", "s", "-", "s", "s", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Static_Grid(Grid_height, Grid_length, mixed_grid_before) == mixed_grid_after

def test_Change_Score():
    Grid_length = 7 # Needs to be 5 or more
    Grid_height = 5 # needs to be 3 or more

    Score_initial = 0
    Score_final = 0
    MT_row_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Change_Score(Score_initial, Grid_height,Grid_length, MT_row_grid) == Score_final

    Score_initial = 0
    Score_final = 100
    second_row_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "s"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Change_Score(Score_initial, Grid_height,Grid_length, second_row_grid) == Score_final

    Score_initial = 0
    Score_final = 200
    second_row_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "-"],
    ["s", "s", "s", "s", "s", "s", "s"],
    ["s", "s", "s", "s", "s", "s", "s"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Change_Score(Score_initial, Grid_height,Grid_length, second_row_grid) == Score_final

    Score_initial = 0
    Score_final = 300
    second_row_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "s", "-", "s", "-", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "s"],
    ["s", "s", "s", "s", "s", "s", "s"],
    ["s", "s", "s", "s", "s", "s", "s"]]

    assert Change_Score(Score_initial, Grid_height,Grid_length, second_row_grid) == Score_final

def test_Break_Static():
    Grid_length = 7 # Needs to be 5 or more
    Grid_height = 5 # needs to be 3 or more
    empty_grid_placeholder = "-"

    break_yes_grid_input = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "s", "-", "-", "s", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "s"],
    ["s", "-", "-", "-", "-", "-", "s"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    break_yes_grid_output = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "s", "-", "-", "s", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["s", "-", "-", "-", "-", "-", "s"],
    ["-", "-", "-", "-", "-", "-", "-"]]
    assert Break_Static(Grid_height,Grid_length, break_yes_grid_input, empty_grid_placeholder) == break_yes_grid_output

    break_yes_grid_two_input = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "s", "-", "-", "s", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "s"],
    ["s", "-", "-", "-", "-", "-", "s"],
    ["s", "s", "s", "s", "s", "s", "s"]]

    break_yes_grid_two_output = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "s", "-", "-", "s", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["s", "-", "-", "-", "-", "-", "s"],
    ["-", "-", "-", "-", "-", "-", "-"]]
    assert Break_Static(Grid_height,Grid_length, break_yes_grid_two_input, empty_grid_placeholder) == break_yes_grid_two_output

    break_no_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["s", "-", "s", "-", "-", "s", "-"],
    ["s", "s", "-", "s", "s", "-", "s"],
    ["-", "-", "-", "-", "s", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]
    assert Break_Static(Grid_height,Grid_length, break_no_grid, empty_grid_placeholder) == break_no_grid
    
    break_none = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]
    assert Break_Static(Grid_height,Grid_length, break_none, empty_grid_placeholder) == break_none

    grid_active = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["a", "a", "a", "a", "a", "a", "a"]]
    assert Break_Static(Grid_height,Grid_length, grid_active, empty_grid_placeholder) == grid_active

def test_Move_Static():

    Grid_length = 7 # Needs to be 5 or more
    Grid_height = 5 # needs to be 3 or more
    empty_grid_placeholder = "-"

    empty_grid = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    assert Move_Static(empty_grid, Grid_height, Grid_length, empty_grid_placeholder) == empty_grid

    input_grid_1 = [ # Just broke a line moving all "s" down
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "s", "-", "s", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "s"]]

    output_grid_1 = [
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "s", "-", "s", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "-"],
    ["-", "-", "-", "-", "-", "-", "s"]]

    assert Move_Static(input_grid_1, Grid_height, Grid_length, empty_grid_placeholder) == output_grid_1

    input_grid_2 = [ # Just broke a line at the bottom moving all "s" down
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "s", "-", "s", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "-"],
    ["s", "-", "s", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    output_grid_2 = [ 
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "s", "-", "s", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "-"],
    ["s", "-", "s", "-", "-", "-", "-"]]

    assert Move_Static(input_grid_2, Grid_height, Grid_length, empty_grid_placeholder) == output_grid_2

    input_grid_3 = [ # Just broke 2 lines at the bottom moving all "s" down
    ["-", "-", "-", "-", "-", "-", "s"],
    ["-", "-", "s", "-", "s", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"]]

    output_grid_3 = [ 
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-", "-", "s"],
    ["-", "-", "s", "-", "s", "-", "-"],
    ["s", "s", "s", "s", "s", "s", "-"]]

    assert Move_Static(input_grid_3, Grid_height, Grid_length, empty_grid_placeholder) == output_grid_3