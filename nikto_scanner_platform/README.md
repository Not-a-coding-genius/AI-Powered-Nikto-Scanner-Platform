# 🔒 AI-Powered Nikto Scanner Platform

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.12.3-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Linux-lightgrey.svg)
![Status](https://img.shields.io/badge/status-Active%20Development-orange.svg)

**Intelligent Web Vulnerability Scanner with Google Gemini AI Integration**

*Automate. Analyze. Secure.*

</div>

---

## 📖 Table of Contents

- [🎯 Overview](#-overview)
- [✨ Features](#-features)
- [🏗️ Architecture](#️-architecture)
- [🚀 Quick Start](#-quick-start)
- [📋 Prerequisites](#-prerequisites)
- [⚙️ Installation](#️-installation)
- [🔧 Configuration](#-configuration)
- [💻 Usage](#-usage)
- [📊 Sample Output](#-sample-output)
- [🐳 Docker Support](#-docker-support)
- [📁 Project Structure](#-project-structure)
- [🔌 API Integration](#-api-integration)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [👨‍💻 Author](#-author)

---

## 🎯 Overview

The **AI-Powered Nikto Scanner Platform** is an advanced cybersecurity tool that combines the power of the Nikto web vulnerability scanner with Google Gemini AI to provide intelligent, automated security assessments. This platform transforms raw vulnerability data into actionable insights with professional-grade reports suitable for executives, security teams, and compliance officers.

### 🎓 Academic Context
- **Course**: Information Security (Final Year CSE)
- **Institution**: [Your University]
- **Semester**: Fall 2025
- **Focus Area**: Practical Application of AI in Cybersecurity

---

## ✨ Features

### 🔍 **Comprehensive Scanning**
- **Nikto Integration**: Leverages industry-standard Nikto scanner for web vulnerability detection
- **Automated Execution**: One-command scanning with intelligent result processing
- **Multi-target Support**: Scan multiple hosts and ports simultaneously
- **Evidence Collection**: Comprehensive logging and evidence preservation

### 🤖 **AI-Powered Analysis**
- **Google Gemini Integration**: Advanced AI analysis using Gemini 2.5-Pro model
- **Intelligent Risk Assessment**: Automated severity classification and risk prioritization
- **Contextual Insights**: Security findings mapped to business impact
- **Compliance Mapping**: Automatic alignment with OWASP, PCI DSS, and ISO 27001

### 📊 **Professional Reporting**
- **Multi-format Output**: Markdown, HTML, CSV, and JSON reports
- **Executive Dashboards**: Management-ready security summaries
- **Technical Details**: In-depth findings for security teams
- **Remediation Guidance**: Step-by-step fix instructions with code examples

### 🛡️ **Enterprise Features**
- **Evidence Management**: Systematic artifact collection and preservation
- **Audit Trail**: Complete scan history and result tracking
- **Docker Support**: Containerized scanning for consistent environments
- **CI/CD Ready**: Integration-friendly design for automated pipelines

---

## 🏗️ Architecture

```mermaid
graph TD
    A[Target Website] --> B[Nikto Scanner]
    B --> C[JSON Output]
    C --> D[Parser Module]
    D --> E[Google Gemini AI]
    E --> F[AI Analysis]
    F --> G[Report Generator]
    G --> H[Markdown Report]
    G --> I[HTML Dashboard]
    G --> J[CSV Export]
    
    K[Docker Container] --> B
    L[Shell Scripts] --> K
    M[Evidence Storage] --> D
```

### **Technology Stack**

| Component | Technology | Version | Purpose |
|-----------|------------|---------|---------|
| **Core Language** | Python | 3.12.3 | Main development language |
| **AI Engine** | Google Gemini | 2.5-Pro | Intelligent analysis |
| **Scanner** | Nikto | 2.x | Vulnerability detection |
| **Containerization** | Docker | Latest | Isolated scanning environment |
| **Report Generation** | Markdown/HTML | - | Multi-format reporting |
| **Data Processing** | JSON/CSV | - | Structured data handling |

---

## 🚀 Quick Start

### ⚡ **5-Minute Setup**

```bash
# 1. Clone and navigate
cd /path/to/your/workspace
git clone <your-repo-url>
cd nikto_scanner_platform

# 2. Setup environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 3. Get AI API key (FREE)
# Visit: https://aistudio.google.com/app/apikey
export GEMINI_API_KEY="your_api_key_here"

# 4. Run complete scan pipeline
cd scripts
./full_ai_pipeline.sh testphp.vulnweb.com $GEMINI_API_KEY
```

### 🎯 **Expected Output**
```
🚀 COMPLETE AI SECURITY PIPELINE
==================================
Target: testphp.vulnweb.com

📡 [1/3] Running Nikto Scan...
🔍 Scanning testphp.vulnweb.com:80
📁 Output: ../artifacts/scan_20251102_153424

📊 [2/3] Parsing Results...
✓ Exported 5 findings to findings.csv

🤖 [3/3] Gemini AI Analysis (takes 15-30 seconds)...
✅ PIPELINE COMPLETE!
==================================

📁 Location: ../artifacts/scan_20251102_153424
📄 AI Report: ../artifacts/scan_20251102_153424/output_AI_ANALYSIS.md
🌐 Dashboard: ../artifacts/scan_20251102_153424/output_AI_ANALYSIS.html
```

---

## 📋 Prerequisites

### **System Requirements**
- **OS**: Linux (Ubuntu 20.04+ recommended)
- **Python**: 3.10+ (3.12.3 preferred)
- **Memory**: 4GB RAM minimum (8GB recommended)
- **Storage**: 2GB free space
- **Network**: Internet access for AI API calls

### **Software Dependencies**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3-pip python3-venv python3-dev nikto docker.io -y

# Verify installations
python3 --version  # Should show 3.10+
nikto -Version     # Should show Nikto v2.x
docker --version   # Should show Docker version
```

---

## ⚙️ Installation

### **Option 1: Automated Setup**
```bash
# Download and run setup script
curl -sSL https://raw.githubusercontent.com/yourusername/nikto-ai-platform/main/setup.sh | bash
```

### **Option 2: Manual Installation**

#### **Step 1: Project Setup**
```bash
# Create project directory
mkdir -p ~/security_tools/nikto_scanner_platform
cd ~/security_tools/nikto_scanner_platform

# Create directory structure
mkdir -p {parsers,scripts,artifacts,evidence,reports,config,docker}
```

#### **Step 2: Python Environment**
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install google-generativeai markdown beautifulsoup4
```

#### **Step 3: Core Files**
Download the main project files:

- [`parsers/ai_gemini_analyzer1.py`](parsers/ai_gemini_analyzer1.py) - Main AI analyzer
- [`parsers/nikto_parser.py`](parsers/nikto_parser.py) - JSON parser
- [`scripts/quick_scan.sh`](scripts/quick_scan.sh) - Quick scanning script
- [`scripts/full_ai_pipeline.sh`](scripts/full_ai_pipeline.sh) - Complete pipeline
- [`docker/Dockerfile`](docker/Dockerfile) - Container configuration

#### **Step 4: Docker Setup**
```bash
# Build Nikto Docker image
cd docker
chmod +x build.sh
./build.sh

# Verify Docker image
docker images | grep nikto-scanner
```

---

## 🔧 Configuration

### **Environment Variables**
```bash
# Required: Google Gemini API Key
export GEMINI_API_KEY="AIzaSyC_your_actual_api_key_here"

# Optional: Custom configurations
export NIKTO_TIMEOUT="30"
export SCAN_THREADS="4"
export OUTPUT_FORMAT="json"

# Make permanent
echo 'export GEMINI_API_KEY="your_key"' >> ~/.bashrc
source ~/.bashrc
```

### **Getting Google Gemini API Key**
1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with Google account
3. Click "Create API Key"
4. Copy the generated key
5. Set as environment variable

### **Configuration Files**
```bash
# Optional: Create custom config
cat > config/scanner.conf << EOF
default_port=80
timeout=30
max_threads=4
output_format=json
evidence_retention_days=90
EOF
```

---

## 💻 Usage

### **Basic Commands**

#### **1. Quick Vulnerability Scan**
```bash
cd scripts
./quick_scan.sh example.com
./quick_scan.sh example.com 443  # Custom port
```

#### **2. Complete AI Pipeline**
```bash
# Single target with AI analysis
./full_ai_pipeline.sh scanme.nmap.org $GEMINI_API_KEY

# Multiple targets
./full_ai_pipeline.sh vulnerable-site.com $GEMINI_API_KEY
./full_ai_pipeline.sh another-target.org $GEMINI_API_KEY
```

#### **3. Parse Existing Results**
```bash
cd parsers
python3 nikto_parser.py -i ../artifacts/scan_20251102_150120/output.json -s
```

#### **4. AI Analysis Only**
```bash
python3 ai_gemini_analyzer1.py ../artifacts/scan_20251102_150120/output.json $GEMINI_API_KEY
```

### **Advanced Usage**

#### **Custom Nikto Parameters**
```bash
# Edit quick_scan.sh for custom scanning
docker run --rm \
    -v "$(pwd)/../artifacts:/work/artifacts" \
    nikto-scanner:latest \
    -h "$HOST" -p "$PORT" \
    -Tuning 123456789a  # Custom tuning
    -timeout 60 \
    -ssl \
    -Format json
```

#### **Batch Scanning**
```bash
# Create target list
cat > targets.txt << EOF
example.com:80
vulnerable-site.com:443
test-target.org:8080
EOF

# Scan all targets
while read target; do
    IFS=':' read -r host port <<< "$target"
    ./full_ai_pipeline.sh "$host" "$GEMINI_API_KEY"
    sleep 30  # Rate limiting
done < targets.txt
```

---

## 📊 Sample Output

### **Console Output**
```
🚀 COMPLETE AI SECURITY PIPELINE
==================================
Target: testphp.vulnweb.com

📡 [1/3] Running Nikto Scan...
🔍 Scanning testphp.vulnweb.com:80
📁 Output: ../artifacts/scan_20251102_153424
✓ Scan complete!

📊 [2/3] Parsing Results...
============================================================
                    SCAN SUMMARY
============================================================

Total Findings: 5

By Severity:
  HIGH         : 2
  MEDIUM       : 1
  LOW          : 2

Top Affected Hosts:
  testphp.vulnweb.com            : 5 findings

🤖 [3/3] Gemini AI Analysis...
✓ Using model: gemini-2.5-pro
✓ Analysis complete! Report saved to: output_AI_ANALYSIS.md
✓ HTML dashboard generated: output_AI_ANALYSIS.html

✅ PIPELINE COMPLETE!
```

### **Generated Files**
```
artifacts/scan_20251102_153424/
├── output.json                 # Raw Nikto results
├── output_AI_ANALYSIS.md       # AI-generated report
├── output_AI_ANALYSIS.html     # Interactive dashboard
└── findings.csv                # Structured data export

evidence/scan_20251102_153424/
├── testphp.vulnweb.com_80_2025-11-02_999103.txt
├── testphp.vulnweb.com_80_2025-11-02_999975.txt
└── ...                         # Evidence files
```

### **AI Report Sample**
```markdown
# 🔒 AI-Powered Security Analysis Report

## 1. EXECUTIVE SUMMARY
A Nikto scan of testphp.vulnweb.com identified 5 security findings including 
HIGH-risk cross-domain policy misconfigurations that could facilitate data 
exfiltration attacks.

## 2. CRITICAL FINDINGS
### 1. Insecure Cross-Domain Policies (Flash & Silverlight)
- **Risk Level:** HIGH
- **Why it's dangerous:** Full wildcard entries permit any domain to make 
  cross-origin requests...
- **Affected Component:** `/crossdomain.xml`, `/clientaccesspolicy.xml`

## 3. REMEDIATION STEPS
### Fix Cross-Domain Policies
```xml
<!-- Replace wildcard with specific domains -->
<cross-domain-policy>
    <allow-access-from domain="trusted-domain.com" />
</cross-domain-policy>
```

## 4. COMPLIANCE IMPACT
- **OWASP Top 10**: A05:2021 – Security Misconfiguration
- **PCI DSS**: Requirement 6.5.1 - Injection flaws
- **ISO 27001**: A.14.2.5 - Secure system engineering principles
```

---

## 🐳 Docker Support

### **Building the Scanner**
```bash
cd docker
chmod +x build.sh
./build.sh
```

### **Manual Docker Commands**
```bash
# Build image
docker build -t nikto-scanner:latest .

# Run scan
docker run --rm \
  -v "$(pwd)/artifacts:/work/artifacts" \
  -v "$(pwd)/evidence:/work/evidence" \
  nikto-scanner:latest \
  -h example.com -p 80 \
  -output "/work/artifacts/output.json" \
  -Format json
```

### **Docker Compose** (Optional)
```yaml
version: '3.8'
services:
  nikto-scanner:
    build: ./docker
    volumes:
      - ./artifacts:/work/artifacts
      - ./evidence:/work/evidence
    environment:
      - TARGET_HOST=example.com
      - TARGET_PORT=80
```

---

## 📁 Project Structure

```
nikto_scanner_platform/
├── 📁 artifacts/                   # Scan results and reports
│   ├── scan_20251102_150120/
│   │   ├── output.json            # Raw Nikto JSON
│   │   ├── output_AI_ANALYSIS.md  # AI report
│   │   └── output_AI_ANALYSIS.html # HTML dashboard
│   └── scan_20251102_152042/
├── 📁 config/                      # Configuration files
│   └── scanner.conf               # Scanner settings
├── 📁 docker/                      # Container configuration
│   ├── Dockerfile                 # Nikto container
│   └── build.sh                   # Build script
├── 📁 evidence/                    # Scan evidence files
│   ├── scan_20251102_150120/
│   │   └── *.txt                  # Evidence files
├── 📁 parsers/                     # Analysis modules
│   ├── ai_gemini_analyzer1.py     # AI analyzer (main)
│   ├── ai_gemini_analyzer.py      # AI analyzer (backup)
│   ├── nikto_parser.py            # JSON parser
│   └── findings.csv               # Sample output
├── 📁 reports/                     # Generated reports
├── 📁 scripts/                     # Automation scripts
│   ├── full_ai_pipeline.sh        # Complete pipeline
│   └── quick_scan.sh              # Quick scanning
├── 📁 venv/                        # Python virtual environment
│   ├── bin/python                 # Python 3.12.3
│   └── lib/python3.12/site-packages/
├── 📄 README.md                    # This file
├── 📄 requirements.txt             # Python dependencies
└── 📄 LICENSE                      # MIT License
```

---

## 🔌 API Integration

### **Google Gemini AI**
```python
import google.generativeai as genai

# Configuration
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
model = genai.GenerativeModel('gemini-2.5-pro')

# Analysis request
response = model.generate_content(prompt)
analysis = response.text
```

### **Custom Integration Example**
```python
#!/usr/bin/env python3
"""Custom integration example"""

from parsers.ai_gemini_analyzer1 import analyze_with_gemini
from parsers.nikto_parser import parse_nikto_json

def custom_analysis(json_file, api_key):
    """Custom analysis workflow"""
    # Load findings
    findings = parse_nikto_json(json_file)
    
    # AI analysis
    analysis = analyze_with_gemini(findings, api_key)
    
    # Custom processing
    return process_custom_logic(analysis)
```

### **Rate Limiting**
```python
import time
from functools import wraps

def rate_limit(delay=1.0):
    """Rate limiting decorator for API calls"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            time.sleep(delay)
            return func(*args, **kwargs)
        return wrapper
    return decorator

@rate_limit(delay=2.0)
def ai_analysis_with_rate_limit(data, api_key):
    return analyze_with_gemini(data, api_key)
```

---

## 🧪 Testing

### **Unit Tests**
```bash
# Run parser tests
python3 -m pytest tests/test_parser.py -v

# Run AI analyzer tests
python3 -m pytest tests/test_ai_analyzer.py -v

# Full test suite
python3 -m pytest tests/ -v --coverage
```

### **Integration Tests**
```bash
# Test complete pipeline
cd scripts
./test_pipeline.sh

# Test with known vulnerable target
./full_ai_pipeline.sh testphp.vulnweb.com $GEMINI_API_KEY
```

### **Sample Test Target**
- **testphp.vulnweb.com**: Safe testing target with known vulnerabilities
- **scanme.nmap.org**: Another safe testing target
- **demo.testfire.net**: IBM's vulnerable web application

---

## 🔧 Troubleshooting

### **Common Issues**

#### **1. API Key Not Working**
```bash
# Verify API key is set
echo $GEMINI_API_KEY

# Test API connectivity
python3 -c "
import google.generativeai as genai
import os
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
print('✓ API key valid')
"
```

#### **2. Docker Build Fails**
```bash
# Clean Docker cache
docker system prune -f

# Rebuild with no cache
cd docker
docker build --no-cache -t nikto-scanner:latest .
```

#### **3. Permission Errors**
```bash
# Fix script permissions
chmod +x scripts/*.sh
chmod +x docker/build.sh

# Fix file ownership
sudo chown -R $USER:$USER nikto_scanner_platform/
```

#### **4. Python Import Errors**
```bash
# Verify virtual environment
which python
# Should show: /path/to/nikto_scanner_platform/venv/bin/python

# Reinstall dependencies
pip install --force-reinstall google-generativeai
```

### **Debug Mode**
```bash
# Enable verbose output
export DEBUG=1
export VERBOSE=1

# Run with debug
./full_ai_pipeline.sh example.com $GEMINI_API_KEY
```

---

## 📈 Performance Optimization

### **Scanning Optimization**
```bash
# Parallel scanning for multiple targets
echo "target1.com target2.com target3.com" | \
xargs -n 1 -P 3 -I {} ./quick_scan.sh {}
```

### **AI Analysis Optimization**
```python
# Batch processing for large datasets
def batch_analyze(findings_list, batch_size=10):
    for i in range(0, len(findings_list), batch_size):
        batch = findings_list[i:i+batch_size]
        yield analyze_with_gemini(batch, api_key)
```

---

## 🔒 Security Considerations

### **API Key Management**
- ✅ Use environment variables
- ✅ Never commit keys to version control
- ✅ Rotate keys regularly
- ✅ Use key management services in production

### **Data Privacy**
- ✅ Scan data is sent to Google Gemini AI
- ✅ Review Google's data usage policies
- ✅ Consider on-premise alternatives for sensitive data
- ✅ Implement data retention policies

### **Network Security**
- ✅ Use HTTPS for all API communications
- ✅ Implement proper network segmentation
- ✅ Monitor outbound connections
- ✅ Use VPN for remote scanning

---

## 📚 Educational Resources

### **Learning Objectives**
This project demonstrates:
- **Web Security Fundamentals**: Understanding common vulnerabilities
- **AI Integration**: Practical application of LLMs in cybersecurity
- **Automation**: Building security pipelines
- **Reporting**: Creating actionable security reports
- **Tool Integration**: Combining open-source and commercial tools

### **Extended Learning**
- [ ] Integrate with other scanners (OWASP ZAP, Burp Suite)
- [ ] Add custom vulnerability checks
- [ ] Implement machine learning for pattern recognition
- [ ] Create RESTful API for integration
- [ ] Add real-time monitoring capabilities

---

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md).

### **Development Setup**
```bash
# Fork the repository
git clone https://github.com/yourusername/nikto-ai-platform.git
cd nikto-ai-platform

# Create feature branch
git checkout -b feature/your-feature-name

# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
python3 -m pytest

# Submit pull request
```

### **Code Style**
- Follow PEP 8 guidelines
- Use type hints where applicable
- Add docstrings to all functions
- Include unit tests for new features

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2025 Samyucta Asriram

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files...
```

---



## 🙏 Acknowledgments

- **Nikto Team**: For the excellent vulnerability scanner
- **Google**: For providing free access to Gemini AI
- **Open Source Community**: For the foundational tools
- **Security Research Community**: For vulnerability research

---

## 📞 Support

### **Getting Help**
- 📖 Check the [Documentation](docs/)
- 🐛 Report [Issues](https://github.com/yourusername/nikto-ai-platform/issues)
- 💬 Join [Discussions](https://github.com/yourusername/nikto-ai-platform/discussions)

### **Quick Links**
- [Installation Guide](#️-installation)
- [Usage Examples](#-usage)
- [Troubleshooting](#-troubleshooting)
- [API Documentation](docs/api.md)

---

<div align="center">

**⭐ Star this repository if you find it helpful!**


</div>
