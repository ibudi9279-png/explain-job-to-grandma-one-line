"""Explain a modern job to grandma in one sentence.

Candidate selection: drafted ten lines across cloud engineer, data analyst,
content moderator, game tester, drone operator, UX designer, social media
manager, AI trainer, cybersecurity analyst and ethical hacker. The first
idea (photos stored in the sky) was discarded as the field's stock line.
The winner keeps a specific job detail (being paid to break in before
criminals), lets grandma answer back with an action of her own (hiding her
password in the Bible), and ends on an identity she assigns, not a summary.
"""
import os
import sys

LINE = (
    "Grandma, banks pay me to break into their computers before "
    "criminals do; you hid your password in the Bible and promoted me "
    "to family burglar."
)


def validate(text):
    if not text or not text.strip():
        raise ValueError("blank line")
    if "\n" in text or "\r" in text:
        raise ValueError("must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("gate: 1 to 200 characters")
    if len(text.split()) > 25:
        raise ValueError("at most 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("must be one sentence")
    return text


def main():
    try:
        text = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
