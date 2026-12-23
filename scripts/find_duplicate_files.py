"""Find duplicate files by content (report only — never deletes anything).

Usage:
    python scripts/find_duplicate_files.py [path]

Files are first grouped by size; only same-size files are hashed
(SHA-256, read in 64 KB chunks), so unique-size files are never read.
"""

import argparse
import hashlib
import sys
from collections import defaultdict
from pathlib import Path

CHUNK_SIZE = 65536  # 64 KB
SKIP_DIRS = {"__pycache__", ".git", "venv", ".venv", "node_modules"}


def file_hash(path):
    """Return the SHA-256 hex digest of a file, reading it in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(CHUNK_SIZE)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def iter_files(root):
    """Yield every regular file under root, skipping noisy directories."""
    try:
        entries = sorted(root.iterdir(), key=lambda p: p.name.lower())
    except OSError as error:
        print(f"warning: could not read {root}: {error}", file=sys.stderr)
        return
    for entry in entries:
        if entry.is_dir() and not entry.is_symlink():
            if entry.name in SKIP_DIRS:
                continue
            yield from iter_files(entry)
        elif entry.is_file() and not entry.is_symlink():
            yield entry


def find_duplicates(root):
    """Return a list of (size, [paths]) groups with identical content."""
    by_size = defaultdict(list)
    for path in iter_files(root):
        try:
            by_size[path.stat().st_size].append(path)
        except OSError as error:
            print(f"warning: could not stat {path}: {error}", file=sys.stderr)

    duplicates = []
    for size, same_size in by_size.items():
        if len(same_size) < 2:
            continue  # unique size: cannot have a duplicate, never hashed
        by_hash = defaultdict(list)
        for path in same_size:
            try:
                by_hash[file_hash(path)].append(path)
            except OSError as error:
                print(f"warning: could not read {path}: {error}", file=sys.stderr)
        for paths in by_hash.values():
            if len(paths) > 1:
                duplicates.append((size, sorted(paths)))
    return sorted(duplicates, key=lambda group: group[0], reverse=True)


def format_size(num_bytes):
    for unit in ("B", "KB", "MB", "GB"):
        if num_bytes < 1024 or unit == "GB":
            return f"{num_bytes:.0f} {unit}" if unit == "B" else f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024


def main(argv=None):
    parser = argparse.ArgumentParser(description="Find duplicate files by content (report only).")
    parser.add_argument("path", nargs="?", default=".", help="directory to scan (default: current directory)")
    args = parser.parse_args(argv)

    root = Path(args.path)
    if not root.exists():
        print(f"error: '{args.path}' does not exist", file=sys.stderr)
        return 1
    if not root.is_dir():
        print(f"error: '{args.path}' is not a directory", file=sys.stderr)
        return 1

    duplicates = find_duplicates(root)
    if not duplicates:
        print(f"No duplicate files found under {args.path}.")
        return 0

    total_wasted = 0
    for size, paths in duplicates:
        wasted = size * (len(paths) - 1)
        total_wasted += wasted
        print(f"\n{len(paths)} identical files, {format_size(size)} each "
              f"({format_size(wasted)} wasted):")
        for path in paths:
            print(f"  {path}")
    print(f"\nFound {len(duplicates)} duplicate group(s); "
          f"{format_size(total_wasted)} could be reclaimed. "
          "Nothing was deleted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
