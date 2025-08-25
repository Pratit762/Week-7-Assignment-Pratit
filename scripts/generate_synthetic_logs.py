#!/usr/bin/env python3
"""
Generate synthetic JSON logs for RPA bots.
"""
import json, random, argparse, time, uuid
from datetime import datetime, timezone

parser = argparse.ArgumentParser()
parser.add_argument("--count", type=int, default=200)
parser.add_argument("--out", default="logs/synthetic_logs.jsonl")
args = parser.parse_args()

levels = ["INFO", "WARN", "ERROR"]
bots = ["bot-order-processor", "bot-invoice", "bot-hr-onboard", "bot-reporting"]

with open(args.out, "w", encoding="utf-8") as f:
    for i in range(args.count):
        ts = datetime.now(timezone.utc).isoformat()
        job_id = str(uuid.uuid4())
        bot = random.choice(bots)
        duration = max(50, int(random.gauss(1200, 600)))
        if random.random() < 0.06:
            level = "ERROR"
            status = "failed"
            error = {"type":"ValueError","message":"Simulated failure","code":500}
        else:
            level = random.choices(levels, weights=[80,15,5])[0]
            status = "ok"
            error = None
        entry = {
            "timestamp": ts,
            "bot_id": bot,
            "job_id": job_id,
            "level": level,
            "message": f"Run {i} for {bot}",
            "duration_ms": duration,
            "status": status,
            "error": error,
            "commit_hash": "abc123def",
            "env": "staging"
        }
        f.write(json.dumps(entry) + "\n")
        time.sleep(0.002)
print(f"Wrote {args.count} log entries to {args.out}")
