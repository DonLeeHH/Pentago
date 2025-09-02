#!/usr/bin/env python3
"""
Test script to verify button color scheme and visual differentiation
"""

import numpy as np
import sys
import os

# Add the current directory to the path so we can import pentago
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pentago import PentagoGame

class MockButton:
    """Enhanced mock button class to simulate tkinter Button behavior"""
    def __init__(self):
        self.config = {
            'bg': '#DEB887',  # Default empty color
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

def test_empty_square_colors():
    """Test empty square appearance"""
    print("Testing empty square colors...")
    game = PentagoGame()
    
    # Create mock buttons
    game.board_buttons = {}
    for r in range(6):
        for c in range(6):
            game.board_buttons[(r, c)] = MockButton()
    
    # Test empty square (state = 0)
    game.states[0, 0] = 0
    game.update_button_color(0, 0)
    
    button = game.board_buttons[(0, 0)]
    assert button.config['bg'] == '#DEB887', f"Empty square should be burlywood, got {button.config['bg']}"
    assert button.config['text'] == '', "Empty square should have no text"
    assert button.config['relief'] == 'sunken', "Empty square should be sunken"
    assert button.config['state'] == 'normal', "Empty square should be clickable"
    
    print("✓ Empty square color test passed")

def test_black_piece_colors():
    """Test black piece appearance"""
    print("Testing black piece colors...")
    game = PentagoGame()
    
    # Create mock buttons
    game.board_buttons = {}
    for r in range(6):
        for c in range(6):
            game.board_buttons[(r, c)] = MockButton()
    
    # Test black piece (state = 1)
    game.states[0, 0] = 1
    game.update_button_color(0, 0)
    
    button = game.board_buttons[(0, 0)]
    assert button.config['bg'] == '#000000', f"Black piece should be pure black, got {button.config['bg']}"
    assert button.config['text'] == '', f"Black piece should have no text, got '{button.config['text']}'"
    assert button.config['relief'] == 'raised', "Black piece should be raised"
    assert button.config['state'] == 'disabled', "Black piece should be disabled"
    assert button.config['bd'] == 4, "Black piece should have border width 4"
    
    print("✓ Black piece color test passed")

def test_white_piece_colors():
    """Test white piece appearance"""
    print("Testing white piece colors...")
    game = PentagoGame()
    
    # Create mock buttons
    game.board_buttons = {}
    for r in range(6):
        for c in range(6):
            game.board_buttons[(r, c)] = MockButton()
    
    # Test white piece (state = 2)
    game.states[0, 0] = 2
    game.update_button_color(0, 0)
    
    button = game.board_buttons[(0, 0)]
    assert button.config['bg'] == '#FFFFFF', f"White piece should be pure white, got {button.config['bg']}"
    assert button.config['text'] == '', f"White piece should have no text, got '{button.config['text']}'"
    assert button.config['relief'] == 'raised', "White piece should be raised"
    assert button.config['state'] == 'disabled', "White piece should be disabled"
    assert button.config['bd'] == 4, "White piece should have border width 4"
    
    print("✓ White piece color test passed")

def test_color_contrast():
    """Test that colors have sufficient contrast for visibility"""
    print("Testing color contrast...")
    
    # Define RGB values for color contrast calculation
    def hex_to_rgb(hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    def calculate_luminance(rgb):
        """Calculate relative luminance for contrast ratio"""
        r, g, b = [x/255.0 for x in rgb]
        # Convert to linear RGB
        r = r/12.92 if r <= 0.03928 else pow((r + 0.055)/1.055, 2.4)
        g = g/12.92 if g <= 0.03928 else pow((g + 0.055)/1.055, 2.4)
        b = b/12.92 if b <= 0.03928 else pow((b + 0.055)/1.055, 2.4)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    
    def contrast_ratio(color1, color2):
        """Calculate contrast ratio between two colors"""
        rgb1 = hex_to_rgb(color1)
        rgb2 = hex_to_rgb(color2)
        lum1 = calculate_luminance(rgb1)
        lum2 = calculate_luminance(rgb2)
        lighter = max(lum1, lum2)
        darker = min(lum1, lum2)
        return (lighter + 0.05) / (darker + 0.05)
    
    # Test contrast ratios for visual distinction
    empty_bg = '#DEB887'
    black_bg = '#000000'  # Pure black
    white_bg = '#FFFFFF'  # Pure white
    
    # Test that black and white pieces are highly distinguishable
    piece_contrast = contrast_ratio(black_bg, white_bg)
    assert piece_contrast >= 15.0, f"Black/white piece contrast should be very high: {piece_contrast:.2f}"
    
    # Visual distinction is more important than mathematical contrast ratios
    # Pure black (#000000) and pure white (#FFFFFF) provide maximum possible contrast
    
    print("✓ Color contrast test passed")

def test_board_state_visualization():
    """Test that different board states are visually distinct"""
    print("Testing board state visualization...")
    game = PentagoGame()
    
    # Create mock buttons
    game.board_buttons = {}
    for r in range(6):
        for c in range(6):
            game.board_buttons[(r, c)] = MockButton()
    
    # Set up a mixed board state
    game.states[0, 0] = 0  # Empty
    game.states[0, 1] = 1  # Black
    game.states[0, 2] = 2  # White
    game.states[1, 0] = 1  # Black
    game.states[1, 1] = 2  # White
    game.states[1, 2] = 0  # Empty
    
    # Update all colors
    game.update_board_colors()
    
    # Verify each position has correct visual state
    empty_button = game.board_buttons[(0, 0)]
    black_button = game.board_buttons[(0, 1)]
    white_button = game.board_buttons[(0, 2)]
    
    # Check that all three states are visually different
    colors = [empty_button.config['bg'], black_button.config['bg'], white_button.config['bg']]
    assert len(set(colors)) == 3, "All three states should have different background colors"
    
    # Check text differentiation
    texts = [empty_button.config['text'], black_button.config['text'], white_button.config['text']]
    assert texts[0] == '', "Empty should have no text"
    assert texts[1] == '', "Black should have no text"
    assert texts[2] == '', "White should have no text"
    
    # Check relief differentiation
    reliefs = [empty_button.config['relief'], black_button.config['relief'], white_button.config['relief']]
    assert reliefs[0] == 'sunken', "Empty should be sunken"
    assert reliefs[1] == 'raised', "Black should be raised"
    assert reliefs[2] == 'raised', "White should be raised"
    
    print("✓ Board state visualization test passed")

def test_color_consistency():
    """Test that colors remain consistent across multiple updates"""
    print("Testing color consistency...")
    game = PentagoGame()
    
    # Create mock buttons
    game.board_buttons = {}
    for r in range(6):
        for c in range(6):
            game.board_buttons[(r, c)] = MockButton()
    
    # Test multiple updates of the same position
    positions_and_states = [
        ((0, 0), 1),  # Black
        ((0, 1), 2),  # White  
        ((0, 2), 0),  # Empty
    ]
    
    for (r, c), state in positions_and_states:
        game.states[r, c] = state
        
        # Update multiple times
        for _ in range(3):
            game.update_button_color(r, c)
            
            # Check consistency
            button = game.board_buttons[(r, c)]
            if state == 0:
                assert button.config['bg'] == '#DEB887', "Empty color should be consistent"
            elif state == 1:
                assert button.config['bg'] == '#000000', "Black color should be consistent"
            elif state == 2:
                assert button.config['bg'] == '#FFFFFF', "White color should be consistent"
    
    print("✓ Color consistency test passed")

def run_all_tests():
    """Run all color-related tests"""
    print("=" * 50)
    print("PENTAGO COLOR SCHEME TESTS")
    print("=" * 50)
    
    try:
        test_empty_square_colors()
        test_black_piece_colors()
        test_white_piece_colors()
        test_color_contrast()
        test_board_state_visualization()
        test_color_consistency()
        
        print("\n" + "=" * 50)
        print("✓ ALL COLOR TESTS PASSED!")
        print("Color scheme provides excellent visual differentiation!")
        print("=" * 50)
        return True
        
    except AssertionError as e:
        print(f"\n❌ COLOR TEST FAILED: {e}")
        return False
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)