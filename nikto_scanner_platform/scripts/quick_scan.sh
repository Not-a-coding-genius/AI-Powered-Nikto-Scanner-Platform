#!/bin/bash

if [ "$#" -lt 1 ]; then
    echo "Usage: ./quick_scan.sh <target_host> [port]"
    echo "Example: ./quick_scan.sh example.com 80"
    exit 1
fi

HOST=$1
PORT=${2:-80}
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
OUTDIR="../artifacts/scan_${TIMESTAMP}"

mkdir -p "$OUTDIR"
mkdir -p "../evidence/scan_${TIMESTAMP}"

echo "🔍 Scanning $HOST:$PORT"
echo "📁 Output: $OUTDIR"

docker run --rm \
    -v "$(pwd)/../artifacts:/work/artifacts" \
    -v "$(pwd)/../evidence:/work/evidence" \
    nikto-scanner:latest \
    -h "$HOST" -p "$PORT" \
    -Tuning 23 \
    -timeout 10 \
    -Display V \
    -output "/work/artifacts/scan_${TIMESTAMP}/output.json" \
    -Format json \
    -Save "/work/evidence/scan_${TIMESTAMP}"

echo ""
echo "✓ Scan complete!"
echo "Results: $OUTDIR/output.json"
echo ""
echo "Parse results:"
echo "python3 ../parsers/nikto_parser.py -i $OUTDIR/output.json"
