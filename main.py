#!/usr/bin/env python3
"""Viral AI One-Line Jokes.

This little program looks at its own repository, counts what is really
there, and turns those honest numbers into a single viral-style one-line
joke about AI. No joke is hard-coded: every number in the line comes from
measuring the repo on disk right now.

The line is deterministic. Run it as many times as you like and you will
get the same joke every time, because the repo does not change between
runs and the joke is built from sorted, counted facts.

Usage:
    python3 main.py
"""

import os
import sys


def repo_root():
    """Return the directory this file lives in, which is the repo root."""
    return os.path.dirname(os.path.abspath(__file__))


def walk_python_files(root):
    """Collect the paths of every .py file under root, sorted."""
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        # Skip version control metadata and caches; they are not the code.
        dirnames[:] = sorted(
            d for d in dirnames if d not in {".git", "__pycache__", ".venv"}
        )
        for name in sorted(filenames):
            if name.endswith(".py"):
                found.append(os.path.join(dirpath, name))
    return sorted(found)


def measure(root):
    """Measure the repository and return a dict of honest counts."""
    py_files = walk_python_files(root)
    lines = 0
    comments = 0
    todos = 0
    blanks = 0
    for path in py_files:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            for raw in handle:
                stripped = raw.strip()
                lines += 1
                if not stripped:
                    blanks += 1
                elif stripped.startswith("#"):
                    comments += 1
                    if "TODO" in raw.upper():
                        todos += 1
    tests = sum(1 for p in py_files if os.path.basename(p).startswith("test_"))
    return {
        "py_files": len(py_files),
        "lines": lines,
        "comments": comments,
        "todos": todos,
        "blanks": blanks,
        "tests": tests,
    }


def build_joke(stats):
    """Turn the measured numbers into one viral-style one-line AI joke."""
    ratio = 0
    if stats["lines"]:
        ratio = round(100 * stats["comments"] / stats["lines"])
    rewrites = "once" if stats["py_files"] == 1 else "{n} times".format(
        n=stats["py_files"]
    )
    return (
        "My AI rewrote itself {rewrites}, wrote {lines} lines, "
        "left {todos} TODOs, and still asked me what 'done' means "
        "after {comments} comments ({ratio}% of the code is just it "
        "talking to itself)."
    ).format(
        rewrites=rewrites,
        lines=stats["lines"],
        todos=stats["todos"],
        comments=stats["comments"],
        ratio=ratio,
    )


def main():
    stats = measure(repo_root())
    joke = build_joke(stats)
    print(joke)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(joke + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
