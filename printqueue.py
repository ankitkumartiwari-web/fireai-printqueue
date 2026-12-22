#!/usr/bin/env python3
"""printqueue - what a print job really costs in waiting time.

Reads a CSV of jobs observed at one print-shop counter and answers:

  1. How long does a job actually take, by hour and by job type?
  2. Which jobs earn less per minute of machine time than the rest?

No network calls, no scraping, no generated rows.
"""
from __future__ import annotations

import argparse
import csv
import statistics
import sys
from datetime import datetime
from pathlib import Path

DEFAULT_CSV = Path(__file__).with_name("data.csv")
TIME_FMT = "%H:%M"


def parse_clock(value: object) -> datetime:
    text = str(value or "").strip().replace(".", ":")
    if not text:
        raise ValueError("empty time")
    try:
        return datetime.strptime(text, TIME_FMT)
    except ValueError:
        raise ValueError(f"time '{text}' is not HH:MM")


def money(value: object) -> float:
    text = str(value or "").strip().replace(",", "").replace("\u20b9", "")
    for prefix in ("Rs.", "Rs", "INR"):
        if text.lower().startswith(prefix.lower()):
            text = text[len(prefix):].strip()
    if not text:
        raise ValueError("empty amount")
    return float(text)


def number(value: object, default: float | None = None) -> float:
    text = str(value or "").strip()
    if not text:
        if default is None:
            raise ValueError("empty number")
        return default
    return float(text)


def inr(amount: float) -> str:
    return f"\u20b9{amount:,.0f}"


def pct(value: float | None) -> str:
    return "-" if value is None else f"{value:.0f}%"


def normalize(raw: dict, line: int) -> dict:
    job = (raw.get("job_type") or "").strip().lower()
    if not job:
        raise ValueError("no job type")
    time_in = parse_clock(raw.get("time_in"))
    time_done = parse_clock(raw.get("time_done"))
    wait = (time_done - time_in).total_seconds() / 60
    if wait < 0:
        raise ValueError("time_done is before time_in")
    pages = number(raw.get("pages"))
    copies = number(raw.get("copies"), default=1)
    price = money(raw.get("price"))
    promised_raw = str(raw.get("promised_min") or "").strip()
    promised = number(promised_raw) if promised_raw else None
    if pages <= 0:
        raise ValueError("pages must be greater than zero")
    if copies <= 0:
        raise ValueError("copies must be greater than zero")
    if price <= 0:
        raise ValueError("price must be greater than zero")
    if promised is not None and promised < 0:
        raise ValueError("promised_min is negative")
    sides = pages * copies
    rate = price / wait if wait > 0 else None
    return {
        "line": line,
        "date": (raw.get("date") or "").strip(),
        "time_in": time_in,
        "time_done": time_done,
        "hour": time_in.hour,
        "job_type": job,
        "pages": pages,
        "copies": copies,
        "sides": sides,
        "colour": (raw.get("colour") or "n").strip().lower()[:1] == "y",
        "binding": (raw.get("binding") or "n").strip().lower()[:1] == "y",
        "promised_min": promised,
        "wait": wait,
        "price": price,
        "per_side": price / sides if sides > 0 else None,
        "rate": rate,
        "on_time": (wait <= promised) if promised is not None else None,
        "notes": (raw.get("notes") or "").strip(),
    }


def load_rows(path: Path) -> tuple[list[dict], list[str], list[str]]:
    rows: list[dict] = []
    skipped: list[str] = []
    warnings: list[str] = []
    try:
        handle = open(path, newline="", encoding="utf-8-sig")
    except OSError as exc:
        raise SystemExit(f"cannot open {path}: {exc}")
    with handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = {"time_in", "time_done", "job_type", "pages", "price"} - fields
        if missing:
            raise SystemExit(f"{path} is missing column(s): {', '.join(sorted(missing))}")
        for line, raw in enumerate(reader, start=2):
            try:
                row = normalize(raw, line)
            except ValueError as exc:
                skipped.append(f"line {line}: {exc}")
                continue
            if row["wait"] > 240:
                warnings.append(f"line {line} {row['job_type']}: wait of {row['wait']:.0f} min looks like a break or a lost ticket")
            rows.append(row)
    return rows, skipped, warnings


def median(values: list[float]) -> float | None:
    return statistics.median(values) if values else None


def print_summary(rows: list[dict], path: Path) -> None:
    waits = [r["wait"] for r in rows]
    prices = [r["price"] for r in rows]
    rates = [r["rate"] for r in rows if r["rate"] is not None]
    promised = [r["promised_min"] for r in rows if r["promised_min"] is not None]
    on_time = [r for r in rows if r["on_time"] is not None]
    dates = sorted({r["date"] for r in rows if r["date"]})
    types = sorted({r["job_type"] for r in rows})
    first = min(r["time_in"] for r in rows).strftime(TIME_FMT)
    last = max(r["time_done"] for r in rows).strftime(TIME_FMT)

    print(f"Data: {path.name} - {len(rows)} jobs")
    if dates:
        print(f"Date(s): {', '.join(dates)}  |  observed {first}-{last}")
    print(f"Job types: {', '.join(types)}")
    print(f"Median wait: {median(waits):.0f} min (range {min(waits):.0f}-{max(waits):.0f})")
    if promised:
        on = sum(1 for r in on_time if r["on_time"])
        print(
            f"Promised vs actual: median promised {median(promised):.0f} min, "
            f"median actual {median(waits):.0f} min; on time {on}/{len(on_time)}"
        )
    print(f"Median price: {inr(median(prices))}  |  median earning: {inr(median(rates))}/min")


def print_hours(rows: list[dict]) -> None:
    buckets: dict[int, list[dict]] = {}
    for r in rows:
        buckets.setdefault(r["hour"], []).append(r)
    print("\nWait by hour of arrival:")
    print(f"  {'hour':>5}  {'jobs':>4}  {'median wait':>11}  {'median price':>12}")
    for hour in sorted(buckets):
        group = buckets[hour]
        print(
            f"  {hour:02d}:00  {len(group):>4}  {median([r['wait'] for r in group]):>9.0f} min  "
            f"{inr(median([r['price'] for r in group])):>12}"
        )


def print_types(rows: list[dict]) -> None:
    buckets: dict[str, list[dict]] = {}
    for r in rows:
        buckets.setdefault(r["job_type"], []).append(r)
    print("\nWait and pay by job type:")
    print(f"  {'type':<12}  {'jobs':>4}  {'median wait':>11}  {'median price':>12}  {'median /min':>11}")
    for job_type in sorted(buckets):
        group = buckets[job_type]
        rates = [r["rate"] for r in group if r["rate"] is not None]
        print(
            f"  {job_type:<12}  {len(group):>4}  {median([r['wait'] for r in group]):>9.0f} min  "
            f"{inr(median([r['price'] for r in group])):>12}  {inr(median(rates)) if rates else '-':>11}"
        )


def print_slow(rows: list[dict], limit: float) -> None:
    slow = sorted((r for r in rows if r["wait"] > limit), key=lambda r: r["wait"], reverse=True)
    print(f"\nJobs slower than {limit:.0f} min - {len(slow)}")
    for r in slow:
        promised = f"promised {r['promised_min']:.0f}" if r["promised_min"] is not None else "no promise"
        print(
            f"  {r['wait']:>5.0f} min  {inr(r['price']):>6}  {r['job_type'][:12]:<12}  "
            f"{r['pages']:.0f}p x{r['copies']:.0f}  {promised}"
        )


def print_low_rate(rows: list[dict], limit: float) -> None:
    low = sorted((r for r in rows if r["rate"] is not None and r["rate"] < limit), key=lambda r: r["rate"])
    print(f"\nJobs earning under {inr(limit)}/min - {len(low)}")
    for r in low:
        print(
            f"  {inr(r['rate']):>5}/min  {inr(r['price']):>6}  {r['wait']:>4.0f} min  "
            f"{r['job_type'][:12]:<12}  {r['pages']:.0f}p x{r['copies']:.0f}"
        )


def print_best_hour(rows: list[dict]) -> None:
    buckets: dict[int, list[dict]] = {}
    for r in rows:
        buckets.setdefault(r["hour"], []).append(r)
    usable = {h: g for h, g in buckets.items() if len(g) >= 2}
    if not usable:
        print("\nNot enough jobs per hour to name a quiet hour.")
        return
    hour, group = min(usable.items(), key=lambda kv: median([r["wait"] for r in kv[1]]))
    print(
        f"\nQuietest hour with 2+ jobs: {hour:02d}:00 - {len(group)} jobs, "
        f"median wait {median([r['wait'] for r in group]):.0f} min"
    )


def print_estimate(rows: list[dict], args: argparse.Namespace) -> None:
    job_type = args.type.lower()
    same = [r for r in rows if r["job_type"] == job_type]
    group = same if len(same) >= 3 else rows
    basis = f"{job_type}, n={len(same)}" if len(same) >= 3 else f"all jobs, n={len(rows)} (only {len(same)} of type {job_type})"
    sides = args.pages * args.copies
    print(f"\nEstimate for {args.pages:.0f} pages x {args.copies:.0f} copies ({sides:.0f} sides), {job_type}")
    print(f"  Basis: {basis}")
    print(f"  Median wait: {median([r['wait'] for r in group]):.0f} min  |  median price: {inr(median([r['price'] for r in group]))}")
    if same:
        per_side = [r["per_side"] for r in same if r["per_side"] is not None]
        if per_side:
            print(f"  Observed {job_type} rate: {inr(median(per_side))}/side")
    print("  This is the median of observed jobs, not a promise to the customer.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="What a print job really costs in waiting time.")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="observed-jobs CSV (default: data.csv)")
    parser.add_argument("--hour", type=int, help="only jobs that arrived in this hour (0-23)")
    parser.add_argument("--slow", type=float, metavar="MINUTES", help="list jobs slower than this")
    parser.add_argument("--min-rate", type=float, metavar="RUPEES_PER_MIN", help="list jobs earning less than this per minute")
    parser.add_argument("--best-hour", action="store_true", help="name the quietest hour with 2+ jobs")
    parser.add_argument("--estimate", action="store_true", help="estimate wait and price for a new job")
    parser.add_argument("--pages", type=float, default=1.0)
    parser.add_argument("--copies", type=float, default=1.0)
    parser.add_argument("--type", default="bw", help="job type for --estimate (default: bw)")
    return parser


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    args = build_parser().parse_args(argv)

    rows, skipped, warnings = load_rows(args.csv)
    for line in skipped:
        print(f"skipped {line}", file=sys.stderr)
    for line in warnings:
        print(f"warning: {line}", file=sys.stderr)

    if args.hour is not None:
        rows = [r for r in rows if r["hour"] == args.hour]
    if not rows:
        print(f"No valid jobs in {args.csv} for this filter. Add rows from observation_sheet.md.", file=sys.stderr)
        return 1

    print_summary(rows, args.csv)
    print_hours(rows)
    print_types(rows)
    if args.estimate:
        print_estimate(rows, args)
    if args.slow is not None:
        print_slow(rows, args.slow)
    if args.min_rate is not None:
        print_low_rate(rows, args.min_rate)
    if args.best_hour:
        print_best_hour(rows)
    print("\nSnapshot of one counter and a few windows - wait depends on queue, not only on the job.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
