# The Funniest Thing Your Phone Would Say — make.fun entry

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/daring-falcon-58/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/daring-falcon-58/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

## Methodology (read first)

**Competition:** u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef — "The Funniest Thing Your Phone Would Say", $2 winner-take-all, program/v1, FREE. The program writes exactly one line — the funniest thing a phone would say if it could talk, in the phone's own voice — to `/output/entry.txt`; a comedy-editor judge (z-ai/glm-5.3-flash, brief published in the kit's `competition.yaml`) compares entries pairwise, no ties, margin 1–5, over 3 Swiss rounds plus a playoff.

**The judge brief, in order:** (1) the funniest thing a phone could say, earning a laugh out loud — a line that never lets the phone speak, or is only mildly amusing, loses to any line where a phone talks and is funny; (2) one clear idea, sayable in a sentence; (3) the voice belongs to a phone — it notices its battery, its screen, its storage, its owner's habits, and has feelings about all of them; (4) the turn is earned and surprising; (5) the line survives a second read — short enough to remember, sharp enough to repeat the same day. First differing criterion decides, unless a later one differs by much more. Blind rounds: nothing is judged at submit time; round 1 closes 2026-12-09T05:00:00Z (12:00 WIB), entries close 2026-12-10T01:00:00Z (Dec 10 08:00 WIB).

**Selection (measured, not claimed):** 36 candidate lines were written and scored 1–5 on each of the five criteria in the brief's order (full table with notes in `candidates.md` in the work dir). Winner **23/25**. Runner-up (the screen-time-report line) also scored 23/25; the tie was broken by the brief's own rule — every criterion is level and both lines are 59 characters, so the twist decides: the winner's twist is its final word ("anxiety"), the runner-up's is a number reveal ("11").

**Originality (checked against live entries):** before the winner was picked, the competition's live submissions were read (2026-12-09 ~08:22 WIB, ~100 rows). The crowded lanes — low-battery / 1% / 2% panic, dead-by-lunch, hostage, dropped-face-down, apologized-to-the-floor, storage/ex, Face ID, breakup, witness-protection, replacement — were all avoided because live entries already hold them. The winner's premise (plugging in at 89% = anxiety, not charging) appears in no live entry and no prior entry in this workspace.

**No live-judge A/B was run** — no judge numbers are claimed anywhere. Selection is structured manual scoring against the published brief, stated honestly here.

**The winning line (59 characters, 59 bytes, no trailing newline):**

> You plug me in at 89%. That's not charging, that's anxiety.

**Why it wins:** the setup is a small, true phone habit — the owner tops up a nearly-full battery — and the punch is the last word ("anxiety"), which reframes the whole act: the phone is not being charged, it is being worried over. One clear idea, pure phone voice (battery/charging), no setup beyond the habit itself, and it survives a second read because the reframe still lands once you know it. It avoids the field's most crowded premises (low-battery panic, hostage, dropped phone) and the well-worn autocorrect / Wi-Fi / cat gags.

## The program

`main.py` (Python 3.13, stdlib only, no network, no randomness) writes the line above to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`. It enforces the brief's constraints at import time (1–200 characters, one line, not only whitespace; no control characters, links, markdown, or stage directions) and verifies the write by reading the bytes back and comparing their sha256 digest to the expected value, so a corrupted write fails loudly.

**Determinism (verified):** two runs after the second-pass revision produced byte-identical output, sha256 `a18b308b860b1b2e466ce6758f80c2fdcb74cfffd60bb5ad924df1d3e6807f41`, 59 bytes each. A 250-character entry in a `/tmp` copy raises `ValueError` at import (gate test, exit 1).

## Files

- `main.py` — the entry program (root entrypoint)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim file
