#!/usr/bin/env python3
"""
Nikto JSON Parser - Fixed for Nikto 2.5.0 JSON format
"""

import json
import csv
import argparse
from pathlib import Path
from collections import Counter
from datetime import datetime
import sys

def parse_nikto_json(input_file):
    """Parse Nikto JSON output into normalized structure"""
    try:
        with open(input_file, 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: File not found: {input_file}")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in file: {input_file}")
        sys.exit(1)
    
    findings = []
    
    # Handle both list and dict formats
    if isinstance(data, list):
        hosts = data
    else:
        hosts = data.get('hosts', data.get('vulnerabilities', []))
    
    for host_data in hosts:
        # Extract host info
        if isinstance(host_data, dict):
            host = host_data.get('host', host_data.get('ip', 'unknown'))
            port = host_data.get('port', '80')
            
            # Get vulnerabilities
            vulns = host_data.get('vulnerabilities', host_data.get('items', []))
            
            for vuln in vulns:
                findings.append({
                    'host': host,
                    'port': str(port),
                    'url': vuln.get('url', vuln.get('uri', '')),
                    'method': vuln.get('method', 'GET'),
                    'description': vuln.get('msg', vuln.get('description', '')),
                    'test_id': vuln.get('id', vuln.get('NIKTO-ID', '')),
                    'osvdb': vuln.get('OSVDB', vuln.get('osvdb', '')),
                    'references': vuln.get('references', ''),
                    'tuning_class': extract_tuning(vuln),
                    'severity': classify_severity(extract_tuning(vuln))
                })
    
    return findings

def extract_tuning(vuln):
    """Extract tuning class from vulnerability data"""
    tuning = vuln.get('tuning', vuln.get('Tuning', ''))
    if not tuning:
        msg = str(vuln.get('msg', '')).lower()
        if 'injection' in msg or 'sql' in msg:
            return '9'
        elif 'xss' in msg or 'script' in msg:
            return '4'
        elif 'disclosure' in msg or 'information' in msg:
            return '3'
        elif 'config' in msg or 'default' in msg:
            return '2'
    return tuning or 'unknown'

def classify_severity(tuning_class):
    """Map tuning class to severity level"""
    critical = ['8', '9', 'a', 'c']
    high = ['4', '5', '7']
    medium = ['0', '2']
    low = ['1', '3', 'b']
    
    if tuning_class in critical:
        return 'CRITICAL'
    elif tuning_class in high:
        return 'HIGH'
    elif tuning_class in medium:
        return 'MEDIUM'
    elif tuning_class in low:
        return 'LOW'
    return 'INFO'

def generate_csv(findings, output_file):
    """Export findings to CSV"""
    if not findings:
        print("⚠ No findings to export")
        return
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=findings[0].keys())
        writer.writeheader()
        writer.writerows(findings)
    
    print(f"✓ Exported {len(findings)} findings to {output_file}")

def generate_summary(findings):
    """Generate executive summary statistics"""
    if not findings:
        return {'total_findings': 0}
    
    total = len(findings)
    by_severity = Counter([f['severity'] for f in findings])
    by_host = Counter([f['host'] for f in findings])
    by_class = Counter([f['tuning_class'] for f in findings])
    
    return {
        'total_findings': total,
        'by_severity': dict(by_severity),
        'by_host': dict(by_host),
        'by_tuning_class': dict(by_class),
        'top_affected_hosts': by_host.most_common(10),
        'critical_count': by_severity.get('CRITICAL', 0),
        'high_count': by_severity.get('HIGH', 0),
        'medium_count': by_severity.get('MEDIUM', 0),
        'low_count': by_severity.get('LOW', 0)
    }

def print_summary(summary):
    """Pretty print summary"""
    print("\n" + "="*60)
    print("                    SCAN SUMMARY")
    print("="*60)
    print(f"\nTotal Findings: {summary['total_findings']}")
    
    if summary['total_findings'] == 0:
        print("\n✓ No vulnerabilities found or scan failed")
        print("\nCheck that:")
        print("  - Target is reachable")
        print("  - Port is correct (try 80 instead of 443)")
        print("  - Network/firewall allows connection")
        return
    
    print("\nBy Severity:")
    for severity in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'INFO']:
        count = summary.get(f'{severity.lower()}_count', 
                           summary.get('by_severity', {}).get(severity, 0))
        if count > 0:
            print(f"  {severity:12} : {count}")
    
    if summary.get('top_affected_hosts'):
        print("\nTop Affected Hosts:")
        for host, count in summary['top_affected_hosts'][:5]:
            print(f"  {host:30} : {count} findings")
    
    print("\n" + "="*60 + "\n")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description='Parse Nikto JSON output and generate reports',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument('-i', '--input', required=True, 
                       help='Input Nikto JSON file')
    parser.add_argument('-o', '--output', 
                       help='Output CSV file')
    parser.add_argument('-s', '--summary', action='store_true',
                       help='Print summary statistics')
    
    args = parser.parse_args()
    
    print(f"\n📊 Parsing Nikto output: {args.input}\n")
    
    findings = parse_nikto_json(args.input)
    
    if args.output:
        generate_csv(findings, args.output)
    
    if args.summary or not args.output:
        summary = generate_summary(findings)
        print_summary(summary)

