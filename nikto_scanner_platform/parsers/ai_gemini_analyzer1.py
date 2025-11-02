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
    
    # Use working models
    model_names = [
        'gemini-2.5-pro'
    ]
    
    model = None
    for model_name in model_names:
        try:
            model = genai.GenerativeModel(model_name)
            print(f"✓ Using model: {model_name}")
            break
        except:
            continue
    
    if not model:
        print("❌ Could not find working Gemini model")
        return None
    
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
(2-3 sentences for management explaining overall security posture)

## 2. CRITICAL FINDINGS
List the top 3-5 most severe vulnerabilities with:
- Vulnerability name
- Risk level (CRITICAL/HIGH/MEDIUM/LOW)
- Why it's dangerous
- Affected component

## 3. REMEDIATION STEPS
For each finding, provide:
- Specific fix instructions
- Configuration changes needed
- Code examples if applicable

## 4. COMPLIANCE IMPACT
How these findings affect:
- OWASP Top 10
- PCI DSS compliance
- ISO 27001 requirements

## 5. NEXT STEPS
Recommended follow-up actions with timeline.

Format using clear Markdown with headers and bullet points."""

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
        f.write(f"**Powered by:** Google Gemini (FREE)\n\n")
        f.write("---\n\n")
        f.write(analysis)
    
    return output_file

def generate_html_report(md_file, findings_data):
    """Convert markdown to stunning HTML dashboard"""
    try:
        import markdown
    except ImportError:
        return None
    
    html_file = md_file.replace('.md', '.html')
    
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Count findings by severity
    total = 0
    critical = high = medium = low = 0
    
    if isinstance(findings_data, list):
        for host in findings_data:
            vulns = host.get('vulnerabilities', [])
            total += len(vulns)
            for v in vulns:
                msg = str(v.get('msg', '')).lower()
                if 'critical' in msg or 'injection' in msg:
                    critical += 1
                elif 'high' in msg or 'xss' in msg:
                    high += 1
                elif 'medium' in msg:
                    medium += 1
                else:
                    low += 1
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🔒 Security Analysis Dashboard - Nikto Scanner</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 40px 20px;
            line-height: 1.6;
            color: #333;
        }}
        
        .header {{
            text-align: center;
            color: white;
            margin-bottom: 40px;
            animation: fadeInDown 0.8s ease;
        }}
        
        .header h1 {{
            font-size: 3em;
            font-weight: 700;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }}
        
        .header .subtitle {{
            font-size: 1.2em;
            opacity: 0.9;
            font-weight: 300;
        }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            max-width: 1400px;
            margin: 0 auto 40px;
            animation: fadeInUp 0.8s ease 0.2s both;
        }}
        
        .stat-card {{
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            text-align: center;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }}
        
        .stat-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.3);
        }}
        
        .stat-number {{
            font-size: 3em;
            font-weight: 700;
            margin: 10px 0;
        }}
        
        .stat-label {{
            font-size: 0.9em;
            color: #666;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-weight: 600;
        }}
        
        .critical {{ color: #e74c3c; }}
        .high {{ color: #f39c12; }}
        .medium {{ color: #3498db; }}
        .low {{ color: #2ecc71; }}
        .total {{ color: #9b59b6; }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            padding: 50px;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            animation: fadeInUp 0.8s ease 0.4s both;
        }}
        
        h1 {{
            color: #2c3e50;
            border-bottom: 4px solid #667eea;
            padding-bottom: 15px;
            margin-bottom: 30px;
            font-size: 2.5em;
        }}
        
        h2 {{
            color: #667eea;
            margin-top: 40px;
            margin-bottom: 20px;
            font-size: 2em;
            display: flex;
            align-items: center;
        }}
        
        h2:before {{
            content: "";
            display: inline-block;
            width: 8px;
            height: 40px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin-right: 15px;
            border-radius: 4px;
        }}
        
        h3 {{
            color: #34495e;
            margin-top: 25px;
            font-size: 1.5em;
        }}
        
        p {{
            margin: 15px 0;
            color: #555;
        }}
        
        ul, ol {{
            margin: 15px 0 15px 30px;
        }}
        
        li {{
            margin: 10px 0;
            color: #555;
        }}
        
        code {{
            background: #f8f9fa;
            padding: 3px 8px;
            border-radius: 4px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            color: #e74c3c;
            border: 1px solid #e9ecef;
        }}
        
        pre {{
            background: #2c3e50;
            color: #ecf0f1;
            padding: 20px;
            border-radius: 8px;
            overflow-x: auto;
            margin: 20px 0;
            border-left: 4px solid #667eea;
        }}
        
        pre code {{
            background: transparent;
            border: none;
            color: #ecf0f1;
        }}
        
        strong {{
            color: #2c3e50;
            font-weight: 600;
        }}
        
        .badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.85em;
            font-weight: 600;
            margin: 0 5px;
        }}
        
        .badge-critical {{
            background: #fee;
            color: #e74c3c;
            border: 1px solid #e74c3c;
        }}
        
        .badge-high {{
            background: #fef5e7;
            color: #f39c12;
            border: 1px solid #f39c12;
        }}
        
        .badge-medium {{
            background: #ebf5fb;
            color: #3498db;
            border: 1px solid #3498db;
        }}
        
        .badge-low {{
            background: #eafaf1;
            color: #2ecc71;
            border: 1px solid #2ecc71;
        }}
        
        .footer {{
            margin-top: 60px;
            text-align: center;
            padding: 30px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }}
        
        .footer p {{
            margin: 10px 0;
            color: white;
        }}
        
        .footer strong {{
            color: #fff;
            font-weight: 700;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 25px 0;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            border-radius: 8px;
            overflow: hidden;
        }}
        
        th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: 600;
        }}
        
        td {{
            padding: 12px 15px;
            border-bottom: 1px solid #e9ecef;
        }}
        
        tr:hover {{
            background: #f8f9fa;
        }}
        
        @keyframes fadeInDown {{
            from {{
                opacity: 0;
                transform: translateY(-30px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
        
        @keyframes fadeInUp {{
            from {{
                opacity: 0;
                transform: translateY(30px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
        
        .timestamp {{
            display: inline-block;
            background: #f8f9fa;
            padding: 8px 15px;
            border-radius: 20px;
            font-size: 0.9em;
            color: #666;
            margin: 10px 0;
        }}
        
        @media (max-width: 768px) {{
            .container {{
                padding: 30px 20px;
            }}
            
            .header h1 {{
                font-size: 2em;
            }}
            
            .stats-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🔒 Security Analysis Dashboard</h1>
        <p class="subtitle">AI-Powered Vulnerability Assessment Report</p>
        <p class="timestamp">⏰ Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
    </div>
    
    <div class="stats-grid">
        <div class="stat-card">
            <div class="stat-label">Total Findings</div>
            <div class="stat-number total">{total}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Critical</div>
            <div class="stat-number critical">{critical}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">High</div>
            <div class="stat-number high">{high}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Medium</div>
            <div class="stat-number medium">{medium}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Low</div>
            <div class="stat-number low">{low}</div>
        </div>
    </div>
    
    <div class="container">
        {markdown.markdown(md_content, extensions=['tables', 'fenced_code', 'nl2br'])}
        
        <div class="footer">
            <p><strong>🛡️ Nikto Scanner Platform with AI Analysis</strong></p>
            <p>Powered by Google Gemini AI | Developed by Samyucta Asriram</p>
            <p>📧 samyuctaasriram@gmail.com</p>
            <p style="margin-top: 15px; font-size: 0.9em; opacity: 0.9;">
                Final Year CSE Project | Information Security
            </p>
        </div>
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
    
    html_file = generate_html_report(md_file, findings)
    if html_file:
        print(f"   ✓ HTML Dashboard: {html_file}")
    
    print("\n" + "="*70)
    print("✅ ANALYSIS COMPLETE!")
    print("="*70 + "\n")
    
    print(analysis[:600] + "...\n")
    print(f"\n📄 Full report: {md_file}")
    if html_file:
        print(f"🌐 Open dashboard:")
        print(f"   firefox {html_file} &\n")

if __name__ == '__main__':
    main()
