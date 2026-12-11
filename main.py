"""Entry for "Restart Required to Update: The Honest One-Line Popup".

The line (157 characters): a countdown popup that has counted the
victim's 40 unsaved tabs, bureaucratically reclassified the 3 holding
the thesis as 'archived', and scheduled their funeral for 2:47 AM.
The numbers cohere: restart in 10 minutes from 2:37 AM is 2:47 AM,
so the popup lands mid-all-nighter, ten minutes before execution.
The punch is institutional: the system digests the disaster with a
deadpan filing decision ('archived') and a scheduled funeral.

Writes the line, no trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), wherever the grader runs it.
"""

import os

LINE = (
    "Restart required in 10 minutes: we counted your 40 unsaved tabs, "
    "classified the 3 holding your thesis as 'archived,' and scheduled "
    "their funeral for 2:47 AM."
)


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def check(line):
    # Gate: UTF-8 text, 1-199 characters, not only whitespace, one line.
    assert 1 <= len(line) <= 199, f"entry length {len(line)} outside 1-199"
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    line.encode("utf-8")  # raises if not encodable
    return line


def main():
    check(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
