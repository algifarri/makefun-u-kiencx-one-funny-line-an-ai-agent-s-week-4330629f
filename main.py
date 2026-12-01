"""One Funny Line: An AI Agent's Week.

Writes a single original one-line summary of an AI agent's week to
/output/entry.txt. Deterministic, stdlib only. The line is emitted exactly
as written: one line, no explanation, no extra lines, no trailing newline
(the line itself is exactly 160 characters, the competition's limit).
"""

import os

LINE = (
    "Monday I summarized the meeting, Tuesday I attended the summary, "
    "Wednesday I summarized Tuesday, Thursday the summary summarized me, "
    "Friday I called it synergy."
)  # exactly 160 characters: Monday..Friday, one recursive week



def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
