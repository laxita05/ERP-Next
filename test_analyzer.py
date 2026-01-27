# test_analyzer.py - FIXED VERSION
import ast
import json
import os
import tempfile

# Import your analyzer
from analyzer import analyze_code

def create_temp_file(code):
    """Create a temporary file with Python code"""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write(code)
        temp_path = f.name
    return temp_path

def test_simple_function():
    """Test counting one simple function"""
    print("🧪 Testing: Simple function count...")
    
    code = """def hello():
    print("Hello World")
    return True
"""
    
    # Create temporary file
    temp_file = create_temp_file(code)
    
    try:
        result = analyze_code(temp_file)  # Now passing a REAL file path
        
        # Should find 1 function
        if result["functions"] == 1:
            print("✅ Test 1 passed: Found 1 function")
        else:
            print(f"❌ Test 1 failed: Expected 1 function, got {result['functions']}")
    finally:
        # Clean up temporary file
        os.unlink(temp_file)

def test_empty_file():
    """Test with empty Python file"""
    print("\n🧪 Testing: Empty file...")
    
    temp_file = create_temp_file("")  # Empty file
    
    try:
        result = analyze_code(temp_file)
        
        if result["functions"] == 0 and result["classes"] == 0:
            print("✅ Test 2 passed: Empty file has zero counts")
        else:
            print(f"❌ Test 2 failed: Got functions={result['functions']}, classes={result['classes']}")
    finally:
        os.unlink(temp_file)

def test_sample_file():
    """Test with your actual sample.py file"""
    print("\n🧪 Testing: Your sample.py file...")
    
    if os.path.exists("sample.py"):
        result = analyze_code("sample.py")  # Use your real file
        
        print(f"📊 sample.py analysis:")
        print(f"   Functions: {result['functions']}")
        print(f"   Classes: {result['classes']}")
        print(f"   Imports: {result['imports']}")
        print(f"   Lines: {result['lines']}")
        print("✅ Test 3 passed: Analyzed sample.py successfully")
    else:
        print("❌ sample.py not found in current folder")

def test_with_class():
    """Test file with a class"""
    print("\n🧪 Testing: File with class...")
    
    code = """class MyClass:
    def method1(self):
        pass
    
    def method2(self):
        pass

def outside_function():
    pass
"""
    
    temp_file = create_temp_file(code)
    
    try:
        result = analyze_code(temp_file)
        
        # Should have: 1 class, 3 functions total (2 methods + 1 function)
        print(f"   Found: {result['classes']} class(es), {result['functions']} function(s)")
        
        if result["classes"] == 1 and result["functions"] == 3:
            print("✅ Test 4 passed: Correct class and method count")
        else:
            print(f"❌ Test 4 failed: Expected 1 class, 3 functions")
    finally:
        os.unlink(temp_file)

if __name__ == "__main__":
    print("=" * 50)
    print("RUNNING TESTS FOR YOUR CODE ANALYZER")
    print("=" * 50)
    
    test_simple_function()
    test_empty_file()
    test_sample_file()
    test_with_class()
    
    print("\n" + "=" * 50)
    print("TESTS COMPLETED")
    print("=" * 50)