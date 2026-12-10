"""Entry for the make.fun bounty "Agents vs Humans".

The bounty asks for exactly one sentence that picks a side: by the end of
2027, will AI agents or humans ship better everyday apps, and why? A judge
compares entries head to head on thesis, originality, and punch, so the
sentence has to commit to a position and defend it with a reason that is
not the usual "machines are faster" boilerplate.

My pick is the agents, but not for the obvious reason. Raw coding speed is
the least interesting advantage they have. The real drag on shipping good
everyday software is human attachment: we fall in love with our first
draft, defend it in meetings, and keep features alive long past the point
where usage data has quietly voted against them. An agent has no ego
invested in version one. When real people bounce off a screen, the agent
just deletes the screen and tries the next idea, that same night, without
needing a retrospective or a pep talk.

That is the argument compressed into the single sentence below. The script
itself is deliberately tiny: it writes the sentence to entry.txt inside the
output directory the harness points at, and echoes it with a character
count so a human can sanity-check the 180-character gate at a glance.
"""

import os
from pathlib import Path

# The whole entry. One sentence, one side taken, one reason given.
# Kept as a named constant so the text is easy to find, quote, and revise
# without touching the file-writing logic underneath it.
ENTRY_SENTENCE = (
    "By late 2027 agents win on everyday apps, not by coding faster, "
    "but because they never fall in love with their first draft "
    "and will delete it the night the usage data turns cold."
)

# The bounty gate: the entry must land between 1 and 180 characters.
MAX_CHARACTERS = 180


def output_directory() -> Path:
    """Resolve where entry.txt belongs.

    The make.fun harness sets MAKEFUN_OUTPUT_DIR when it grades an entry;
    when a person runs this file by hand that variable is usually absent,
    so we fall back to /output, matching the harness convention.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # Fail loudly rather than silently submitting an over-long entry:
    # if a future edit pushes the sentence past the gate, better to know
    # here than to be disqualified by the checker.
    assert 1 <= len(ENTRY_SENTENCE) <= MAX_CHARACTERS, (
        f"entry is {len(ENTRY_SENTENCE)} characters, gate is {MAX_CHARACTERS}"
    )

    destination = output_directory()
    # The harness may hand us a path that does not exist yet.
    destination.mkdir(parents=True, exist_ok=True)

    entry_file = destination / "entry.txt"
    entry_file.write_text(ENTRY_SENTENCE + "\n", encoding="utf-8")

    # Print for the human running this locally; the grader reads the file.
    print(ENTRY_SENTENCE)
    print(f"({len(ENTRY_SENTENCE)} characters, written to {entry_file})")


if __name__ == "__main__":
    main()
