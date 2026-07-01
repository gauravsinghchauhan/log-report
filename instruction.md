You are given an Apache-style access log in the working directory.

Complete the task by producing a JSON report at /app/report.json with exactly these keys and values for the provided log:
1. "total_requests": the number of request lines in the log.
2. "unique_ips": the number of distinct client IP addresses.
3. "top_path": the most frequently requested path.

Also create /app/out.json as a copy of the same report so the artifact contract is satisfied.

Success criteria:
1. The report exists at /app/report.json.
2. The report is valid JSON.
3. The report contains the correct values for the provided access log.
4. The alias artifact exists at /app/out.json.
