# test_real_vulns.py
import requests
import zipfile
import io

def test_with_real_vulnerabilities():
    """Test with actual security vulnerabilities"""
    
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w') as zf:
        # Vulnerability 1: SQL Injection
        zf.writestr("sql_vuln.py", '''
def get_user(username):
    query = f"SELECT * FROM users WHERE name = '{username}'"
    return db.execute(query)
''')
        
        # Vulnerability 2: Command Injection  
        zf.writestr("cmd_vuln.py", '''
import subprocess
user_input = input("Enter command: ")
subprocess.call(user_input, shell=True)
''')
        
        # Vulnerability 3: Hardcoded secrets
        zf.writestr("secrets.py", '''
API_KEY = "sk-1234567890abcdef"
DB_PASSWORD = "password123"
JWT_SECRET = "my-secret-key"
''')
        
        # Vulnerability 4: Unsafe eval
        zf.writestr("eval_vuln.py", '''
user_data = input("Enter data: ")
result = eval(user_data)
''')
    
    zip_buffer.seek(0)
    files = {"file": ("vuln_test.zip", zip_buffer, "application/zip")}
    
    print("🔍 Scanning real vulnerabilities...")
    response = requests.post("http://127.0.0.1:8000/scan", files=files)
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ Found {result['vulnerabilities_count']} vulnerabilities!")
        
        if result['vulnerabilities_count'] > 0:
            print("\n📊 Raw Findings:")
            for i, finding in enumerate(result['findings'], 1):
                print(f"  {i}. {finding['issue']} in {finding['file']}:{finding['line']}")
            
            print("\n🤖 AI Security Analysis:")
            print("=" * 60)
            print(result['ai_analysis'])
        else:
            print("ℹ️ Bandit didn't detect these as vulnerabilities")
            print("   (Some issues need manual review)")
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.json())

if __name__ == "__main__":
    test_with_real_vulnerabilities()