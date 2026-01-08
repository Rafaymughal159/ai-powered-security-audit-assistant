# github_scanner.py
import subprocess
import tempfile
import shutil
from pathlib import Path

def scan_github_repository(repo_url, branch="main"):
    """Clone and scan a GitHub repository"""
    print(f"🌐 Cloning GitHub repository: {repo_url}")
    
    # Create temporary directory
    with tempfile.TemporaryDirectory() as temp_dir:
        try:
            # Clone the repository
            clone_result = subprocess.run(
                ["git", "clone", "--depth", "1", "--branch", branch, repo_url, temp_dir],
                capture_output=True,
                text=True,
                timeout=120
            )
            
            if clone_result.returncode != 0:
                return {"error": f"Git clone failed: {clone_result.stderr}", "results": []}
            
            print(f"✅ Repository cloned successfully")
            
            # Detect project type and scan
            from scanner_engine import run_security_scan
            return run_security_scan(temp_dir)
            
        except subprocess.TimeoutExpired:
            return {"error": "Git clone timed out", "results": []}
        except Exception as e:
            return {"error": f"GitHub scan error: {e}", "results": []}

def validate_github_url(url):
    """Validate if URL is a proper GitHub repository URL"""
    github_patterns = [
        "https://github.com/",
        "https://www.github.com/",
        "git@github.com:"
    ]
    
    return any(pattern in url for pattern in github_patterns)