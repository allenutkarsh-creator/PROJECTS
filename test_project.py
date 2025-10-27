#!/usr/bin/env python3
"""
Test script to validate the physics demonstration files
"""

import sys
import os

def test_file_syntax():
    """Test Python file syntax"""
    print("🔍 Testing Python file syntax...")
    
    files_to_test = [
        'gravity_vs_coulomb_comparison.py',
        'simple_physics_demo.py'
    ]
    
    for filename in files_to_test:
        try:
            with open(filename, 'r') as f:
                compile(f.read(), filename, 'exec')
            print(f"✅ {filename} - Syntax OK")
        except SyntaxError as e:
            print(f"❌ {filename} - Syntax Error: {e}")
            return False
        except FileNotFoundError:
            print(f"❌ {filename} - File not found")
            return False
    
    return True

def test_file_structure():
    """Test that all required files exist"""
    print("📁 Testing file structure...")
    
    required_files = [
        'gravity_vs_coulomb_comparison.py',
        'simple_physics_demo.py',
        'requirements.txt',
        'PHYSICS_LAWS_README.md',
        'setup.sh'
    ]
    
    all_exist = True
    for filename in required_files:
        if os.path.exists(filename):
            print(f"✅ {filename} - Found")
        else:
            print(f"❌ {filename} - Missing")
            all_exist = False
    
    return all_exist

def test_imports():
    """Test that import statements work (where possible)"""
    print("📦 Testing import capabilities...")
    
    # Test basic Python imports
    try:
        import time
        import os
        print("✅ Basic Python modules - OK")
    except ImportError as e:
        print(f"❌ Basic Python modules - Error: {e}")
        return False
    
    # Test manim import (may fail if not installed)
    try:
        import manim
        print("✅ Manim - Available")
    except ImportError:
        print("⚠️  Manim - Not installed (this is OK, see setup instructions)")
    
    return True

def main():
    """Main test function"""
    print("🧪 Running Physics Laws Comparison Tests")
    print("=" * 50)
    
    tests = [
        test_file_structure,
        test_file_syntax,
        test_imports
    ]
    
    all_passed = True
    for test in tests:
        result = test()
        all_passed = all_passed and result
        print()
    
    if all_passed:
        print("🎉 All tests passed! The project is ready to use.")
        print()
        print("Next steps:")
        print("1. Run './setup.sh' to install dependencies")
        print("2. Run 'python3 simple_physics_demo.py' for text demo")
        print("3. Run 'manim gravity_vs_coulomb_comparison.py GravityVsCoulombComparison' for animation")
    else:
        print("❌ Some tests failed. Please check the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main()