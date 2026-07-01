#!/bin/bash
set -euo pipefail

VERIFIER_DIR="${VERIFIER_DIR:-/logs/verifier}"
mkdir -p "$VERIFIER_DIR" /app

# pytest is baked into the environment image (environment/Dockerfile).
if pytest /tests/test_outputs.py -rA > /tmp/pytest.log 2>&1; then
  status=0
else
  status=$?
fi

cat /tmp/pytest.log

reward=0
if [ "$status" -eq 0 ]; then
  reward=1
fi

echo "$reward" > "$VERIFIER_DIR/reward.txt"
echo "{\"reward\": $reward}" > "$VERIFIER_DIR/reward.json"
