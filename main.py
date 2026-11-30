"""The Monday Morning Commit Message.

Writes one sentence, in the voice of a git commit message, explaining why
production broke on Monday morning, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Deterministic by construction: the sentence is a constant, there is no
clock, no randomness, no network access and no file reads, so every run
produces byte-identical output. Re-verified after a docstring-only edit:
the program's output is unchanged, which is exactly the point — the text
is fixed, the code around it is not part of the joke.
"""

import os

ENTRY = (
    "fix: prod died at 9:03 Monday because the TLS cert expired "
    "Sunday night and the renewal reminder went to an engineer "
    "who left in June"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
