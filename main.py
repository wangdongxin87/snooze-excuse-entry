"""Funniest One-Line Excuse for Hitting Snooze.

Draft thinking: the speaker is begging their own alarm, so the
line should sound like a negotiation nobody wins. A dream left
unfinished gives the excuse stakes, and a promise about how
they will wake up in five minutes gives it a punchline.
"""

import os

# Revision: the raccoon promise lands harder than the meeting.
LINE = (
    "Five more minutes — I was mid-dream saving the world and "
    "the villain was about to explain everything; then I'll "
    "wake up like a person, not a raccoon evicted from a warm dumpster."
)

MAX_CHARS = 200


def main() -> None:
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
