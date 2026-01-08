# javascript_scanner.py
import subprocess
import json
import sys
from pathlib import Path
import os

def scan_javascript_project(scan_path):
    """Comprehensive JavaScript/Node.js security scanning"""
    print(f"🔍 Scanning JavaScript project: {scan_path}")
    
    findings = []
    
    try:
        # 1. npm audit for dependency vulnerabilities
        findings.extend(run_npm_audit(scan_path))
        
        # 2. Static analysis of JavaScript files
        findings.extend(scan_js_files(scan_path))
        
        # 3. Package.json security checks
        findings.extend(scan_package_json(scan_path))
        
    except Exception as e:
        print(f"❌ JavaScript scan error: {e}")
    
    return {"results": findings}

def run_npm_audit(scan_path):
    """Run npm audit for dependency vulnerabilities"""
    findings = []
    
    # Check if package.json exists
    package_json = Path(scan_path) / "package.json"
    if not package_json.exists():
        return findings
    
    try:
        print("📦 Running npm audit...")
        
        # First check if npm is available
        npm_check = subprocess.run(["npm", "--version"], capture_output=True, text=True)
        if npm_check.returncode != 0:
            print("⚠️ npm not found, skipping dependency audit")
            return findings
        
        # Run npm audit
        result = subprocess.run(
            ["npm", "audit", "--json"],
            cwd=scan_path,
            capture_output=True,
            text=True,
            timeout=120
        )
        
        if result.stdout.strip():
            audit_data = json.loads(result.stdout)
            
            # Parse npm audit results
            if "vulnerabilities" in audit_data:
                for pkg, vuln in audit_data["vulnerabilities"].items():
                    severity = vuln.get("severity", "medium").upper()
                    
                    findings.append({
                        "file": "package.json",
                        "issue": f"npm vulnerability in {pkg}: {vuln.get('via', ['Unknown'])[0] if vuln.get('via') else 'Unknown vulnerability'}",
                        "severity": severity,
                        "line": 0,
                        "code": f"{pkg}@{vuln.get('range', 'Unknown')}",
                        "confidence": "HIGH",
                        "type": "npm_dependency"
                    })
                    
                    print(f"  Found npm vulnerability: {pkg} ({severity})")
        
    except subprocess.TimeoutExpired:
        print("⚠️ npm audit timed out")
    except json.JSONDecodeError:
        print("⚠️ Could not parse npm audit output")
    except Exception as e:
        print(f"⚠️ npm audit error: {e}")
    
    return findings

def scan_js_files(scan_path):
    """Static security analysis of JavaScript files"""
    findings = []
    js_files = list(Path(scan_path).glob("**/*.js"))
    
    print(f"🔍 Analyzing {len(js_files)} JavaScript files...")
    
    security_patterns = {
        'eval(': {"issue": "Code injection via eval()", "severity": "HIGH"},
        'innerHTML': {"issue": "XSS risk via innerHTML", "severity": "HIGH"},
        'document.write(': {"issue": "XSS risk via document.write()", "severity": "MEDIUM"},
        'localStorage.setItem.*password': {"issue": "Password stored in localStorage", "severity": "HIGH"},
        'localStorage.setItem.*secret': {"issue": "Secret stored in localStorage", "severity": "HIGH"},
        'http://': {"issue": "Insecure HTTP connection", "severity": "MEDIUM"},
        'XMLHttpRequest': {"issue": "Consider using fetch API with proper security", "severity": "LOW"},
        'window.location': {"issue": "URL redirection - validate target", "severity": "MEDIUM"},
        'postMessage': {"issue": "Cross-window messaging - validate origin", "severity": "MEDIUM"},
        'crypto.getRandomValues': {"issue": "Good: Using secure random values", "severity": "INFO"},
    }
    
    for js_file in js_files:
        try:
            with open(js_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            for i, line in enumerate(lines, 1):
                line_stripped = line.strip()
                
                # Skip comments and empty lines
                if not line_stripped or line_stripped.startswith('//') or line_stripped.startswith('/*'):
                    continue
                
                # Check each security pattern
                for pattern, info in security_patterns.items():
                    if pattern in line_stripped:
                        findings.append({
                            "file": str(js_file),
                            "issue": info["issue"],
                            "severity": info["severity"],
                            "line": i,
                            "code": line_stripped[:100],  # First 100 chars
                            "confidence": "HIGH",
                            "type": "js_security"
                        })
                        break  # One finding per line max
        
        except Exception as e:
            print(f"⚠️ Error scanning {js_file}: {e}")
    
    return findings

def scan_package_json(scan_path):
    """Security analysis of package.json"""
    findings = []
    package_json = Path(scan_path) / "package.json"
    
    if not package_json.exists():
        return findings
    
    try:
        with open(package_json, 'r') as f:
            data = json.load(f)
        
        # Check for security-related scripts
        scripts = data.get("scripts", {})
        for script_name, script_cmd in scripts.items():
            if "http://" in script_cmd:
                findings.append({
                    "file": "package.json",
                    "issue": f"Insecure HTTP in npm script '{script_name}'",
                    "severity": "MEDIUM",
                    "line": 0,
                    "code": f"{script_name}: {script_cmd}",
                    "confidence": "HIGH",
                    "type": "package_json"
                })
        
        # Check for dangerous dependencies
        all_deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
        dangerous_packages = ["eval", "exec", "dangerous"]
        
        for pkg in all_deps:
            if any(dangerous in pkg.lower() for dangerous in dangerous_packages):
                findings.append({
                    "file": "package.json",
                    "issue": f"Potentially dangerous package: {pkg}",
                    "severity": "MEDIUM",
                    "line": 0,
                    "code": f"{pkg}: {all_deps[pkg]}",
                    "confidence": "MEDIUM",
                    "type": "package_json"
                })
    
    except Exception as e:
        print(f"⚠️ Error scanning package.json: {e}")
    
    return findings