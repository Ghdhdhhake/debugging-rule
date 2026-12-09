#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

The contest asks for a single sentence that states a debugging rule a
working programmer would actually use. The rule here is a discipline
for the first minutes of a bug hunt: reproduce before you touch
anything, shrink the failing input to the smallest case that still
fails, then change exactly one thing at a time and re-run after each
change — and the reason it works is that the fault is almost never in
the line you are staring at, but one layer down, in the helper you
trusted without re-reading and the cache you assumed was fresh.

The house text-micro gate applies: 1 to 600 UTF-8 characters, exactly
one sentence, no trailing newline. The assert below enforces that gate
before any file is written. The entry is 315 characters (317 UTF-8
bytes, the em dash counts twice).

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the one-sentence debugging rule — 315 characters (317 UTF-8
# bytes), inside the 1-600 gate, exactly one sentence.
ENTRY = (
    "Before changing a single line, reproduce the bug twice with the "
    "smallest input that still fails, then change one thing at a time "
    "and re-run after each change, because the bug is almost never in "
    "the line you are staring at — it is hiding one layer down, in the "
    "helper you trusted and the cache you assumed was fresh."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY.encode("utf-8")) <= 600, (
        f"entry is {len(ENTRY.encode('utf-8'))} UTF-8 bytes, outside the 1-600 gate"
    )
    assert ENTRY.strip(), "entry is only white space"
    assert not ENTRY.endswith("\n"), "entry must not end with a trailing newline"
    # Exactly one sentence: a single terminal period, and no other
    # sentence-ending punctuation anywhere in the text.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "!" not in ENTRY and "?" not in ENTRY, (
        "entry must be exactly one sentence"
    )
    # The rule is only worth shipping if it kept its concrete discipline:
    # reproduce twice, smallest failing input, one change at a time.
    for anchor in ("reproduce the bug twice", "smallest input", "one thing at a time"):
        assert anchor in ENTRY, f"entry lost its {anchor!r} detail"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
