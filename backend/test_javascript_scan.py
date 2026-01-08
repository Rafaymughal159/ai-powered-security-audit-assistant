# test_javascript_scan.py
import requests
import zipfile
import io
import json

def create_test_javascript_project():
    """Create a comprehensive JavaScript test project with vulnerabilities"""
    
    zip_buffer = io.BytesIO()
    
    with zipfile.ZipFile(zip_buffer, 'w') as zf:
        # package.json with vulnerable dependencies
        zf.writestr("package.json", json.dumps({
            "name": "vulnerable-js-app",
            "version": "1.0.0",
            "dependencies": {
                "lodash": "4.17.4",  # Known vulnerable version
                "express": "4.16.0",  # Older version with potential issues
                "jquery": "1.12.4"   # Very old jQuery with XSS issues
            },
            "scripts": {
                "start": "node app.js",
                "dev": "http-server -p 8080",  # Insecure HTTP server
                "test": "echo Testing with http://test-server.com"  # Insecure URL
            }
        }, indent=2))
        
        # Main app.js with multiple vulnerabilities
        zf.writestr("app.js", '''
const express = require('express');
const app = express();

// XSS vulnerability - line 6
app.get('/user-input', (req, res) => {
    const userInput = req.query.input;
    res.send(`<div>${userInput}</div>`);  // XSS risk
});

// Code injection - line 11
app.post('/execute', (req, res) => {
    const code = req.body.code;
    const result = eval(code);  // Dangerous!
    res.json({ result });
});

// Command injection - line 16
app.get('/system', (req, res) => {
    const { exec } = require('child_process');
    const command = req.query.cmd;
    exec(command, (error, stdout) => {  // Command injection!
        res.send(stdout);
    });
});

// Insecure storage - line 24
const secretKey = "super-secret-key-12345";  // Hardcoded secret
localStorage.setItem('apiKey', secretKey);   // Storing in localStorage

// Insecure HTTP requests - line 28
const http = require('http');  // Should use https
http.get('http://api.example.com/data', (res) => {
    let data = '';
    res.on('data', (chunk) => data += chunk);
    res.on('end', () => console.log(data));
});

// Unsafe regex - line 35
const unsafeRegex = /(a+)+$/;  // ReDoS vulnerability

app.listen(3000, () => {
    console.log('Server running on http://localhost:3000');
});
''')
        
        # Frontend JavaScript with client-side vulnerabilities
        zf.writestr("public/js/main.js", '''
// XSS via innerHTML - line 2
function displayUserInput() {
    const userInput = document.getElementById('input').value;
    document.getElementById('output').innerHTML = userInput;  // XSS!
}

// DOM manipulation vulnerabilities - line 7
function updateContent() {
    const content = location.hash.substring(1);
    document.write(content);  // XSS via document.write
}

// Insecure postMessage - line 12
window.addEventListener('message', (event) => {
    // Missing origin validation
    processMessage(event.data);  // Accept messages from any origin
});

// LocalStorage abuse - line 17
function saveCredentials() {
    const password = document.getElementById('password').value;
    localStorage.setItem('userPassword', password);  // Storing password!
    sessionStorage.setItem('creditCard', '1234-5678-9012-3456');  // Credit card!
}

// Unsafe URL handling - line 22
function redirectUser() {
    const url = new URLSearchParams(window.location.search).get('redirect');
    window.location = url;  // Open redirect vulnerability
}

// Clickjacking vulnerability - line 27
document.getElementById('important-button').style.opacity = '0.1';
document.getElementById('important-button').style.position = 'absolute';
''')
        
        # Configuration with security issues
        zf.writestr("config.js", '''
// Insecure configuration
module.exports = {
    database: {
        host: 'localhost',
        user: 'admin',
        password: 'admin123',  // Hardcoded password
        database: 'myapp'
    },
    api: {
        key: 'sk-1234567890abcdef',  // Hardcoded API key
        endpoint: 'http://api.example.com'  // HTTP instead of HTTPS
    },
    jwt: {
        secret: 'my-super-secret-jwt-key',  // Hardcoded JWT secret
        expiresIn: '1y'  // Too long expiration
    }
};
''')
        
        # Vulnerable React component (if React was a dependency)
        zf.writestr("components/UserProfile.jsx", '''
import React, { useState } from 'react';

function UserProfile({ userData }) {
    const [html, setHtml] = useState('');
    
    // Dangerous HTML rendering - line 7
    useEffect(() => {
        fetch(`/api/user/${userData.id}`)
            .then(res => res.text())
            .then(data => {
                setHtml(data);  // Rendering raw HTML!
            });
    }, [userData.id]);
    
    return <div dangerouslySetInnerHTML={{__html: html}} />;  // XSS risk
}
''')
        
        # Insecure API endpoint
        zf.writestr("api/users.js", '''
const express = require('express');
const router = express.Router();

// No authentication required - line 4
router.get('/users', (req, res) => {
    const query = `SELECT * FROM users WHERE id = ${req.query.id}`;  // SQL injection!
    db.query(query, (err, results) => {
        if (err) throw err;
        res.json(results);
    });
});

// Mass assignment vulnerability - line 13
router.post('/users', (req, res) => {
    const user = req.body;  // No input validation!
    db.query('INSERT INTO users SET ?', user, (err) => {
        if (err) throw err;
        res.json({ message: 'User created' });
    });
});

module.exports = router;
''')

    return zip_buffer

def test_javascript_scanning():
    """Test JavaScript scanning with comprehensive vulnerable code"""
    
    print("🧪 Creating JavaScript test project with vulnerabilities...")
    
    # Create the test ZIP
    zip_buffer = create_test_javascript_project()
    zip_buffer.seek(0)
    
    files = {"file": ("js_vulnerable_app.zip", zip_buffer, "application/zip")}
    
    print("🔍 Scanning JavaScript project for vulnerabilities...")
    
    try:
        response = requests.post("http://127.0.0.1:8000/scan-js", files=files)
        
        if response.status_code == 200:
            result = response.json()
            
            print(f"\n✅ JavaScript scan completed!")
            print(f"📊 Project type: {result['project_type']}")
            print(f"🐛 Vulnerabilities found: {result['vulnerabilities_count']}")
            
            if result['vulnerabilities_count'] > 0:
                print(f"\n📍 TOP VULNERABILITIES:")
                print("=" * 60)
                
                for i, finding in enumerate(result['findings'][:5], 1):
                    print(f"\n{i}. 🚨 {finding['severity']}: {finding['issue']}")
                    print(f"   📁 File: {finding.get('file_short', finding['file'])}")
                    if finding['line'] > 0:
                        print(f"   📍 Line: {finding['line']}")
                    if finding.get('code'):
                        print(f"   💀 Code: {finding['code'][:80]}...")
                    
                    # Add specific fix recommendations
                    if 'eval' in finding['issue'].lower():
                        print("   🔧 Fix: Replace eval() with JSON.parse() or safe parsing")
                    elif 'innerHTML' in finding['issue'].lower():
                        print("   🔧 Fix: Use textContent or sanitize HTML before insertion")
                    elif 'localStorage' in finding['issue'].lower():
                        print("   🔧 Fix: Never store passwords in localStorage, use secure cookies")
                    elif 'http:' in finding['issue'].lower():
                        print("   🔧 Fix: Use HTTPS for all external requests")
                    elif 'npm' in finding['issue'].lower():
                        print("   🔧 Fix: Update dependency to latest secure version")
                
                print(f"\n🤖 AI SECURITY ANALYSIS:")
                print("=" * 60)
                print(result['ai_analysis'][:500] + "..." if len(result['ai_analysis']) > 500 else result['ai_analysis'])
                
            else:
                print("✅ No JavaScript vulnerabilities detected")
                
        else:
            print(f"❌ JavaScript scan failed: {response.json().get('detail', 'Unknown error')}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend server")
        print("   → Make sure FastAPI is running: uvicorn main:app --reload")
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")

if __name__ == "__main__":
    test_javascript_scanning()