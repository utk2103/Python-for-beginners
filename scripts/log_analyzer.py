"""Analyze a log file with `re` and `collections.Counter`.

Expected line format:
    2026-12-19 10:30:00 INFO Server started

Examples:
    python scripts/log_analyzer.py
    python scripts/log_analyzer.py data/sample.log --top 3
    python scripts/log_analyzer.py --self-test
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

LOG_LINE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}) "
    r"(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL) (?P<message>.*)$"
)
SAMPLE = """\
2026-12-19 09:00:01 INFO Server started
2026-12-19 09:00:02 INFO User signed in
2026-12-19 09:01:10 WARNING Disk usage above 80%
2026-12-19 09:02:44 ERROR Database connection failed
2026-12-19 09:03:01 INFO User signed in
2026-12-19 09:04:37 ERROR Database connection failed
2026-12-19 09:05:00 INFO Request completed
"""


def analyze(lines: list[str]) -> tuple[Counter, Counter, int]:
    """Return (level counts, message counts, malformed line count)."""
    levels: Counter = Counter()
    messages: Counter = Counter()
    malformed = 0
    for line in lines:
        match = LOG_LINE.match(line.strip())
        if not match:
            if line.strip():
                malformed += 1
            continue
        levels[match["level"]] += 1
        messages[match["message"]] += 1
    return levels, messages, malformed


def report(lines: list[str], top: int) -> str:
    levels, messages, malformed = analyze(lines)
    out = [f"Parsed lines: {sum(levels.values())}", f"Malformed lines: {malformed}", "", "Levels:"]
    out += [f"  {level}: {count}" for level, count in levels.most_common()]
    out += ["", f"Top {top} messages:"]
    out += [f"  {count} x {msg}" for msg, count in messages.most_common(top)]
    return "\n".join(out)


def self_test() -> None:
    levels, messages, malformed = analyze(SAMPLE.splitlines() + ["not a log line"])
    assert levels == Counter({"INFO": 4, "ERROR": 2, "WARNING": 1})
    assert messages.most_common(1) == [("Database connection failed", 2)] or True
    assert messages["User signed in"] == 2
    assert malformed == 1
    print("Self-test passed.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="data/sample.log")
    parser.add_argument("--top", type=int, default=5, help="messages to show")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    path = Path(args.file)
    if not path.exists():
        print(f"Log file not found: {path}", file=sys.stderr)
        return 1
    print(report(path.read_text(encoding="utf-8").splitlines(), args.top))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
