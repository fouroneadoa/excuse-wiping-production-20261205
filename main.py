"""One-liner entry for make.fun: The Excuse You Blurt Out After Wiping Production.

The program writes a single spoken line -- the excuse a developer blurts
out in the first second after deleting the production database -- to
/output/entry.txt. The output is a fixed, deterministic string: the same
line on every run, well inside the 1-140 character gate.
"""

import os
import sys

LINE = "On the bright side, the GDPR deletion request from 2019 is finally done. All 41,000 users, in one query."


def _validate_text(text):
    """Check the line against the competition gate before writing it.

    The gate is UTF-8 text of 1 to 140 characters, not only whitespace.
    Returns the text unchanged so the caller can write it verbatim.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def _resolve_output_dir():
    """Return the grader's output directory.

    The grader sets MAKEFUN_OUTPUT_DIR; OUT_DIR is the documented fallback.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def _write_output(directory, text):
    """Write the validated line to entry.txt inside the output directory.

    Creates the directory when it does not exist yet and writes exactly
    the given text: no trailing newline, no extra whitespace, so the
    file's bytes are the line's bytes.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main():
    text = _validate_text(LINE)
    path = _write_output(_resolve_output_dir(), text)
    print(
        "wrote %s (%d chars, %d bytes)"
        % (path, len(text), len(text.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
