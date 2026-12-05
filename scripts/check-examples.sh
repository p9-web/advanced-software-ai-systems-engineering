#!/usr/bin/env bash
set -euo pipefail
python3 -m unittest discover -s examples
for path in examples/{ai_,math_,project_,systems_}*.py; do
  python3 "$path"
done
