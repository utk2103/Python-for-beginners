#!/usr/bin/env python3
"""PR gate: every notebook changed in this PR must run top to bottom. Run from the repo root."""

import argparse
import json
import subprocess
import sys


def changed_notebooks(base):
    out = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=AMR", "-z", f"{base}...HEAD", "--", "*.ipynb"],
        capture_output=True, text=True, check=True,
    ).stdout
    return [p for p in out.split("\0") if p]


def needs_keyboard(path):
    # Why: input() cannot be answered in CI, so these notebooks are reported and skipped
    with open(path, encoding="utf-8") as fh:
        cells = json.load(fh).get("cells", [])
    return any(c.get("cell_type") == "code" and "input(" in "".join(c.get("source", [])) for c in cells)


def run(path):
    result = subprocess.run(
        [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--stdout",
         "--ExecutePreprocessor.timeout=300", "--ExecutePreprocessor.kernel_name=python3", path],
        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True,
    )
    return result.returncode == 0, result.stderr


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base", default="origin/main", help="branch or ref to diff against")
    args = ap.parse_args()

    failed = 0
    for path in changed_notebooks(args.base):
        if needs_keyboard(path):
            print(f"skip  {path} (calls input(), needs a person)")
            continue
        ok, log = run(path)
        print(f"{'ok  ' if ok else 'FAIL'}  {path}", flush=True)
        if not ok:
            failed += 1
            print("\n".join(log.strip().splitlines()[-25:]))
    if failed:
        print(f"\n{failed} notebook(s) failed. Use Kernel -> Restart & Run All locally to reproduce.")
        print("A cell that raises on purpose needs the cell tag `raises-exception` (see CONTRIBUTING.md).")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
