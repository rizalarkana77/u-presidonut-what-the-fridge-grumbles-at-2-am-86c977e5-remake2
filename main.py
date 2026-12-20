"""Night-shift complaint desk, staffed by one refrigerator.

The grievance this time is not theft, it is optimism: the human
closes the door on the same leftovers, then reopens it seconds
later as if the menu inside might have quietly upgraded itself.
Soup does not get promoted. The fridge checked. Twice.
"""

from pathlib import Path
import os
import sys

CEILING = 139
# Final polish: the deadpan "I checked: no." is the fridge filing
# its report. It spends the spare budget on voice, not on more plot.
COMPLAINT = (
    "At 2 AM you open me, sigh at the leftovers, close me, then "
    "reopen me like the soup got promoted to pizza while you "
    "blinked. I checked: no."
)


def gate(text):
    """The competition gate, restated plainly: one line, short, real."""
    problems = []
    if not text.strip():
        problems.append("empty")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if len(text) > CEILING:
        problems.append(f"{len(text)} chars over a {CEILING} ceiling")
    if problems:
        raise SystemExit("fridge refuses: " + ", ".join(problems))
    return text


def destination():
    """Runner folder when given, a local output folder otherwise."""
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    root.mkdir(parents=True, exist_ok=True)
    return root / "entry.txt"


def main():
    text = gate(COMPLAINT)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)}/{CEILING} chars ({CEILING - len(text)} to spare) -> {target}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
