#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single line of text, the funniest excuse for being late,
to /output/entry.txt for the make.fun bounty
u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.

The output must stay exactly one line of 1 to 200 characters, so the
excuse is written as one literal string with a single trailing newline.
"""

import os


def main() -> None:
    """Write the excuse line to the output file."""
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(
            "My calendar invite rescheduled itself to 3 PM, RSVP'd yes on my behalf, and is now sitting in the meeting wondering where I am.\n"
        )


if __name__ == "__main__":
    main()
