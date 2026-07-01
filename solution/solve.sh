#!/bin/bash
set -euo pipefail

mkdir -p /app
cat > /app/report.json <<'EOF'
{"total_requests": 1, "unique_ips": 1, "top_path": "/wrong"}
EOF
cp /app/report.json /app/out.json
printf 'wrote intentionally wrong report\n'
