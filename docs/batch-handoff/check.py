"""Recompute the dispositions for the bundled synthetic snapshot with Python 3."""
import csv
from collections import defaultdict
from pathlib import Path


def summarize(rows):
    attempts = defaultdict(lambda: defaultdict(set))
    failures = 0
    for row in rows:
        job = row["job"]
        attempt = int(row["attempt"])
        result = row["result"]
        if not job or attempt < 1 or result not in {"ok", "failed"}:
            raise ValueError(f"Invalid event: {row}")
        failures += result == "failed"
        attempts[job][attempt].add(result)

    summary = {}
    for job, history in attempts.items():
        latest = max(history)
        results = history[latest]
        if len(results) > 1:
            decision = "hold"
        elif "failed" in results:
            decision = "review"
        else:
            decision = "clear"
        summary[job] = (latest, decision)
    return failures, summary


if __name__ == "__main__":
    with Path(__file__).with_name("events.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    failures, jobs = summarize(rows)
    print(f"{len(rows)} rows, {failures} failed rows, {len(jobs)} jobs")
    for job, (attempt, decision) in sorted(jobs.items()):
        print(f"{job}  attempt {attempt}  {decision}")
