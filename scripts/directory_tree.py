"""Print a directory tree recursively.

Usage:
    python scripts/directory_tree.py [path] [--max-depth N]

Examples:
    python scripts/directory_tree.py
    python scripts/directory_tree.py docs --max-depth 2
"""

import argparse
import sys
from pathlib import Path

# Names that are almost never interesting in a beginner's tree view.
SKIP_NAMES = {"__pycache__", ".git", ".ipynb_checkpoints", ".DS_Store", "venv", ".venv", "node_modules"}


def sorted_entries(path):
    """Return path's entries, directories first, then alphabetically."""
    try:
        entries = [entry for entry in path.iterdir() if entry.name not in SKIP_NAMES]
    except PermissionError:
        print(f"{path}: permission denied", file=sys.stderr)
        return []
    return sorted(entries, key=lambda entry: (not entry.is_dir(), entry.name.lower()))


def print_tree(path, prefix="", depth=1, max_depth=None):
    """Recursively print the entries under path using tree connectors."""
    if max_depth is not None and depth > max_depth:
        return
    entries = sorted_entries(path)
    for index, entry in enumerate(entries):
        is_last = index == len(entries) - 1
        connector = "└── " if is_last else "├── "
        suffix = "/" if entry.is_dir() else ""
        print(f"{prefix}{connector}{entry.name}{suffix}")
        # Do not follow symlinked directories: they can create cycles.
        if entry.is_dir() and not entry.is_symlink():
            extension = "    " if is_last else "│   "
            print_tree(entry, prefix + extension, depth + 1, max_depth)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print a directory tree recursively.")
    parser.add_argument("path", nargs="?", default=".", help="directory to print (default: current directory)")
    parser.add_argument("--max-depth", type=int, default=None, help="only descend this many levels")
    args = parser.parse_args(argv)

    if args.max_depth is not None and args.max_depth < 0:
        parser.error("--max-depth must be 0 or greater")

    root = Path(args.path)
    if not root.exists():
        print(f"error: '{args.path}' does not exist", file=sys.stderr)
        return 1
    if not root.is_dir():
        print(f"error: '{args.path}' is not a directory", file=sys.stderr)
        return 1

    print(args.path)
    print_tree(root, max_depth=args.max_depth)
    return 0


if __name__ == "__main__":
    sys.exit(main())
