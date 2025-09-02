#!/usr/bin/env python3
"""
Test runner to execute all Pentago tests
"""

import subprocess
import sys
import os

def run_test_file(test_file):
    """Run a single test file and return result"""
    try:
        result = subprocess.run([sys.executable, test_file], 
                              capture_output=True, 
                              text=True, 
                              timeout=30)
        
        return {
            'file': test_file,
            'success': result.returncode == 0,
            'stdout': result.stdout,
            'stderr': result.stderr
        }
    except subprocess.TimeoutExpired:
        return {
            'file': test_file,
            'success': False,
            'stdout': '',
            'stderr': 'Test timed out after 30 seconds'
        }
    except Exception as e:
        return {
            'file': test_file,
            'success': False,
            'stdout': '',
            'stderr': str(e)
        }

def main():
    """Run all tests and provide summary"""
    test_files = [
        'test_game_logic.py',
        'test_ui_logic.py', 
        'test_integration.py',
        'test_colors.py'
    ]
    
    print("=" * 60)
    print("PENTAGO COMPLETE TEST SUITE")
    print("=" * 60)
    
    results = []
    
    for test_file in test_files:
        if not os.path.exists(test_file):
            print(f"❌ Test file {test_file} not found!")
            continue
            
        print(f"\n🧪 Running {test_file}...")
        result = run_test_file(test_file)
        results.append(result)
        
        if result['success']:
            print(f"✓ {test_file} PASSED")
        else:
            print(f"❌ {test_file} FAILED")
            if result['stderr']:
                print(f"Error: {result['stderr']}")
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for r in results if r['success'])
    total = len(results)
    
    for result in results:
        status = "✓ PASS" if result['success'] else "❌ FAIL"
        print(f"{result['file']}: {status}")
        
        if not result['success'] and result['stderr']:
            print(f"  Error: {result['stderr'][:200]}...")
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED! The Pentago game is working correctly.")
        return True
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)