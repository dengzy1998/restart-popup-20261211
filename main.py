"""Entry for "Restart Required to Update: The Honest One-Line Popup".

v2 line (160 characters): Dave from IT, a named human, announces a
restart at 5:03 PM Friday, five minutes out (so it is 4:58 PM now),
reveals he can see all 40 tabs -- 12 job listings and 1 unsaved
resignation letter -- and lands the betrayal: he has copied your
manager. The numbers are the consequence: the tab census is the
evidence, and the final beat re-interprets the update as exposure.
v1 (thesis tabs 'archived', funeral 2:47 AM) ranked 1669/3590 in R1;
v2 replaces it after head-to-head duels (see submission record).

Writes the line, no trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), wherever the grader runs it.
"""

import os

LINE = (
    "Dave from IT: restart at 5:03 PM Friday, in 5 minutes. I can see "
    "your 40 tabs \u2014 12 job listings and 1 unsaved resignation letter "
    "\u2014 and I've copied your manager."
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
