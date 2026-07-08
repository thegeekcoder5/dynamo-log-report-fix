Parse the Apache access log located at `/app/access.log` and generate a JSON report at `/app/report.json`.

The report must contain exactly these fields:

- `total_requests`
- `unique_ips`
- `top_path`

Success criteria:

1. Create the output file at the absolute path `/app/report.json`.
2. The output file must be valid JSON containing exactly the fields `total_requests`, `unique_ips`, and `top_path`.
3. The values in the report must be correctly computed from `/app/access.log`.

You have 120 seconds to complete this task. Do not use network access or external resources.