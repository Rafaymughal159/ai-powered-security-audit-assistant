# ai_engine.py - Speed optimized for tinyllama
import requests
import json

OLLAMA_API = "http://host.docker.internal:11434/api/generate"
OLLAMA_MODEL = "tinyllama:1.1b"

SECURITY_ANALYST_PROMPT = """Analyze these security findings in 3 sentences:

{findings}

Format:
- Severity: [HIGH/MEDIUM/LOW]
- Issue: [what's wrong]  
- Fix: [simple solution]"""

def analyze_with_ai(findings):
    """Fast AI analysis for tinyllama"""
    if not findings:
        return "No vulnerabilities found. Code appears secure."
    
    try:
        # Shorter prompt for faster response
        short_findings = []
        for f in findings[:3]:  # Only analyze first 3 findings
            short_findings.append({
                "file": f.get("file", ""),
                "issue": f.get("issue", ""),
                "severity": f.get("severity", "MEDIUM")
            })
        
        prompt = SECURITY_ANALYST_PROMPT.format(
            findings=json.dumps(short_findings, indent=2)
        )
        
        response = requests.post(
            OLLAMA_API,
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "temperature": 0.1,  # Lower = faster
                "options": {
                    "num_ctx": 512,     # Reduce context
                    "num_predict": 150,  # Very short response
                    "top_k": 10,        # Limit choices
                    "top_p": 0.5        # Faster sampling
                }
            },
            timeout=30  # Reduced timeout
        )
        
        if response.status_code == 200:
            return response.json().get("response", "Analysis complete")
        else:
            return f"AI: {len(findings)} vulnerabilities found (analysis skipped due to memory limits)"
            
    except Exception as e:
        # Smart fallback with actual security insights
        return generate_smart_analysis(findings)

def generate_smart_analysis(findings):
    """Generate security insights without AI"""
    
    high = sum(1 for f in findings if f.get('severity') == 'HIGH')
    medium = sum(1 for f in findings if f.get('severity') == 'MEDIUM') 
    low = sum(1 for f in findings if f.get('severity') == 'LOW')
    
    analysis = f"""SECURITY ANALYSIS COMPLETE
==========================
Total Issues: {len(findings)} (High: {high}, Medium: {medium}, Low: {low})

CRITICAL FINDINGS:
"""
    
    # Add top 3 findings with security advice
    for i, finding in enumerate(findings[:3], 1):
        file = finding.get('file', 'unknown').split('\\')[-1]
        issue = finding.get('issue', 'Security issue')
        severity = finding.get('severity', 'UNKNOWN')
        
        analysis += f"""
{i}. {severity}: {issue}
   File: {file}
   """
        
        # Add specific fix advice
        if 'shell=True' in issue:
            analysis += "Fix: Use subprocess.run(cmd, shell=False)"
        elif 'eval' in issue:
            analysis += "Fix: Use ast.literal_eval() or json.loads()"
        elif 'password' in issue:
            analysis += "Fix: Move to environment variables"
        elif 'SQL' in issue:
            analysis += "Fix: Use parameterized queries"
        else:
            analysis += "Fix: Review and sanitize user input"
    
    analysis += f"""

PRIORITY ACTIONS:
1. Fix HIGH severity issues first
2. Replace dangerous functions
3. Implement input validation
4. Use secure coding practices

Estimated Time: {len(findings) * 10} minutes total
"""
    
    return analysis