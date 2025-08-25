import json
import os
import statistics
from pathlib import Path

# Path to the log file
log_file = os.path.join("logs", "synthetic_logs.jsonl")

entries = []

# Read JSONL file line by line
with open(log_file, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:  # skip empty lines
            continue
        try:
            obj = json.loads(line)
            entries.append(obj)
        except json.JSONDecodeError:
            print(f"Skipping invalid JSON line: {line}")

# Extract metrics
durations = [e["duration_ms"] for e in entries if "duration_ms" in e]
errors = [e for e in entries if e.get("status") != "ok"]

error_rate = (len(errors) / len(entries) * 100) if entries else 0
avg_dur = statistics.mean(durations) if durations else 0

# Print summary
print(f"Total runs: {len(entries)}")
print(f"Error rate: {error_rate:.2f}%")
print(f"Average duration (ms): {avg_dur:.1f}")

# Trigger alert if error rate too high
if error_rate > 2.0:
    print("ALERT: Error rate exceeds 2% — create incident and investigate.")
    alert = {
        "time": entries[-1].get("timestamp") if entries else None,
        "error_rate": error_rate,
        "action": "notify-on-call",
    }
    Path("logs/alert.json").write_text(json.dumps(alert, indent=2), encoding="utf-8")
    print("Wrote logs/alert.json")
else:
    print("System healthy.")
