#!/usr/bin/env python3
"""
AI-Powered Nikto Log Analyzer using Google Gemini (FREE)
"""

import json
import sys
import os
from datetime import datetime

try:
    import google.generativeai as genai
except ImportError:
    print("❌ Error: google-generativeai not installed")
    print("Install with: pip install google-generativeai")
    sys.exit(1)

def analyze_with_gemini(findings_json, api_key):
    """Send findings to Gemini for intelligent analysis"""
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.5-pro')
    
    # Handle both list and dict formats
    if isinstance(findings_json, list):
        hosts = findings_json
        total_findings = sum(len(h.get('vulnerabilities', [])) for h in hosts if isinstance(h, dict))
    else:
        hosts = findings_json.get('hosts', [])
        total_findings = sum(len(h.get('vulnerabilities', [])) for h in hosts)
    
    # Create prompt
    prompt = f"""You are a senior cybersecurity analyst reviewing a Nikto web vulnerability scan.

SCAN SUMMARY:
- Total Findings: {total_findings}
- Hosts Scanned: {len(hosts)}

DETAILED FINDINGS:
{json.dumps(findings_json, indent=2)[:4000]}

Provide a comprehensive security report with:

## 1. EXECUTIVE SUMMARY
(2-3 sentences for management)

## 2. CRITICAL FINDINGS
List top 3-5 most severe vulnerabilities with risk levels.

## 3. REMEDIATION STEPS
Specific fixes for each critical finding.

## 4. COMPLIANCE IMPACT
How findings affect OWASP, PCI DSS, ISO 27001.

## 5. NEXT STEPS
Recommended actions and timeline.

Format using Markdown."""

    try:
        print("🤖 Analyzing with Google Gemini AI...")
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"❌ Error calling Gemini API: {e}")
        return None

def load_nikto_json(json_file):
    """Load Nikto JSON output"""
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        print(f"❌ Error: File not found: {json_file}")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"❌ Error: Invalid JSON in file: {json_file}")
        sys.exit(1)

def save_report(analysis, json_file):
    """Save AI analysis to markdown"""
    output_file = json_file.replace('.json', '_AI_ANALYSIS.md')
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"# 🔒 AI-Powered Security Analysis Report\n\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Powered by:** Google Gemini Pro (FREE)\n\n")
        f.write("---\n\n")
        f.write(analysis)
    
    return output_file

def generate_html_report(md_file):
    """Convert markdown to HTML"""
    try:
        import markdown
    except ImportError:
        return None
    
    html_file = md_file.replace('.md', '.html')
    
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Security Analysis Report</title>
    <style>
        body {{ font-family: Arial; max-width: 1200px; margin: 50px auto; padding: 30px; background: #f5f5f5; }}
        .container {{ background: white; padding: 40px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #d9534f; border-bottom: 3px solid #d9534f; padding-bottom: 10px; }}
        h2 {{ color: #5bc0de; margin-top: 30px; }}
        code {{ background: #f4f4f4; padding: 2px 6px; border-radius: 3px; }}
    </style>
</head>
<body>
    <div class="container">
        {markdown.markdown(md_content, extensions=['tables', 'fenced_code'])}
    </div>
</body>
</html>"""
    
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    return html_file

def main():
    print("\n" + "="*70)
    print("🤖 GEMINI AI VULNERABILITY ANALYZER (FREE)")
    print("="*70 + "\n")
    
    if len(sys.argv) < 2:
        print("Usage: python3 ai_gemini_analyzer.py <nikto_output.json> [api_key]")
        sys.exit(1)
    
    json_file = sys.argv[1]
    api_key = sys.argv[2] if len(sys.argv) > 2 else os.getenv('GEMINI_API_KEY')
    
    if not api_key:
        print("❌ Error: Gemini API key required!")
        print("\nGet FREE API key: https://aistudio.google.com/app/apikey")
        print("\nThen: export GEMINI_API_KEY='your-key'")
        sys.exit(1)
    
    print(f"📂 Loading: {json_file}")
    findings = load_nikto_json(json_file)
    
    analysis = analyze_with_gemini(findings, api_key)
    
    if not analysis:
        sys.exit(1)
    
    print("💾 Saving reports...")
    md_file = save_report(analysis, json_file)
    print(f"   ✓ Markdown: {md_file}")
    
    html_file = generate_html_report(md_file)
    if html_file:
        print(f"   ✓ HTML: {html_file}")
    
    print("\n" + "="*70)
    print("✅ ANALYSIS COMPLETE!")
    print("="*70 + "\n")
    print(analysis[:500] + "...\n")
    print(f"\n📄 Full report: {md_file}\n")

if __name__ == '__main__':
    main()
