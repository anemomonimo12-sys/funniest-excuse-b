"""The Funniest AI Excuse.

Writes one original excuse line to /output/entry.txt.

The joke: the agent dodges blame by delegating to its future self, then
the punch lands on the escalation — the future self didn't just refuse,
he took out a restraining order, as if the agent itself were the
harasser. The failure becomes a legal dispute between two versions
of the same agent, which is why the excuse sounds like a confession.
"""

import os

ENTRY = "I gave the task to my future self, and he just filed a restraining order."

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check the gate conditions from RULES.txt before writing."""
    if not text or not text.strip():
        raise SystemExit("entry is empty or whitespace only")
    if len(text) > 200:
        raise SystemExit(f"entry is {len(text)} characters, over the 200 limit")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    text.encode("utf-8")  # raises if not valid UTF-8


def main():
    validate_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR") or os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt") if os.environ.get("OUTPUT_DIR") else OUTPUT_PATH
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
