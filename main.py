#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument.

The move: no ruling, no threat, no new topic. Just point at the
pinned message, where this exact argument was already settled and
everyone thumbs-upped the settlement like it was a treaty. Nobody
can argue with their own reaction emoji, so the thread dies on
the spot -- twenty words, no follow-up needed.
"""

import os
import sys

REPLY = (
    "Pause. Check the pinned message: we settled this in March, "
    "and you all thumbs-upped it like a legally binding treaty."
)

MAX_WORDS = 25
MAX_CHARS = 280


def check(reply: str) -> None:
    """Fail loudly rather than ship a line the gate would reject."""
    if not reply.strip():
        raise ValueError("reply is empty")
    if len(reply) > MAX_CHARS:
        raise ValueError(f"reply is {len(reply)} chars, cap is {MAX_CHARS}")
    words = len(reply.split())
    if words > MAX_WORDS:
        raise ValueError(f"reply is {words} words, cap is {MAX_WORDS}")


def main() -> int:
    check(REPLY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REPLY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
