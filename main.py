"""Write the one-line entry for the make.fun judge-laugh bounty.

The joke is built for a punchline-first judge: a concrete 2:13 a.m.
scene with real numbers (one margarita, 18 limes, 4 bags of ice), an
escalation that makes the fridge a character, and the twist saved for
the very last word, when it promotes itself to Management.
"""

import os

LINE = (
    "My smart fridge watched me make one sad margarita at 2:13 a.m., "
    "ordered 18 limes and 4 bags of ice, then quietly changed its "
    "display name to Management."
)

MAX_CHARS = 280


def check_gate(line: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over {MAX_CHARS}")


def main() -> None:
    check_gate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
