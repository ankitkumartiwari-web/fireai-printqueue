#!/usr/bin/env python3
"""add_job.py - type one observed job at a time into data.csv.

Runs the same checks as printqueue.py while you type, so a typo is caught
before it lands in the file. Ctrl+C or end of input stops cleanly.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import sys
from pathlib import Path

import printqueue

FIELDS = ["date", "time_in", "time_done", "job_type", "pages", "copies", "colour",
          "binding", "promised_min", "price", "notes"]
HEADER = "date,time_in,time_done,job_type,pages,copies,colour,binding,promised_min,price,notes\n"


def ask(label: str, default: str = "") -> str:
    suffix = f" [{default}]" if default != "" else ""
    value = input(f"{label}{suffix}: ").strip()
    return value if value else default


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    parser = argparse.ArgumentParser(description="Append observed print jobs to a CSV.")
    parser.add_argument("--csv", type=Path, default=printqueue.DEFAULT_CSV)
    args = parser.parse_args(argv)
    path: Path = args.csv
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.stat().st_size == 0:
        path.write_text(HEADER, encoding="utf-8")

    print(f"Typing jobs into {path.name}. Ctrl+C to stop after the current one.")
    saved = 0
    while True:
        print(f"\n--- job {saved + 1} ---")
        raw = {
            "date": ask("date (YYYY-MM-DD)", datetime.date.today().isoformat()),
            "time_in": ask("time in (HH:MM)"),
            "time_done": ask("time done (HH:MM)"),
            "job_type": ask("job type (bw/colour/binding/lamination/scan/photo/mixed)"),
            "pages": ask("pages"),
            "copies": ask("copies", "1"),
            "colour": ask("colour? (y/n)", "n"),
            "binding": ask("binding? (y/n)", "n"),
            "promised_min": ask("promised minutes (blank = none)"),
            "price": ask("price charged (Rs)"),
            "notes": ask("notes"),
        }
        try:
            row = printqueue.normalize(raw, 0)
        except ValueError as exc:
            print(f"  NOT saved: {exc}. Type this job again.")
            continue
        with open(path, "rb") as handle:
            handle.seek(0, 2)
            needs_newline = handle.tell() > 0
            if needs_newline:
                handle.seek(-1, 2)
                needs_newline = handle.read(1) not in (b"\n", b"\r")
        with open(path, "a", newline="", encoding="utf-8") as handle:
            if needs_newline:
                handle.write("\n")
            csv.DictWriter(handle, fieldnames=FIELDS).writerow({k: raw[k] for k in FIELDS})
        saved += 1
        rate = f"{row['rate']:.1f}" if row["rate"] is not None else "-"
        print(f"  saved #{saved}: {row['wait']:.0f} min, Rs {row['price']:.0f}, Rs {rate}/min")


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, EOFError):
        print("\nstopped.")
        raise SystemExit(0)
