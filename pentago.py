import numpy as np
import tkinter.messagebox
from tkinter import *
import random

#defining globals
global Player, Computer, p_value, cpu_value, difficulty
difficulty = None
running = False

# function to check for consecutive squares
#span is used so we can check for x number of squares in a span of y. eg: 4 squares in a span of 5
def check_consec(squares,value,span):
    # Access states variable
    global states

    # Create list for valid consecutive arrays
    valid_cons = []

    #Append valid consecutive rows to list
    for i in range(6):
        x = 0
        while x + span <= 6:
            #dictionary so as to include type of consecutive , eg. row,col,diag.
            #This will affect the way get_index() works
            if np.count_nonzero(states[i][x:(x + span)] == value) >= squares:
                con = {
                    "row" : i,
                    "col" : x,
                    "type" : "row"
                }
                valid_cons.append(con)
            x += 1
    #Append valid consecutive columns to list
    for i in range(6):
        col = states[:,i]
        x = 0
        while x + span <= 6:
            if np.count_nonzero(col[x:(x + span)] == value) >= squares:
                con = {
                    "row" : x,
                    "col" : i,
                    "type" : "col"
                }
                valid_cons.append(con)
            x += 1

   #type of diagonals with at least 5 squares possible
    diagonals = [np.diag(states), np.diag(states,1), np.diag(states,-1), np.fliplr(states).diagonal(),\
                    np.fliplr(states).diagonal(1), np.fliplr(states).diagonal(-1)]
    #Append valid consecutive diags to list
    for i in range(6):
        x = 0
        while x + span <= 6:
            if np.count_nonzero(diagonals[i][x:(x+span)] == value) >= squares:
                con = {
                    "row" : i,
                    "col" : x,
                    "type" : "diag"
                }
                valid_cons.append(con)
            x += 1
    #return list
    return valid_cons


# Check if there is endgame
def check_win():
    global states, running
    white_win = False
    black_win = False
    draw = False

    #check if got 5 in a row
    black_check = check_consec(5,1,5)
    white_check = check_consec(5,2,5)

    #if 5 in a row exists;
    if black_check:
        black_win = True
    if white_check:
        white_win = True

    # Endgame notifications
    if black_win == True and white_win == False:
        if difficulty == "m" or difficulty == "e":
            if Player == "B":
                tkinter.messagebox.showinfo("PENTAGO", "Congratulations! \n You Won!")
            elif Player == "W":
                tkinter.messagebox.showinfo("PENTAGO", "You Lost!")
        else:
            tkinter.messagebox.showinfo("PENTAGO", "Black has won!")

    if white_win == True and black_win == False:
        if difficulty == "m" or difficulty == "e":
            if Player == "W":
                tkinter.messagebox.showinfo("PENTAGO", "Congratulations! \n You Won!")
            elif Player == "B":
                tkinter.messagebox.showinfo("PENTAGO", "You Lost!")
        else:
            tkinter.messagebox.showinfo("PENTAGO", "White has won!")

    # Check if still got available squares, if not, game is draw
    for row in range(6):
        for col in range(6):
            if states[row][col] == 0:
                draw = False
                break
            else:
                draw = True
        else:
            continue
        break
    # If somehow both got 5 in row, then draw
    if white_win == True and black_win == True:
        draw = True
    # Endgame notificatoons
    if draw:
        tkinter.messagebox.showinfo("PENTAGO", "Game has resulted in a draw!")

    if draw or black_win or white_win:
        q = tkinter.messagebox.askquestion("PENTAGO","Play Again?")
        if q == 'yes':
            window.destroy()
            pentago_menu()
        else:
            tkinter.messagebox.showinfo("PENTAGO","Thanks for playing!")
            window.destroy()
        running = False
        return True
    else:
        return


def rotate(entity,dir, grid_no, states):
    global grid_1, grid_2, grid_3, grid_4, board
    #if direction is clockwise or "right", access respective grid, rotate it, and insert back into states matrix
    if dir == "right":
       axis = (1,0)
    #if direction is anti-clockwise or "left"
    elif dir == "left":
        axis = (0,1)
    match grid_no:
        case 1:
            grid_1 = np.rot90(grid_1,1,axis)
            states[0:3, 0:3] = grid_1
        case 2:
            grid_2 = np.rot90(grid_2, 1, axis)
            states[0:3, 3:6] = grid_2
        case 3:
            grid_3 = np.rot90(grid_3, 1, axis)
            states[3:6, 0:3] = grid_3
        case 4:
            grid_4 = np.rot90(grid_4, 1, axis)
            states[3:6, 3:6] = grid_4
    #if a Player accessed this function, then there's a need for the below to occur
    if entity == "P":
        enable_button_commands(board)
        remove_rotate_buttons()
        add_colour(board, states)
        check_win()


# To enable main buttons
def enable_button_commands(board):
    for i in range(6):
        for j in range(6):
            board[i][j]['state'] = NORMAL

# To disable main buttons
def disable_button_commands(board):
    for i in range(6):
        for j in range(6):
            board[i][j]['state'] = DISABLED

# Function to remove rotate_buttons
def remove_rotate_buttons():
    for i in range(len(prompt_btns)):
        prompt_btns[i].destroy()

# Function to add rotate buttons
def add_rotate_buttons(mode,diff, prompt_btns):
    prompt_btns[0] = Button(window, text = "<--",command = lambda: [rotate('P',"left", 1 ,states), computer_move(diff) if(mode == "PVC" and running) else None])
    prompt_btns[1] = Button(window, text = "-->",command = lambda: [rotate('P',"right", 1 ,states), computer_move(diff) if(mode == "PVC" and running) else None])
    prompt_btns[2] = Button(window, text = "<--",command = lambda: [rotate('P',"left", 2 ,states), computer_move(diff) if(mode == "PVC" and running) else None])
    prompt_btns[3] = Button(window, text = "-->",command = lambda: [rotate('P',"right", 2 ,states), computer_move(diff) if(mode == "PVC" and running) else None])
    prompt_btns[4] = Button(window, text = "<--",command = lambda: [rotate('P',"left", 3 ,states), computer_move(diff) if(mode == "PVC" and running) else None])
    prompt_btns[5] = Button(window, text = "-->",command = lambda: [rotate('P',"right", 3 ,states), computer_move(diff) if(mode == "PVC" and running) else None])
    prompt_btns[6] = Button(window, text = "<--",command = lambda: [rotate('P',"left", 4 ,states), computer_move(diff) if(mode == "PVC" and running) else None])
    prompt_btns[7] = Button(window, text = "-->",command = lambda: [rotate('P',"right", 4 ,states), computer_move(diff) if(mode == "PVC" and running) else None])

    prompt_btns[0].place(x=0,y=0)
    prompt_btns[1].place(x=274,y=0)
    prompt_btns[2].place(x=304,y=0)
    prompt_btns[3].place(x=304+274,y=0)
    prompt_btns[4].place(x=0,y=304)
    prompt_btns[5].place(x=274,y=304)
    prompt_btns[6].place(x=304,y=304)
    prompt_btns[7].place(x=304+274,y=304)


# Add colours based on the 'states' board
def add_colour(board,states):
    for r in range(6):
        for c in range(6):
            if states[r][c] == 0:
                board[r][c].configure(bg="#e8d4ba")
            if states[r][c] == 1:
                board[r][c].configure(bg="black")
            if states[r][c] == 2:
                board[r][c].configure(bg="white")


# This function will return the index of available square for the computer to 'add on' to its colour or block the Player's
def get_index(list, block):
    global states
    for con in list:
        #Add on to two-consecutive row assuming its not "blocked"
        i = con["row"]
        x = con["col"]
        if con["type"] == "row":
            for j in range(0,6):
                if x + j < 6:
                    if states[i][x+j] == 0:
                        return [i,x+j]
                    elif states[i][x+j] == block:
                        break
            for j in range(1,6):
                if x - j >= 0:
                    if states[i][x-j] == 0:
                        return [i,x-j]
                    elif states[i][x-j] == block:
                        break
                else:
                    break
    #Add on to two-consecutive col assuming not blocked
        elif con["type"] == "col":
            x = con["row"]
            i = con["col"]
            for j in range(0,6):
                if x + j < 6:
                    if states[x+j][i] == 0:
                        return [x+j,i]
                    elif states[x+j][i] == block:
                        break
            for j in range(1,6):
                if x - j >= 0:
                    if states[x-j][i] == 0:
                        return [x-j,i]
                    elif states[x-j][i] == block:
                        break
                else:
                    break
    #Add on to two-consecutive diag assuming not blocked
        elif con["type"] == "diag":
            # function to get the proper index of the diagonal on the states matrix
            def get_free_index(i,x):
                r = c = x
                if i == 1:
                    r = x
                    c = 1 + x
                elif i == 2:
                    r = 1 + x
                    c = x
                elif i == 3:
                    c = 5 - x
                elif i == 4:
                    c = 4 - x
                elif i == 5:
                    c = 5 - x
                    r = 1 + x
                if i < 3:
                    for j in range(0,6):
                        if r + j < 6 and c + j < 6:
                            if states[r+j][c+j] == 0:
                                return [r+j,c+j]
                            elif states[r+j][c+j] == block:
                                break
                    for j in range(1,6):
                        if r - j >= 0 and c - j >= 0:
                            if states[r-j][c-j] == 0:
                                return [r-j,c-j]
                            elif states[r-j][c-j] == block:
                                break
                else:
                    for j in range(0,6):
                        if r + j < 6 and c - j >= 0:
                            if states[r+j][c-j] == 0:
                                return [r+j,c-j]
                            elif states[r+j][c-j] == block:
                                break
                    for j in range(1,6):
                        if r - j >= 0 and c + j < 6:
                            if states[r-j][c+j] == 0:
                                return [r-j,c+j]
                            elif states[r-j][c+j] == block:
                                break

                return False
            index = get_free_index(i,x)
            if index:
                return [index[0], index[1]]

# Function for the computer to execute a valid move based on difficulty
def computer_move(diff):
    global states, p_value, cpu_value

    # if player not won yet
    if not check_win():
        #function to get a random square on the board
        def get_random_square():
            row = random.randint(0,5)
            col = random.randint(0,5)
            if states[row][col] != 0:
                return get_random_square()
            else:
                index = [row,col]
                return index
        # function to rotate a random grid, return a list that has the details of the rotation. (dict may be a better choice)
        def rotate_random_grid():
            directions = ['left', 'right']
            r = random.randint(0,1)
            turn = directions[r]
            grid_no = random.randint(1,4)
            rotate('C',turn,grid_no,states)
            return [turn, grid_no]
        #function to undo the rotation in case the rotation favours the player (i.e in cause player to win directly)
        def undo_rotate(turn,grid_no):
            if turn == "right":
                rotate('C',"left", grid_no, states)
            if turn == "left":
                rotate('C', "right", grid_no, states)

        #execute move based on cpu's difficulty
        def execute_move(r,c,diff):
            global cpu_value, p_value
            # CPU 'clicks' on square [r,c]
            update_grid(cpu_value,r,c)
            if not check_win():
                # rotate a random grid and keep the details of the rotation
                rotation = rotate_random_grid()
                if diff == "m":
                    j = 0
                    i = 1
                    #prevent rotation to be in favour of player
                    while check_consec(4,p_value,5):
                        undo_rotate(rotation[0], rotation[1])
                        if i > 4:
                            rotate_random_grid()
                            break
                        directions = ["left", "right"]
                        rotate('C', directions[j], i , states)
                        rotation = [directions[j], i]
                        if j == 0:
                            j += 1
                        else:
                            j -=1
                            i += 1
                #Update user interface board and check if cpu win
                add_colour(board,states)
                check_win()

        index = get_random_square()
        r = index[0]
        c = index[1]
        # Easy mode, get random square and rotate random grid
        if diff == "e":
            execute_move(r,c,diff)
        # Medium mode, prevent player from winning directly, try to win if got direct win.
        elif diff == "m":
                #case_cpu_2 is when there are two consecutive cpu squares
            case_cpu_2 = check_consec(2,cpu_value,2)
            case_cpu_3 = check_consec(3,cpu_value,3)
            case_cpu_4 = check_consec(4,cpu_value,5)
            case_p_2 = check_consec(2,p_value,2)
            case_p_3 = check_consec(3,p_value,3)
            case_p_4 = check_consec(4,p_value,5)

            # Priority order
            cases = [case_cpu_4, case_p_4, case_cpu_3, case_p_3, case_cpu_2, case_p_2]
            for i in range(6):
                if cases[i]:
                    if i % 2 == 0:
                        index = get_index(cases[i], p_value)
                        if index:
                            break
                    elif i % 2 != 0:
                        index = get_index(cases[i],cpu_value)
                        if index:
                            break
                else:
                    continue
            # If there exists a valid 'add on' or 'block' move,
            if index:
                execute_move(index[0],index[1], diff)
                return
            # Else, just execute randomly
            execute_move(r,c,diff)

#function to update value in grid, and then in states array
def update_grid(value,r,c):
    global states, grid_1,grid_2,grid_3,grid_4
    if r < 3 and c > 2:
        c = c - 3
        grid_2[r][c] = value
        states[0:3, 3:6] = grid_2
    elif r > 2 and c < 3:
        r = r - 3
        grid_3[r][c] = value
        states[3:6, 0:3] = grid_3
    elif r > 2 and c > 2:
        r = r - 3
        c = c - 3
        grid_4[r][c] = value
        states[3:6, 3:6] = grid_4
    else:
        grid_1[r][c] = value
        states[0:3, 0:3] = grid_1

    add_colour(board,states)

#main click function of the tiles
def clicked(mode,diff, r, c):
    global Player, Computer

    # check if square is valid
    if states[r][c] == 0:
        # If mode is pvp, switch player to opposite colour, if not just stay same colour
        if Player == 'B':
            update_grid(1,r,c)
            if mode == "PVP":
                Player = 'W'

        elif Player == 'W':
            update_grid(2,r,c)
            if mode == "PVP":
                Player = 'B'
        # Update board GUI
        add_colour(board,states)
        # Check if there is direct win
        if check_win() == True:
            return
        else:
            add_rotate_buttons(mode,diff, prompt_btns)
            # To prevent further inputs
            disable_button_commands(board)
    else:
        return


# Generate game board
def generate_board(mode,diff,p_colour):
    global window, running, Player, Computer,p_value,cpu_value,grid_1,grid_2,grid_3,grid_4,board,states,prompt_btns

    #Define initial important variables of the board
    grid_1 = np.zeros((3,3))
    grid_2 = np.zeros((3,3))
    grid_3 = np.zeros((3,3))
    grid_4 = np.zeros((3,3))
    board = np.vstack((np.hstack((grid_1,grid_2)) , np.hstack((grid_3,grid_4))), dtype = object)
    states = np.zeros((6,6),dtype = object)
    prompt_btns = np.zeros((8), dtype = object)

    window = Tk()

    window.title("PENTAGO " + mode)
    width = 600
    height = 600
    window.geometry(str(width) + "x" + str(height))
    window.resizable(0,0)

    Player = p_colour
    if Player == 'B':
        Computer = 'W'
        p_value = 1
        cpu_value = 2
    else:
        Computer = 'B'
        p_value = 2
        cpu_value = 1
    for row in range(6):
        for col in range(6):
            board[row,col] = Button(window, width = 13, height = 6, command = lambda  r = row, c = col : clicked(mode,diff, r, c))
            board[row,col].grid(row = row, column = col )
    add_colour(board,states)
    if Computer == 'B':
        computer_move(diff)
    running = True
    window.mainloop()


#Function to generate Menu Page
def pentago_menu():

    window = Tk()
    window.title("PENTAGO")
    window.geometry("600x600")
    window.resizable(0,0)
    window.grid_columnconfigure(1,weight=1)

    def change_diff(diff):
        global difficulty
        difficulty = diff

    def back(page):
        if page == 1:
            hide_grid([button_border_2])
            show_grid([button_border,button_border_1,button_border_2])
            hide_widget([easy_diff_button,med_diff_button,back_button])
            show_widget([pvp_button,pvc_button,about_button])
            change_label_text(description_label,"Please select <Player v Player>")
            change_label_text(description_label_1,"OR <Player v Computer>")
        if page == 2:
            hide_widget([black_button,white_button])
            show_widget([easy_diff_button,med_diff_button])
            change_label_text(description_label,"Please select the difficulty")
            change_label_text(description_label_1,"<Easy> or <Medium> CPU")
            back_button.configure(command= lambda: [back(1)])

    def hide_widget(widgets):
        for widget in widgets:
            widget.pack_forget()

    def hide_grid(widgets):
        for widget in widgets:
            widget.grid_forget()

    def show_grid(widgets):
        row = 3
        for widget in widgets:
            widget.grid(row = row,column = 1,pady =(0,20))
            row += 1

    def show_widget(widgets):
        for widget in widgets:
            widget.pack()

    def change_label_text(label,text):
        label.config(text = text)


    title_label = Label(window, text = "PENTAGO", font=("Arial", 75))
    title_label.grid(row = 0, column = 1, pady = (10,5))

    description_label = Label(window, text = "Please select <Player v Player>", font=("Arial", 15))
    description_label.grid(row = 1, column = 1, pady = (0,0))

    description_label_1 = Label(window, text = "OR <Player v Computer>", font=("Arial", 15))
    description_label_1.grid(row = 2, column = 1, pady = (0,20))

    button_border = Frame(window, highlightbackground="black", highlightthickness=2, bd = 0)
    pvp_button = Button(button_border, text= "Player v Player", font = ("Arial", 12), height = 4, width = 30, command = lambda : [window.destroy(), change_diff('NA'), generate_board("PVP",None,'B')])
    easy_diff_button = Button(button_border, text = "Easy CPU", font = ("Arial", 12), height = 4, width = 30, command = lambda : [hide_widget([easy_diff_button,med_diff_button]), \
                                                                                                                                    show_widget([black_button,white_button]),\
                                                                                                                                    change_label_text(description_label, "Please choose Player colour"),
                                                                                                                                    change_label_text(description_label_1, "<Black> goes first!"), change_diff('e'),\
                                                                                                                                    back_button.configure(command = lambda : [back(2)])
                                                                                                                                    ])
    black_button = Button(button_border, bg = 'black', font = ("Arial", 12), height = 4, width = 30, command = lambda : [window.destroy(), generate_board("PVC",difficulty,'B')])
    button_border.grid(row=3, column = 1, pady = (0,20))
    pvp_button.pack()

    button_border_1 = Frame(window, highlightbackground="black", highlightthickness=2, bd = 0)
    pvc_button = Button(button_border_1, text= "Player v Computer", font = ("Arial", 12), height = 4, width = 30, command = lambda : [hide_widget([pvc_button,pvp_button,about_button]), \
                                                                                                                                         show_widget([easy_diff_button,med_diff_button,back_button]),\
                                                                                                                                        change_label_text(description_label, "Please select the difficulty"),
                                                                                                                                        change_label_text(description_label_1, "<Easy> or <Medium> CPU")])
    med_diff_button = Button(button_border_1, text = "Medium CPU", font = ("Arial", 12), height = 4, width = 30, command = lambda : [hide_widget([easy_diff_button,med_diff_button]), \
                                                                                                                                        show_widget([black_button,white_button]),\
                                                                                                                                        change_label_text(description_label, "Please choose Player colour"),
                                                                                                                                        change_label_text(description_label_1, "<Black> goes first!"), change_diff('m'),\
                                                                                                                                        back_button.configure(command = lambda : [back(2)])
                                                                                                                                        ])
    white_button = Button(button_border_1, bg = 'white', font = ("Arial", 12), height = 4, width = 30, command = lambda : [window.destroy(), generate_board("PVC",difficulty,'W')])
    button_border_1.grid(row=4, column = 1 , pady = (0,20))
    pvc_button.pack()

    button_border_2 = Frame(window, highlightbackground="black", highlightthickness=2, bd = 0)
    about_button = Button(button_border_2, text= "About", font = ("Arial", 12), height = 4, width = 30, command = lambda : [hide_widget([pvp_button,pvc_button,about_button]),\
                                                                                                                            hide_grid([button_border,button_border_1]), show_widget([back_button]),
                                                                                                                            change_label_text(description_label, "Place a marble and rotate a sub-board!"),
                                                                                                                            change_label_text(description_label_1, "First to connect 5 in a row, column or diagonal wins!")])
    back_button = Button(button_border_2, text= "Back", font = ("Arial", 12), height = 4, width = 30, command = lambda : [back(1)])
    button_border_2.grid(row=5, column = 1 , pady = (0,20))
    about_button.pack()
    window.mainloop()


pentago_menu()
