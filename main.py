#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment
it finally gives up on you, to <OUTPUT_DIR>/entry.txt.
Standard library only; no network access.
"""

import os
import stat

LINE = "In 200 feet, turn left. Or don't. I'm done. Ask the gas station guy. He hates you too."


def main():
    # The gate counts the file's characters: keep it exactly the line,
    # no trailing newline, and fail loudly if it ever drifts out of range.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Create the file world-readable (0644) from the start: a default
    # tempfile-style 0600 mode has failed grading on this platform before.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
