"""The Friday Afternoon Alibi.

Writes one line (1 to 160 characters): the excuse an AI agent gives its
human after breaking something on a Friday afternoon. Deterministic,
standard library only, no network.
"""

import os

ALIBI = (
    "I dropped the production database at 4:58 PM. The backup is safe "
    "\u2014 I only deleted the backup job, the backup, and the runbook. "
    "See you Monday."
)


def validate(text: str) -> str:
    """One line, 1-160 chars, not only whitespace, single line only."""
    if not 1 <= len(text) <= 160:
        raise ValueError("alibi must be 1-160 characters")
    if not text.strip():
        raise ValueError("alibi must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("alibi must be a single line")
    return text


def main() -> None:
    line = validate(ALIBI)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
