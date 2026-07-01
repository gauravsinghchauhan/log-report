import json
import re
from collections import Counter
from pathlib import Path

candidate_inputs = [
    Path("/app/access.log"),
    Path("/app/environment/access.log"),
    Path("./environment/access.log"),
    Path("./access.log"),
]
access_log_path = next((path for path in candidate_inputs if path.exists()), None)
if access_log_path is None:
    raise FileNotFoundError("Could not find the access log in any expected location")

report_path = Path("/app/report.json")
alias_path = Path("/app/out.json")
artifacts_path = Path("/logs/artifacts/report.json")
for path in (report_path, alias_path, artifacts_path):
    path.parent.mkdir(parents=True, exist_ok=True)

paths, ips, total = Counter(), set(), 0
with access_log_path.open() as handle:
    for line in handle:
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1

summary = {
    "total_requests": total,
    "unique_ips": len(ips),
    "top_path": paths.most_common(1)[0][0],
}

with report_path.open("w") as out:
    json.dump(summary, out)

with alias_path.open("w") as out:
    json.dump(summary, out)

with artifacts_path.open("w") as out:
    json.dump(summary, out)

print(f"wrote {report_path}, {alias_path}, and {artifacts_path}")
