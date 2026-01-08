# test_scan.py
import requests
import zipfile
import io

def test_scan():
    # Create a test zip with vulnerable code
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w') as zf:
        zf.writestr("test_vuln.py", 
            "import subprocess\n"
            "user_input = input('Enter command: ')\n"
            "subprocess.call(user_input, shell=True)  # Vulnerable!\n"
        )
    
    # Send to your API - FIXED URL (removed trailing space)
    zip_buffer.seek(0)
    files = {"file": ("test.zip", zip_buffer, "application/zip")}
    
    print("🚀 Sending file to scan...")
    print("Make sure your FastAPI server is running in another terminal!")
    print("Command: uvicorn main:app --reload\n")
    
    try:
        response = requests.post(
            "http://127.0.0.1:8000/scan",  # ✅ Fixed: no trailing space
            files=files,
            timeout=120  # 2 minute timeout for AI analysis
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Scan successful!")
            print(f"\n📊 Raw Findings ({result['vulnerabilities_count']} found):")
            for finding in result['findings']:
                print(f"  - {finding['issue']} in {finding['file']}:{finding['line']}")
            
            print("\n🤖 AI Analysis:")
            print("=" * 50)
            print(result['ai_analysis'])
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.json())
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to localhost:8000")
        print("   → Is your FastAPI server running?")
        print("   → Run: uvicorn main:app --reload")
    except requests.exceptions.Timeout:
        print("❌ Request timed out")
        print("   → AI analysis might be taking too long")
        print("   → Try a smaller test file")

if __name__ == "__main__":
    test_scan()