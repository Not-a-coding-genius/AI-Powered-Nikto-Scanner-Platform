#!/bin/bash
cd "$(dirname "$0")"
docker build -t nikto-scanner:latest .
echo "✓ Build complete!"
