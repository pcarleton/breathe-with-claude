#!/bin/bash
# Hide the breathing circle when Claude needs input

PID_FILE="$HOME/.claude/hooks/breathing-circle.pid"

if [ -f "$PID_FILE" ]; then
    PID=$(cat "$PID_FILE")
    if kill -0 "$PID" 2>/dev/null; then
        kill "$PID" 2>/dev/null
    fi
    rm -f "$PID_FILE"
fi

exit 0
