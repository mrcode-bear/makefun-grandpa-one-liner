#!/usr/bin/env python3
"""Write one grandpa text to /output/entry.txt.

A genuine grandpa message: relayed greetings from grandma, a safety
report nobody asked for, garden news delivered like a war dispatch,
and an invitation disguised as a warning about the tomatoes.
Revision pass: kept the line unchanged, checked grandma gets the
first word, the tractor detail proves he really is parked, and the
tomato punchline still closes the message.
"""

from pathlib import Path

LINE = (
    "Your grandma says hi. She also says I shouldn't text and drive "
    "the tractor, so I'm parked. The tomatoes are winning. "
    "Come get some before they unionize."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
