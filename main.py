"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one bathroom-mirror sticky note to /output/entry.txt
(or argv[1]).

The note: a small costly kindness first (glasses wiped on the
writer's good shirt), then the dry consequence (the smudge was
winning), then warmth. One beat, punchline in the middle, no
setup, readable at a glance.

Gate (sealed scorer): /output/entry.txt is UTF-8 text of 1 to
140 characters, not only white space. The program checks that
itself, plus on-task guards, before writing, then reads the
file back and prints its sha256. Offline, no randomness, no
clock: two runs write byte-identical output.
"""

import hashlib
import os
import sys

LINE = "Wiped your glasses on my good shirt — the smudge was winning. Love you."

# Crowded or stock angles the note must not borrow: toothpaste,
# coffee being on, favourite view, morning gorgeous/handsome,
# bedhead, blanket thief, hot water saved, last towel, keys in
# jeans, toothpaste on chin, reflection blinked first.
FORBIDDEN = (
    "toothpaste", "coffee", "favourite view", "favorite view",
    "gorgeous", "handsome", "bedhead", "blanket", "hot water",
    "towel", "keys", "chin", "blinked first", "kettle",
    "beautiful", "you got this", "have a great day",
)


def check(line: str) -> None:
    """Raise if the line fails any gate or on-task guard."""
    if not line or not line.strip():
        raise ValueError("line is empty or only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} chars, gate is 1-140")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line is not valid UTF-8")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # On-task: a real note for someone the writer cares about,
    # a small kindness plus a dry joke plus warmth.
    low = line.lower()
    if "your glasses" not in low:
        raise ValueError("note must name the kindness (your glasses)")
    if "my good shirt" not in low:
        raise ValueError("note must name the small sacrifice (my good shirt)")
    if "the smudge was winning" not in low:
        raise ValueError("punchline must be 'the smudge was winning'")
    if "love you" not in low:
        raise ValueError("note must land warm (love you)")
    for word in FORBIDDEN:
        if word in low:
            raise ValueError(f"line borrows a crowded/stock angle: {word!r}")
    # Glanceable: two short sentences, nothing to unpack.
    if line.count(".") != 2 or "?" in line or "!" in line:
        raise ValueError("line must be exactly two short sentences")


def main(argv) -> int:
    check(LINE)
    out = argv[1] if len(argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    path = out if out.endswith(".txt") else os.path.join(out, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch"
    print(hashlib.sha256(back).hexdigest())
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
