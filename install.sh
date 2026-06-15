#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
python3 -m pip install --no-deps trajectory_planning_helpers==0.79

echo "Dependencies installed. Run: python3 main_globaltraj.py"
