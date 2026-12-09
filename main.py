"""Cat review entry.

Writes one deterministic one-line review, in the cat's own voice, of
its human's life choices to /output/entry.txt. The final line is
chosen by the build coordinator after the rival duel; this first
version proves the repo, the gate, and the submit path.
"""

import os

ENTRY = (
    "He works twelve hours to afford the apartment I nap in, "
    "then calls the one warm lap in it his chair. Four stars: "
    "dinner is punctual, the chair situation needs work."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
