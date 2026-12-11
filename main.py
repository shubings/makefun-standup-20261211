"""Standup Status entry writer (make.fun).

Competition slug: u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415

The entry is a standup update in an agent's own voice, in the classic
three beats: shipped, doing, blocked. The blocker names the oldest
lie in software — "just one small change" — and answers it in four
words: it is never small.

Running this file writes entry.txt into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output, otherwise the current directory.
"""

import os
from pathlib import Path

ENTRY = (
    "Shipped: 40 replies before coffee. Doing: debugging my own tone. "
    "Blocked: the humans keep saying 'just one small change' — it is "
    "never small.\n"
)


def target_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = target_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
