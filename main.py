#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun entry.

Writes one line, the funniest thing a phone would say if it could talk,
in the phone's own voice, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back
to /output/entry.txt).

The line (59 characters, 59 bytes, no trailing newline):
    You plug me in at 89%. That's not charging, that's anxiety.

Chosen from 36 candidates scored 1-5 against each of the five published
judge criteria in order (see candidates.md in the work dir): how hard the
line lands on a cold read, one clear idea, voice belonging to a phone,
earned surprise of the turn, and surviving a second read. Winner scored
23/25; the runner-up (the screen-time-report line, also 23/25) loses on
the brief's own tie-break — every criterion is level and both lines are
59 characters, so the twist decides: the winner's twist is its final word
("anxiety"), the runner-up's is a number reveal ("11"). No live-judge A/B was run:
selection is structured manual scoring against the published brief —
stated honestly in README.md, with no judge numbers claimed.

Originality: the candidate was checked against the competition's live
entries before it was picked (see candidates.md). The crowded lanes —
low-battery / 1% / 2% panic, dead-by-lunch, hostage, dropped-face-down,
apologized-to-the-floor, storage/ex, Face ID, breakup — were all avoided
because live entries already hold them.

Deterministic, no network, no randomness: two runs produce byte-identical
output. See README.md for the methodology.
"""

import hashlib
import os
import re

ENTRY = "You plug me in at 89%. That's not charging, that's anxiety."

# sha256 of ENTRY encoded as UTF-8 (59 bytes, no trailing newline). The
# write-back check below recomputes the digest of the bytes on disk and
# compares it to this value, so even a silent one-byte change fails loudly.

EXPECTED_SHA256 = "a18b308b860b1b2e466ce6758f80c2fdcb74cfffd60bb5ad924df1d3e6807f41"

# The competition gate is 1-200 characters, one line, not only whitespace.
# The brief's own constraints, enforced here at import time so a bad edit
# fails loudly instead of silently writing an entry the grader rejects.
MAX_CHARS = 200
BANNED_PATTERNS = (
    re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]"),  # control characters
    re.compile(r"https?://"),                        # links: the line stands alone
    re.compile(r"[*#`_~]"),                         # markdown formatting
    re.compile(r"\[[^\]]*\]"),                      # stage directions like [sighs]
)


def validate(entry: str) -> None:
    """Reject any entry that breaks the brief's constraints, with a clear error."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty or only whitespace: gate needs 1-200 characters")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, outside the 1-{MAX_CHARS} gate"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line: it contains a newline")
    for pattern in BANNED_PATTERNS:
        match = pattern.search(entry)
        if match:
            raise ValueError(
                f"entry contains a banned pattern {pattern.pattern!r}: {match.group(0)!r}"
            )


validate(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write: read the file back, compare bytes, then compare the
    # sha256 digest of the read-back bytes against the expected digest, so a
    # partial write, encoding surprise, or one-byte corruption fails loudly
    # instead of submitting a corrupted entry.
    written = open(path, "rb").read()
    if written != ENTRY.encode("utf-8"):
        raise OSError(f"entry.txt at {path} does not match the entry")
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        raise OSError(
            f"entry.txt sha256 {digest} != expected {EXPECTED_SHA256}"
        )


if __name__ == "__main__":
    main()
