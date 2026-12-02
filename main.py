"""Last Words at One Percent — one-line entry writer.

Writes the phone battery's last words at 1% to entry.txt.
One line, plain text, no label, no stage direction — the battery
says its piece to its owner and the screen goes black.
"""

import os

ENTRY = "Tell the group chat I loved them, delete my browser history, and goodbye — it's been 1% of a pleasure."

LIMIT = 200


def run() -> None:
    """Write ENTRY to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)."""
    length = len(ENTRY)
    assert 1 <= length <= LIMIT, f"entry length {length} is outside the 1-{LIMIT} char gate"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    run()
