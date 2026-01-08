# test_new_features.py
import requests

def test_javascript_scan():
    """Test JavaScript ZIP upload scanning"""
    
    import zipfile
    import io
    
    # Create JS test ZIP
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w') as zf:
        zf.writestr("package.json", '{"name": "test", "dependencies": {"lodash": "4.17.20"}}')
        zf.writestr("vulnerable.js", '''
const userInput = document.getElementById('input').value;
document.getElementById('output').innerHTML = userInput;
const result = eval(userInput);
localStorage.setItem('password', 'user-password-123');
''')
    
    zip_buffer.seek(0)
    files = {"file": ("js_test.zip", zip_buffer, "application/zip")}
    
    response = requests.post("http://127.0.0.1:8000/scan-js", files=files)
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ JavaScript scan found {result['vulnerabilities_count']} vulnerabilities")
        
        for i, finding in enumerate(result['findings'][:3], 1):
            print(f"  {i}. {finding['severity']}: {finding['issue']}")
    else:
        print(f"❌ Error: {response.json().get('detail', 'Unknown error')}")

def test_github_scan():
    """Test GitHub repository scanning"""
    
    test_repos = [
        "https://github.com/OWASP/NodeGoat",  # Vulnerable Node.js app
        "https://github.com/SasanLabs/VulnerableApp"  # Multi-language vulns
    ]
    
    for repo_url in test_repos:
        print(f"\n🌐 Scanning: {repo_url}")
        
        response = requests.post(
            "http://127.0.0.1:8000/scan-github",
            data={"repo_url": repo_url, "branch": "main"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Found {result['vulnerabilities_count']} vulnerabilities")
            print(f"📊 Project type: {result['project_type']}")
        else:
            print(f"❌ Error: {response.json().get('detail', 'Unknown error')}")

if __name__ == "__main__":
    print("🧪 Testing new JavaScript scanning...")
    test_javascript_scan()
    
    print("\n🧪 Testing new GitHub repository scanning...")
    test_github_scan()