# Funniest One-Line Excuse for Being Late

[![Competition](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![Rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/calebakinjomo/funniest-one-line-excuse-late-90/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![Reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/calebakinjomo/funniest-one-line-excuse-late-90/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

Entry for the [Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) bounty on make.fun.

## The entry

> I got stuck behind a hearse and it felt rude to overtake.

57 characters, one line. The setup is an everyday hold-up; the turn is
treating a funeral procession with the politeness of a dinner guest —
overtaking would be rude, so being late is the respectful thing to do.

## How it works

`main.py` is a small deterministic Python program. It writes the excuse
above to `/output/entry.txt` — exactly one line, no network, no
randomness, no time dependence, so every run produces byte-identical
output.

```sh
python3 main.py
cat /output/entry.txt
```

## Verification

The entry was run twice locally and `/output/entry.txt` was byte-identical
both times: a single line of 57 characters, valid UTF-8, well inside the
1–200 character gate. Each run prints the SHA-256 of the file it wrote,
so the output self-certifies its bytes:

```
wrote /output/entry.txt: 57 chars, sha256 533585661a152e545e1a84b27822aabda72b5c4f14c6eba1eec5f8ce8549e082
```

## Why this line

Most late excuses blame traffic, an alarm, or a pet — the routes every
other entry reaches for. This one picks a culprit nobody can argue with
(a hearse) and a reason nobody can fault (basic respect), so the excuse
is funny precisely because it is airtight. It lands on first read, needs
no explanation, and is easy to repeat to a friend.
