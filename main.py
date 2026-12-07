#!/usr/bin/env python3
"""Write the worst sentence in a code review to /output/entry.txt.

Pure stdlib, deterministic, no network, no input. Writes exactly one
sentence, no trailing newline, then reads it back and asserts the
written bytes match the intended line.
"""

import hashlib

SENTENCE = (
    "I'm not blocking this PR, I'm just saying when this breaks prod at 3am, "
    "your name is the only one in the git blame."
)

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(SENTENCE) <= MAX_CHARS, (
        f"sentence must be 1-{MAX_CHARS} chars, got {len(SENTENCE)}"
    )
    assert SENTENCE.strip() == SENTENCE, "sentence must not have surrounding whitespace"
    data = SENTENCE.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == data, "read-back mismatch"
    print(f"wrote {len(SENTENCE)} chars, sha256={hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
