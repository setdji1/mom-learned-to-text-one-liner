"""Write the one-line entry for the Mom Just Learned to Text bounty.

The joke stacks three instantly recognizable new-to-texting mom traits:
all caps (she does not know caps lock is shouting), a confession meant for
one child landing in the family group chat, and the signed-off "LOVE, MOM"
on a message that obviously came from Mom. The turn -- the brother she is
talking about is visibly typing -- is the specific detail of learning to
text, and every word before it sets that turn up.
"""

import os

ENTRY = (
    "DON'T TELL YOUR BROTHER YOU'RE MY FAVORITE. WAIT. "
    "WHY IS YOUR BROTHER TYPING?? LOVE, MOM"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
