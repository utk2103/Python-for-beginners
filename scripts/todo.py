"""A small to-do list CLI with JSON storage.

Examples:
    python scripts/todo.py add "Buy milk"
    python scripts/todo.py list
    python scripts/todo.py list --pending
    python scripts/todo.py done 1
    python scripts/todo.py remove 1
    python scripts/todo.py --self-test
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

DEFAULT_FILE = Path("todo.json")


def load_tasks(path: Path) -> list[dict]:
    """Return tasks from *path*; a missing or empty file means no tasks."""
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(path: Path, tasks: list[dict]) -> None:
    path.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")


def next_id(tasks: list[dict]) -> int:
    return max((task["id"] for task in tasks), default=0) + 1


def add_task(tasks: list[dict], title: str) -> dict:
    task = {"id": next_id(tasks), "title": title, "done": False}
    tasks.append(task)
    return task


def find_task(tasks: list[dict], task_id: int) -> dict | None:
    return next((task for task in tasks if task["id"] == task_id), None)


def format_task(task: dict) -> str:
    mark = "x" if task["done"] else " "
    return f"{task['id']}. [{mark}] {task['title']}"


def run(args: argparse.Namespace) -> int:
    path = Path(args.file)
    tasks = load_tasks(path)
    if args.command == "add":
        task = add_task(tasks, args.title)
        save_tasks(path, tasks)
        print(f"Added {format_task(task)}")
    elif args.command == "list":
        shown = [t for t in tasks if not (args.pending and t["done"])]
        print("\n".join(format_task(t) for t in shown) or "No tasks.")
    elif args.command in {"done", "remove"}:
        task = find_task(tasks, args.id)
        if task is None:
            print(f"No task with id {args.id}.", file=sys.stderr)
            return 1
        if args.command == "done":
            task["done"] = True
            print(f"Done: {task['title']}")
        else:
            tasks.remove(task)
            print(f"Removed: {task['title']}")
        save_tasks(path, tasks)
    return 0


def self_test() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "todo.json"
        tasks = load_tasks(path)
        assert tasks == []
        first = add_task(tasks, "Write tests")
        add_task(tasks, "Ship it")
        save_tasks(path, tasks)
        loaded = load_tasks(path)
        find_task(loaded, first["id"])["done"] = True
        loaded = [t for t in loaded if t["id"] != first["id"]]
        save_tasks(path, loaded)
        assert [t["title"] for t in load_tasks(path)] == ["Ship it"]
    print("Self-test passed.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", default=str(DEFAULT_FILE), help="JSON task file")
    parser.add_argument("--self-test", action="store_true", help="run a quick check")
    sub = parser.add_subparsers(dest="command")
    add = sub.add_parser("add", help="add a task")
    add.add_argument("title")
    listing = sub.add_parser("list", help="list tasks")
    listing.add_argument("--pending", action="store_true", help="only unfinished")
    for name in ("done", "remove"):
        cmd = sub.add_parser(name, help=f"{name} a task by id")
        cmd.add_argument("id", type=int)
    args = parser.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    if not args.command:
        parser.print_help()
        return 2
    return run(args)


if __name__ == "__main__":
    raise SystemExit(main())
