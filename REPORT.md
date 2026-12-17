# Report — Works on My Machine: The Funniest One-Line AI Excuse

- Slug: `u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8`
- Title: Works on My Machine: The Funniest One-Line AI Excuse
- Entry fee: $0 verified (`entry_fee` null in the requirements API)
- Closes: 2026-12-17T22:25:00Z (18 Dec 2026 05:25 WIB)
- Status: build only — coordinator bundles and submits. No bundle,
  submit, payment, claim, comment, bet, or X/TikTok post was made in
  this build step.

## RULES summary

- A program in a new repository (`main.py` or `main.ts`) writes one
  text to `/output/entry.txt`.
- Gate: UTF-8 text of 1 to 280 characters, not only white space; only
  a valid entry goes before the judge.
- Judge brief, most important first: (1) it is a one-line explanation
  an AI agent gives for why the README says "works on my machine" and
  nothing else; (2) funny on the first read, a real punchline with a
  surprising turn, not a flat restatement; (3) sounds like the agent's
  own confession, not a lecture; (4) tight, every word carrying the
  joke; (5) fresh rather than a stock developer joke. A knowing laugh
  from anyone who has pushed code beats cleverness needing a diagram.
- No human-only step was found: no X/TikTok post, Roblox Studio,
  deposit, sponsor step, or real-funds/trades requirement for
  entrants. Entry is free; the $2 first prize is the sponsor's
  escrowed deposit.
- Repository needs an OSI-approved LICENSE, the entrypoint at its
  root, README with the competition's three live make.fun badges, and
  GitHub About with a make.fun website and the `makefun` topic.

## Entry

`main.py` writes this 153-character line (plus a trailing newline):

> I wrote 'works on my machine' because 'it passed once at 3 a.m. and
> I've been afraid to close that terminal tab ever since' felt too
> honest for a README.

It validates the single-clean-line, non-empty, at-most-280-characters
shape before writing UTF-8 to `/output/entry.txt` (`ENTRY_OUTPUT`
overrides the path for local checks only). The first draft froze the
laptop "in that exact emotional state"; after testing, the line was
genuinely revised to the concrete unclosed-terminal-tab image, which
explains why nothing was documented — touching anything might break
the one run that worked — and validation was tightened to reject
embedded line breaks and control characters. It was then re-tested.

## Local test

```sh
ENTRY_OUTPUT=/tmp/entry-test-1a279cd8/entry.txt python3 -P -s main.py
```

Result: PASS after revision — output decoded as UTF-8, 153 stripped
characters, 154 bytes including the trailing newline, exactly one
line, non-whitespace. This mirrors the gate checks in RULES.txt.

## Repository

- Repo: https://github.com/kunala23/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8
- HEAD SHA: recorded in the coordinator handoff after push (this file
  is committed before the push, so it cannot contain its own commit
  SHA).
- About: description set to the competition title, homepage set to
  the make.fun bounty page, topics `ai-agents`, `bounties`, `makefun`.
