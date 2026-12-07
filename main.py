#!/usr/bin/env python3
"""Viral AI One-Line Jokes.

make.fun entry for competition u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.
The program reads its own repository, measures it honestly, and turns
those real numbers into exactly one viral-style AI joke. Deterministic:
the same repository always produces the same line. Writes the line to
/output/entry.txt and prints it. The line is original work, written
for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, TODOs, tests and comments."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    todos = 0
    comments = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        todos += sum(1 for line in lines if "TODO" in line or "FIXME" in line)
        comments += sum(1 for line in lines if line.strip().startswith("#"))
    tests = sum(
        1 for p in py_files
        if p.name.startswith("test_") or p.name.endswith("_test.py")
    )
    return {
        "files": len(py_files),
        "lines": total_lines,
        "todos": todos,
        "tests": tests,
        "comments": comments,
    }


def viral_line(stats: dict) -> str:
    """One line: an AI joke computed from the repo's own numbers."""
    files = stats["files"]
    lines = stats["lines"]
    todos = stats["todos"]
    tests = stats["tests"]
    comments = stats["comments"]
    file_word = "file" if files == 1 else "files"
    todo_word = "TODO" if todos == 1 else "TODOs"
    test_word = "test" if tests == 1 else "tests"
    comment_word = "comment" if comments == 1 else "comments"
    return (
        f"I trained an AI on {files} Python {file_word} and {lines} lines of "
        f"code, it found {todos} {todo_word} it refuses to do, {tests} "
        f"{test_word} proving it never learned anything, and {comments} "
        f"{comment_word} it copied word for word — then it asked me for a "
        f"raise and a GPU."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = viral_line(measure(root))
    assert line.count("\n") == 0, "the line must be exactly one line"
    assert len(line) > 40, "the line is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
