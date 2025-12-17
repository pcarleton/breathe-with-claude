#!/bin/bash
# Show the breathing circle when Claude is processing

PID_FILE="$HOME/.claude/hooks/breathing-circle.pid"
SCRIPT="$HOME/.claude/hooks/breathing-circle.py"

# Check if already running
if [ -f "$PID_FILE" ]; then
    PID=$(cat "$PID_FILE")
    if kill -0 "$PID" 2>/dev/null; then
        # Already running, do nothing
        exit 0
    fi
fi

# Start the breathing circle in the background
nohup python3 "$SCRIPT" > /dev/null 2>&1 &

exit 0
