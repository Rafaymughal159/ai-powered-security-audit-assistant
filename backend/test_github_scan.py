# test_github_scan.py
import requests

from test_javascript_scan import test_javascript_scanning

def test_github_repository_scanning():
    """Test GitHub repository scanning with real vulnerable repositories"""
    
    print("🌐 Testing GitHub Repository Scanning")
    print("=" * 60)
    
    # Curated list of intentionally vulnerable repositories for testing
    test_repositories = [
        {
            "url": "https://github.com/OWASP/NodeGoat",
            "name": "NodeGoat (OWASP)",
            "description": "Intentionally vulnerable Node.js application",
            "expected_type": "javascript"
        },
        {
            "url": "https://github.com/SasanLabs/VulnerableApp",
            "name": "VulnerableApp",
            "description": "Vulnerable application for learning security",
            "expected_type": "java"
        },
        {
            "url": "https://github.com/digininja/DVWA",
            "name": "DVWA (Damn Vulnerable Web App)",
            "description": "PHP/MySQL web application with vulnerabilities",
            "expected_type": "php"
        },
        {
            "url": "https://github.com/web-security-hub/vulnerable-app",
            "name": "Vulnerable Web App",
            "description": "Modern web app with security issues",
            "expected_type": "javascript"
        }
    ]
    
    for i, repo in enumerate(test_repositories, 1):
        print(f"\n{i}. Scanning: {repo['name']}")
        print(f"   📁 Repository: {repo['url']}")
        print(f"   📝 Description: {repo['description']}")
        print(f"   🔍 Expected type: {repo['expected_type']}")
        
        try:
            response = requests.post(
                "http://127.0.0.1:8000/scan-github",
                data={"repo_url": repo['url'], "branch": "main"},
                timeout=300  # 5 minutes timeout for large repos
            )
            
            if response.status_code == 200:
                result = response.json()
                
                print(f"   ✅ Scan completed successfully!")
                print(f"   📊 Project type detected: {result['project_type']}")
                print(f"   🐛 Vulnerabilities found: {result['vulnerabilities_count']}")
                
                if result['vulnerabilities_count'] > 0:
                    print(f"   📍 Top vulnerabilities:")
                    
                    for j, finding in enumerate(result['findings'][:3], 1):
                        print(f"      {j}. {finding['severity']}: {finding['issue'][:60]}...")
                        if finding.get('file') and finding['line'] > 0:
                            file_short = finding['file'].split('/')[-1]
                            print(f"         📄 {file_short}:{finding['line']}")
                    
                    print(f"   ⏱️  Estimated fix time: {result['vulnerabilities_count'] * 10} minutes")
                else:
                    print(f"   ✅ No security vulnerabilities detected")
                
                # Show AI analysis summary
                ai_analysis = result['ai_analysis']
                if len(ai_analysis) > 200:
                    print(f"   🤖 AI Analysis: {ai_analysis[:200]}...")
                else:
                    print(f"   🤖 AI Analysis: {ai_analysis}")
                
            else:
                error_detail = response.json().get('detail', 'Unknown error')
                print(f"   ❌ Scan failed: {error_detail}")
                
        except requests.exceptions.Timeout:
            print(f"   ⏰ Scan timed out - repository may be too large")
        except requests.exceptions.ConnectionError:
            print(f"   ❌ Cannot connect to backend server")
            print(f"      → Make sure FastAPI is running: uvicorn main:app --reload")
        except Exception as e:
            print(f"   ❌ Unexpected error: {str(e)}")
        
        print()  # Empty line between repositories

def test_specific_repositories():
    """Test specific repositories that are known to have vulnerabilities"""
    
    print("\n🎯 Testing Specific High-Profile Vulnerable Repositories")
    print("=" * 70)
    
    # These are famous vulnerable applications used for security training
    specific_repos = [
        "https://github.com/OWASP/WebGoat",  # OWASP's flagship vulnerable app
        "https://github.com/vulhub/vulhub",  # Docker-based vulnerable environments
        "https://github.com/ethicalhack3r/DVWA",  # Damn Vulnerable Web Application
        "https://github.com/rapid7/hackazon",  # E-commerce vulnerable app
    ]
    
    for repo_url in specific_repos:
        print(f"\n🌐 Quick scan: {repo_url}")
        
        try:
            response = requests.post(
                "http://127.0.0.1:8000/scan-github",
                data={"repo_url": repo_url},
                timeout=180  # 3 minutes
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Found {result['vulnerabilities_count']} vulnerabilities")
                print(f"   📊 Type: {result['project_type']}")
                
                # Quick summary
                if result['vulnerabilities_count'] > 0:
                    severities = {}
                    for finding in result['findings']:
                        sev = finding.get('severity', 'UNKNOWN')
                        severities[sev] = severities.get(sev, 0) + 1
                    
                    print(f"   📈 Severity breakdown: {severities}")
            else:
                print(f"   ⚠️  Scan issue: {response.json().get('detail', 'Unknown')}")
                
        except Exception as e:
            print(f"   ⚠️  Quick test failed: {str(e)[:50]}...")

def demonstrate_features():
    """Full demonstration of both new features"""
    
    print("\n🎉 COMPLETE FEATURE DEMONSTRATION")
    print("=" * 50)
    
    print("\n1️⃣  JavaScript ZIP Upload Scanning")
    print("   Testing with comprehensive vulnerable JavaScript code...")
    test_javascript_scanning()
    
    print("\n" + "="*60)
    print("2️⃣  GitHub Repository Scanning")
    print("   Testing with real vulnerable repositories...")
    test_github_repository_scanning()
    
    print("\n" + "="*60)
    print("3️⃣  Quick Repository Tests")
    print("   Scanning famous vulnerable applications...")
    test_specific_repositories()
    
    print("\n🎊 FEATURE DEMONSTRATION COMPLETE!")
    print("✅ Your AI security auditor now supports:")
    print("   • Python file scanning (original feature)")
    print("   • JavaScript/Node.js project scanning")
    print("   • GitHub repository scanning")
    print("   • AI-powered vulnerability analysis")
    print("   • Multi-language vulnerability detection")

if __name__ == "__main__":
    demonstrate_features()