# test_locations.py - Show exact vulnerability locations
import requests
import zipfile
import io

def test_vulnerability_locations():
    """Test to see exact vulnerability locations"""
    
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w') as zf:
        # Simple vulnerable code
        zf.writestr("vulnerable.py", '''
import subprocess
import os

# This is line 4 - vulnerable subprocess call
user_input = input("Enter command: ")
subprocess.call(user_input, shell=True)

# This is line 7 - another vulnerability
secret_key = "my-secret-password-123"

# This is line 10 - eval vulnerability
data = input("Enter data: ")
result = eval(data)
''')
    
    zip_buffer.seek(0)
    files = {"file": ("location_test.zip", zip_buffer, "application/zip")}
    
    print("🔍 Testing vulnerability location detection...")
    response = requests.post("http://127.0.0.1:8000/scan", files=files)
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ Found {result['vulnerabilities_count']} vulnerabilities!")
        
        print("\n📍 EXACT VULNERABILITY LOCATIONS:")
        print("=" * 60)
        
        for i, finding in enumerate(result['findings'], 1):
            print(f"\n{i}. 🚨 {finding['severity']}: {finding['issue']}")
            print(f"   📁 File: {finding['file_short']} (Line {finding['line']})")
            print(f"   💀 Vulnerable Code: {finding['code']}")
            
            if finding['code']:
                print(f"   🔧 Fix needed at line {finding['line']}")
        
        print(f"\n🎯 Next: Check lines {[f['line'] for f in result['findings']]} in {finding['file_short']}")
    else:
        print(f"❌ Error: {response.status_code}")

if __name__ == "__main__":
    test_vulnerability_locations()