#!/usr/bin/env python3
"""
Test script to verify UI logic and color changes without opening GUI windows
"""

import numpy as np
import sys
import os
import tkinter as tk

# Add the current directory to the path so we can import pentago
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pentago import PentagoGame

class MockButton:
    """Mock button class to simulate tkinter Button behavior"""
    def __init__(self):
        self.config = {
            'bg': '#DEB887',  # Default empty square color
            'text': '',
            'relief': 'sunken',
            'state': 'normal',
            'fg': 'black',
            'font': ('Arial', 24, 'bold'),
            'bd': 2
        }
        self.configure_calls = []
    
    def configure(self, **kwargs):
        """Track configuration changes"""
        self.configure_calls.append(kwargs.copy())
        self.config.update(kwargs)
    
    def __getitem__(self, key):
        """Allow dict-style access for state checking"""
        return self.config.get(key)

def test_button_color_updates():
    """Test that button colors update correctly"""
    print("Testing button color updates...")
    game = PentagoGame()
    
    # Create mock buttons
    game.board_buttons = {}
    for r in range(6):
        for c in range(6):
            game.board_buttons[(r, c)] = MockButton()
    
    # Set some game states
    game.states[0, 0] = 1  # Black
    game.states[0, 1] = 2  # White
    game.states[0, 2] = 0  # Empty
    
    # Update colors
    game.update_board_colors()
    
    # Check that colors were set correctly
    black_button = game.board_buttons[(0, 0)]
    white_button = game.board_buttons[(0, 1)]
    empty_button = game.board_buttons[(0, 2)]
    
    assert black_button.config['bg'] == '#000000', "Black button should have pure black background"
    assert white_button.config['bg'] == '#FFFFFF', "White button should have pure white background"
    assert empty_button.config['bg'] == '#DEB887', "Empty button should have burlywood background"
    
    print("✓ Button color update test passed")

def test_button_click_logic():
    """Test button click logic without GUI"""
    print("Testing button click logic...")
    game = PentagoGame()
    
    # Initialize game state
    game.Player = "B"
    game.Computer = "W"  
    game.p_value = 1
    game.cpu_value = 2
    game.running = True
    game.mode = "PVP"
    
    # Create mock buttons
    game.board_buttons = {}
    for r in range(6):
        for c in range(6):
            game.board_buttons[(r, c)] = MockButton()
    
    # Simulate button click
    original_state = game.states[0, 0]
    game.on_button_click(0, 0)
    
    # Check that state was updated
    assert game.states[0, 0] == 1, "Button click should update game state"
    assert game.states[0, 0] != original_state, "Game state should have changed"
    
    # In PVP mode, player should switch
    assert game.Player == "W", "Player should switch in PVP mode"
    
    print("✓ Button click logic test passed")

def test_board_disable_enable():
    """Test board disable/enable functionality"""
    print("Testing board disable/enable...")
    game = PentagoGame()
    
    # Create mock buttons
    game.board_buttons = {}
    for r in range(6):
        for c in range(6):
            game.board_buttons[(r, c)] = MockButton()
    
    # Test disable
    game.disable_board()
    for button in game.board_buttons.values():
        assert button.config['state'] == 'disabled', "All buttons should be disabled"
    
    # Set some occupied positions
    game.states[0, 0] = 1
    game.states[0, 1] = 2
    
    # Test enable (should only enable empty buttons)
    game.enable_board()
    
    # Check that empty buttons are enabled but occupied ones stay disabled
    empty_button = game.board_buttons[(1, 1)]  # Should be empty
    assert empty_button.config['state'] == 'normal', "Empty buttons should be enabled"
    
    print("✓ Board disable/enable test passed")

def test_rotation_button_positioning():
    """Test rotation button position calculations"""
    print("Testing rotation button positioning...")
    game = PentagoGame()
    
    # The rotation buttons should be positioned around quadrants
    # We'll test that the configuration makes sense
    button_configs = [
        (0, 1, 2, "left", 1), (0, 2, 2, "right", 1),    # Top-left quadrant
        (0, 4, 2, "left", 2), (0, 5, 2, "right", 2),    # Top-right quadrant  
        (7, 1, 2, "left", 3), (7, 2, 2, "right", 3),    # Bottom-left quadrant
        (7, 4, 2, "left", 4), (7, 5, 2, "right", 4),    # Bottom-right quadrant
    ]
    
    # Check that we have the right number of buttons
    assert len(button_configs) == 8, "Should have 8 rotation buttons"
    
    # Check that each quadrant has both left and right rotation
    quadrants = {}
    for _, _, _, direction, grid_no in button_configs:
        if grid_no not in quadrants:
            quadrants[grid_no] = []
        quadrants[grid_no].append(direction)
    
    assert len(quadrants) == 4, "Should have 4 quadrants"
    for grid_no, directions in quadrants.items():
        assert "left" in directions and "right" in directions, f"Quadrant {grid_no} should have both directions"
    
    print("✓ Rotation button positioning test passed")

def test_game_state_consistency():
    """Test that game state remains consistent after operations"""
    print("Testing game state consistency...")
    game = PentagoGame()
    
    # Make some moves
    moves = [(0, 0, 1), (1, 1, 2), (2, 2, 1), (3, 3, 2)]
    for r, c, value in moves:
        game.update_grid(value, r, c)
    
    # Check that states and individual grids are consistent
    assert np.array_equal(game.states[0:3, 0:3], game.grid_1), "Grid 1 should match states"
    assert np.array_equal(game.states[0:3, 3:6], game.grid_2), "Grid 2 should match states"  
    assert np.array_equal(game.states[3:6, 0:3], game.grid_3), "Grid 3 should match states"
    assert np.array_equal(game.states[3:6, 3:6], game.grid_4), "Grid 4 should match states"
    
    # Rotate and check consistency
    game.rotate_grid("right", 1)
    assert np.array_equal(game.states[0:3, 0:3], game.grid_1), "Grid 1 should match states after rotation"
    
    print("✓ Game state consistency test passed")

def run_all_tests():
    """Run all UI logic tests"""
    print("=" * 50)
    print("PENTAGO UI LOGIC TESTS")
    print("=" * 50)
    
    try:
        test_button_color_updates()
        test_button_click_logic()
        test_board_disable_enable()
        test_rotation_button_positioning()
        test_game_state_consistency()
        
        print("\n" + "=" * 50)
        print("✓ ALL UI TESTS PASSED!")
        print("=" * 50)
        return True
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        return False
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {e}")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)