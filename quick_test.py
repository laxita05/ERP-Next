# quick_test.py - Minimal test
import os

print("Testing your analyzer...")

# Test 1: Run analyzer on sample.py
print("\n1. Running: python analyzer.py sample.py")
os.system("python analyzer.py sample.py")

# Test 2: Create a simple test file
print("\n2. Testing with simple function...")
with open("temp_test.py", "w") as f:
    f.write("""def test():
    return 42
""")

os.system("python analyzer.py temp_test.py")
os.remove("temp_test.py")

print("\n3. Testing empty file...")
with open("empty_test.py", "w") as f:
    f.write("")

os.system("python analyzer.py empty_test.py")
os.remove("empty_test.py")

print("\n✅ Quick test completed!")