#!/usr/bin/env python3
"""
Test script to verify Pentago game logic functionality
"""

import numpy as np
import sys
import os

# Add the current directory to the path so we can import pentago
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pentago import PentagoGame

def test_game_initialization():
    """Test game initialization"""
    print("Testing game initialization...")
    game = PentagoGame()
    
    # Check initial state
    assert np.all(game.states == 0), "Initial game state should be all zeros"
    assert game.Player is None, "Player should be None initially"
    assert not game.running, "Game should not be running initially"
    print("✓ Game initialization test passed")

def test_grid_updates():
    """Test grid updates work correctly"""
    print("Testing grid updates...")
    game = PentagoGame()
    
    # Test updating different quadrants
    test_cases = [
        (0, 0, 1),  # Top-left quadrant
        (0, 5, 2),  # Top-right quadrant  
        (5, 0, 1),  # Bottom-left quadrant
        (5, 5, 2),  # Bottom-right quadrant
        (1, 1, 1),  # Middle of top-left
        (2, 4, 2),  # Cross-quadrant position
    ]
    
    for r, c, value in test_cases:
        game.update_grid(value, r, c)
        assert game.states[r][c] == value, f"Grid update failed for position ({r}, {c})"
    
    print("✓ Grid update test passed")

def test_rotation():
    """Test grid rotation functionality"""
    print("Testing grid rotation...")
    game = PentagoGame()
    
    # Set up a test pattern in grid 1 (top-left) using update_grid to ensure consistency
    game.update_grid(1, 0, 0)  # Top-left corner
    game.update_grid(2, 0, 1)  # Top-middle
    game.update_grid(0, 1, 0)  # Middle-left (empty)
    
    # Store the state before rotation
    original_top_left = game.states[0, 0]
    original_top_middle = game.states[0, 1]
    
    # Rotate right - in numpy rot90 with axis=(1,0), the rotation should move:
    # [0,0] -> [0,2], [0,1] -> [1,2], [1,0] -> [0,0]
    game.rotate_grid("right", 1)
    
    # After right rotation of top-left quadrant:
    # What was at [1,0] should now be at [0,0]
    # What was at [0,0] should now be at [0,2]
    assert game.states[0, 2] == original_top_left, f"Right rotation failed: expected {original_top_left} at [0,2], got {game.states[0, 2]}"
    
    # Rotate left to restore
    game.rotate_grid("left", 1)
    
    # Should be back close to original
    assert game.states[0, 0] == original_top_left, "Left rotation failed to restore"
    
    print("✓ Grid rotation test passed")

def test_win_conditions():
    """Test win condition detection"""
    print("Testing win conditions...")
    game = PentagoGame()
    
    # Test horizontal win
    for i in range(5):
        game.states[0, i] = 1
    
    result = game.check_consec(5, 1, 5)
    assert len(result) > 0, "Horizontal win not detected"
    
    # Reset and test vertical win
    game.states = np.zeros((6, 6), dtype=int)
    for i in range(5):
        game.states[i, 0] = 2
    
    result = game.check_consec(5, 2, 5)
    assert len(result) > 0, "Vertical win not detected"
    
    # Reset and test diagonal win
    game.states = np.zeros((6, 6), dtype=int)
    for i in range(5):
        game.states[i, i] = 1
    
    result = game.check_consec(5, 1, 5)
    assert len(result) > 0, "Diagonal win not detected"
    
    print("✓ Win condition test passed")

def test_game_flow_simulation():
    """Test a basic game flow without GUI"""
    print("Testing game flow simulation...")
    game = PentagoGame()
    
    # Initialize game state manually
    game.Player = "B"
    game.Computer = "W"
    game.p_value = 1
    game.cpu_value = 2
    game.running = True
    game.mode = "PVP"
    
    # Simulate some moves
    moves = [(0, 0), (1, 1), (0, 1), (1, 0), (2, 2)]
    
    for i, (r, c) in enumerate(moves):
        if game.states[r][c] == 0:  # Only move if empty
            value = 1 if i % 2 == 0 else 2
            game.update_grid(value, r, c)
            
            # Simulate rotation
            game.rotate_grid("right", 1)
    
    # Check that moves were made
    non_empty = np.count_nonzero(game.states)
    assert non_empty > 0, "No moves were made"
    
    print("✓ Game flow simulation test passed")

def run_all_tests():
    """Run all tests"""
    print("=" * 50)
    print("PENTAGO GAME LOGIC TESTS")
    print("=" * 50)
    
    try:
        test_game_initialization()
        test_grid_updates()
        test_rotation()
        test_win_conditions()
        test_game_flow_simulation()
        
        print("\n" + "=" * 50)
        print("✓ ALL TESTS PASSED!")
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