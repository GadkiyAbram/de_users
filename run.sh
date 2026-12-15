#!/usr/bin/env bash

set -e

# Resolve the project directory
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Move to the project directory
cd "$PROJECT_DIR"

echo "Starting Users Service..."

# Load environment variables
if [[ -f ".env" ]]; then
    set -a
    source .env
    set +a
else
    echo "WARNING: .env file not found. Using defaults."
fi

# Default configuration
HOST="${HOST:-0.0.0.0}"
PORT="${PORT:-7003}"

# Check virtual environment
if [[ ! -x ".venv/bin/uvicorn" ]]; then
    echo "ERROR: Uvicorn not found in .venv."
    echo "Install dependencies using: .venv/bin/pip install -r requirements.txt"
    exit 1
fi

echo "Host: $HOST"
echo "Port: $PORT"

# Start application
exec .venv/bin/uvicorn app.main:app \
    --reload \
    --host "$HOST" \
    --port "$PORT"
