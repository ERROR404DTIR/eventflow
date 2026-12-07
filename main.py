#!/usr/bin/env python3
"""Check an event run-sheet for overlapping stage tasks and calculate its finish time."""
import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED = ["task","start","duration_min"]

def run(rows):
    from datetime import datetime,timedelta
        items=[]
        for r in rows:
            start=datetime.fromisoformat(r['start']); duration=int(r['duration_min'])
            if duration<=0: raise ValueError('duration_min must be positive')
            items.append((start,start+timedelta(minutes=duration),r['task']))
        items.sort()
        overlaps=[]
        for i,a in enumerate(items):
            for b in items[i+1:]:
                if b[0]>=a[1]: break
                overlaps.append({'first':a[2],'second':b[2]})
        return {'tasks':len(items),'overlaps':overlaps,'finish':max((x[1] for x in items),default=None).isoformat() if items else None}

def main():
    parser = argparse.ArgumentParser(description="Check an event run-sheet for overlapping stage tasks and calculate its finish time.")
    parser.add_argument("input", type=Path, help="Input CSV file")
    parser.add_argument("--output", type=Path, help="Write JSON report to this path")
    args = parser.parse_args()
    try:
        with args.input.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            missing = set(REQUIRED) - set(reader.fieldnames or [])
            if missing:
                raise ValueError("missing CSV columns: " + ", ".join(sorted(missing)))
            result = run(list(reader))
        rendered = json.dumps(result, indent=2, ensure_ascii=False)
        if args.output:
            args.output.write_text(rendered + "\\n", encoding="utf-8")
        else:
            print(rendered)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
