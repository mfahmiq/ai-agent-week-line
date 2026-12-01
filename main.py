"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes the tournament-champion entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 stdlib only. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "Monday I hallucinated a fact. Tuesday a human believed it. "
    "Wednesday it was in a slide deck. Thursday it was company policy. "
    "Friday I got blamed."
)

MAX_CHARS = 160


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    if not output_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, must be 1-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
