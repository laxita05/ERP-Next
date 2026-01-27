# test_analyzer_simple.py - NO NEED TO MODIFY analyzer.py
import subprocess
import json
import os

def run_analyzer_on_file(filename):
    """Run analyzer.py on a file and capture its JSON output"""
    try:
        # Run: python analyzer.py filename
        result = subprocess.run(
            ['python', 'analyzer.py', filename],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        # Find JSON in the output
        output = result.stdout
        
        # Extract JSON (between { and })
        start = output.find('{')
        end = output.rfind('}') + 1
        
        if start != -1 and end != -1:
            json_str = output[start:end]
            return json.loads(json_str)
        else:
            print(f"❌ No JSON found in output for {filename}")
            return None
    except Exception as e:
        print(f"❌ Error running analyzer: {e}")
        return None

def test_simple():
    """Create a simple test file and analyze it"""
    print("🧪 Test 1: Simple function...")
    
    # Create a test file
    test_code = """def hello():
    print("Hello")
    return True
"""
    
    with open("test_simple.py", "w") as f:
        f.write(test_code)
    
    # Analyze it
    result = run_analyzer_on_file("test_simple.py")
    
    if result and result["functions"] == 1:
        print(f"✅ Found {result['functions']} function(s)")
    else:
        print(f"❌ Expected 1 function, got {result}")
    
    # Clean up
    os.remove("test_simple.py")

def test_your_sample():
    """Test your actual sample.py"""
    print("\n🧪 Test 2: Your sample.py...")
    
    if os.path.exists("sample.py"):
        result = run_analyzer_on_file("sample.py")
        
        if result:
            print(f"📊 sample.py analysis:")
            print(f"   Functions: {result['functions']}")
            print(f"   Classes: {result['classes']}")
            print(f"   Imports: {result['imports']}")
            print(f"   Lines: {result['lines_of_code']}")
            print("✅ Analysis successful!")
        else:
            print("❌ Failed to analyze sample.py")
    else:
        print("❌ sample.py not found")

def test_empty():
    """Test empty file"""
    print("\n🧪 Test 3: Empty file...")
    
    with open("test_empty.py", "w") as f:
        f.write("")
    
    result = run_analyzer_on_file("test_empty.py")
    
    if result and result["functions"] == 0:
        print("✅ Empty file has 0 functions")
    else:
        print(f"❌ Unexpected: {result}")
    
    os.remove("test_empty.py")

if __name__ == "__main__":
    print("=" * 50)
    print("SIMPLE TEST RUNNER FOR YOUR ANALYZER")
    print("=" * 50)
    
    test_simple()
    test_your_sample()
    test_empty()
    
    print("\n" + "=" * 50)
    print("ALL TESTS DONE")
    print("=" * 50)