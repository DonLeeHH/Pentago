import numpy as np
import tkinter as tk
from tkinter import messagebox
import random

class PentagoGame:
    def __init__(self):
        self.Player = None
        self.Computer = None
        self.p_value = None
        self.cpu_value = None
        self.difficulty = None
        self.running = False
        self.mode = None
        
        # Game state
        self.states = np.zeros((6, 6), dtype=int)
        self.grid_1 = np.zeros((3, 3), dtype=int)
        self.grid_2 = np.zeros((3, 3), dtype=int)
        self.grid_3 = np.zeros((3, 3), dtype=int)
        self.grid_4 = np.zeros((3, 3), dtype=int)
        
        # UI elements
        self.window = None
        self.board_buttons = {}
        self.rotation_buttons = []
        
    def check_consec(self, squares, value, span):
        """Check for consecutive squares in rows, columns, and diagonals"""
        valid_cons = []
        
        # Check rows
        for i in range(6):
            x = 0
            while x + span <= 6:
                if np.count_nonzero(self.states[i][x:(x + span)] == value) >= squares:
                    valid_cons.append({"row": i, "col": x, "type": "row"})
                x += 1
        
        # Check columns  
        for i in range(6):
            col = self.states[:, i]
            x = 0
            while x + span <= 6:
                if np.count_nonzero(col[x:(x + span)] == value) >= squares:
                    valid_cons.append({"row": x, "col": i, "type": "col"})
                x += 1
        
        # Check diagonals
        diagonals = [
            np.diag(self.states), 
            np.diag(self.states, 1), 
            np.diag(self.states, -1),
            np.fliplr(self.states).diagonal(),
            np.fliplr(self.states).diagonal(1), 
            np.fliplr(self.states).diagonal(-1)
        ]
        
        for i in range(6):
            if len(diagonals[i]) >= span:
                x = 0
                while x + span <= len(diagonals[i]):
                    if np.count_nonzero(diagonals[i][x:(x+span)] == value) >= squares:
                        valid_cons.append({"row": i, "col": x, "type": "diag"})
                    x += 1
        
        return valid_cons
    
    def check_win(self):
        """Check if there's a winner"""
        black_win = bool(self.check_consec(5, 1, 5))
        white_win = bool(self.check_consec(5, 2, 5))
        
        # Check for draw (board full)
        draw = not np.any(self.states == 0)
        
        if black_win and white_win:
            draw = True
        
        if black_win and not white_win:
            if self.difficulty in ["m", "e"]:
                if self.Player == "B":
                    messagebox.showinfo("PENTAGO", "Congratulations!\nYou Won!")
                else:
                    messagebox.showinfo("PENTAGO", "You Lost!")
            else:
                messagebox.showinfo("PENTAGO", "Black has won!")
        elif white_win and not black_win:
            if self.difficulty in ["m", "e"]:
                if self.Player == "W":
                    messagebox.showinfo("PENTAGO", "Congratulations!\nYou Won!")
                else:
                    messagebox.showinfo("PENTAGO", "You Lost!")
            else:
                messagebox.showinfo("PENTAGO", "White has won!")
        elif draw:
            messagebox.showinfo("PENTAGO", "Game has resulted in a draw!")
        
        if draw or black_win or white_win:
            q = messagebox.askquestion("PENTAGO", "Play Again?")
            if q == 'yes':
                self.window.destroy()
                self.show_menu()
            else:
                messagebox.showinfo("PENTAGO", "Thanks for playing!")
                self.window.destroy()
            self.running = False
            return True
        
        return False
    
    def rotate_grid(self, direction, grid_no):
        """Rotate a specific grid quadrant"""
        if direction == "right":
            axis = (1, 0)
        else:  # left
            axis = (0, 1)
        
        if grid_no == 1:
            self.grid_1 = np.rot90(self.grid_1, 1, axis)
            self.states[0:3, 0:3] = self.grid_1
        elif grid_no == 2:
            self.grid_2 = np.rot90(self.grid_2, 1, axis)
            self.states[0:3, 3:6] = self.grid_2
        elif grid_no == 3:
            self.grid_3 = np.rot90(self.grid_3, 1, axis)
            self.states[3:6, 0:3] = self.grid_3
        elif grid_no == 4:
            self.grid_4 = np.rot90(self.grid_4, 1, axis)
            self.states[3:6, 3:6] = self.grid_4
    
    def update_grid(self, value, r, c):
        """Update a specific cell in the grid and its visual representation"""
        if r < 3 and c >= 3:
            self.grid_2[r][c - 3] = value
            self.states[0:3, 3:6] = self.grid_2
        elif r >= 3 and c < 3:
            self.grid_3[r - 3][c] = value
            self.states[3:6, 0:3] = self.grid_3
        elif r >= 3 and c >= 3:
            self.grid_4[r - 3][c - 3] = value
            self.states[3:6, 3:6] = self.grid_4
        else:
            self.grid_1[r][c] = value
            self.states[0:3, 0:3] = self.grid_1
        
        # Optimized: Only update the specific button that changed - O(1)
        if hasattr(self, 'board_buttons') and self.board_buttons:
            self.update_button_color(r, c)
    
    def update_button_color(self, r, c):
        """Update the visual appearance of a specific button - O(1) operation"""
        button = self.board_buttons[(r, c)]
        if self.states[r][c] == 0:
            # Empty square - wood-like board color - use button for clicking
            if hasattr(button, 'piece_label'):
                button.piece_label.destroy()
                del button.piece_label
            button.configure(
                bg="#DEB887",  # Burlywood - wood-like
                activebackground="#D2B48C",  # Tan when hovered
                text="", 
                relief='sunken',
                bd=2,
                state='normal'
            )
        else:
            # Disable the button and add a colored label on top
            button.configure(state='disabled')
            
            # Create or update piece label
            if not hasattr(button, 'piece_label'):
                button.piece_label = tk.Label(
                    button,
                    text="",
                    width=button['width'],
                    height=button['height'],
                    relief='raised',
                    bd=3
                )
                button.piece_label.place(x=0, y=0, relwidth=1, relheight=1)
            
            if self.states[r][c] == 1:  # Black piece
                button.piece_label.configure(bg="#000000")
            elif self.states[r][c] == 2:  # White piece
                button.piece_label.configure(bg="#FFFFFF")
    
    def update_board_colors(self):
        """Update the visual appearance of all board buttons - O(n²) operation for full refresh"""
        for r in range(6):
            for c in range(6):
                self.update_button_color(r, c)
    
    def update_player_indicator(self):
        """Update the current player indicator display"""
        if hasattr(self, 'player_label') and hasattr(self, 'player_indicator'):
            self.player_label.config(text=f"Current Player: {self.Player}")
            
            # Update visual indicator for current player with better contrast
            if self.Player == "B":
                indicator_color = "#FFFFFF"  # White text on dark background
                indicator_text = "BLACK"
            else:
                indicator_color = "#F0F8FF"  # Alice blue for better visibility
                indicator_text = "WHITE"
                
            self.player_indicator.config(text=indicator_text, fg=indicator_color)
    
    def on_button_click(self, r, c):
        """Handle button click events"""
        if not self.running or self.states[r][c] != 0:
            return
        
        # Make the move (update_grid now handles the O(1) button color update)
        if self.Player == 'B':
            self.update_grid(1, r, c)
        elif self.Player == 'W':
            self.update_grid(2, r, c)
        
        # Check for immediate win
        if self.check_win():
            return
        
        # Show rotation buttons and disable board
        self.show_rotation_buttons()
        self.disable_board()
    
    def on_rotation_click(self, direction, grid_no):
        """Handle rotation button clicks"""
        self.rotate_grid(direction, grid_no)
        self.update_board_colors()
        self.hide_rotation_buttons()
        self.enable_board()
        
        if self.check_win():
            return
        
        # Switch player after completing turn (place + rotate)
        if self.mode == "PVP":
            self.Player = 'W' if self.Player == 'B' else 'B'
            self.update_player_indicator()
        
        # Computer move if playing against AI
        if self.mode == "PVC" and self.running:
            self.computer_move()
    
    def disable_board(self):
        """Disable all board buttons"""
        for button in self.board_buttons.values():
            if button['state'] != 'disabled':
                button.configure(state='disabled')
    
    def enable_board(self):
        """Enable empty board buttons"""
        for r in range(6):
            for c in range(6):
                if self.states[r][c] == 0:
                    self.board_buttons[(r, c)].configure(state='normal')
    
    def show_rotation_buttons(self):
        """Show rotation buttons for each quadrant"""
        self.hide_rotation_buttons()  # Clear existing buttons
        
        # Use window if board_frame doesn't exist (e.g., in tests)
        parent = getattr(self, 'board_frame', self.window)
        if parent is None:
            parent = self.window
        
        # Position rotation buttons around the board frame with better styling
        button_configs = [
            # Row, Col, direction, grid_no, position
            (0, 1, "left", 1, "top-left-L"), (0, 2, "right", 1, "top-left-R"),      # Top-left quadrant
            (0, 4, "left", 2, "top-right-L"), (0, 5, "right", 2, "top-right-R"),   # Top-right quadrant  
            (7, 1, "left", 3, "bottom-left-L"), (7, 2, "right", 3, "bottom-left-R"), # Bottom-left quadrant
            (7, 4, "left", 4, "bottom-right-L"), (7, 5, "right", 4, "bottom-right-R"), # Bottom-right quadrant
        ]
        
        for row_pos, col, direction, grid_no, position in button_configs:
            symbol = "↶" if direction == "left" else "↷"
            
            # Style based on quadrant
            if "top" in position:
                btn_color = "#4682B4"  # Steel blue
                active_color = "#5F9EA0"  # Cadet blue
            else:
                btn_color = "#CD853F"  # Peru
                active_color = "#D2691E"  # Chocolate
                
            btn = tk.Button(
                parent,
                text=symbol,
                font=('Arial', 16, 'bold'),
                bg=btn_color,
                activebackground=active_color,
                fg="white",
                relief='raised',
                bd=3,
                command=lambda d=direction, g=grid_no: self.on_rotation_click(d, g),
                width=2,
                height=1
            )
            
            # Position differently based on whether we have board_frame or not
            if hasattr(self, 'board_frame') and self.board_frame:
                # Use relative positioning to board frame
                btn.grid(row=row_pos-1 if row_pos > 0 else 6, column=col, pady=8, padx=5, sticky='ew')
            else:
                # Use absolute positioning to window
                btn.grid(row=row_pos, column=col, pady=5, sticky='ew')
                
            self.rotation_buttons.append(btn)
    
    def hide_rotation_buttons(self):
        """Hide all rotation buttons"""
        for button in self.rotation_buttons:
            button.destroy()
        self.rotation_buttons.clear()
    
    def computer_move(self):
        """Execute computer move based on difficulty"""
        if not self.running or self.check_win():
            return
        
        # Simple random move for now
        empty_cells = [(r, c) for r in range(6) for c in range(6) if self.states[r][c] == 0]
        if empty_cells:
            r, c = random.choice(empty_cells)
            self.update_grid(self.cpu_value, r, c)
            self.update_board_colors()
            
            if not self.check_win():
                # Random rotation
                direction = random.choice(["left", "right"])
                grid_no = random.randint(1, 4)
                self.rotate_grid(direction, grid_no)
                self.update_board_colors()
                self.check_win()
    
    def create_game_board(self, mode, difficulty, player_color):
        """Create the main game window and board"""
        self.mode = mode
        self.difficulty = difficulty
        self.Player = player_color
        self.Computer = 'W' if player_color == 'B' else 'B'
        self.p_value = 1 if player_color == 'B' else 2
        self.cpu_value = 2 if player_color == 'B' else 1
        self.running = True
        
        # Reset game state
        self.states = np.zeros((6, 6), dtype=int)
        self.grid_1 = np.zeros((3, 3), dtype=int)
        self.grid_2 = np.zeros((3, 3), dtype=int)
        self.grid_3 = np.zeros((3, 3), dtype=int)
        self.grid_4 = np.zeros((3, 3), dtype=int)
        
        self.window = tk.Tk()
        self.window.title(f"PENTAGO - {mode}")
        self.window.geometry("900x1000")
        self.window.resizable(True, True)
        self.window.minsize(700, 800)
        self.window.configure(bg="#2F4F4F")  # Dark slate gray background
        
        # Configure grid weights for responsive design
        for i in range(8):
            self.window.grid_columnconfigure(i, weight=1)
            self.window.grid_rowconfigure(i, weight=1)
        
        # Add attractive title with shadow effect
        title_frame = tk.Frame(self.window, bg="#2F4F4F")
        title_frame.grid(row=0, column=0, columnspan=8, pady=20)
        
        # Shadow label (slightly offset)
        shadow_label = tk.Label(
            title_frame,
            text="PENTAGO", 
            font=("Arial", 28, "bold"),
            fg="#1C1C1C",
            bg="#2F4F4F"
        )
        shadow_label.grid(row=0, column=0, padx=(2, 0), pady=(2, 0))
        
        # Main title label
        title_label = tk.Label(
            title_frame,
            text="PENTAGO", 
            font=("Arial", 28, "bold"),
            fg="#F0F8FF",  # Alice blue
            bg="#2F4F4F"
        )
        title_label.grid(row=0, column=0)
        
        # Create attractive game board with quadrant separation
        self.board_frame = tk.Frame(self.window, bg="#8B4513", relief='raised', bd=5)  # Saddle brown frame
        self.board_frame.grid(row=1, column=0, columnspan=8, padx=20, pady=20)
        
        # Create board buttons
        self.board_buttons = {}
        for row in range(6):
            for col in range(6):
                # Add visual separation between quadrants  
                padx = (3, 12) if col == 2 else (3, 3)  # Extra space after column 2
                pady = (3, 12) if row == 2 else (3, 3)  # Extra space after row 2
                
                # Create button with proper closure for row,col
                def make_click_handler(r, c):
                    return lambda: self.on_button_click(r, c)
                
                btn = tk.Button(
                    self.board_frame,
                    text="",
                    bg="#DEB887",  # Burlywood - empty square
                    activebackground="#D2B48C",
                    relief='sunken',
                    bd=2,
                    font=('Arial', 24, 'bold'),
                    width=3,
                    height=1,
                    cursor="hand2",  # Hand cursor on hover
                    command=make_click_handler(row, col),
                    highlightbackground="#DEB887",  # macOS fix
                    borderwidth=0  # Remove system border on macOS
                )
                btn.grid(
                    row=row, 
                    column=col, 
                    padx=padx, 
                    pady=pady, 
                    sticky='nsew',
                    ipadx=15,
                    ipady=15
                )
                self.board_buttons[(row, col)] = btn
        
        # Configure board button grid weights
        for i in range(6):
            self.board_frame.grid_rowconfigure(i, weight=1, minsize=70)
            self.board_frame.grid_columnconfigure(i, weight=1, minsize=70)
        
        # Add current player indicator with better styling
        player_frame = tk.Frame(self.window, bg="#2F4F4F")
        player_frame.grid(row=2, column=0, columnspan=8, pady=20)
        
        self.player_label = tk.Label(
            player_frame,
            text=f"Current Player: {self.Player}",
            font=("Arial", 18, "bold"),
            fg="#F0F8FF",  # Alice blue
            bg="#2F4F4F"
        )
        self.player_label.pack()
        
        # Add visual indicator for current player
        if self.Player == "B":
            indicator_color = "#FFFFFF"  # White text for visibility
            indicator_text = "BLACK"
        else:
            indicator_color = "#F0F8FF"  # Alice blue for visibility
            indicator_text = "WHITE"
            
        self.player_indicator = tk.Label(
            player_frame,
            text=indicator_text,
            font=("Arial", 16, "bold"),
            fg=indicator_color,
            bg="#2F4F4F"
        )
        self.player_indicator.pack(pady=(5, 0))
        
        # Computer starts if it's black
        if self.Computer == 'B':
            self.window.after(1000, self.computer_move)
        
        self.window.mainloop()
    
    def show_menu(self):
        """Show the main menu"""
        self.window = tk.Tk()
        self.window.title("PENTAGO")
        self.window.geometry("500x600")
        self.window.resizable(False, False)
        
        # Configure grid
        self.window.grid_columnconfigure(0, weight=1)
        
        # Title
        title_label = tk.Label(
            self.window, 
            text="PENTAGO", 
            font=("Arial", 48, "bold"),
            fg="darkblue"
        )
        title_label.grid(row=0, column=0, pady=30)
        
        # Description
        desc_label = tk.Label(
            self.window,
            text="Place a marble and rotate a sub-board!\nFirst to connect 5 in a row wins!",
            font=("Arial", 14),
            justify=tk.CENTER
        )
        desc_label.grid(row=1, column=0, pady=20)
        
        # Buttons
        button_style = {
            'font': ("Arial", 16),
            'height': 2,
            'width': 20,
            'relief': 'raised',
            'bd': 3
        }
        
        pvp_button = tk.Button(
            self.window,
            text="Player vs Player",
            bg="lightgreen",
            command=lambda: [self.window.destroy(), 
                           self.create_game_board("PVP", None, "B")],
            **button_style
        )
        pvp_button.grid(row=2, column=0, pady=15)
        
        pvc_easy_button = tk.Button(
            self.window,
            text="vs Easy Computer",
            bg="lightblue",
            command=lambda: [self.window.destroy(),
                           self.create_game_board("PVC", "e", "B")],
            **button_style
        )
        pvc_easy_button.grid(row=3, column=0, pady=15)
        
        pvc_medium_button = tk.Button(
            self.window,
            text="vs Medium Computer", 
            bg="orange",
            command=lambda: [self.window.destroy(),
                           self.create_game_board("PVC", "m", "B")],
            **button_style
        )
        pvc_medium_button.grid(row=4, column=0, pady=15)
        
        quit_button = tk.Button(
            self.window,
            text="Quit",
            bg="lightcoral",
            command=self.window.destroy,
            **button_style
        )
        quit_button.grid(row=5, column=0, pady=30)
        
        self.window.mainloop()

if __name__ == "__main__":
    game = PentagoGame()
    game.show_menu()