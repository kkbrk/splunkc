#!/bin/bash
APP_NAME="splunk-app"
OUTPUT="$APP_NAME.tgz"

echo "Packaging Splunk app..."
tar -czf $OUTPUT .
echo "Output: $OUTPUT"
