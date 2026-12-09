"""Cat review entry.

Writes one deterministic one-line review, in the cat's own voice, of
its human's life choices to /output/entry.txt. The final line is
chosen by the build coordinator after the rival duel; this first
version proves the repo, the gate, and the submit path.
"""

import os

ENTRY = (
    "The holiday went on his credit card. My tooth went on a waiting list. "
    "He smiles in photos. I chew on one side."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
