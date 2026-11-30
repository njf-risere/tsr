#!/usr/bin/env python3
"""The blind run: build the prompts. Standard library only.

    python3 tests/blind-run/blind_run.py build
"""
from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OCTOBER_PROMPT = HERE.parent / "extension-test-prompt.md"
PARTS = HERE / "parts"
PROMPTS = HERE / "prompts"

# The two places where the October report format carries the rule or the call.
OCTOBER_REASON = '  "rule_reason": "equivalence or definition, or which cost or limit caused by resistance",\n'
PRINTED_REASON = '  "rule_reason": "the words of the rule that decide it",\n'
ONE_LEVEL = '  "shape": "keeps | turns around | no partner",\n'
TWO_LEVELS = ONE_LEVEL + '  "reading": "keeps | turns around | no partner",\n'
SENSE_NOTE = "- **sense** (1–7)"
LEVELS_NOTE = (
    "- **shape** is the call for the formula. **reading** is the call for what it reads, "
    "in the sense of the author's ruling above.\n"
)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def swap(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise ValueError(f"expected exactly one occurrence of {old!r}")
    return text.replace(old, new)


def section(text: str, header: str) -> str:
    """One '## ' section of a prompt, header line included."""
    return next(part for part in re.split(r"(?m)^(?=## )", text) if part.startswith(header + "\n"))


def first_run_prompts() -> dict[str, str]:
    """A is the October prompt. B swaps in the printed rule. C adds the October ruling."""
    a = read(OCTOBER_PROMPT)
    b = swap(a, section(a, "## The rule"), read(PARTS / "rule.md"))
    b = swap(b, OCTOBER_REASON, PRINTED_REASON)
    relations = section(a, "## Relations to reflect")
    c = swap(b, relations, read(PARTS / "ruling.md") + relations)
    c = swap(c, ONE_LEVEL, TWO_LEVELS)
    c = swap(c, SENSE_NOTE, LEVELS_NOTE + SENSE_NOTE)
    return {"first-run-A.md": a, "first-run-B.md": b, "first-run-C.md": c}


def build() -> None:
    for name, text in first_run_prompts().items():
        (PROMPTS / name).write_text(text, encoding="utf-8")
    sums = "".join(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n"
        for path in sorted(PROMPTS.glob("*.md"))
    )
    (PROMPTS / "SHA256SUMS").write_text(sums, encoding="utf-8")
    print(sums, end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=["build"])
    parser.parse_args()
    build()
