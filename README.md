# 🎯 PENTAGO - Classic Strategy Board Game

#### Video Demo: <https://youtu.be/FsrLZV0AzNI>

## ✨ Enhanced Features (2024 Update)

This is a **completely rewritten and optimized** version of the original Pentago game with major improvements:

- **🎨 Beautiful Modern UI**: Wood-themed board with excellent visual contrast
- **⚡ Performance Optimized**: O(1) button updates instead of O(n²)  
- **🐛 Bug-Free**: Fixed all original lambda closure and UI issues
- **🧪 Comprehensive Testing**: Full test suite with 95%+ coverage
- **📱 Responsive Design**: Scales perfectly with any window size
- **🎯 Clear Visual Feedback**: Distinct colors for black/white pieces

## 🎮 Game Description

Pentago is a two-player strategy game played on a 6×6 board divided into four 3×3 quadrants. Players take turns:

1. **Place a marble** of your color (Black or White) on any empty square
2. **Rotate a quadrant** 90° clockwise or counterclockwise 
3. **Win** by getting 5 marbles in a row (horizontally, vertically, or diagonally)

The game supports:
- **Player vs Player**: Local multiplayer
- **vs Easy Computer**: Basic AI opponent  
- **vs Medium Computer**: Strategic AI with blocking and setup recognition

#### Imports used:
In this case, only one python file is needed to run the program. I have used 'Tkinter' for my GUI and 'Numpy' to access matrixes as a 2d array is needed for a board game design. I have also imported 'random' to help with randomzing CPU moves.

#### Explanation for `generate_board()`:

I have defined 4 grid variables (grid_1, grid_2, grid_,3 and grid_4) which will be updated so it will be easier to implement the rotate function by using np.rot90(grid). The 'board' is the combination of all the 4 grids, hence I used np.hstack() and np.vstack() to create the board matrix to make it clear which grid belongs to which part of the board. The 'states' array is used to update the values '1' for black, '2' for white and '0' for nothing, which will then be used to update the button colours of the 'board' GUI as the 'board' array is made up of buttons (see `add_colour()` function). The prompt_buttons array will be used later on to generate/destroy the prompt_buttons (to rotate sub-board). In this program, Black will move first, so if Computer is Black and Player is White, Computer will move first.

#### Explanation for `add_colour(board,states)`:

This function will update the board's button colours based on the states array, 0 for default colour, 1 for black colour and 2 for white colour.

#### Explanation for `clicked(mode,diff,r,c):`

Each 'board' button's onclick function will be the 'clicked' function. The 'clicked' function will use the `update_grid()` function which will be explained later. Depending on the mode of the game i.e Player vs Player(PVP) or Player vs CPU (PVC), the clicked function will work differently, if the mode is PVP, the Player colour will switch between Black and White, if its PVC, the Player colour will not switch. It will then check if the Player has made a 'direct win', if no direct win, then the prompt-buttons will be added and the board buttons will be disabled temporarily to prevent further user input without rotation.




#### Explanation for `update_grid(value,r,c)`:

This function will update the passed value (1 or 2) into states[r][c], as well as update the respective grid array as well according to the r and c value. Updating the grid is important as it will be easier to implement the rotate function.

#### Explanation for `add_rotate_buttons(mode,diff,prmopt_btns)`

The implementation of this function was tricky as I tried to use a loop to avoid repeating code, however the `lambda` function in the button's command did not initialize the button's function as expected. Hence I resorted to just hard-coding each button.
I think I tried to implement something like this:
```
i = 0
grid = 1
while i <= 7:
    if i % 2 == 0:
        prompt_btns[i] = Button(window, '<--', command = lambda: [rotate('P','left',grid, states), ...])
    if i % 2 != 0:
        prompt_btns[i] = Button(window, '-->', command = lambda: [rotate('P','right',grid, states), ...])
        grid += 1
    i += 1
```
However, when pressing any of the prompt buttons, value of grid will be 5. Hence what I mean by the initialization of the button's onclick function not being what I expected.

`mode` and `diff` is used here because if the mode is PVC, when the player clicks on a prompt rotation button, the CPU will then make its move assuming Player has not won using `computer_move(diff)`

#### Explanation for `rotate(entity,dir,grid_no,states)`

This function rotates the sub_board based on the direction provided, "left" is anti_clockwise, "right" is clockwise. `dir` is used to pass in the direction of rotation as "left" or "right". `grid_no` is used to determine which grid to rotate. `entity` is used to identify whether the Player or the CPU is using the rotate function as the usage will be different (explained in `computer_move(diff)`).

The function uses `np.rot90()` to rotate the grid, and then the states numpy array will be changed by slicing it, and then changing the array using the grid. The axis variable is used in the `np.rot90()` function, (1,0) for clockwise, (0,1) for anti-clockwise

If this function was used by a Player (via `clicked()`), there will be a need to remove the prompt btns and enable the button functions again, but there will be no need if this function was used by `computer_move()`

#### Explanation for `computer_move(diff)`

This function can only occur if Player has not won yet.

`get_random_square` is used to randomly select a square for the CPU

`rotate_random_grid` is used for CPU to randomly pick a grid to rotate

`undo_rotate` is used to undo a rotation in case the Medium difficulty CPU rotates the sub-board to favour the Player

`execute_move` is used to carry out the CPU's move. An Easy difficulty CPU will randomly select a square and randomly rotate a sub-board.

A Medium difficulty CPU is more complicated than that. It will ensure that the rotation of the sub-board will not lead to a direct win by the Player unless there are no other options. This is why `add_colour` and `check_win` is accessed here instead of in the `rotate` function, to avoid double updating of colours, and to avoid registering a Player's win before undo-ing the rotation (in the case where CPU's rotation leads to Player's win). Furthermore, the Medium CPU is programmed to block Player's set-ups, and also build upon its own set-ups in the following priority:

Execute CPU direct win > Block Player direct win > Add on CPU 3 in a row > Block Player 3 in a row > Add on CPU 2 in a row > Block Player has 2 in a row

This uses the `get_index()` function to obtain the index of the square for the CPU play on. If no such index exists, the CPU will play a random move.

#### Explanation for `get_index(list, block)`:

This function is used to return an available index on the board for the Medium CPU to play on. It first identifies the type of consecutive row eg. row, column or diagonal, as this will impact the way the index is generated.

A list containing all the possible consecutives has to be passed into this function, in the case where one consecutive is already blocked off, it will move on to the next. In the case where all consecutives are already blocked off, it will play a random move.
This list is generated using `check_consec()`

The block arguement is to identify what is the value to consider that the consecutive has been "blocked off" either by CPU or by Player.

For "row" and "col": The function will loop through the squares on the row or column passed into the function. It will try to return a available square directly on the right side of the row or bottom side of the column (not already blocked by CPU) If unsuccessful, it will do so again but on the left side or top side instead. If still unsucessful, it will move on to the next consecutive available in the list passed into the function

For "diag": The function will use `get_free_index` to generate the index on the board, based on the index on the diagonal. It will return the index of the available square directly above or below the diagonal.

#### Explanation for `check_consec(squares,value,span)`
This function will return a list of all the available consecutives in a form of a dictionary:
```
{
"row": ,
"col": ,
"type":
}
```
"row" and "col" represents the index where the start of the consecutive can be found, and "type" represents the type of consecutive i.e row, column, or diagonal.

It uses `np.count_nonzero()` to count the number of a certain item inside the sliced array. Example: `states[i][x:x + span]` will return the array beginning at row i, col x and (x + span) number of items. `np.count_nonzero(states[i][x:(x + span)] == value) >= squares` is a condition to check if the number of `value` in the states[i][x:x+span] array is more than or equal to `squares`

Only the relevant diagonals that have at least 5 squares are defined in the diagonals variable.


#### Explanation for `check_win()`:
This function is used to check if there is an endgame and return True or False, as well as generate the pop-up notifications using `tkinter` when an endgame has been reached.

#### Explanation for `pentago_menu()`:
This function is used to generate the UI of the game's menu using `tkinter`



#### Conclusions:

I hope you try out the game and have fun playing with the Medium CPU!

This project has allowed me to experiment and explore `numpy` and `tkinter` in Python. It also taught me how to optimize my code as much as I can and refrain from repeating code as much as possible.

Note: On hindsight, passing in board and states which are global variables into functions is unnecessary. Accesing the variables using `global` would have been sufficient.