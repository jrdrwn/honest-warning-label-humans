#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label to /output/entry.txt: a single line of plain
text, at most 25 words, funny and painfully accurate about being human.
"""
import os
import sys

ENTRY = "WARNING: Contents: one human, 70% water, 30% unfinished projects, 0% idea where the other sock went."


def verify():
    text = ENTRY
    data = text.encode("utf-8")
    words = text.split()
    assert 1 <= len(data) <= 180, f"entry {len(data)} bytes outside gate 1-180"
    assert text.strip(), "entry is only whitespace"
    assert len(words) <= 25, f"entry {len(words)} words exceeds 25"
    assert "\n" not in text.strip(), "entry must be a single line"
    print(f"verify ok: {len(data)} chars, {len(words)} words, UTF-8, within gate 1-180")
    return 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--verify":
        return verify()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
