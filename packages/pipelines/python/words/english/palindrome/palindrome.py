#!/usr/bin/env python3
"""Extract palindrome words from words.docslite into out/palindrome.txt.

A word counts as a palindrome if it is a single alphabetic token of length
>= 2 whose lowercase form reads the same backwards (single letters excluded
as trivial). One word per line, sorted alphabetically.

Run:  uv run python palindrome.py
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent
DB = ROOT.parent / "words.docslite"
OUT_FILE = ROOT / "palindrome.txt"


def export_words() -> list[str]:
    # Snapshot-copy first: `docslite studio` may hold the file lock.
    snap = Path(tempfile.gettempdir()) / "words-palindrome-snapshot.docslite"
    shutil.copyfile(DB, snap)
    proc = subprocess.run(
        ["docslite", "--db", str(snap), "export", "--jsonl"],
        capture_output=True,
        text=True,
        check=True,
    )
    return [json.loads(line)["word"] for line in proc.stdout.splitlines()]


def main() -> None:
    words = export_words()
    palindromes = sorted(
        {
            w.lower()
            for w in words
            if w.isalpha() and len(w) >= 2 and w.lower() == w.lower()[::-1]
        }
    )

    OUT_FILE.parent.mkdir(exist_ok=True)
    OUT_FILE.write_text("\n".join(palindromes) + "\n")
    print(f"{len(palindromes)} palindromes -> {OUT_FILE}")
    print("  longest:", ", ".join(sorted(palindromes, key=len, reverse=True)[:5]))


if __name__ == "__main__":
    sys.exit(main())
