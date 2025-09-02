#!/usr/bin/env python3
"""
Debug script to test button colors visually
"""

import tkinter as tk
from pentago import PentagoGame

def test_colors():
    """Create a simple window to test button colors"""
    root = tk.Tk()
    root.title("Color Test")
    root.geometry("400x200")
    root.configure(bg="#2F4F4F")
    
    # Create test buttons
    empty_btn = tk.Button(root, text="EMPTY", bg="#DEB887", width=10, height=3)
    empty_btn.grid(row=0, column=0, padx=10, pady=10)
    
    black_btn = tk.Button(root, text="BLACK", bg="#000000", fg="white", width=10, height=3)
    black_btn.grid(row=0, column=1, padx=10, pady=10)
    
    white_btn = tk.Button(root, text="WHITE", bg="#FFFFFF", fg="black", width=10, height=3)
    white_btn.grid(row=0, column=2, padx=10, pady=10)
    
    # Test button without text (as pieces should be)
    black_piece = tk.Button(root, text="", bg="#000000", width=10, height=3, relief='raised', bd=4)
    black_piece.grid(row=1, column=0, padx=10, pady=10)
    
    white_piece = tk.Button(root, text="", bg="#FFFFFF", width=10, height=3, relief='raised', bd=4)
    white_piece.grid(row=1, column=1, padx=10, pady=10)
    
    # Test with game logic
    game = PentagoGame()
    
    def test_update():
        # Create a mock button to test our update function
        mock_btn = tk.Button(root, text="TEST", bg="#DEB887", width=10, height=3)
        mock_btn.grid(row=1, column=2, padx=10, pady=10)
        
        # Simulate the game's button update
        game.states = [[0, 1, 2] + [0]*3 for _ in range(6)]
        
        # Test state 1 (black)
        def make_black():
            mock_btn.configure(
                bg="#000000",
                activebackground="#000000",
                text="",
                relief='raised',
                bd=4,
                state='normal'  # Keep normal for testing
            )
        
        # Test state 2 (white) 
        def make_white():
            mock_btn.configure(
                bg="#FFFFFF",
                activebackground="#FFFFFF", 
                text="",
                relief='raised',
                bd=4,
                state='normal'  # Keep normal for testing
            )
            
        # Test state 0 (empty)
        def make_empty():
            mock_btn.configure(
                bg="#DEB887",
                activebackground="#D2B48C",
                text="",
                relief='sunken',
                bd=2,
                state='normal'
            )
        
        # Add control buttons
        control_frame = tk.Frame(root, bg="#2F4F4F")
        control_frame.grid(row=2, column=0, columnspan=3, pady=10)
        
        tk.Button(control_frame, text="Make Black", command=make_black).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="Make White", command=make_white).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="Make Empty", command=make_empty).pack(side=tk.LEFT, padx=5)
    
    # Run the test
    root.after(100, test_update)
    
    root.mainloop()

if __name__ == "__main__":
    test_colors()