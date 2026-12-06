"""One line in the voice of a rice cooker that has steamed ten thousand dinners without a single thank-you and is finally clocking out.

Deterministic: the same line, byte for byte, on every run. No network,
no extra files, no randomness. The line must be exactly one line:
no internal newline, no trailing whitespace.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 140

LINE = "I've steamed ten thousand dinners without one thank-you, so tonight the rice stays warm and I'm clocking out — find your own steam."


def build_line():
    """The entry line, ending with a newline."""
    return LINE + "\n"


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 140 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    if "\n" in text.rstrip("\n"):
        raise ValueError("line must be a single line")
    if text.rstrip("\n") != text.rstrip():
        raise ValueError("line must not have trailing whitespace")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    line = build_line()
    validate_line(line)
    write_entry(line)


if __name__ == "__main__":
    main()
