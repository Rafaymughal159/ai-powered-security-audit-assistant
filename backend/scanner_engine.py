# scanner_engine.py
import subprocess
import json
import sys
from pathlib import Path

def run_bandit_scan(scan_path):
    """
    Run Bandit security scanner on the given path
    Returns raw JSON results
    """
    print(f"🔍 Running Bandit scan on: {scan_path}")  # Debug print
    
    # Ensure path exists
    if not Path(scan_path).exists():
        print(f"❌ Path does not exist: {scan_path}")
        return {"error": "Path does not exist", "results": []}
    
    try:
        # Run bandit with explicit path and JSON output
        cmd = [
            sys.executable, "-m", "bandit",
            "-r", str(scan_path),
            "-f", "json",
            "--verbose"
        ]
        
        print(f"Executing: {' '.join(cmd)}")  # Debug print
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=60
        )
        
        print(f"Bandit exit code: {result.returncode}")  # Debug print
        
        if result.stderr:
            print(f"Bandit stderr: {result.stderr}")  # Debug print
        
        # Parse JSON output
        if result.stdout.strip():
            return json.loads(result.stdout)
        else:
            print("⚠️ Bandit returned empty output")
            return {"results": [], "errors": []}
            
    except subprocess.TimeoutExpired:
        print("❌ Bandit scan timed out")
        return {"error": "Scan timed out", "results": []}
    except FileNotFoundError:
        print("❌ Bandit not found. Install with: pip install bandit")
        return {"error": "Bandit not installed", "results": []}
    except json.JSONDecodeError as e:
        print(f"❌ Failed to parse Bandit output: {e}")
        print(f"Raw output: {result.stdout[:500]}")
        return {"error": "Invalid JSON from Bandit", "results": []}
    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")
        return {"error": str(e), "results": []}

def parse_findings(raw_results):
    """
    Parse Bandit JSON into enhanced findings with exact locations and code
    """
    findings = []
    
    if "results" in raw_results and raw_results["results"]:
        print(f"✅ Found {len(raw_results['results'])} vulnerabilities")
        
        for item in raw_results["results"]:
            # Extract the vulnerable code snippet
            full_code = item.get("code", "")
            line_number = item.get("line_number", 0)
            
            # Parse the code block to find the exact vulnerable line
            vulnerable_line = ""
            if full_code:
                # Bandit shows code as multi-line string, find the problematic line
                code_lines = full_code.split('\n')
                
                # Look for the line that matches the vulnerability
                for line in code_lines:
                    line = line.strip()
                    # Skip empty lines and comments
                    if line and not line.startswith('#'):
                        # Check for common vulnerability patterns
                        if any(pattern in line for pattern in [
                            'shell=True', 'eval(', 'exec(', 
                            'password', 'secret', 'key', 
                            'SELECT', 'INSERT', 'UPDATE',
                            'subprocess', 'os.system', 'input('
                        ]):
                            vulnerable_line = line
                            break
                
                # If no specific pattern found, use the first non-empty line
                if not vulnerable_line:
                    for line in code_lines:
                        if line.strip() and not line.strip().startswith('#'):
                            vulnerable_line = line.strip()
                            break
            
            findings.append({
                "file": item.get("filename", "unknown"),
                "issue": item.get("issue_text", "Unknown issue"),
                "severity": item.get("issue_severity", "UNKNOWN"),
                "confidence": item.get("issue_confidence", "UNKNOWN"),
                "line": line_number,
                "code": vulnerable_line,  # The exact vulnerable code line
                "test_id": item.get("test_id", ""),
                "full_code": full_code,   # Keep full code for reference
                "file_short": item.get("filename", "unknown").split('\\')[-1]  # Just filename
            })
    elif "errors" in raw_results and raw_results["errors"]:
        print(f"❌ Bandit errors: {raw_results['errors']}")
    else:
        print("ℹ️ No vulnerabilities found or unexpected format")
        print(f"Raw results keys: {raw_results.keys()}")
    
    return findings