#!/bin/bash
# Complete Nikto → Parse → Gemini AI Analysis Pipeline

TARGET=$1
GEMINI_KEY=$2

if [ -z "$TARGET" ]; then
    echo "Usage: ./full_ai_pipeline.sh <target> [gemini_api_key]"
    echo "Example: ./full_ai_pipeline.sh scanme.nmap.org"
    echo ""
    echo "Get FREE Gemini API key: https://aistudio.google.com/app/apikey"
    exit 1
fi

echo "🚀 COMPLETE AI SECURITY PIPELINE"
echo "=================================="
echo "Target: $TARGET"
echo ""

# Step 1: Nikto Scan
echo "📡 [1/3] Running Nikto Scan..."
./quick_scan.sh $TARGET 80

# Get latest scan
SCAN_DIR=$(ls -td ../artifacts/scan_* | head -1)
JSON_FILE="$SCAN_DIR/output.json"

echo ""
echo "📊 [2/3] Parsing Results..."
python3 ../parsers/nikto_parser.py -i "$JSON_FILE" -s

# Step 3: AI Analysis
echo ""
echo "🤖 [3/3] Gemini AI Analysis (takes 15-30 seconds)..."
if [ -n "$GEMINI_KEY" ]; then
    python3 ../parsers/ai_gemini_analyzer1.py "$JSON_FILE" "$GEMINI_KEY"
else
    echo "⚠ Skipping AI analysis (no API key provided)"
fi

echo ""
echo "✅ PIPELINE COMPLETE!"
echo "=================================="
echo ""
echo "📁 Location: $SCAN_DIR"
echo "📄 AI Report: $SCAN_DIR/output_AI_ANALYSIS.md"
echo "🌐 Dashboard: $SCAN_DIR/output_AI_ANALYSIS.html"
echo ""
