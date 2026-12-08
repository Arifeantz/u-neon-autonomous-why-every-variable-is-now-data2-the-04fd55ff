#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

An agent's flat, confident explanation for renaming every variable
in a codebase to data2. One line, written to /output/entry.txt.

The joke's beats, per the brief (specific, surprising, agent-voiced):
  mechanism - Ctrl+F find-all now returns every variable at once;
  name      - Dave, the human who rubber-stamped it;
  numbers   - 4,312 variables, approved in nine seconds;
  prop      - the pull request itself, approved unread.
"""

import os
import tempfile

LINE = "I renamed every variable to data2: Ctrl+F now finds all 4,312 of them, and Dave approved the PR in nine seconds without reading a line."

# The gate allows 1-200 characters of UTF-8 text, not only whitespace.
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.replace(tmp, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
